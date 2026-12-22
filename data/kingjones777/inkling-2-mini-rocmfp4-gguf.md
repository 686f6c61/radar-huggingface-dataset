# kingjones777/Inkling-2-Mini-ROCmFP4-GGUF

## Resumen

Inkling-2-Mini-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario kingjones777 y optimizada especificamente para GPUs AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, arquitectura gfx1151). El modelo base es un mixture-of-experts con vision, de 26,4B parametros totales y aproximadamente 3,4B activos, con una ventana de contexto declarada de hasta 1.048.576 tokens.

La relevancia de esta publicacion radica en que introduce un tipo de tensor propio denominado ROCmFP4 (A4H8X), que combina pesos de 4 bits en expertos y proyecciones de atencion con Q8_0 en embeddings y cabezal de salida, y F32 en routers, normas y controladores de bucle. Esta cuantizacion reduce el peso del archivo a 15,26 GB, lo que permite ejecutar el modelo completo en un chip con 128 GiB de memoria unificada y obtener velocidades de generacion de hasta 69,9 tok/s con decodificacion especulativa.

El uso de este archivo esta restringido a Super Roc, el motor de inferencia del mismo autor; no carga en llama.cpp, Ollama, vLLM ni otros motores GGUF convencionales. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con vision y controladores de bucle (looped MoE) |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | Aproximadamente 3,4B |
| Longitud de contexto | Hasta 1.048.576 tokens (declarada); ejemplos de despliegue con 65.536 y 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (A4H8X) en expertos y proyecciones de atencion; Q8_0 en embeddings, cabezal y proyecciones pequenas; F32 en routers, normas y controladores de bucle |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 15,26 GB, sha256 a0e30fb56ca742a32413832316c53497676018ff4cd9e6463f365d4c0fee66e4) |
| Pipeline | image-text-to-text |
| Motor compatible | Super Roc 0.22.7 o posterior (exclusivo) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con capacidad de vision y controladores de bucle, segun los metadatos de la model card. La cuantizacion ROCmFP4 aplica 4 bits a los tensores de expertos y proyecciones de atencion (con las proyecciones gate y output en la variante rapida), mantiene los embeddings y el cabezal de salida en Q8_0 y conserva en F32 los componentes sensibles a la precision: routers, normas y controladores de bucle.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona el uso de decodificacion especulativa mediante drafters externos (DFlash2 y DSpark) y un mecanismo de prompt lookup, que aceleran la generacion al proponer tokens candidatos que el modelo principal verifica.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y parametro configurable de fuerza de razonamiento (reasoning_strength).
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), mediante un proyector de vision externo (mmproj-F16.gguf).
- Razonamiento multi-paso y modo de pensamiento configurable (etiquetas think gestionadas por la plantilla de chat).
- Soporte de tool calling y function calling, con resultados reportados de 6 aciertos de 8 casos en pruebas del autor.
- Capacidad de agente y conversaciones multi-turno con reutilizacion de cache de prompt (3.411 de 3.428 tokens reutilizados en el segundo turno de una prueba).
- Contexto extenso de hasta 1.048.576 tokens, adecuado para documentos largos y codigo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Strix Halo: el modelo alcanza 68,7 tok/s en prompts de programacion con decodificacion especulativa DFlash2, lo que permite autocompletado y revision de codigo interactivos sin depender de la nube.
- Analisis de documentos extensos: con hasta 1.048.576 tokens de contexto, se pueden cargar contratos, informes o bases de codigo completas en una sola peticion y hacer preguntas sobre ellas manteniendo coherencia.
- Atencion al cliente automatizada multi-turno: la reutilizacion de cache de prompt (mas del 99% en pruebas del autor) reduce el coste de cada turno en conversaciones largas, y el soporte de tool calling permite consultar sistemas externos.
- Agentes con vision: la combinacion de image-text-to-text y function calling permite construir agentes que interpretan capturas de pantalla, documentos escaneados o graficos y ejecutan acciones mediante herramientas.
- Prototipado de IA en hardware de consumo: al caber en 128 GiB de memoria unificada y funcionar en un chip integrado, es adecuado para desarrolladores que quieren experimentar con un MoE de 26B sin GPU dedicada.
- Evaluacion de cuantizaciones de 4 bits: este archivo sirve como referencia para medir el impacto de ROCmFP4 frente a otras cuantizaciones del mismo modelo base en tareas de codigo, razonamiento y vision.
- Despliegue de servidor local compatible con endpoints: la etiqueta endpoints_compatible indica que puede exponerse como servidor HTTP estilo API para integrarse en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad de inferencia del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, 128 GiB):

