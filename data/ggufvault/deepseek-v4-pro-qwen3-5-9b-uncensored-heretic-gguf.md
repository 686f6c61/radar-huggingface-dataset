# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic es un modelo de generación de texto de aproximadamente 9.200 millones de parámetros, distribuido en formato GGUF por el usuario ggufvault a partir del modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic. Se trata de un derivado de la familia Qwen3.5, según indica la arquitectura `Qwen3_5ForConditionalGeneration` declarada en la model card, y su linaje se remonta a Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B. El nombre comercial mezcla referencias a DeepSeek y a Qwen, pero la arquitectura efectiva corresponde a Qwen3.5 según los metadatos del autor.

El modelo se presenta como una variante "uncensored" y "heretic", etiquetas que en la práctica indican un ajuste fino orientado a reducir los rechazos y filtros de seguridad del modelo original. Según los tags de la model card, el entrenamiento habría combinado destilación, SFT, RL con GSPO y razonamiento (reasoning), además de matemáticas. No obstante, no se aportan detalles verificables sobre el dataset, el número de tokens ni las recetas exactas.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización Q8_0 lista para despliegue local en llama.cpp, Ollama y LM Studio; por otro, advierte de que el modelo arrastra un ajuste de alineación agresivo que puede comprometer la seguridad en producción. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque con las cautelas propias de un modelo "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only, según metadatos del autor) |
| Parametros totales | 9.197.093.888 (~9,2B); la model card indica 9,41B |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los ejemplos de ejecución usan `-c 8192` |
| Tipos de cuantizacion | Q8_0 (archivo publicado); la model card menciona también Q6_K, Q5_K_M y Q4_K_M como métodos de conversión, aunque solo se lista Q8_0 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q8_0, 9,79 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, es decir, un transformer decoder-only de la familia Qwen3.5 con atención causal estándar. El repositorio no documenta si incorpora innovaciones como atención lineal, decodificación especulativa o multi-token prediction (MTP), aunque el tag `mtp` sugiere que el modelo base podría incluir multi-token prediction. Tampoco se especifica el número de capas, dimensiones ocultas ni cabezas de atención.

En cuanto al entrenamiento, los tags indican un pipeline que combina destilación (`distillation`), ajuste supervisado (`sft`), aprendizaje por refuerzo con GSPO (`rl`, `gspo`) y especialización en matemáticas (`math`). El calificativo "heretic" hace referencia a una técnica de ablación de dirección de rechazo que reduce la tendencia del modelo a negarse a responder. No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de alineación. La cuantización a Q8_0 se realizó con llama.cpp mediante conversión estática K-Quant.

## Capacidades

- Generación de texto conversacional multi-turno en formato ChatML.
- Razonamiento y matemáticas, según los tags `reasoning` y `math`.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` documentado en la model card.
- Capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.
- Modo de razonamiento (reasoning) heredado del modelo base, presumiblemente con etiquetas think, aunque no se detalla su funcionamiento.
- Ajuste "uncensored": menor probabilidad de rechazo ante peticiones que el modelo original declinaría.
- Compatibilidad con endpoints OpenAI a través de llama-server.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en formato ChatML con una ventana de 8.192 tokens en los ejemplos de despliegue, adecuado para prototipos en estación de trabajo con una sola GPU.
- Generación de código y scripting: su soporte de tool calling permite integrarlo en asistentes que invocan funciones externas, aunque su tamaño de 9B limita la calidad frente a modelos mayores en tareas complejas.
- Razonamiento matemático asistido: los tags de entrenamiento en matemáticas y RL con GSPO lo orientan a resolver problemas paso a paso, útil en herramientas educativas o de verificación simbólica.
- Investigación sobre alineación y seguridad: al ser una variante "heretic", sirve para estudiar cómo la ablación de rechazo afecta al comportamiento del modelo y para construir clasificadores de seguridad.
- Despliegue en local con Ollama o LM Studio: el archivo Q8_0 de 9,79 GB cabe en GPU de consumo con 12 GB o más de VRAM, lo que facilita pruebas offline sin dependencia de la nube.
- Traducción y asistencia multilingüe: con soporte declarado para seis idiomas, puede emplearse en tareas de traducción o atención al cliente en mercados de habla hispana, china, coreana, japonesa y rusa.
- Generación creativa sin filtros: para proyectos de escritura o guion donde se requiere menor censura, aunque con revisión humana obligatoria por el riesgo de contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 12 GB mínimos según la model card (archivo de 9,79 GB más margen de KV-cache).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 o H100 para despliegues con mayor concurrencia; también funciona en GPUs de 12 GB con offload parcial.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4080, RTX 4090 y modelos con 12 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante endpoint compatible con OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repositorio ocupa 17,8 GB en total, aunque el archivo Q8_0 individual pesa 9,79 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (GGUF) | ~9,2B | no disponible | apache-2.0 | GGUF Q8_0 | Variante sin censura, tool calling |
| Modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | ~9,2B | no disponible | apache-2.0 | safetensors | Mismo modelo sin cuantizar |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | ~9,2B | no disponible | no disponible | no disponible | Linaje upstream, presumiblemente alineado |
| Qwen3.5-9B (familia original) | ~9B | no disponible | no disponible | safetensors | Arquitectura base de referencia |

No se dispone de datos de rendimiento comparativos verificables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" y "heretic" reduce deliberadamente los rechazos de seguridad, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; no es apto para producción sin filtros externos.
- Riesgo elevado de alucinación, especialmente en tareas factuales y matemáticas complejas, al ser un modelo de 9B con ajuste fino agresivo.
- No se documenta la longitud de contexto real; los ejemplos usan 8.192 tokens, pero el máximo podría ser mayor o menor.
- El número de parámetros declarado en la model card (9,41B) no coincide con el de los metadatos del Hub (9,197B), lo que genera ambigüedad sobre el tamaño exacto.
- El nombre del modelo mezcla referencias a DeepSeek y Qwen; la arquitectura real es Qwen3.5, lo que puede confundir en la selección de plantillas y tokenizadores.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento legal del contenido generado.
- No hay información sobre sesgos específicos ni sobre evaluación de seguridad del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
