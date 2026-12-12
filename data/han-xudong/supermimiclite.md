# han-xudong/SuperMimicLite

## Resumen

SuperMimicLite es un conjunto de políticas de control para el robot humanoide Unitree G1 orientadas al seguimiento de movimiento (motion tracking) en simulación MuJoCo. Lo desarrolla han-xudong y se publica como artefacto reproducible junto con código, datos de entrenamiento y un protocolo de evaluación fijo de 228 movimientos. No es un modelo de lenguaje: es un paquete de políticas de aprendizaje por refuerzo (reinforcement learning) exportadas a ONNX y en checkpoints nativos PyTorch, acompañadas de un world model en las variantes SuperMimic.

El proyecto compara dos métodos de entrenamiento, PPO convencional y SuperMimic (basado en un world model con encoder y decoder), sobre dos composiciones de datos distintas: LaFAN40 y un conjunto mixto que incorpora datos adicionales. Las cuatro políticas resultantes (P-L, P-M, S-L, S-M) se entrenan hasta 32k pasos y se evalúan sobre el mismo benchmark de 228 movimientos, lo que permite una comparación controlada entre método y datos.

Su relevancia actual radica en la reproducibilidad: pesos, 3.692 movimientos de entrenamiento, el set completo de evaluación, el asset del robot y scripts de descarga con verificación de revisiones y hashes SHA256 están publicados. La política recibe 535 valores de política y 304 de comando en PPO, o 990 de historial y 730 de objetivo en SuperMimic, y emite 29 acciones articulares a 50 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de reinforcement learning (PPO y SuperMimic con world model encoder/decoder); no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 535 valores de política + 304 de comando (PPO) o 990 de historial + 730 de objetivo (SuperMimic) |
| Tipos de cuantizacion | no disponible (exportación ONNX estándar; no se documentan cuantizaciones) |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | other; el código original es Apache-2.0, artefactos de terceros y movimientos conservan sus propios términos |
| Formato de pesos | ONNX (política con normalización incluida) y checkpoints nativos .pt (PyTorch) |

## Arquitectura y entrenamiento

El sistema ofrece dos familias de políticas. La primera es PPO clásico, que mapea observaciones de política y comandos directamente a 29 acciones articulares. La segunda es SuperMimic, que incorpora un world model con encoder y decoder empaquetado dentro del ONNX, de modo que la política exportada incluye esas componentes. Ambas emiten acciones a 50 Hz sobre el humanoide Unitree G1 en el simulador MuJoCo.

El entrenamiento se realiza hasta 32k pasos y se exploran dos regímenes de datos: LaFAN40 y un conjunto mixto. Los checkpoints nativos publicados son finales y no incluyen estado completo de optimizador para reanudar el entrenamiento. Los movimientos SONIC se obtienen por separado bajo sus propios términos, y parte de los datos de entrenamiento proviene de Bones Studio, sujeto a la BONES Motion Capture Dataset License Agreement. El proyecto se apoya en MimicLite, Uni-SuperMimic y SuperMimic como bases upstream.

## Capacidades

- Seguimiento de movimiento (motion tracking) de un humanoide G1 en simulación MuJoCo a partir de comandos de referencia.
- Control articular de 29 grados de libertad a 50 Hz.
- Dos modos de inferencia: PPO (observación + comando) y SuperMimic (historial + objetivo con world model).
- Exportación ONNX autocontenida, con normalización y, en SuperMimic, encoder y decoder incluidos.
- Evaluación reproducible sobre un benchmark fijo de 228 movimientos con métricas de error de cuerpo, muñeca y raíz.
- Ejecución por lotes con múltiples workers para el benchmark completo.
- No incluye generación de texto, visión, audio, tool calling ni razonamiento multi-paso; no es un modelo generativo de lenguaje.

## Casos de uso

- Investigación en control de humanoides: comparar PPO frente a SuperMimic bajo un protocolo idéntico de 228 movimientos para aislar el efecto del método y de los datos.
- Reproducción de experimentos: descargar pesos, datos y asset del robot con verificación de hashes y ejecutar el smoke test y el benchmark completo de forma determinista.
- Desarrollo de políticas de imitación: usar los checkpoints nativos como punto de partida para fine-tuning sobre nuevos conjuntos de movimientos capturados.
- Integración en pipelines de simulación: cargar los ONNX en un runtime compatible para evaluar el seguimiento en entornos MuJoCo personalizados.
- Análisis de robustez y fallos: estudiar las curvas de aprendizaje y los resultados por movimiento para identificar qué tipos de movimiento provocan la primera falla.
- Docencia y divulgación en robótica: emplear el proyecto como ejemplo completo de entrenamiento, exportación y evaluación de políticas de RL para humanoides.
- Benchmarking de infraestructura: medir throughput de evaluación con distintos números de workers sobre el set de 228 movimientos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el benchmark fijo de 228 movimientos (una sola semilla de simulación):

