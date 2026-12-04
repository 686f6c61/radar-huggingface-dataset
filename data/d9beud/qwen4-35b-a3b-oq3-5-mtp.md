# d9beuD/Qwen4-35B-A3B-oQ3.5-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5-mtp es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5). El modelo base es un transformer de tipo MoE (mixture of experts) con capacidades multimodales (texto e imagen), y esta versión cuantizada preserva tanto el codificador visual como la cabeza de predicción multi-token (MTP), lo que permite decodificación especulativa.

La cuantización emplea un esquema de precisión mixta con nivel oQ 3.5, que resulta en un tamaño efectivo de aproximadamente 4,47 bits por peso y un peso total de unos 32 GB. El objetivo es hacer viable la ejecución del modelo en Macs con memoria unificada de 48 GB o superior, algo imposible con el checkpoint original en bfloat16.

Es relevante para desarrolladores que trabajan en el ecosistema Apple Silicon y necesitan desplegar un modelo MoE multimodal de gran tamaño en hardware de consumo, manteniendo capacidades de razonamiento, visión y decodificación especulativa. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador visual y cabeza MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ nivel 3.5: 8-bit (1,1%), 6-bit (1,7%), 5-bit (0,4%), 4-bit (57,5%), 3-bit (39,2%); grupo 64 por defecto (algunos módulos 32 o 128); ~4,47 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con un codificador visual integrado, lo que le permite procesar entradas de imagen y texto (pipeline image-text-to-text). Incluye una cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers: 1`, que habilita decodificación especulativa para acelerar la generación. También incorpora una tabla de embeddings N-gram.

La información disponible no detalla los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). Respecto a esta versión cuantizada, el mapa de sensibilidad por capa de oQ se midió sobre el checkpoint d9beuD/Qwen4-35B-A3B-oQ4e-mtp (128 muestras × 256 tokens, conjunto de calibración `code_multilingual`), en lugar del checkpoint completo en bf16, que no cabe en memoria en un Mac de 128 GB. La cuantización preserva el codificador visual, la tabla de embeddings N-gram y la cabeza MTP.

## Capacidades

- Generación de texto y razonamiento en el marco del modelo base Qwen4.
- Procesamiento de imágenes (image-text-to-text) gracias al codificador visual incluido.
- Decodificación especulativa mediante la cabeza MTP preservada, que acelera la inferencia.
- Codificación de chat oficial de Qwen4 (tokenizer custom, requiere `trust_remote_code=True`).
- Soporte de plantilla de chat Jinja y tokenizer rápido en `tokenizer-compat/` para herramientas que no ejecutan el codificador Python.
- Capacidades de tool calling, agentes o multilingüismo: no disponibles en la información proporcionada (dependen del modelo base).

## Casos de uso

- Despliegue local en Mac con Apple Silicon: el modelo cabe en equipos con 48 GB de memoria unificada o más, lo que permite ejecutar un MoE multimodal de ~56,8 mil millones de parámetros en hardware de consumo sin GPU dedicada.
- Asistentes multimodales en local: al incluir el codificador visual, puede procesar imágenes junto con texto para tareas de descripción, extracción de información o respuesta a preguntas sobre documentos escaneados.
- Generación de código asistida: el conjunto de calibración `code_multilingual` sugiere orientación a código; la decodificación especulativa vía MTP reduce la latencia en tareas de autocompletado.
- Prototipado e investigación en entornos macOS: sirve para evaluar el comportamiento de un MoE multimodal grande sin infraestructura de servidor, usando oMLX como servidor de inferencia.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en local, los datos de imagen y texto no salen del equipo, adecuado para entornos con requisitos de confidencialidad.
- Evaluación comparativa de cuantizaciones: útil para medir la pérdida de calidad frente al checkpoint bf16 original en tareas de razonamiento y visión, dado el esquema de precisión mixta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos: aproximadamente 32 GB. Se necesita un Mac con más de 32 GB de memoria unificada (el autor sugiere 48 GB).
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato MLX está diseñado para Apple Silicon.
- Cabe en consumer GPU: no, el formato es específico de MLX y no está pensado para GPUs NVIDIA.
- Despliegue: oMLX v0.8.5 o superior (sirve `qwen4_moe` mediante su motor Qwen4 con texto, entrada de imagen y decodificación especulativa MTP). `mlx-lm` y `mlx-vlm` estándar no soportan esta arquitectura todavía.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5-mtp (este) | ~56,8 mil millones | no disponible | MLX safetensors, ~4,47 bits/peso | Apache 2.0 | Cuantización mixta con MTP y visión; ~32 GB |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | MLX safetensors | Apache 2.0 | Variante de mayor precisión del mismo autor, usada para calibrar la sensibilidad |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 mil millones | no disponible | safetensors bf16 | Apache 2.0 | Checkpoint original; no cabe en un Mac de 128 GB según el autor |

## Limitaciones y advertencias

- Modelo cuantizado: la precisión mixta de ~4,47 bits por peso introduce pérdida de calidad respecto al bf16 original; el 39,2% de los parámetros están a 3 bits.
- El mapa de sensibilidad se midió sobre otro checkpoint cuantizado (oQ4e) y no sobre el bf16 completo, lo que puede afectar a la optimalidad de la asignación de bits.
- Requiere oMLX v0.8.5 o superior; no funciona con `mlx-lm` ni `mlx-vlm` estándar, lo que limita la portabilidad.
- El tokenizer es código custom de Qwen4 y exige `trust_remote_code=True`, con el riesgo de seguridad que ello implica.
- Exclusivo para Apple Silicon; no desplegable en GPUs NVIDIA ni en servidores x86 convencionales.
- Sin descargas ni likes en el momento de la consulta: modelo recién publicado (diciembre de 2026) sin validación comunitaria.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de calibración: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
