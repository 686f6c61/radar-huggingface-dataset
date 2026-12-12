# daibfc/h2r-weights

## Resumen

H2R es un conjunto de políticas de control de cuerpo completo para el robot humanoide Unitree G1, orientadas a tareas de loco-manipulación: caminar hasta una caja, agarrarla, transportarla y depositarla. Lo desarrolla el usuario daibfc y se apoya en SONIC, el modelo de NVIDIA GR00T-WholeBodyControl, que permanece congelado en la mayoría de las variantes mientras las políticas publicadas actúan como residuos entrenados sobre él. El repositorio incluye además una variante "flagship" en la que SONIC se afina directamente sobre el conjunto de datos propio.

El modelo resuelve un problema concreto de robótica: la manipulación de objetos voluminosos con un humanoide de dos manos y locomoción simultánea, un escenario donde las referencias de movimiento no suelen ser fiables. Para ello emplea referencias retargetizadas del dataset OMOMO, con pares de referencias limpias y corrompidas, y entrenamiento con PPO en Isaac Lab. La relevancia actual radica en que publica pesos, configuraciones y una base de steering que permiten reproducir la evaluación, algo poco habitual en políticas de loco-manipulación de humanoides.

El repositorio ocupa 4,3 GB e incluye checkpoints en formato `.pt` (PyTorch) con estado de política, función de valor y optimizador, además de los pesos congelados de SONIC. No es un modelo de lenguaje ni procesa texto: es un artefacto de robótica con pipeline declarado como "robotics" y etiquetas de control de cuerpo completo y Unitree G1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas residuales PPO sobre SONIC (GR00T-WholeBodyControl) congelado; variante flagship con fine-tune de SONIC (encoder g1 + decoder g1_dyn) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en coma flotante) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | `.pt` (PyTorch, incluye estado de política, valor y optimizador) y `config.yaml` por carpeta |

## Arquitectura y entrenamiento

Las políticas se construyen como residuos sobre SONIC congelado: la red base genera la acción de cuerpo completo y la política residual añade una corrección. El entrenamiento se realizó con PPO en Isaac Lab sobre movimientos `largebox` de OMOMO retargetizados, usando únicamente pares de referencias limpias y corrompidas. La variante `flagship_ft_18k` no es un residuo: afina SONIC completo (encoder g1, decoder g1_dyn y columnas de entrada de caja) sobre el mismo conjunto de entrenamiento, con receta "squeeze" y semilla 505, en un único checkpoint del paso 18000.

Hay dos configuraciones de manos (goma R15 y Dex3 P23) y dos fuentes de información sobre la caja: un estimador desplegable basado en cámara virtual y odometría (R15 y flagship) o la pose privilegiada del simulador (P23). La evaluación flagship es "gated": la SONIC publicada actúa hasta que se abre la puerta de interacción planificada (una muñeca planificada a menos de 0,55 m de la caja) y después lo hacen las redes afinadas. El repositorio incluye también una matriz de steering de tokens (`A_nav150.npz`, formato `steer_basis_v1`, forma [2, 64] float32) que mapea correcciones de pelvis a desplazamientos sobre los tokens del encoder g1, con regla de ritmo basada en error de progreso del plan, ganancia 160 por metro y tope de 15 cm.

## Capacidades

- Control de cuerpo completo de un Unitree G1 para caminar, agacharse, agarrar una caja, transportarla y depositarla.
- Loco-manipulación integrada: locomoción y manipulación bimanual en una sola política.
- Dos morfologías de mano: goma R15 y Dex3 P23.
- Entrada de caja desplegable mediante estimador (cámara virtual más odometría) en R15 y flagship; entrada privilegiada de simulador en P23.
- Steering de ritmo mediante matriz de tokens sobre el encoder g1, con presets como `nav150_off1`.
- Evaluación híbrida: base SONIC hasta la puerta de interacción y política residual o afinada después.
- No soporta tool calling, agentes de texto, razonamiento simbólico ni capacidades multilingües.

## Casos de uso

