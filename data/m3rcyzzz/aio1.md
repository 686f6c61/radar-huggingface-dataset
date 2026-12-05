# M3rcyzzz/AIO1

## Resumen

AIO1 es una red neuronal preentrenada de extremo a extremo, con aproximadamente 131 millones de parámetros, concebida como un controlador genérico multivariable de control avanzado de procesos (APC) para plantas industriales. Lo desarrolla el autor independiente M3rcyzzz y se distribuye con licencia MIT. A diferencia de un APC convencional, no requiere una prueba de escalón de puesta en marcha ni ejecuta en tiempo de inferencia un identificador, un solucionador MPC o un bucle PID subyacente: recibe únicamente lecturas normalizadas de instrumentación pública y actúa directamente sobre las válvulas.

El modelo se enmarca en la categoría de aprendizaje por refuerzo aplicado a control de procesos. Su interfaz es agnóstica a la planta: variables controladas, consignas, bandas, límites, prioridades, perturbaciones medidas, aperturas de válvula, límites de velocidad, emparejamientos opcionales de lazo y el intervalo de muestreo. A partir de su propio historial en bucle cerrado infiere la dinámica, el tiempo muerto y la deriva operativa de la instalación.

Es relevante ahora porque representa un intento de sustituir la ingeniería de identificación planta por planta por un único modelo preentrenado que arranca en bucle cerrado sobre plantas no vistas. Según la model card, el checkpoint publicado corresponde a la etapa 15B (ronda 50 del Hub), con unos 8,9 millones de pasos acumulados de entorno RL de caja negra en horizontes de 384 pasos, todo ello en simulación y sin validación en plantas industriales reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espaciotemporal (12 capas, ancho 768, 12 cabezas, RoPE, QK-Norm, KV caching) con memorias recurrentes persistentes (EMA multicanal y atención lineal DeltaNet) |
| Parametros totales | 131.005.519 (~131 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | atención temporal causal de 128 pasos; atención multicanal con 8 retardos fijos de 1 a 64 pasos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de control, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La red de inferencia es un único modelo autónomo. Codificadores compartidos y adimensionales proyectan cada variable controlada, perturbación medida y válvula a vectores de 768 dimensiones, de modo que un mismo conjunto de pesos se adapta de forma nativa a plantas de cualquier tamaño (entrenado con configuraciones de 12×5, 24×10 y 48×20). Sobre esa representación se apilan 12 capas Transformer espaciotemporales que combinan atención temporal causal de 128 pasos, atención multicanal de múltiples retardos en 8 desfases fijos (de 1 a 64 pasos) para tiempos muertos largos, atención de interacción simultánea entre canales para la coordinación multivariable y una red feed-forward de 3.072 unidades. Se añaden dos memorias recurrentes persistentes: una EMA multicanal multiescala (de 4 a 2.048 pasos) para deriva lenta y niveles, y una memoria de acoplamiento por atención lineal en línea (DeltaNet) actualizada en O(1) por paso que estima ganancias válvula-sensor en vivo y movimientos en vuelo dentro del tubo de retardo, con filtrado de valores atípicos de Cauchy y una salvaguarda de signo en régimen estacionario. La cabeza de acción es directa, con escalado adaptativo del tamaño de paso y acotación de límites de velocidad mediante tanh.

El entrenamiento se realizó con RL de caja negra sobre el simulador Hflash. El reparto de escenas es bidireccional: un 75 % de escenas generadas por procedimientos (9 familias que cubren tiempo muerto largo, respuesta inversa, no linealidad fuerte, perturbaciones de carga no medidas de 4 a 12 veces la banda, límites duros y fallos) y un 25 % de escenas mecanicistas (18 unidades ODE/DAE). La evaluación emplea 20 escenas mecanicistas no vistas, pistas congeladas de multiescala, deriva, fallos y emparejamiento ciego, y los simuladores comerciales externos NeqSim y DWSIM. La etapa A es un calentamiento con DAgger en línea (85 % estudiante, 15 % profesor), donde solo los episodios emparejados imitan a un profesor MPC que usa exclusivamente instrumentos públicos. La etapa B aplica RL de caja negra en horizontes de 384 pasos (γ = 0,995), pasando de PPO a GRPO contrafactual sin redes de valor ni imitación del profesor, con 4 rollouts paralelos por planta, evento y semilla idénticos, exploración por bloques de 1/4/8 pasos, ruido de exploración escalado por dimensión, región de confianza KL con EMA móvil y escalas de paso Muon 1D/2D más AdamW sincronizadas con DiLoCo multi-GPU.

## Capacidades

- Control multivariable de proceso en bucle cerrado sobre plantas no vistas, sin prueba de escalón de puesta en marcha.
- Inferencia de dinámica, tiempo muerto y deriva operativa a partir del historial de bucle cerrado.
- Manejo de variables controladas, consignas, bandas, límites, prioridades y perturbaciones medidas.
- Coordinación entre canales mediante atención de interacción simultánea.
- Gestión de tiempos muertos largos gracias a la atención multicanal de 8 retardos fijos.
- Seguimiento de deriva lenta y niveles mediante memoria EMA multiescala.
- Estimación en línea de ganancias válvula-sensor y de movimientos en vuelo (memoria DeltaNet).
- Respeto de límites de velocidad de válvula mediante acotación tanh.
- Soporte opcional de emparejamiento de lazos y direcciones conocidas de válvula.
- No dispone de tool calling, function calling, capacidades de agente conversacional ni procesamiento de lenguaje o visión.

## Casos de uso

- Control de columnas de destilación: el modelo puede operar la coordinación multivariable entre temperaturas de plato, presiones y reflujo usando solo lecturas públicas, infiriendo el tiempo muerto característico de la columna a partir de su historial en bucle cerrado.
- Regulación de reactores con respuesta inversa: las familias de escenas de entrenamiento incluyen respuesta inversa y no linealidad fuerte, por lo que el controlador puede gestionar dinámicas no monótonas sin un identificador previo.
- Gestión de perturbaciones de carga no medidas: el filtrado de Cauchy de la memoria DeltaNet está diseñado para absorber shocks repentinos de carga de 4 a 12 veces la banda, lo que encaja en procesos con perturbaciones intermitentes.
- Sustitución de MPC en plantas con modelo obsoleto: al no requerir un modelo congelado en t=0, resulta adecuado para instalaciones donde la deriva de ganancia (±35 % a ±65 %) degrada un MPC de modelo estático.
- Control de válvulas con desgaste: la acotación de límites de velocidad y la estimación en línea de ganancias permiten compensar el desgaste progresivo de actuadores sin recalibración manual.
- Prototipado y evaluación en simuladores comerciales: puede desplegarse contra NeqSim o DWSIM para comparar su comportamiento frente a un MPC industrial antes de cualquier pilotaje real.
- Investigación en RL para control: sirve como referencia reproducible para estudiar generalización entre plantas de distinto tamaño (12×5, 24×10, 48×20) con la misma red.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre AIOGym Bench (escala 0-100, 720 pasos; 0 = válvulas congeladas, 100 = MPC oráculo privilegiado estrictamente causal). Todas las plantas están excluidas del entrenamiento y se comparan contra un MPC de modelo estático con puesta en marcha robusta congelada en t=0.

| Pista AIOGym Bench | Unidades | AIO1 (Stage 15B r50) | MPC de modelo estático |
|---|---:|---:|---:|
| `mech-industrial` (6 escenas industriales con deriva) | 6 | 89,7 (100 % seguro) | 90,3 |
| `GasLib` | no disponible | 95,2 | 53,3 |
| `shift-12x5` (deriva permanente) | no disponible | 66,3 | 39,2 |
| NeqSim 3.30 | no disponible | 83,0 (100 % seguro) | 32,3 |
| DWSIM 10.3 | no disponible | 45,0 (100 % seguro) | −38,6 |
| Media de las 7 pistas principales | no disponible | 46,4 | 58,6 |

La model card indica además una mejora de +4,3 puntos sobre la versión r82 (42,1) en la media de las 7 pistas principales. No se han publicado en la información disponible resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros), que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 131 M parámetros en fp32 los pesos ocupan aproximadamente 0,52 GB, y el repositorio completo pesa 3,7 GB (incluye artefactos adicionales).
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM libre debería poder alojar los pesos, aunque la memoria KV y las memorias recurrentes añaden consumo no cuantificado.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se especifican requisitos mínimos ni GPUs concretas validadas.
- Opciones de despliegue: no disponible; la librería declarada es pytorch y no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no encajan con un modelo de control numérico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIO1 | ~131 M | 128 pasos temporales + 8 retardos | Control APC neuronal de extremo a extremo | MIT | Hugging Face, ModelScope, GitHub |
| MPC de modelo estático (referencia industrial) | no aplica | no aplica | Optimización con modelo congelado en t=0 | no aplica | Comercial/industrial |
| MPC oráculo privilegiado (referencia de evaluación) | no aplica | no aplica | MPC con acceso a información privilegiada | no aplica | Solo como referencia de benchmark |

