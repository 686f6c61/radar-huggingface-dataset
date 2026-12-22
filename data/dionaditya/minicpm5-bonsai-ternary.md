# dionaditya/minicpm5-bonsai-ternary

## Resumen

MiniCPM5-15B-A2.5B Bonsai Ternary es un checkpoint experimental de cuantizacion ternaria (1,58 bits) con QAT y destilacion sobre el modelo base `openbmb/MiniCPM5-15B-A2.5B`, publicado por el usuario dionaditya. El modelo base es un MoE de 15.000 millones de parametros totales con 2.500 millones activos, 28 capas y 160 expertos enrutados con top-16. El checkpoint representa los pesos con trits `{-1, 0, +1}` en base Hadamard plegada, con escalas por grupo de 128 elementos en fp32 y adaptadores LoRA de rango 8 en 223 modulos.

El objetivo del proyecto es explorar una via de compresion agresiva tipo Bonsai: reducir el modelo a representacion ternaria y recuperar calidad mediante entrenamiento de cuantizacion (QAT) y destilacion desde el profesor BF16. Es relevante como prototipo tecnico reproducible, no como modelo listo para produccion: los propios resultados del autor muestran una perplejidad muy lejos del profesor (13.225 frente a 18,72 tras 48 pasos), y el repositorio no incluye pesos en formato de despliegue directo.

Este repositorio contiene artefactos de entrenamiento (trits int8 congelados, escalas y LoRA), no un modelo servible sin cargador y dequantizador propios. La licencia es "other" y no se especifican idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer, 28 capas, 160 expertos enrutados top-16 |
| Parametros totales | 15,0B (modelo base); 314,21M entrenables (escalas + LoRA) en el checkpoint |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 1,58-bit (trits int8 `{-1, 0, +1}` + escalas fp32 por grupo de 128), base Hadamard plegada; pipeline PTQ a GGUF disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | Checkpoint PyTorch `.pt` (14,43 GiB) + `.meta.json`; exportacion GGUF via `bonsai_ternarize.py` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base MiniCPM5-15B-A2.5B: 28 capas con 160 expertos enrutados y seleccion top-16, 15B parametros totales y 2,5B activos. Sobre esa base, el checkpoint aplica cuantizacion ternaria con grupo de 128 elementos y transformacion Hadamard plegada (`R = H D / sqrt(2048)`, Hadamard de Sylvester con semilla 1337) para reducir la sensibilidad de los pesos a la cuantizacion. Los pesos base se almacenan como trits en int8 y se congelan; la parte entrenable son las escalas por grupo en fp32 y adaptadores LoRA de rango 8 en 223 modulos (27 tensores 3D de expertos enrutados y 196 capas lineales).

El entrenamiento combina QAT con destilacion desde el profesor BF16. La ejecucion publicada en el README usa 48 pasos de 512 tokens (unos 25.000 tokens), learning rate 5e-5, objetivos de profesor en cache (64 chunks de entrenamiento), gradient checkpointing y un pico de 29,3 GiB en una V100 SXM3 de 32 GB. Se menciona tambien una ejecucion previa con profesor en linea de 120 pasos que paso de PPL 126.529 a 26.657. El autor indica que para un resultado utilizable harian falta ordenes de magnitud mas de tokens.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base, aunque degradados severamente por el estado actual del QAT (PPL 13.225 frente a 18,72 del profesor en la evaluacion de 4 chunks).
- Soporte de codigo, matematicas y tool calling: no disponible de forma verificada en este checkpoint; dependera del base y de la calidad recuperada.
- Capacidades multilingues: no disponible.
- Modo de pensamiento, vision o audio: no disponible en la informacion proporcionada.
- Carga y exportacion: el repositorio incluye `load_token_stream` y formato de exportacion en `qat/bonsai_qat.py`, ademas del pipeline PTQ GGUF en `bonsai_ternarize.py`.

## Casos de uso