- Investigación en loco-manipulación de humanoides: reproducir el benchmark HOI2ROI feasible43 (43 casos fuera de distribución por 8 episodios) para comparar políticas residuales frente a fine-tunes completos de SONIC.
- Prototipado de agarre y transporte de cajas en simulación: usar `r15/` con el estimador de caja para validar un pipeline desplegable sin verdad de simulador antes de trasladarlo a hardware.
- Evaluación de robustez ante referencias corruptas: el entrenamiento con pares limpios y corrompidos permite medir la degradación de la política cuando la referencia de movimiento es imperfecta.
- Ajuste de ritmo de marcha: aplicar la matriz `A_nav150` para corregir el avance según el error de progreso del plan, útil en estudios de steering de políticas de cuerpo completo.
- Benchmarking de fine-tune completo frente a residuos: comparar `flagship_ft_18k` (94,2 % pickup, 91,2 % éxito con steering `nav150_off1`) con las variantes residuales para decidir qué arquitectura conviene en producción.
- Docencia y divulgación en robótica: emplear los checkpoints y configuraciones para ilustrar el entrenamiento PPO en Isaac Lab y la evaluación con puertas de interacción.

## Benchmarks y rendimiento

Resultados publicados en la model card. Benchmark v3, HOI2ROI feasible43 (430 episodios), steering estándar `nav150_off1`:

| Política | Pickup | Éxito |
|---|---|---|
| `flagship_ft_18k` (fine-tune completo, gated) | 94,2 % | 91,2 % |
| `flagship_ft_16k` (fine-tune completo, gated) | 87,0 % | 84,2 % |
| `degen_v2_19k` híbrido (escala de caja 0,7601, 344 episodios) | 58,7 % | 40,7 % |

Resultados de referencia sin steering, HOI2ROI feasible43 con caja a tamaño completo:

| Política | Pickup | Éxito |
|---|---|---|
| R15, estimador de caja (emulador) | 29,4 % | 20,1 % |
| R15, pipeline de cámara real (sim) | 29,7 % | 20,9 % |
| P23 | 20,3 % | 11,3 % |

Advertencia del autor: los movimientos HOI2ROI se generaron para una caja escalada ×0,76 (unos 25 cm) y estas cifras usan la caja a tamaño completo; R15 es específico de un único tamaño de caja.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 4,3 GB e incluye pesos congelados de SONIC y estados de optimizador, por lo que el checkpoint completo no refleja el coste de inferencia.
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento se realizó en Isaac Lab, lo que habitualmente requiere GPU NVIDIA, pero no se especifica modelo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el código de referencia es el repositorio `BFCmath/H2ROI` (fork de NVIDIA GR00T-WholeBodyControl), con evaluación mediante `scripts_sonic_render/eval/run_eval.py --checkpoint <carpeta>/model_step_015000.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada de caja | Manos | Éxito publicado | Licencia |
|---|---|---|---|---|---|
| H2R `flagship_ft_18k` | Fine-tune completo de SONIC | Estimador desplegable | R15 | 91,2 % (con steering) | nvidia-open-model-license |
| H2R `r15/` | Residuo sobre SONIC congelado | Estimador desplegable | R15 | 20,1 % (sin steering) | nvidia-open-model-license |
| H2R `p23/` | Residuo sobre SONIC congelado | Pose privilegiada de simulador | Dex3 | 11,3 % (sin steering) | nvidia-open-model-license |
| SONIC (NVIDIA GR00T-WholeBodyControl) | Política base de cuerpo completo | no disponible | no disponible | no disponible en esta ficha | nvidia-open-model-license |

No se dispone de datos de otras políticas comparables de loco-manipulación de humanoides en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de código `BFCmath/H2ROI` es privado y requiere acceso de colaborador; sin él no se pueden cargar ni evaluar los checkpoints.
- R15 está entrenado para un único tamaño de caja; los resultados con cajas de otras dimensiones no están validados.
- La evaluación flagship es "gated": mezcla la SONIC publicada con las redes afinadas, por lo que las cifras no corresponden a la política afinada actuando sola.
- `flagship_ft_16k` está superado por `flagship_ft_18k`; usar el primero solo por reproducibilidad.
- Los resultados de referencia sin steering son bajos (11-30 % de éxito), lo que indica fragilidad fuera de distribución.
- P23 depende de la pose privilegiada del simulador y no es directamente desplegable en hardware real.
- Los números de "headline" con steering completo más steering de caja están pendientes (TBD) según el autor.
- Riesgo de alucinación y sesgos lingüísticos: no aplica, al no ser un modelo de lenguaje.
- Licencia NVIDIA Open Model License: conviene revisar sus términos antes de uso comercial, especialmente en lo relativo a redistribución de pesos derivados.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/daibfc/h2r-weights
- Dataset de calibración de steering: https://huggingface.co/datasets/daibfc/h2r-steering-calib
- Bases de steering: https://huggingface.co/daibfc/h2r-steering
- Código (privado, acceso de colaborador): https://github.com/BFCmath/H2ROI
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
