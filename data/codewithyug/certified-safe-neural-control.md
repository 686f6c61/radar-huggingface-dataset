# codewithyug/certified-safe-neural-control

## Resumen

`certified-safe-neural-control` es un paquete de pesos y un marco de certificación de seguridad para control robótico, publicado por el usuario `codewithyug` bajo licencia MIT. El repositorio acompaña al artículo *Certified-Safe Neural Control Under Closed-Loop Distribution Shift* (2026) y propone combinar barreras de control neuronales (Neural CBF) verificadas formalmente con una capa de calibración conformal adaptativa en línea (`AdaptNC`) para filtrar acciones de control nominales antes de aplicarlas al robot. No es un modelo de lenguaje: es un conjunto de redes MLP pequeñas que actúan como filtros de seguridad en tiempo real, resueltas mediante un programa cuadrático convexo (QP) con OSQP.

El paquete incluye tres checkpoints en PyTorch orientados a dos morfologías: un robot móvil terrestre de 4 dimensiones de estado y 2 de control (variantes de 64x64 y 128x128x64 neuronas) y un cuadricóptero SE(3) de 12 dimensiones de estado y 4 de control (MLP 64x64). Las frecuencias máximas de resolución declaradas están entre 820 y 884 Hz, y la verificación formal se realiza mediante *branch and bound* (BaB).