- Investigacion en cuantizacion ternaria: el checkpoint sirve como punto de partida reproducible para estudiar QAT con base Hadamard plegada sobre un MoE, comparando perplejidad de PTQ frente a QAT con el mismo profesor y protocolo de evaluacion.
- Destilacion continuada: el autor documenta que faltan muchos mas tokens; un equipo con GPU puede retomar el checkpoint con los LoRA y escalas entrenables para prolongar la destilacion desde el profesor BF16.
- Evaluacion de pipelines de exportacion: validar el flujo `bonsai_ternarize.py` y `load_token_stream` para convertir el checkpoint a GGUF y medir el impacto de la cuantizacion en herramientas de inferencia locales.
- Estudio de transformaciones Hadamard: comparar distintas semillas, tamanos de grupo o variantes de Hadamard sobre la misma arquitectura MoE para caracterizar la sensibilidad de los expertos enrutados.
- Prototipado de despliegue de bajo bit: experimentar con el formato ternario para estimar requisitos de memoria y latencia en GPUs de 16-32 GB, siempre asumiendo calidad muy inferior al base.
- Docencia y analisis de QAT: usar los resultados publicados (curvas de PPL por paso, pitfalls de fp16/fp32 en V100, cache de profesor) como material de referencia sobre entrenamiento de modelos cuantizados.

## Benchmarks y rendimiento

Evaluacion en `wiki.test`, 4 chunks, secuencia 512, V100 SXM3 32 GB, profesor BF16:

| Etapa | NLL | PPL |
|---|---:|---:|
| Profesor BF16 | 2,9297 | 18,72 |
| PTQ ternario (sin entrenamiento) | 11,2508 | 76.943,94 |
| QAT paso 12 | 10,2315 | 27.763,28 |
| QAT paso 24 | 9,7698 | 17.496,98 |
| QAT paso 36 | 9,7566 | 17.268,45 |
| QAT paso 48 | 9,4899 | 13.225,25 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que las evaluaciones de 4 y 8 chunks no son comparables y que siempre debe citarse el numero de chunks junto a la PPL.

## Requisitos de hardware

- Memoria durante entrenamiento: pico de 29,3 GiB en V100 SXM3 32 GB con cache de profesor y `--store-trits`; el modo con profesor en linea necesita unos 70 GiB.
- Memoria del checkpoint: 14,43 GiB en disco; tras envolver con `--store-trits` el autor reporta 15,7 GiB asignados frente a 28 GiB con pesos fp16.
- GPU recomendadas para entrenamiento: V100 32 GB (configuracion usada por el autor); tarjetas con 40-80 GB (A100, H100) permitirian profesor en linea sin cache.
- GPU de consumo: no hay datos de inferencia publicados; el checkpoint no es directamente servible sin cargador propio, por lo que no se puede confirmar compatibilidad con RTX 4090 u otras consumer.
- Opciones de despliegue: exportacion a GGUF via `bonsai_ternarize.py` (compatible con llama.cpp/Ollama en principio, no verificado en la informacion); no hay soporte documentado para vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (wiki.test, 4 chunks) | Licencia | Estado |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B Bonsai Ternary (este) | 15B totales / 2,5B activos, ternario | no disponible | 13.225,25 (QAT paso 48) | other | Prototipo de investigacion |
| MiniCPM5-15B-A2.5B (base BF16) | 15B totales / 2,5B activos | no disponible | 18,72 | no disponible | Modelo base publicado |
| PTQ ternario sin entrenamiento (mismo pipeline) | 15B totales / 2,5B activos | no disponible | 76.943,94 | other | Referencia interna del proyecto |

No se dispone de comparativas con otros modelos ternarios (por ejemplo, variantes 1,58-bit de la familia BitNet) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad muy degradada: la PPL tras 48 pasos de QAT es 13.225 frente a 18,72 del profesor; el autor califica explicitamente el resultado como no utilizable.
- No es un modelo listo para servir: el repositorio contiene artefactos de entrenamiento; requiere cargador/dequantizador propio (`qat/bonsai_qat.py`) o exportacion a GGUF.
- Entrenamiento insuficiente: solo unos 25.000 tokens en la ejecucion publicada; se necesitan ordenes de magnitud mas para una destilacion real.
- Riesgo de alucinacion elevado dado el nivel actual de perplejidad.
- Licencia "other": hay que revisar los terminos exactos del modelo base y del proyecto antes de cualquier uso comercial.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada en este checkpoint.
- Pitfalls de entrenamiento documentados: mantener los maestros LoRA en fp32 cuando se entrena fp16 en V100 (`GradScaler.unscale_` falla con gradientes fp16); usar cache de profesor y `--store-trits` en GPUs de 32 GB; no comparar evaluaciones de 4 y 8 chunks.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/dionaditya/minicpm5-bonsai-ternary
- Repositorio del proyecto: https://github.com/dionaditya/minicpm5-bonsai-ternary
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
