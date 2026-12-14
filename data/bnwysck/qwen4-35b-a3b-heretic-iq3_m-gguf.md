# bnwysck/Qwen4-35B-A3B-Heretic-IQ3_M-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-IQ3_M-GGUF es una cuantización en formato GGUF del modelo sss22213/Qwen4-35B-A3B-Heretic-NoRefusal, que a su vez es una abliteración (eliminación de rechazos de seguridad) del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen. El trabajo de cuantización y publicación lo firma el usuario bnwysck. El modelo resuelve el problema de ejecutar un modelo de arquitectura MoE de aproximadamente 35.900 millones de parámetros totales en hardware de consumo, comprimiéndolo a 16,0 GB mediante cuantización IQ3_M de 3,57 bits por peso.

La relevancia de esta ficha radica en tres particularidades técnicas: primero, se trata de un modelo abliterado, es decir, con los mecanismos de rechazo eliminados mediante la herramienta heretic (ARA); segundo, la cuantización excluye deliberadamente la tabla de embeddings n-gram por capa (`per_layer_token_embd`) de 20.500 millones de parámetros, que debe cargarse en tiempo de ejecución mediante el flag `--ple` de llama.cpp; tercero, requiere una versión de llama.cpp compilada a partir del 3 de diciembre de 2026 para soportar Qwen4 y dicha tabla.

