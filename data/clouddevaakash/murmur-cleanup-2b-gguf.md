# clouddevaakash/murmur-cleanup-2b-gguf

## Resumen

Murmur Cleanup 2B (GGUF) es una compilación en formato GGUF del modelo ajustado `clouddevaakash/murmur-cleanup-2b`, un fine-tuning mediante LoRA (QLoRA, rango 64) del modelo base Qwen3.5-2B de Alibaba. El autor, clouddevaakash, lo publica para su uso dentro de la aplicación Murmur para Windows, que emplea llama.cpp y LLamaSharp como motor de inferencia. La tarea concreta que resuelve es la limpieza de dictados por voz: recibe una transcripción en bruto y devuelve un texto corregido, con formato y tono ajustables.

El modelo conserva la arquitectura del Qwen3.5-2B original (transformer denso, alrededor de 1.880 millones de parámetros reales según los safetensors) y se distribuye con licencia Apache-2.0. El repositorio incluye dos cuantizaciones: Q8_0 (unos 2,01 GB) y Q4_K_M (unos 1,27 GB), lo que permite ejecutarlo en equipos de consumo sin GPU dedicada.

Su relevancia actual es acotada pero práctica: demuestra el flujo completo de adaptación de un modelo pequeño a una tarea de post-procesado de voz, con conversión a GGUF y despliegue local en escritorio. No es un modelo generalista de propósito amplio, sino una herramienta especializada en limpieza de dictados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF); el adaptador se fusiono en fp16 |
| Idiomas soportados | No disponible (heredados del base Qwen3.5-2B, no declarados) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-2B` en la revision `fffbc0d8711cf87df6d1f97938c5e50ef94aadc7`, una reempaquetación de `Qwen/Qwen3.5-2B`. Sobre esa base se aplicó un fine-tuning con LoRA de rango 64 en modalidad QLoRA (ejecución de entrenamiento identificada como `s3-o2-e3-s3410`). El adaptador se fusionó en fp16 mediante `merge_and_unload` de PEFT, se guardó como checkpoint de Hugging Face y se convirtió a GGUF con `convert_hf_to_gguf.py --no-mtp` del commit `c7fc5094179bf8a9c73c18593db714f8da41a402` de llama.cpp. La cuantización Q8_0 la genera el propio conversor y la Q4_K_M se obtiene con `llama-quantize` a partir del fichero F16.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El prompt de inferencia está fijado: mensaje de sistema `Clean up this dictation.`, seguido de líneas de cabecera opcionales (`[tone: formal]`, `[mode: email|notes|prompt]`, `[vocab: a; b]`, `[screen: ...]`) y la transcripción. Se usa la plantilla de chat de Qwen3.5 con el modo de razonamiento desactivado (bloque think vacío), decodificación greedy y un máximo de 512 tokens nuevos.

## Capacidades

- Limpieza y corrección de transcripciones de dictado: puntuación, mayúsculas, eliminación de muletillas y reformulación.
- Control de tono mediante la cabecera `[tone: formal]`.
- Ajuste de formato de salida según `[mode: email|notes|prompt]` (correo, notas o prompt).
- Adaptación a vocabulario específico con `[vocab: a; b]`.
- Uso de contexto de pantalla mediante `[screen: ...]` para desambiguar el dictado.
- Conversación multi-turno según la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se declaran capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Limpieza de dictado en la aplicación Murmur: el modelo recibe la transcripción bruta del reconocimiento de voz y devuelve texto corregido, integrándose directamente en el flujo de escritorio mediante llama.cpp y LLamaSharp.
- Redacción de correos a partir de notas dictadas: con `[mode: email]` y `[tone: formal]`, el modelo transforma un dictado informal en un correo con estructura y registro adecuados.
- Toma de notas estructuradas: con `[mode: notes]` convierte un dictado desordenado en viñetas o secciones, útil en reuniones o apuntes rápidos.
- Generación de prompts para IA: con `[mode: prompt]` reescribe un dictado en una instrucción clara y bien formada para otro sistema.
- Adaptación a jerga técnica o nombres propios: mediante `[vocab: a; b]` se fuerza el uso correcto de términos específicos del dominio del usuario (medicina, derecho, desarrollo).
- Desambiguación con contexto de pantalla: con `[screen: ...]` el modelo interpreta el dictado en función de lo que el usuario está viendo, reduciendo errores en referencias ambiguas.
- Despliegue local sin GPU: al disponer de Q4_K_M de 1,27 GB, puede ejecutarse en portátiles modestos con llama.cpp u Ollama para post-procesado de voz en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere en torno a 2,1-2,5 GB; Q4_K_M en torno a 1,4-1,8 GB (estimación a partir del tamaño de los ficheros, sin margen de contexto).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también A100 o H100 si se busca throughput alto en servidor.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, LLamaSharp (uso previsto por el autor), Ollama y servidores compatibles con endpoints; vLLM y TGI no están confirmados para GGUF en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Murmur Cleanup 2B (GGUF) | 1,88 mil millones | No disponible | Apache-2.0 | GGUF (Q8_0, Q4_K_M) | Especializado en limpieza de dictados |
| Qwen3.5-2B (base) | 2 mil millones (aprox.) | No disponible | Apache-2.0 | Safetensors, GGUF | Modelo generalista del que deriva |
| Alternativas de 1-3B para post-procesado | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de la tarea de limpieza de dictados no está documentado y probablemente sea inferior al del Qwen3.5-2B original.
- Riesgo de alucinación: al ser un modelo pequeño, puede introducir contenido no presente en la transcripción, especialmente en textos largos o ambiguos.
- Longitud de contexto no declarada: no se especifica la ventana máxima, lo que limita la planificación de dictados largos.
- Idiomas no declarados: aunque herede los del base, no se confirma el soporte multilingüe en esta ficha.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de modificación y atribución al modelo base Qwen.
- Dependencia del prompt: el formato de cabeceras y la plantilla de chat están fijados; un uso fuera de ese esquema puede degradar la calidad.
- Sin benchmarks publicados: no hay métricas objetivas de calidad que respalden su uso en producción.
- Sesgos: no documentados; se heredan los del modelo base Qwen3.5-2B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clouddevaakash/murmur-cleanup-2b-gguf
- Modelo fuente (fine-tuning): https://huggingface.co/clouddevaakash/murmur-cleanup-2b
- Base reempaquetada: https://huggingface.co/unsloth/Qwen3.5-2B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
