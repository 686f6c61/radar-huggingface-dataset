# jakeatx/Inkling-2-Mini-ATX-24GB-4.4bpw-GGUF

## Resumen

Inkling-2-Mini-ATX-24GB-4.4bpw-GGUF es una cuantización de 4,4 bits por peso del modelo multimodal Inkling 2 Mini, desarrollado por Thinking Machines. El trabajo de cuantización lo firma jakeatx y está empaquetado en formato GGUF para su uso con llamAmpere, un fork de llama.cpp orientado a GPUs Ampere (RTX 30-series) con 24 GB de VRAM. El objetivo es claro: hacer que un modelo de 26.070 millones de parámetros, con arquitectura MoE y capacidad de entrada de imagen, quepa entero en una única tarjeta de consumo de gama alta.

El modelo base es un transformer MoE con soporte image-text-to-text, y esta versión cuantizada conserva los expertos de las capas del núcleo en bucle (6 a 17) en su formato NVFP4 original, mientras que el resto de capas de expertos emplean formatos de 4 y 3 bits de llamAmpere, codificados con un método ponderado por Hessiano calibrado sobre 1 millón de tokens. La atención y los embeddings van en Q8_0, y la capa de salida usa el tipo AI6.5NL, exclusivo de la versión 0.8 del runtime.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización agresiva que mantiene una divergencia KL de 0,0048 frente al modelo de precisión completa (97,5% de coincidencia en el token superior); por otro, demuestra que es viable ejecutar un MoE de 26B con ventana de contexto de 262.144 tokens y decodificación especulativa en una RTX 3090 Ti, con un pico de VRAM de unos 19,3 GB. Es, por tanto, una pieza útil para quien quiera evaluar modelos multimodales grandes en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas de núcleo en bucle y soporte multimodal image-text-to-text |
| Parametros totales | 26.070.388.224 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por defecto con `--preset 24ink`; hasta 614.400 tokens en una sola tarjeta de 24 GB (comprobación de arranque en RTX 3090 con v0.8) |
| Tipos de cuantizacion | 4,4 bpw mixto: NVFP4 (expertos del núcleo en bucle, capas 6-17), 4 y 3 bits de llamAmpere para el resto de expertos, Q8_0 en atención y embeddings, AI6.5NL en la capa de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (igual que el modelo base) |
| Formato de pesos | GGUF (con archivo drafter Q8_0 y proyectores de visión F16 y Q8_0 opcionales) |

## Arquitectura y entrenamiento

El modelo base, Inkling 2 Mini de Thinking Machines, es un transformer de mezcla de expertos con capas de núcleo en bucle (looped core layers), una estructura que repite un bloque de capas para aumentar la profundidad efectiva sin multiplicar los parámetros. Esta cuantización preserva los expertos de esas capas 6 a 17 en su formato NVFP4 original, lo que sugiere que el modelo base ya se distribuyó con pesos NVFP4 en esa región. El resto de capas de expertos se recodifican con formatos de 4 y 3 bits de llamAmpere mediante un método ponderado por Hessiano calibrado sobre 1 millón de tokens, una técnica que asigna el error de cuantización de forma proporcional a la sensibilidad de cada peso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card de esta cuantización tampoco detalla innovaciones de entrenamiento. Sí se documenta una innovación de despliegue relevante: el uso de un drafter de decodificación especulativa (archivo `Inkling-2-Mini-ATX-Drafter-Q8_0.gguf`, 0,45 GB) que acelera la generación, y una caché KV de 4 bits (SJ-KVaRN) que permite sostener contextos de cientos de miles de tokens en 24 GB de VRAM.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con la API de OpenAI.
- Entrada de imágenes (image-text-to-text): acepta partes `image_url` en `/v1/chat/completions` cuando se carga el proyector de visión `mmproj`.
- Razonamiento agéntico y de múltiples pasos: la model card menciona pruebas con prompts agénticos y de coding.
- Generación de código: evaluado en las pruebas de calidad con chats de coding.
- Recuperación aumentada (RAG) y preguntas sobre documentos: incluido en el conjunto de evaluación de calidad.
- Decodificación especulativa integrada mediante drafter dedicado.
- Contexto largo: 262.144 tokens por defecto y hasta 614.400 en pruebas de arranque.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un servidor compatible con OpenAI en `127.0.0.1:8080` y usarse desde editores o pipelines de CI/CD para revisión de código y generación de parches, aprovechando su contexto de 262.144 tokens para incluir repositorios completos en la ventana.
- Preguntas sobre documentación extensa (RAG): con 262.144 tokens de contexto y una caché KV de 4 bits, cabe introducir manuales, contratos o informes completos sin trocear, lo que reduce la pérdida de contexto entre fragmentos.
- Análisis de imágenes con texto: al cargar el proyector de visión F16 o Q8_0, el servidor acepta imágenes junto a texto, útil para extraer información de capturas, diagramas o documentos escaneados.
- Agentes autónomos de múltiples pasos: la decodificación especulativa y el rendimiento medido (166,9 tok/s de decode con prompt de 100K) permiten mantener bucles agénticos con latencia aceptable en una sola GPU.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y despliegue en una RTX 3090 Ti, sin necesidad de infraestructura en la nube.
- Prototipado e investigación en hardware de consumo: permite evaluar un MoE de 26B multimodal en una tarjeta de 24 GB, con métricas de calidad (KLD 0,0048) que facilitan comparar recetas de cuantización.
- Procesamiento por lotes de documentos largos: el prefill de aproximadamente 2.600-2.970 tokens/s con prompts de 3K a 100K hace viable procesar lotes de documentos en local.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí aporta métricas de calidad de cuantización y de velocidad de inferencia, que se reproducen a continuación.