Su relevancia radica en que aborda el problema de la deriva de distribución en lazo cerrado —viento lateral, degradación de fricción, cambios de carga no modelados— sin recurrir a un margen conservador fijo, manteniendo tasas de violación de seguridad del 0 % con cobertura empírica del 99,55 % según los resultados reportados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con activación Tanh (redes de barrera de control neuronal, Neural CBF) más capa de calibración conformal adaptativa en línea (`AdaptNC`) y QP convexo resuelto con OSQP |
| Parametros totales | No disponible en la información proporcionada (redes de 64x64, 128x128x64 y 64x64 neuronas según el checkpoint) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control numérico) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`): `checkpoints/cbf_dubins.pt`, `checkpoints/cbf_dubins_production.pt`, `checkpoints/cbf_quadrotor.pt` |

## Arquitectura y entrenamiento

El sistema se compone de tres capas. La primera es una red neuronal de barrera de control `h_θ(x)` que define una función de seguridad diferenciable sobre el espacio de estados del robot. La segunda es un margen conformal adaptativo `γ_t` que se actualiza en línea según la discrepancia entre la derivada de la barrera real y la modelada, normalizada por una estimación de desviación `σ̂_t`, con una tasa de aprendizaje `η` y un umbral de riesgo `α_risk`; el margen se recorta entre 0 y `γ_max`. La tercera es un programa cuadrático convexo resuelto en tiempo real con OSQP que minimiza `½‖u − u_nominal‖² + p_relax‖δ‖²` sujeto a la restricción de barrera `L_f h_θ(x) + L_g h_θ(x) u ≥ −α_cbf (h_θ(x) − γ_t) − δ`, con `δ` como variable de relajación.

La dinámica asumida es control-afín: `ẋ = f(x) + g(x)u + w(t)`, donde `w(t)` representa la deriva de distribución no estacionaria en lazo cerrado. Para manipuladores multi-eslabón se define una barrera por eslabón `k` como la distancia mínima entre el segmento del eslabón y el obstáculo menos un radio de seguridad `R_safe`, con gradiente analítico mediante jacobianas `J_A(q)` y `J_B(q)`. La verificación formal de las barreras neuronales se realiza mediante *branch and bound* (BaB). No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se empleó RLHF, DPO o aprendizaje por refuerzo seguro con recompensas específicas.

## Capacidades

- Filtrado de seguridad en tiempo real sobre acciones de control nominales generadas por cualquier política (RL, MPC, control clásico).
- Certificación formal de barreras de control neuronales mediante *branch and bound*.
- Calibración conformal adaptativa en línea para distribuciones no intercambiables (`AdaptNC`).
- Gestión de deriva de distribución en lazo cerrado hasta `κ = 2.0` (viento lateral, degradación de fricción, cambios de masa de carga no modelados).
- Control de robots móviles diferenciales tipo Dubins (4D estado, 2D control) y cuadricópteros SE(3) (12D estado, 4D control).
- Formulación de barreras multi-eslabón para manipuladores de cuerpo completo, con barrera por eslabón y gradiente analítico.
- Resolución de QP convexo con OSQP a frecuencias de 820–884 Hz según checkpoint.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Robots móviles autónomos (AMR) en almacenes: el checkpoint `cbf_dubins.pt` filtra las consignas de velocidad y giro de la política nominal a 884 Hz, evitando colisiones con operarios u obstáculos cuando el modelo de fricción del suelo no coincide con el real.
- Drones de inspección en exteriores: `cbf_quadrotor.pt` actúa sobre las 4 entradas de control (empuje y momentos) del cuadricóptero SE(3) a 820 Hz, manteniendo distancia mínima certificada frente a obstáculos bajo ráfagas de viento no modeladas.
- Manipuladores industriales con carga variable: la formulación de barreras por eslabón permite garantizar ausencia de colisión de toda la geometría rígida del brazo frente a obstáculos cuando la masa de la pieza transportada cambia entre ciclos.
- Integración en pipelines de aprendizaje por refuerzo seguro: el filtro se coloca como capa de proyección entre la política entrenada y los actuadores, de modo que las violaciones de seguridad se reduzcan sin reentrenar la política.
- Validación y certificación previa a despliegue: la verificación formal con BaB y la cobertura conformal empírica (99,55 % reportada) sirven como evidencia documental para auditorías de seguridad en sistemas autónomos.
- Simulación y gemelos digitales: el pipeline puede ejecutarse en bucle cerrado contra simuladores de dinámica para medir tasas de violación antes de transferir los pesos al robot físico.
- Sistemas de conducción asistida de bajo nivel: el filtro puede envolver políticas de seguimiento de carril o de evitación de obstáculos en vehículos de interior con dinámica tipo Dubins.

## Benchmarks y rendimiento

Resultados reportados por el autor bajo deriva de distribución en lazo cerrado no estacionaria hasta `κ = 2.0`:

| Metodo | Tasa de violacion de seguridad (%) | Cobertura empirica de seguridad (%) | Frecuencia media de resolucion (Hz) | Holgura minima h_min (m) |
|---|---|---|---|---|
| Nominal (politica sin filtrar) | 41,82 | 58,18 | N/A | −0,284 (colision) |
| CBF-QP estandar (no adaptativo) | 10,36 | 89,64 | 892 | −0,071 (colision) |
| CBF conservador en peor caso | 0,00 | 100,0 | 874 | +0,412 (sobreconservador) |
| CBF conformal adaptativo propuesto | 0,00 | 99,55 | 884 | +0,148 (optimo certificado) |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, sobre tareas estándar de RL seguro como Safety-Gym o PyBullet) ni comparaciones con políticas de referencia distintas de las tres filas mostradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Las redes son MLP de 64x64 a 128x128x64 neuronas, por lo que el peso de los parámetros es del orden de decenas de miles de flotantes; el cuello de botella es la resolución del QP con OSQP, no la memoria.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño de las redes, cualquier GPU consumer moderna es suficiente; el requisito real es cumplir la latencia de resolución (< 2 ms declarados en el ejemplo de uso).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte PyTorch; no se detallan modelos concretos.
- Opciones de despliegue: PyTorch con las dependencias `torch`, `cvxpy`, `osqp` y `numpy`; el pipeline se instancia con `CertifiedSafetyPipeline.from_pretrained(...)`. No se mencionan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: el ejemplo de uso declara tiempos de resolución inferiores a 2 ms por acción; las frecuencias medias reportadas en benchmarks están entre 820 y 892 Hz según el método.

## Comparativa con modelos similares

| Modelo / metodo | Tipo | Estado / control | Frecuencia (Hz) | Tasa de violacion (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Certified-Safe Neural Control (este) | Neural CBF + conformal adaptativo | 4D/2D y 12D/4D | 884 | 0,00 | MIT | Pesos y código en Hugging Face |
| CBF-QP estandar (no adaptativo) | CBF clásico sin margen adaptativo | Depende de la formulación | 892 | 10,36 | No aplica (método) | Implementaciones abiertas en la literatura |
| CBF conservador en peor caso | CBF con margen fijo conservador | Depende de la formulación | 874 | 0,00 | No aplica (método) | Implementaciones abiertas en la literatura |
| Política nominal sin filtrar | Control sin capa de seguridad | Depende de la política | N/A | 41,82 | Depende de la política | Depende de la política |

No se dispone en la información proporcionada de comparaciones con otros paquetes de pesos publicados de Neural CBF (por ejemplo, implementaciones de Safety-Gym o de Neural CBF para cuadricópteros) ni de referencias a modelos comparables concretos con sus cifras.

## Limitaciones y advertencias

- Los resultados de benchmarks provienen únicamente del autor; no hay evaluación independiente en la información disponible.
- La verificación formal con BaB se declara para los tres checkpoints, pero no se detallan en la información proporcionada los dominios de estado sobre los que se verificó ni las hipótesis de la dinámica.
- La garantía de seguridad descansa en la validez de la dinámica control-afín asumida (`f(x) + g(x)u + w(t)`) y en la cota de la deriva `w(t)`; si el sistema real se aleja de ese modelo más allá de lo calibrado, la cobertura conformal puede degradarse.
- La cobertura empírica reportada es del 99,55 %, no del 100 %; existe un margen residual de violación no nulo.
- El margen adaptativo `γ_t` está acotado por `γ_max`; deriva de distribución sostenida por encima de ese límite puede volver el filtro insuficiente o, en el extremo opuesto, excesivamente conservador.
- No se especifican sesgos ni limitaciones idiomáticas porque el modelo no procesa lenguaje.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el usuario debe asumir la responsabilidad de validar la seguridad en su aplicación concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que el paquete es mínimo; conviene verificar la integridad de los checkpoints antes de usarlos en producción.
- El ejemplo de uso importa `src.pipeline`, módulo que debe existir en el repositorio clonado; no se detalla su contenido en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/codewithyug/certified-safe-neural-control
- Space de demostración: https://huggingface.co/spaces/codewithyug/certified-safe-neural-control
- Artículo citado: *Certified-Safe Neural Control Under Closed-Loop Distribution Shift* (2026), referencia arXiv sin identificador en la información disponible.
