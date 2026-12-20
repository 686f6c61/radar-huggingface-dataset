# exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ4e-mtp

## Resumen

Gemma-4-26B-A4B-IT-Uncensored-oQ4e-mtp es una cuantizacion de 4 bits en formato oQ (oMLX) del modelo Gemma 4 26B-A4B IT de Google, en su variante "uncensored" obtenida mediante la tecnica Heretic Arbitrary-Rank Ablation sobre las capas 11 a 30. Se trata de un modelo MoE de 26,23 mil millones de parametros totales con 4 mil millones activos por token, ventana de contexto de 256K y capacidad de vision, empaquetado en 15,37 GiB en disco. La cuantizacion conserva la torre de vision, la plantilla de chat y el cabezal MTP integrado (el asistente de Google fusionado como head de decodificacion especulativa), cuantizado al mismo nivel de 4 bits que el modelo objetivo.

El modelo resuelve el problema de desplegar un modelo multimodal grande en hardware con memoria limitada, manteniendo precision mixta: los expertos enrutados y el cabezal MTP en 4 bits, embeddings en 5 bits, y proyecciones de atencion y MLP denso en 8 bits, con la torre de vision en BF16. La relevancia actual radica en que combina contexto de 256K, vision, razonamiento con modo thinking opcional y decodificacion especulativa integrada sin necesidad de descargar un asistente separado.

El autor es exa-quants, y el modelo deriva de trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 y google/gemma-4-26B-A4B-it-assistant. La licencia es Apache 2.0, heredada de Gemma 4. La biblioteca de ejecucion es MLX (Apple Silicon).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de vision y cabezal MTP integrado |
| Parametros totales | 26,23 B (segun tabla de cuantizacion de la model card) |
| Parametros activos | 4 B (8 expertos activos de 128 por capa MoE, 30 capas) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 4 bits (expertos enrutados, cabezal MTP), 5 bits (embeddings), 8 bits (atencion, MLP denso, proyeccion de vision), BF16 (torre de vision, routers y norms); formato oQ4e de precision mixta con grupo 64 e imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (model-mtp.safetensors y shards asociados) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Gemma 4 26B-A4B IT. La configuracion MoE consta de 30 capas con 128 expertos enrutados por capa, de los cuales 8 se activan por token, lo que da 22,84 B de parametros en expertos enrutados. La atencion (1,11 B), el MLP denso (0,54 B) y los embeddings (0,74 B, con head de salida atado) completan el bloque de lenguaje. La torre de vision y su proyector suman 0,57 B en BF16 (proyeccion en 8 bits). El cabezal MTP integrado (0,42 B, derivado del asistente de Google) permite decodificacion especulativa verificada por el modelo objetivo.

