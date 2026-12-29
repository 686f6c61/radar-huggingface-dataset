# biscet/Qwen4-35B-A3B-ABLITERATED-LoRA

## Resumen

Qwen4-35B-A3B-ABLITERATED-LoRA es un adaptador LoRA de rango 1 en formato GGUF (FP16) publicado por Egor Prokhorov (biscet) sobre el modelo base Qwen/Qwen4-35B-A3B. Su propósito es aplicar una edición de tipo abliteration sobre el modelo base para reducir los rechazos (refusals) en las respuestas, cubriendo tanto el modo chat como el modo pensamiento con un único adaptador de 32,03 MB (30,55 MiB). El adaptador es obra de mrfakename, según indica la propia model card, y biscet lo distribuye empaquetado para su uso con llama.cpp/ThunderLLM.

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE con 35B de parámetros totales y 3B activos (según la nomenclatura A3B), con una arquitectura híbrida que combina capas DeltaNet y atención en cada bloque, y 256 expertos enrutados por bloque en las capas 10-33. La relevancia de esta publicación es de tipo experimental: ofrece una vía portable para modificar el comportamiento de rechazo del modelo base sin reescribir los pesos, aplicando el adaptador en tiempo de inferencia con escala 1.0.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y su tamaño total es de 0,0 GB según la API, aunque la tabla de la model card detalla un archivo LoRA GGUF de 32,03 MB. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (capas DeltaNet + atención); adaptador LoRA de rango 1 sobre el modelo base |
| Parametros totales | 35B en el modelo base (según nomenclatura Qwen4-35B-A3B); adaptador LoRA: 32,03 MB en FP16 |
| Parametros activos | 3B en el modelo base (según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en GGUF FP16; el modelo base se distribuye en GGUF (p. ej. Q4-VOLTA) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador); requiere GGUF base compatible con `qwen4exp` |

## Arquitectura y entrenamiento

El adaptador modificado actúa sobre la salida de DeltaNet o la salida de atención en cada bloque del transformer del modelo base. En las capas 10-33 se incluyen además 256 expertos enrutados por bloque, que suponen 24 grupos y 30 MiB de los 30,55 MiB del archivo. Las capas 23-36 incluyen expertos compartidos, según el mapa de capas publicado.

El adaptador es un LoRA de rango 1 con alpha 1 y escala 1.0, construido por mrfakename para los modos chat y thinking de Qwen4. La model card no detalla el conjunto de datos de entrenamiento, el número de tokens, ni si se empleó RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales más allá de la propia edición de abliteration y de la arquitectura híbrida DeltaNet/atención del modelo base.

## Capacidades

- Generación de texto conversacional en modo chat.
- Modo pensamiento (thinking mode), cubierto por el mismo adaptador.
- Reducción de rechazos (refusals) respecto al modelo base mediante la edición abliteration.
- Alineación con el pipeline `text-generation`.
- Soporte de carga mediante llama.cpp/ThunderLLM con la opción `--lora`.
- Capacidades adicionales del modelo base (código, matemáticas, tool calling, multilingüismo): no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de robustez de salvaguardas: investigadores pueden comparar las respuestas del modelo base frente al modelo con el adaptador aplicado para medir el impacto de la abliteration en las tasas de rechazo.
- Investigación sobre alineación y seguridad: uso del adaptador como herramienta para estudiar cómo varía el comportamiento del modelo al modificar la dirección de rechazo en las capas DeltaNet y de atención.
- Experimentación con LoRA en llama.cpp: integración del adaptador en `llama-server` con `--lora` para validar el flujo de carga de adaptadores GGUF sobre modelos MoE híbridos.
- Pruebas de regresión de comportamiento: comparar respuestas con escala 1.0 y sin adaptador en el mismo binario para detectar cambios no previstos en respuestas ordinarias.
- Desarrollo de pipelines conversacionales internos: entornos controlados donde se desea un asistente con menor tasa de rechazos en tareas de generación de texto.
- Benchmarking de arquitecturas híbridas: uso del modelo base con y sin adaptador para comparar latencia y calidad en despliegues con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La API advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: `llama-server` con soporte de LoRA para `qwen4exp` (ThunderLLM u otro build), aplicando `--lora` con el adaptador y un GGUF base compatible (p. ej. Q4-VOLTA). Para GGUF dividido, mantener todos los shards juntos y apuntar `MODEL` al primero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| biscet/Qwen4-35B-A3B-ABLITERATED-LoRA | LoRA rango 1 (32,03 MB) sobre base 35B-A3B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Requiere GGUF base `qwen4exp` |
| mrfakename/Qwen4-35B-A3B-abliterated-GGUF | Modelo base con abliteration aplicada | No disponible | No disponible | Hugging Face | Origen del LoRA según la model card |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Hugging Face | Modelo base sin edición |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- La propia model card advierte de que el adaptador puede debilitar las salvaguardas del modelo y alterar respuestas ordinarias, no solo reducir rechazos.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero la modificación abliteration puede afectar al cumplimiento de políticas de uso responsable en producción.
- El adaptador requiere un GGUF base compatible con `qwen4exp`; debe omitirse si el modelo base ya incorpora la misma edición.
- La escala del adaptador debe mantenerse en 1.0; para volver al modelo base hay que reiniciar sin `--lora`.
- El repositorio tiene 0 descargas y 0 likes, y el recuento de parámetros no está verificado por la API.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/biscet/Qwen4-35B-A3B-ABLITERATED-LoRA
- Descarga del adaptador: https://huggingface.co/biscet/Qwen4-35B-A3B-ABLITERATED-LoRA/resolve/main/Qwen4-35B-A3B-abliterated-LoRA.gguf
- SHA-256: https://huggingface.co/biscet/Qwen4-35B-A3B-ABLITERATED-LoRA/blob/main/SHA256SUMS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base sugerido (Q4-VOLTA): https://huggingface.co/biscet/Qwen4-35B-A3B-Q4-VOLTA
- Origen del LoRA (mrfakename): https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated-GGUF/tree/7a50b8a1760eae9aa93269d309c1f199e142656a
- ThunderLLM: https://github.com/biscet/ThunderLLM
- Perfil del autor: https://huggingface.co/biscet