| Política | Método | Datos | Cuerpo ↓ mm | Muñeca ↓ mm | Raíz ↓ m | Completados / 228 |
|---|---|---|---:|---:|---:|---:|
| P-L | PPO | LaFAN40 | 40,22 | 62,61 | 1,479 | 120 |
| P-M | PPO | Mixto | 40,50 | 56,21 | 0,911 | 136 |
| S-L | SuperMimic | LaFAN40 | 43,22 | 65,55 | 0,737 | 182 |
| S-M | SuperMimic | Mixto | 32,47 | 42,37 | 0,511 | 198 |

Los errores de cuerpo y muñeca promedian por igual las medias de los subconjuntos Locomotion80 y Manipulation48; el error de raíz usa Locomotion80. El conteo de completados considera los 228 movimientos hasta la primera falla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB, por lo que los pesos son ligeros y caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser políticas pequeñas en ONNX, cualquier GPU con soporte ONNX Runtime es suficiente. Para el benchmark completo conviene una GPU dedicada por el coste de simulación MuJoCo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna; no se documentan requisitos mínimos.
- Opciones de despliegue: ONNX Runtime para los ficheros .onnx y PyTorch para los checkpoints .pt; la evaluación usa scripts propios sobre MuJoCo con soporte de múltiples workers.
- Latencia y throughput: no disponibles; la política emite a 50 Hz, pero no se publican cifras de latencia ni de pasos por segundo.
- Requisitos de sistema: Linux, Git y uv para el flujo de descarga y evaluación documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Método | Datos | Cuerpo ↓ mm | Completados / 228 | Licencia |
|---|---|---|---:|---:|---:|---|
| SuperMimicLite S-M | Política RL + world model | SuperMimic | Mixto | 32,47 | 198 | other (código Apache-2.0) |
| SuperMimicLite S-L | Política RL + world model | SuperMimic | LaFAN40 | 43,22 | 182 | other |
| SuperMimicLite P-M | Política RL | PPO | Mixto | 40,50 | 136 | other |
| SuperMimicLite P-L | Política RL | PPO | LaFAN40 | 40,22 | 120 | other |

La comparación interna muestra que SuperMimic con datos mixtos (S-M) obtiene el mejor error de cuerpo, muñeca y raíz, y el mayor número de movimientos completados. No se dispone de comparación con políticas externas de terceros en la información proporcionada.

## Limitaciones y advertencias

- Los resultados provienen de una única semilla de simulación; la variabilidad entre semillas no se documenta.
- Los conjuntos de entrenamiento y evaluación pueden solaparse, lo que puede inflar las métricas de seguimiento.
- Las políticas son específicas para el humanoide Unitree G1 en MuJoCo; no son transferibles directamente a otros robots ni a hardware real sin trabajo adicional.
- Los checkpoints nativos son finales y carecen de estado completo de optimizador, lo que limita reanudar el entrenamiento exactamente.
- La licencia es "other": el código original es Apache-2.0, pero los artefactos de terceros, los movimientos y el asset del robot conservan sus propios términos; el uso comercial requiere revisar NOTICE y THIRD_PARTY.md.
- Los datos de Bones Studio están sujetos a la BONES Motion Capture Dataset License Agreement.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier uso fuera del control robótico queda fuera de su alcance.
- No se documentan sesgos ni tasas de alucinación en el sentido de modelos generativos; el riesgo relevante es la degradación del seguimiento y la primera falla en movimientos difíciles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/han-xudong/SuperMimicLite
- Dataset: https://huggingface.co/datasets/han-xudong/SuperMimicLite
- Código: https://github.com/han-xudong/SuperMimicLite
- Documentación de entrenamiento: https://github.com/han-xudong/SuperMimicLite/blob/main/docs/TRAINING.md
- Documentación de evaluación: https://github.com/han-xudong/SuperMimicLite/blob/main/docs/EVALUATION.md
- Resultados por movimiento: https://github.com/han-xudong/SuperMimicLite/blob/main/reference/per-motion.json
- Licencia del código: https://github.com/han-xudong/SuperMimicLite/blob/main/LICENSE
- NOTICE: https://github.com/han-xudong/SuperMimicLite/blob/main/NOTICE
- THIRD_PARTY.md: https://github.com/han-xudong/SuperMimicLite/blob/main/THIRD_PARTY.md
- MimicLite: https://github.com/EGalahad/mimic-lite
- Uni-SuperMimic: https://github.com/Motphys/Uni-SuperMimic
- SuperMimic: https://supermimic.github.io/
- Bones Studio: https://bones.studio/
- Licencia del dataset Bones: https://huggingface.co/datasets/bones-studio/seed/blob/main/LICENSE.md