La cuantizacion se realizo con oMLX v0.8.7 en nivel oQ4e, calibrado con imatrix sobre el dataset `oqe_code_multilingual` (256 muestras x 512 tokens). El modelo base sin cuantizar es trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2, que a su vez aplica Heretic v1.2.0+custom con Arbitrary-Rank Ablation sobre las capas 11 a 30 para eliminar rechazos: segun datos del autor upstream, los rechazos pasan de 99/100 a 0/100 en un conjunto de 100 prompts daninos, con una divergencia KL de 0,0799 respecto al original. La cuantizacion conserva los 189 tensores `.linear.weight` restaurados de la torre de vision (`aux-rescue`) y elimina 189 claves duplicadas aplanadas que impedian la carga estricta como VLM. Los tensores MTP son identicos a los del asistente cuantizado correspondiente.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 256K tokens.
- Razonamiento con modo thinking opcional: desactivado por defecto; se activa iniciando el system prompt con la etiqueta think.
- Entrada de imagen (pipeline image-text-to-text): la torre de vision esta incluida en el paquete, sin descarga adicional.
- Generacion de codigo y matematicas (capacidad inferida de Gemma 4; no hay benchmarks en la informacion disponible).
- Decodificacion especulativa con MTP integrado: el asistente de Google actua como head de prediccion verificada por el objetivo, lo que acelera la generacion sin alterar la distribucion de salida.
- Alternativa de especulacion DFlash: mutuamente excluyente con MTP, requiere desactivar MTP y seleccionar Gemma-4-26B-A4B-IT-DFlash-MLX-4bit.
- Multiples niveles de cuantizacion disponibles del mismo autor: oQ8e y oQ6e.
- Comportamiento sin rechazos (uncensored) por ablacion de rangos arbitrarios en capas 11-30.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo se carga en oMLX desde la carpeta de modelos y permite conversaciones con imagen y texto en equipos con memoria unificada, gracias a los 15,37 GiB en disco y la torre de vision incluida.
- Analisis de documentos extensos: con 256K tokens de contexto, se pueden procesar contratos, informes o bases de codigo completas en una sola pasada sin troceado.
- Generacion de codigo asistida con aceleracion especulativa: activando MTP en la configuracion de oMLX, el cabezal integrado acelera la decodificacion manteniendo la verificacion del modelo objetivo, adecuado para autocompletado interactivo.
- Investigacion sobre alineacion y rechazos: la variante uncensored (0/100 rechazos segun el autor upstream) sirve para estudiar el comportamiento de modelos sin filtros de seguridad en entornos controlados de evaluacion.
- Prototipado de aplicaciones VLM: el pipeline image-text-to-text y la plantilla de chat incluida permiten integrar el modelo en demos de descripcion de imagenes o VQA sin infraestructura adicional.
- Evaluacion comparativa de cuantizaciones: el autor publica oQ4e, oQ6e y oQ8e del mismo modelo, lo que permite medir el compromiso entre tamano (15,37 GiB en oQ4e) y calidad en un mismo entorno.
- Despliegue con razonamiento controlado: el modo thinking opcional (activado con la etiqueta think en el system prompt) permite alternar entre respuestas rapidas y cadenas de razonamiento segun la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye el smoke test de correctitud en oMLX 0.8.7 (carga VLM, generacion de texto con MTP activado y desactivado, y entrada de imagen), que no constituye una medicion de velocidad. Los unicos datos cuantitativos del modelo upstream son la tasa de rechazos (99/100 en el original frente a 0/100 en Heretic ARA v2) y la divergencia KL (0,0799), medidos sobre pesos BF16 y no re-medidos sobre esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 15,37 GiB solo de pesos; con overhead de contexto y KV cache, se recomienda al menos 20-24 GiB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (la libreria es MLX, exclusiva de Apple); no hay soporte documentado para A100, H100 ni RTX 4090 en esta informacion.
- Cabe en consumer GPU: no aplica en el sentido habitual; en Apple Silicon cabe en equipos con 24 GiB o mas de memoria unificada.
- Opciones de despliegue: oMLX v0.8.7 (app y libreria MLX); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor indica que el smoke test no es un benchmark de velocidad y que el emparejamiento y velocidad de DFlash no se midieron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-Uncensored-oQ4e-mtp (este) | 26,23 B totales, 4 B activos | 256K | oQ4e (4-8 bits mixto), 15,37 GiB | Apache 2.0 | Hugging Face, MLX |
| Gemma-4-26B-A4B-IT-Uncensored-oQ6e-mtp | 26,23 B totales, 4 B activos | 256K | oQ6e | Apache 2.0 | Hugging Face, MLX |
| Gemma-4-26B-A4B-IT-Uncensored-oQ8e-mtp | 26,23 B totales, 4 B activos | 256K | oQ8e | Apache 2.0 | Hugging Face, MLX |
| trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2 | 26 B totales, 4 B activos | 256K | BF16 sin cuantizar | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26 B totales, 4 B activos | 256K | BF16 | Gemma 4 License | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y su origen; no se dispone de datos de rendimiento para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Modelo uncensored: los rechazos se eliminaron mediante ablacion en capas 11-30, lo que implica que el modelo puede generar contenido danino; no es adecuado para despliegue publico sin filtros externos.
- La tasa de rechazos (0/100) y la divergencia KL (0,0799) se midieron sobre pesos BF16 upstream, no sobre esta cuantizacion de 4 bits; el comportamiento real puede diferir.
- La cuantizacion de 4 bits en expertos y cabezal MTP introduce perdida de precision no cuantificada en la informacion disponible.
- La torre de vision y los routers permanecen en BF16, lo que limita la reduccion de memoria total.
- El modelo solo funciona con MLX (Apple Silicon); no hay pesos GGUF ni safetensors estandar para otros runtimes.
- La decodificacion especulativa MTP y DFlash son mutuamente excluyentes; la velocidad de DFlash no se ha medido.
- Las correcciones de claves duplicadas (189 claves eliminadas) afectan a la carga estricta como VLM; otros cargadores pueden requerir ajustes.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 heredada de Gemma 4; conviene revisar el archivo LICENSE por si existen condiciones adicionales de uso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ4e-mtp
- Modelo base uncensored: https://huggingface.co/trohrbaugh/gemma-4-26B-A4B-it-heretic-ara-v2
- Modelo base Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Asistente MTP de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Variante oQ8e: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ8e-mtp
- Variante oQ6e: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-Uncensored-oQ6e-mtp
- Alternativa DFlash: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-4bit
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