Calidad frente al modelo de precisión completa (16.200 tokens evaluados en chats de coding, agénticos y RAG, caché KV de 4 bits):

| Archivo | Tamano | KLD media | Coincidencia token superior |
|---|---:|---:|---:|
| `Inkling-2-Mini-ATX-24GB-4.4bpw.gguf` (este repo) | 14,33 GB | 0,0048 | 97,5% |
| `Inkling-2-Mini-ATX-AI4-4.4bpw.gguf` (4,4 bpw anterior) | 14,37 GB | 0,0059 | 97,2% |

Velocidad en una RTX 3090 Ti limitada a 350 W, con `--preset 24ink`, drafter, contexto de 262.144 tokens y caché KV de 4 bits (temperatura 1, respuestas de 5.120 tokens, 6 semillas por configuración en orden ABBA):

| Prompt | Decode nuevo (tok/s) | Decode anterior (tok/s) | Prefill nuevo (tok/s) | Prefill anterior (tok/s) |
|---:|---:|---:|---:|---:|
| 3K | 211,6 | 192,8 | 2.668 | 2.776 |
| 32K | 207,0 | 191,0 | 2.973 | 3.079 |
| 100K | 166,9 | 147,9 | 2.669 | 2.741 |

La mayor parte de la ganancia en decode procede del runtime v0.8; el archivo en sí lee prompts un 2% más lento que el 4,4 bpw anterior y decodifica de forma similar. Pico de VRAM medido: aproximadamente 19,3 GB.

## Requisitos de hardware

- VRAM estimada: unos 19,3 GB de pico con el preset de 262.144 tokens, drafter y caché KV de 4 bits en una RTX 3090 Ti.
- GPU objetivo: tarjetas Ampere de 24 GB (RTX 3090, RTX 3090 Ti, RTX A5000). El autor indica que el runtime llamAmpere está pensado para esta familia.
- Cabe en GPU de consumo: sí, en RTX 3090 y 3090 Ti de 24 GB. No cabe en tarjetas de 16 GB o menos con este archivo; el autor publica variantes de 12 GB, 10 GB y 8 GB en otros repositorios.
- Runtime obligatorio: llamAmpere v0.8 o superior (Linux y Windows). No carga en llama.cpp estándar; las versiones v0.7.5.x y anteriores fallan con "invalid ggml type 131".
- Opciones de despliegue: `llama-server` de llamAmpere con `--preset 24ink`, API compatible con OpenAI en `http://127.0.0.1:8080`. Para visión, añadir `--mmproj` con el proyector F16 o Q8_0.
- Contexto ampliado: `-c 614400` arranca en una sola tarjeta de 24 GB según la comprobación de arranque del autor.
- Latencia y throughput: 211,6 tok/s de decode con prompt de 3K, 207,0 con 32K y 166,9 con 100K; prefill de 2.668 a 2.973 tok/s en el mismo rango.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a las variantes de cuantización del mismo modelo publicadas por el autor.

| Modelo | Tamano | Contexto | Calidad (KLD) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este repo (24 GB, 4,4 bpw) | 14,33 GB | 262.144 (hasta 614.400) | 0,0048 | Apache 2.0 | Hugging Face, llamAmpere v0.8 |
| ATX 24 GB 5,4 bpw | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ATX 24 GB 4,4 bpw anterior | 14,37 GB | no disponible | 0,0059 | Apache 2.0 | Hugging Face |
| ATX 12 GB 4,1 bpw | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ATX SmallCard (8 y 10 GB) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Comparativa con modelos de otras familias: no disponible.

## Limitaciones y advertencias

- Dependencia de runtime: el archivo solo carga en llamAmpere v0.8 o superior. No es compatible con llama.cpp estándar ni con versiones anteriores, lo que limita la portabilidad y obliga a usar un fork mantenido por un tercero.
- La cuantización de 4,4 bpw introduce una divergencia respecto al modelo completo (KLD 0,0048, 97,5% de coincidencia en el token superior). En tareas sensibles a la precisión numérica o al razonamiento fino puede haber degradación no medida.
- Los formatos de expertos de 3 bits en parte de las capas pueden afectar de forma desigual a distintos dominios; la evaluación publicada cubre solo coding, agentes y RAG.
- Sesgos conocidos: no disponible. No se documentan evaluaciones de sesgo, toxicidad ni alineación.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponible. No se confirma cobertura multilingüe ni calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la política de uso aceptable del modelo base de Thinking Machines, que puede imponer condiciones adicionales.
- El rendimiento medido corresponde a una RTX 3090 Ti a 350 W; en otras tarjetas Ampere los números pueden variar.
- El contexto de 614.400 tokens se documenta como comprobación de arranque, no como uso sostenido verificado.
- El repositorio tiene 0 likes y 839 descargas en el momento de la consulta; es un artefacto de la comunidad, no una publicación oficial de Thinking Machines.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-24GB-4.4bpw-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio anterior de 24 GB: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-GGUF
- Variante de 12 GB: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-12GB-4.1bpw-GGUF
- Variantes para tarjetas pequeñas (8 y 10 GB): https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-SmallCard-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- llama.cpp (base del fork): https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