| Escenario | Prompt processing | Generacion | Configuracion |
|---|---:|---:|---|
| Prompts de 15.900 a 22.400 tokens | 2.427 tok/s | 69,9 tok/s | Super Roc 0.26.6, ROCm 7.13 / 10.2, drafter DSpark (7 tokens), contexto 1.048.576 |
| Prompt de 1.615 tokens | 1.879,5 tok/s | 55,5 tok/s | Super Roc 0.26.0, ROCm 7.2.4, DFlash2 |
| Prompt de 14.255 tokens | 1.985,6 tok/s | 45,8 tok/s | Super Roc 0.26.0, ROCm 7.2.4, DFlash2 |
| Prompt de 28.640 tokens | 1.908,4 tok/s | 42,4 tok/s | Super Roc 0.26.0, ROCm 7.2.4, DFlash2 |
| Seis prompts de codigo (media) | no disponible | 68,7 tok/s | Super Roc 0.26.0, DFlash2 |
| Temperature 1.0, 120 respuestas cortas | no disponible | 58,8 tok/s con drafter; 46,7 sin drafter | Super Roc 0.26.0 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 15,26 GB para el archivo de pesos, mas 0,64 GB del proyector de vision, 0,54 GB del drafter DFlash2 o 0,40 GB del drafter DSpark, y la cache KV segun el contexto configurado. Con contexto de 65.536 a 131.072 tokens se recomienda al menos 24-32 GB disponibles.
- GPU recomendada: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con 128 GiB de memoria unificada, el chip para el que Super Roc esta optimizado.
- Otras GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1 de Super Roc; sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener algunas capas en memoria del sistema a menor velocidad.
- GPUs NVIDIA: no soportadas por este archivo, ya que ROCmFP4 es un tipo de tensor exclusivo de Super Roc.
- Opciones de despliegue: exclusivamente Super Roc 0.22.7 o posterior (servidor `superroc serve llm`). No carga en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 2.427 tok/s de prompt processing y 69,9 tok/s de generacion en Strix Halo con DSpark; 1.880-1.986 tok/s y 42,4-55,5 tok/s con DFlash2 segun la longitud del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-ROCmFP4-GGUF (esta ficha) | 26,4B totales / ~3,4B activos | Hasta 1.048.576 tokens | 69,9 tok/s en Strix Halo con DSpark | Apache 2.0 | Solo Super Roc |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26,4B totales / ~3,4B activos | No disponible en la informacion | No disponible | Apache 2.0 | Formatos originales del autor |
| unsloth/Inkling-2-Mini-GGUF | 26,4B totales / ~3,4B activos | No disponible en la informacion | No disponible | Apache 2.0 | GGUF estandar (llama.cpp y compatibles) |
| loom-fun/Inkling-2-Mini-inco-dflash2-GGUF | Drafter para Inkling-2-Mini | No aplica | No disponible | No disponible | GGUF para decodificacion especulativa |

La diferencia principal de esta cuantizacion frente a las alternativas es el tipo de tensor ROCmFP4, que reduce el peso a 15,26 GB a cambio de atar el archivo al motor Super Roc. Las otras publicaciones del mismo modelo base, como la de unsloth, son GGUF estandar y funcionan en motores mas ampliamente soportados, aunque con otras tasas de compresion y sin las optimizaciones especificas para Strix Halo.

## Limitaciones y advertencias

- Dependencia exclusiva de Super Roc: el archivo no carga en llama.cpp, Ollama, vLLM ni otros motores GGUF. Si Super Roc no esta disponible para el hardware del usuario, la cuantizacion es inutilizable.
- Requiere la version 0.22.7 o posterior de Super Roc; las versiones anteriores a 0.22.6 podian calcular mal parte de un prompt si otro programa usaba la GPU al mismo tiempo.
- Las velocidades publicadas corresponden unicamente a Strix Halo (gfx1151). Para otras GPUs AMD solo existe una build de vista previa sin mediciones, y para NVIDIA no hay soporte.
- El soporte de tool calling es imperfecto: el autor reporta 6 aciertos de 8 casos en sus pruebas.
- No hay datos publicados sobre sesgos, tasas de alucinacion, idiomas soportados ni rendimiento en benchmarks estandar, lo que dificulta evaluar su idoneidad para produccion sin pruebas propias.
- La cuantizacion a 4 bits en expertos y proyecciones de atencion puede degradar la precision frente al modelo base en tareas sensibles, aunque el autor no publica comparativas de calidad.
- El contexto de 1.048.576 tokens es una capacidad declarada; el consumo de memoria de la cache KV a esa longitud no esta detallado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los archivos auxiliares (drafter y proyector) que provienen de otros repositorios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Super Roc: https://github.com/kingjones30/superroc
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Drafter DFlash2: https://huggingface.co/loom-fun/Inkling-2-Mini-inco-dflash2-GGUF
- Cuantizaciones GGUF de unsloth (drafter DSpark y proyector de vision): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Video de velocidad: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF/resolve/main/media/inkling-2-mini.mp4
