# Mr-J-369/gemma-4-E4B-it-heretic

## Resumen

`Mr-J-369/gemma-4-E4B-it-heretic` es una variante "decensored" (abliterated) del modelo multimodal `google/gemma-4-E4B-it` de Google DeepMind, publicada por el usuario Mr-J-369 en Hugging Face. El proceso de ablacion se ha realizado con la herramienta Heretic v2.1.0, que aplica una tecnica de ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 20 a 26 del modelo base para reducir el comportamiento de rechazo (refusals) manteniendo el resto de capacidades lo mas intactas posible.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts, soporte multimodal (texto, imagen y audio en los modelos E2B, E4B y 12B), una ventana de contexto de 128K tokens en los modelos pequenos y soporte para mas de 140 idiomas. El E4B tiene 4.5B parametros efectivos (8B contando embeddings) gracias al uso de Per-Layer Embeddings (PLE), una tecnica disenada para despliegue en dispositivo.

La relevancia de esta variante radica en que elimina casi por completo los rechazos del modelo original (5/100 frente a 100/100) con una divergencia KL de solo 0.0206, lo que sugiere que la distribucion de salidas se mantiene cercana a la del modelo base. Es un modelo reproducible, ya que el repositorio incluye los parametros exactos de ablacion y el material para repetir el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (sliding window local + atencion global), Per-Layer Embeddings (PLE) y Proportional RoPE (p-RoPE) en capas globales |
| Parametros totales | 4.5B efectivos (8B incluyendo embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Mas de 140 idiomas (segun la documentacion de la familia Gemma 4) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |
| Modalidades | Texto, imagen y audio como entrada; texto como salida |
| Tamano del repo | 15.9 GB |
| Pipeline | any-to-any |
| Ventana deslizante | 512 tokens |
| Capas | 42 |
| Vocabulario | 262K tokens |
| Encoder de vision | ~150M parametros |
| Encoder de audio | ~300M parametros |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea un transformer multimodal con un mecanismo de atencion hibrido que intercala atencion local de ventana deslizante (512 tokens) con atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. Los modelos E2B y E4B incorporan Per-Layer Embeddings (PLE): cada capa decodificadora tiene su propia tabla de embeddings pequena por token, lo que reduce el numero de parametros efectivos necesarios para el calculo sin anadir capas adicionales. El modelo incluye encoders dedicados para vision (~150M parametros) y audio (~300M parametros).

La variante heretic se ha obtenido mediante Arbitrary-Rank Ablation (ARA) con Heretic v2.1.0, aplicada sobre las capas 20 a 26 con los siguientes parametros: `preserve_good_behavior_weight` = 0.1946, `steer_bad_behavior_weight` = 0.0002, `overcorrect_relative_weight` = 0.9689 y `neighbor_count` = 11. El proceso es reproducible y el repositorio incluye un directorio `reproduce` con instrucciones. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en la variante heretic.

## Capacidades

- Generacion de texto, razonamiento con modos de pensamiento configurables (etiquetas think), codigo y matematicas.
- Comprension multimodal: entrada de texto, imagen (con soporte de relacion de aspecto y resolucion variables) y audio.
- Soporte nativo de function calling / tool calling.
- Capacidades agenticas y razonamiento multi-paso para flujos autonomos.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` en las conversaciones, lo que permite un control mas estructurado.
- Comportamiento "decensored": reduce drasticamente los rechazos (5/100 frente a 100/100 del original) manteniendo una divergencia KL baja (0.0206).
- Disenado para despliegue en dispositivo (laptops, moviles) gracias a los parametros efectivos reducidos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite mantener el historial completo de una interaccion larga sin truncar. El soporte nativo del rol `system` facilita definir la personalidad y las restricciones del asistente.
- Generacion de codigo en produccion: con soporte de function calling y tool calling, puede integrarse en pipelines de CI/CD para generar pruebas, revisar diffs o invocar herramientas externas durante la resolucion de tareas.
- Agentes autonomos multi-paso: la combinacion de razonamiento configurable, tool calling y contexto largo lo hace adecuado para agentes que deben planificar y ejecutar secuencias de acciones con retroalimentacion intermedia.
- Procesamiento de documentos con imagenes: al aceptar entrada de imagen con resolucion y relacion de aspecto variables, puede extraer informacion de capturas, formularios o graficos dentro de un flujo de texto.
- Transcripcion y analisis de audio: el encoder de audio (~300M parametros) permite tareas de comprension de audio en dispositivos locales, como resumen de reuniones o clasificacion de grabaciones.
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated reproducible con parametros documentados, sirve como caso de estudio para medir el efecto de la ablacion sobre los rechazos y la divergencia de distribucion.
- Despliegue en edge: con 4.5B parametros efectivos y PLE, es viable en laptops y dispositivos moviles para asistentes locales sin conexion.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (google/gemma-4-E4B-it) |
|---|---|---|
| Rechazos (Refusals) | 5/100 | 100/100 |
| Divergencia KL | 0.0206 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante. Los unicos datos de rendimiento proporcionados son los de rechazos y divergencia KL frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 15.9 GB en safetensors, lo que sugiere pesos en precision completa o bfloat16; con cuantizacion a 8 bits o 4 bits el requisito real de VRAM seria considerablemente menor, pero no se documentan cuantizaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano efectivo (4.5B) y el diseno para dispositivo, cabria esperar viabilidad en GPUs de consumo, pero no se confirma.
- Cabe en consumer GPU: no confirmado en la documentacion; el modelo base esta disenado para laptops y moviles, lo que sugiere que si, pero sin datos de VRAM verificados.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mr-J-369/gemma-4-E4B-it-heretic | 4.5B efectivos (8B con embeddings) | 128K | Apache 2.0 | Variante abliterated, 5/100 rechazos, KL 0.0206 |
| google/gemma-4-E4B-it | 4.5B efectivos (8B con embeddings) | 128K | Apache 2.0 | Modelo base, 100/100 rechazos |
| google/gemma-4-E2B-it | 2.3B efectivos (5.1B con embeddings) | 128K | Apache 2.0 | Version mas pequena de la misma familia |
| google/gemma-4-12B | 11.95B | 256K | Apache 2.0 | Version mediana, sin encoder de audio dedicado |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria (por ejemplo, variantes abliterated de Llama o Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina los rechazos, lo que implica que el modelo puede generar contenido que el modelo base rechazaria; esto conlleva riesgos de seguridad y de cumplimiento en entornos de produccion.
- La divergencia KL de 0.0206 indica que la distribucion de salidas se mantiene cercana al original, pero no garantiza que no haya degradacion en tareas especificas; no se han publicado benchmarks estandar para verificarlo.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion para esta variante.
- Restricciones de licencia: la licencia es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso de Gemma 4 antes de un uso comercial.
- Idiomas: se declaran mas de 140 idiomas para la familia, pero no se especifica el rendimiento por idioma en esta variante.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, AWQ, GPTQ), lo que limita las opciones de despliegue eficiente.
- El modelo tiene pocas descargas (97) y likes (2), por lo que no hay validacion comunitaria extensa.
- La informacion de la model card se corta en el texto proporcionado; puede haber detalles adicionales no incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/gemma-4-E4B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Heretic: https://heretic-project.org
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