El modelo está pensado para despliegue local con llama.cpp, con dos configuraciones documentadas: una GPU con VRAM suficiente para el modelo completo y una combinación de 8 GB de VRAM más 16 GB de RAM con offload de expertos a CPU. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con capa MTP y tabla de embeddings n-gram por capa (`per_layer_token_embd`) |
| Parametros totales | 35.896.231.808 (aprox. 35,9B) |
| Parametros activos | 3B (denominacion A3B); no se detalla el reparto exacto por token en la informacion disponible |
| Longitud de contexto | Configurable en llama.cpp; los ejemplos de la model card usan 32768 y 16384 tokens |
| Tipos de cuantizacion | IQ3_M (3,57 BPW, 16,0 GB); la tabla n-gram se carga aparte en IQ4_NL desde Unsloth |
| Idiomas soportados | no disponible (la model card menciona salida en polaco en pruebas, pero no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos de origen en BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35,9B parámetros totales y 3B activos por token. Incluye una capa MTP (multi-token prediction) que se conserva en esta cuantización y una tabla de embeddings n-gram por capa (`per_layer_token_embd`) de 20,5B parámetros. Esta tabla no fue modificada por el proceso de abliteración, por lo que es idéntica byte a byte a la del modelo original; el autor la excluye del GGUF mediante `convert_hf_to_gguf.py --no-ple` para reducir el tamano de descarga y permitir reutilizar la tabla de cualquier cuantización de Unsloth cargándola con `--ple`.

Sobre el entrenamiento original no se aportan datos en la información disponible: no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es el post-procesado: la abliteración se realizó con la herramienta heretic (p-e-w/heretic, técnica ARA) sobre los pesos del modelo, y la cuantización IQ3_M se generó con una importance matrix de Unsloth y llama.cpp en el commit `0f8f3d7`. No se incluye el proyector de visión (mmproj) en este archivo.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat (la model card usa `--jinja` para la plantilla de chat).
- Razonamiento con modo thinking opcional; se puede desactivar pasando `--chat-template-kwargs '{"enable_thinking":false}'`.
- Ausencia de rechazos: la model card del modelo origen reporta 0/100 rechazos con thinking desactivado.
- Capacidad potencial de visión en el modelo base, pero no disponible en esta cuantización porque el proyector mmproj no está incluido.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no declaradas; en pruebas cortas la salida en polaco mezcló palabras en inglés.
- Decodificación con MTP: la capa MTP está incluida en el archivo.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: cargando el modelo completo en VRAM con `-ngl 999` y la tabla n-gram en CPU (`-ot per_layer_token_embd=CPU`), se obtiene un asistente conversacional privado sin dependencia de API externa.
- Ejecución en equipos modestos de 8 GB de VRAM y 16 GB de RAM: con `--n-cpu-moe 32`, mmap y la tabla en SSD, el modelo sirve para prototipado y pruebas de prompts en local, a costa de latencia (unos 5,5 tok/s en una máquina de 12 vCPU sin GPU).
- Investigación sobre alineación y seguridad: al ser un modelo abliterado, es útil para estudiar el comportamiento de modelos sin rechazos, comparar respuestas frente a la versión alineada y analizar qué tipos de contenido genera.
- Generación de texto creativo sin filtros editoriales: escritura de ficción, guiones o contenido donde los rechazos del modelo base resultan un obstáculo, con la advertencia de que el autor declara responsabilidad total del usuario.
- Evaluación de cuantizaciones de bajo bit: sirve como caso de estudio de la pérdida de calidad a 3,57 BPW frente a BF16, especialmente en idiomas distintos del inglés.
- Pruebas de integración con llama.cpp: útil para validar el soporte de Qwen4, el flag `--ple` y la carga separada de la tabla n-gram en pipelines propios antes de adoptar versiones de mayor precisión.
- Chat multi-turno con contexto de 16K-32K tokens: adecuado para conversaciones largas o análisis de documentos extensos dentro de esos límites, siempre que el hardware soporte la ventana configurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se han ejecutado benchmarks y que la calidad cae de forma notable frente a BF16 a 3,6 bits por peso. El único dato de rendimiento es la velocidad: aproximadamente 5,5 tok/s en una máquina de 12 vCPU sin GPU.

## Requisitos de hardware

- VRAM estimada: 16,0 GB para el archivo GGUF IQ3_M, más el espacio de la tabla n-gram cargada aparte; el autor indica que está dimensionado para unos 24 GB combinados de VRAM y RAM.
- Configuración con GPU suficiente: modelo completo en VRAM con `-ngl 999`, tabla en CPU (`-ot per_layer_token_embd=CPU`), contexto de 32768 y flash attention activada.
- Configuración mínima: 8 GB de VRAM más 16 GB de RAM, con `--n-cpu-moe 32`, `--load-mode mmap`, `--lazy-mode on`, contexto de 16384, caché KV cuantizada en q8_0 y la tabla n-gram en SSD.
- GPU recomendadas: no se especifican modelos concretos; por capacidad de VRAM encajan tarjetas de 24 GB (por ejemplo, RTX 4090 o A10G) para el modelo completo, y GPUs de 8 GB para la configuración mixta.
- Despliegue: llama.cpp (llama-server) exclusivamente; requiere compilación del 3 de diciembre de 2026 o posterior. No se documenta soporte para vLLM, TGI u Ollama.
- Throughput: aproximadamente 5,5 tok/s en CPU pura (12 vCPU); el rendimiento con GPU depende del hardware y no se cuantifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| bnwysck/Qwen4-35B-A3B-Heretic-IQ3_M-GGUF | 35,9B totales / 3B activos | configurable (32K en ejemplos) | IQ3_M, 16,0 GB | Apache 2.0 | Abliterado, sin tabla n-gram ni mmproj |
| sss22213/Qwen4-35B-A3B-Heretic-NoRefusal | 35,9B totales / 3B activos | no disponible | BF16 | no disponible | Modelo origen de la abliteracion |
| Qwen4-35B-A3B (original) | 35,9B totales / 3B activos | no disponible | BF16 y otras | no disponible | Modelo base alineado de Qwen |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B totales / 3B activos | no disponible | varias, incluye IQ4_NL para la tabla | no disponible | Fuente de la importance matrix y de la tabla n-gram |

Las alternativas comparables en el mismo rango de tamano y tarea no se detallan en la información disponible; la comparación se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Modelo abliterado: se han eliminado los rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o inexacto; el autor declara que la responsabilidad recae en el usuario.
- Pérdida de calidad por cuantización: a 3,57 BPW la degradación frente a BF16 es notable; el autor observó mezcla de inglés en salidas en polaco.
- Idiomas: no se declara lista de idiomas soportados y el multilingüismo parece frágil en esta cuantización.
- Dependencia de la tabla n-gram externa: sin descargar y cargar la tabla con `--ple`, el modelo no funciona correctamente; además exige llama.cpp del 3 de diciembre de 2026 o posterior.
- Sin visión: el proyector mmproj no está incluido, por lo que las capacidades multimodales del modelo base no están disponibles.
- Sin benchmarks: no hay datos objetivos de MMLU, HumanEval, GSM8K ni similares para esta cuantización.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado por un modelo sin rechazos puede acarrear responsabilidad legal según la jurisdicción y el caso de uso.
- Rendimiento bajo en CPU: 5,5 tok/s sin GPU limita su uso interactivo en producción.
- Sesgos: no documentados en la información disponible, pero heredados del modelo base y del proceso de abliteración.

## Enlaces

- Hugging Face: https://huggingface.co/bnwysck/Qwen4-35B-A3B-Heretic-IQ3_M-GGUF
- Modelo base (abliteración): https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
- Cuantizaciones de Unsloth (importance matrix y tabla n-gram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Herramienta de abliteración heretic: https://github.com/p-e-w/heretic
- Organización Qwen: https://huggingface.co/Qwen