No se dispone en la información proporcionada de otros modelos neuronales de control APC comparables en parámetros, contexto y licencia.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card lo califica explícitamente como no validado en plantas industriales reales; todo el entrenamiento y la evaluación son en simulación.
- Rendimiento medio por debajo del MPC de modelo estático en las 7 pistas principales (46,4 frente a 58,6), aunque lo supera en deriva permanente y en simuladores comerciales externos.
- Riesgo de comportamiento inseguro fuera de la distribución de entrenamiento: las familias de escenas cubiertas son finitas y no garantizan cobertura de todas las dinámicas industriales.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones incorrectas ante dinámicas no modeladas.
- Limitaciones de contexto: ventana temporal de 128 pasos y retardos fijos de hasta 64 pasos; dinámicas con tiempos muertos mayores podrían quedar fuera de su alcance.
- Idiomas: no aplica; el modelo no procesa lenguaje.
- Licencia MIT: permite uso comercial, pero la ausencia de validación real traslada al integrador toda la responsabilidad de seguridad funcional.
- En producción industrial sería necesario un análisis de seguridad funcional, límites de actuación externos y supervisión humana, dado que el modelo actúa directamente sobre válvulas.

## Enlaces

- Hugging Face: https://huggingface.co/M3rcyzzz/AIO1
- ModelScope: https://www.modelscope.cn/models/M3rcyzzz/AIO1
- Repositorio de código: https://github.com/M3rcyzzz/AIOGym2
- Simulador y benchmark: https://github.com/M3rcyzzz/Hflash
- Progreso de investigación y repeticiones: https://m3rcyzzz.club/aio/
