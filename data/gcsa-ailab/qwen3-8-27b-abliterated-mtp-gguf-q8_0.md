# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0 es una cuantizacion GGUF en precision Q8_0 de Qwen3.8-27B, un modelo multimodal de tipo vision-language desarrollado originalmente por el equipo Qwen y redistribuido aqui por GCSA-AiLab como derivado comunitario no oficial. El modelo base tiene 26.895.998.464 parametros (aproximadamente 27B) y esta orientado a tareas de image-text-to-text, es decir, comprension conjunta de imagenes y texto.

La particularidad de esta variante es que aplica ajustes experimentales de tipo "abliterated" sobre el comportamiento de rechazo del modelo base, modificando los mecanismos de seguridad originales, y anade soporte para decodificacion especulativa mediante MTP (multi-token prediction). Se distribuye en formato GGUF Q8_0 con un proyector visual separado (`mmproj`) y un fichero MTP opcional, pensado para ejecutarse en llama.cpp y runtimes compatibles.

Es relevante ahora porque permite ejecutar localmente un modelo multimodal de ~27B en cuantizacion de 8 bits (26,6 GiB sin proyector, 27,2 GiB con proyector) con aceleracion por decodificacion especulativa, algo que interesa a desarrolladores que quieren desplegar modelos de vision-lenguaje en hardware propio sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) con MTP para decodificacion especulativa; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica precision publicada en este repo) |
| Idiomas soportados | Multilingue (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal + proyector `mmproj` + fichero MTP opcional) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de tipo vision-language, con un proyector visual (`mmproj`) que conecta el codificador de imagenes con el modelo de lenguaje. Esta variante conserva esa arquitectura y anade dos modificaciones: por un lado, ajustes experimentales de "abliteration" que reducen el comportamiento de rechazo del modelo base; por otro, soporte para MTP (multi-token prediction), que permite decodificacion especulativa para acelerar la generacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones adicionales como atencion lineal u otras variantes. La model card indica explicitamente que es un derivado comunitario no oficial y que los ajustes sobre el comportamiento de rechazo pueden alterar las salvaguardas del modelo base.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento y conversacion multiturno (etiqueta `conversational`).
- Capacidades multilingues (etiqueta `multilingual`; idiomas concretos no disponibles).
- Soporte de decodificacion especulativa mediante MTP, con fichero MTP opcional.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp.
- Capacidades de tool calling, agentes, codigo o matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de comportamiento de modelos: el derivado "abliterated" esta pensado para estudiar como cambian las respuestas al modificar los mecanismos de rechazo, en entornos de evaluacion autorizada.
- Despliegue local de vision-lenguaje: con el proyector `mmproj` incluido, permite describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en hardware propio.
- Aceleracion de inferencia con decodificacion especulativa: el fichero MTP opcional permite reducir la latencia en generacion de texto largo si el runtime lo soporta.
- Prototipado de asistentes multimodales: la etiqueta `conversational` y el soporte multilingue lo hacen adecuado para construir demos de chat con entrada de imagen.
- Evaluacion comparativa de cuantizaciones: al estar en Q8_0 con tamano conocido (26,6 GiB), sirve como referencia de calidad frente a cuantizaciones menores del mismo modelo base.
- Experimentos de despliegue con llama.cpp: integrable en pipelines locales que ya usan llama.cpp para modelos GGUF, anadiendo capacidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 26,632 GiB y 27,218 GiB con proyector; el consumo real en memoria es mayor por el contexto y el runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, requiere GPUs de gama alta con al menos ~32 GB de VRAM para cargar el modelo completo en Q8_0.
- Cabe en GPU de consumo: no en GPUs de 24 GB o menos a esta precision; seria necesario usar cuantizaciones inferiores no publicadas en este repo.
- Opciones de despliegue: llama.cpp (etiqueta `llama.cpp`), runtimes compatibles con GGUF y endpoints compatibles; la model card menciona oMLX como backend de ejemplo sin garantizar compatibilidad.
- Latencia y throughput: no disponibles; la decodificacion especulativa via MTP puede mejorar el throughput si el runtime la soporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0 | ~27B | no disponible | Apache-2.0 | GGUF Q8_0 | Derivado comunitario con abliteration y MTP |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | Apache-2.0 | safetensors (presumible) | Modelo oficial sin modificaciones de rechazo |
| Otras cuantizaciones GGUF del mismo base | ~27B | no disponible | Apache-2.0 | GGUF (Q4, Q5, etc.) | No disponibles en este repo |

No se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias

- Los ajustes "abliterated" modifican el comportamiento de rechazo y pueden alterar las salvaguardas del modelo base; hay que validar las salidas y las medidas de seguridad antes de usar en produccion.
- Reducir el rechazo no implica mejor precision ni capacidades intactas; las salidas pueden ser inexactas.
- Es un derivado comunitario no oficial, no una publicacion del proveedor del modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Contexto maximo e idiomas concretos no disponibles.
- Licencia Apache-2.0: se deben conservar los avisos de copyright y la atribucion al redistribuir; el software de inferencia tiene sus propios terminos.
- El tamano en disco no incluye la memoria del runtime; una descarga correcta no garantiza que un backend concreto pueda ejecutar el modelo.
- Cada precision tiene su propio proyector; usar el `mmproj` correspondiente a Q8_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache-2.0 del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Repositorio hermano con MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0/blob/main/docs/pt.md
