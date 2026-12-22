# anik-jha/NemoChonk-Nano-95B-A7B-Preview-32GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-32GB-GGUF es una derivación no oficial del modelo Mistral 5 Nano Preview (publicado por Mistral AI como `mistralai/NemoChonk-Nano-95B-A7B-Preview`), creada por el usuario anik-jha. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con unos 7.000 millones activos por token, que Mistral distribuye en formato MXFP4. El repositorio aplica una poda de expertos (expert pruning) del 50 % por capa para reducir el archivo de 53,4 GB a 29,3 GB, permitiendo ejecutarlo en una GPU de 32 GB con contexto de 32K.

La poda se realizó puntuando cada experto por la masa de gate (peso de enrutamiento acumulado) sobre 3,01 millones de tokens de texto con predominio de código, y conservando los 256 expertos más usados de cada una de las 28 capas MoE (de 512 originales). Los pesos conservados son copias byte a byte del archivo UD-Q4_K_XL de unsloth, sin recuantización adicional. El modelo mantiene capacidades de razonamiento, generación de código y entrada de imágenes mediante un proyector de visión opcional (`mmproj-F16.gguf`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 28 capas de expertos con 512 expertos por capa en el modelo original (256 tras la poda) y 1 experto compartido por capa |
| Parametros totales | 50.073.255.567 (metadatos del Hub); el modelo original declara 95B totales |
| Parametros activos | ~7B por token (router selecciona 10 de 256 expertos por capa tras la poda) |
| Longitud de contexto | 32K verificado con 29,2 GB de VRAM; 128K con 29,9 GB |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits, sin recuantizar); caché KV en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" de Mistral) |
| Formato de pesos | GGUF (llama.cpp); proyector de visión mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Mistral AI: 28 capas de expertos, cada una con 512 subredes pequeñas ("expertos") más un experto compartido que procesa todos los tokens. El router selecciona 10 expertos por token y les asigna un peso. Los expertos representan el 90 % del tamaño del archivo original y Mistral los distribuye en formato MXFP4, por lo que cambiar la cuantización del resto de pesos apenas reduce el tamaño.

La derivación de este repositorio no reentrena ni recuantiza: elimina 256 de los 512 expertos por capa según su masa de gate, calculada sobre 3,01 millones de tokens en formato de chat del modelo (35 % instrucciones de código, 30 % chat general, 17,5 % function calling, 17,5 % registros de sesiones de agentes de código). La selección resultó estable: al puntuar con cada mitad del texto por separado se eligen los mismos expertos en el 95 % de las posiciones retenidas en una capa típica y en el 93 % en la menos estable. Los 1.048 arrays de pesos del archivo se compararon con el original de unsloth y son idénticos en los expertos conservados y en el resto de pesos.

## Capacidades

- Generación de texto y razonamiento en modo "think" (etiquetas think), con el razonamiento devuelto por separado en el campo `reasoning_content` de la API.
- Generación de código: verificado con problemas de LiveCodeBench y con la generación de una función que pasa sus tests en llama.cpp estándar.
- Entrada de imágenes (image-text-to-text) mediante `mmproj-F16.gguf`; verificado con una imagen de prueba ("The number is 47, and the circle is red.").
- Soporte de tool calling y function calling (el texto de selección de expertos incluye un 17,5 % de ejemplos de function calling).
- Uso en agentes de código (los datos de selección incluyen registros de sesiones de agentes de programación).
- Conversacional, con plantilla de chat propia (`--jinja`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación local en una estación de trabajo con GPU de 32 GB: el modelo resuelve problemas de código y razona antes de responder; con 29,2 GB de VRAM y 32K de contexto cabe en una sola tarjeta, lo que permite integrarlo en un IDE o en un servidor llama.cpp local sin depender de la nube.
- Generación de código en pipelines de CI/CD: el soporte de function calling y la plantilla de chat propia permiten invocarlo desde `llama-server` con la API compatible de OpenAI y usarlo para revisiones automáticas o generación de tests.
- Agentes de programación autónomos: el modelo fue seleccionado con registros de sesiones de agentes de código y admite tool calling, por lo que es adecuado para bucles multi-paso de edición de código y ejecución de herramientas (aunque el autor advierte de que el comportamiento agéntico no se ha verificado exhaustivamente).
- Análisis de imágenes con razonamiento: con `mmproj-F16.gguf` y `--no-mmproj-offload` (visión en CPU) se pueden procesar capturas, diagramas o documentos escaneados manteniendo el uso de VRAM en 29,2 GB.
- Atención al cliente o chat multi-turno: la ventana de 32K (hasta 128K con 29,9 GB) permite conversaciones largas con historial extenso y respuestas razonadas.
- Evaluación e investigación de poda de expertos: el repositorio incluye `selections/` con los expertos conservados por capa y `eval/provenance.json` con hashes, versión de llama.cpp y resultados, lo que lo convierte en un caso reproducible para estudiar el impacto de la poda en modelos MoE.
- Despliegue en hardware de borde con 32 GB de memoria unificada (el autor midió en un NVIDIA DGX Spark): permite ejecutar un modelo de 95B totales en un equipo compacto.

## Benchmarks y rendimiento

| Prueba | unsloth UD-Q4_K_XL (sin podar) | Este repositorio |
|---|---|---|
| LiveCodeBench, 25 problemas fáciles y medios (resueltos) | 22 | 21 |
| Memoria GPU, contexto 32K | 53,2 GB | 29,2 GB |
| Memoria GPU, contexto 128K | 54,0 GB | 29,9 GB |
| Memoria GPU, 32K con imagen y visión en GPU | 57,4 GB | 33,4 GB |
| Memoria GPU, 32K con imagen y visión en CPU | no medido | 29,2 GB |
| Tamaño del archivo | 53,4 GB | 29,3 GB |

El autor indica que LiveCodeBench completo (130 problemas), HumanEval+ y MBPP+ están pendientes de medición y se añadirán al repositorio. La muestra de 25 problemas es pequeña y debe interpretarse como una comprobación de que el modelo sigue razonando y programando bien, no como una puntuación.

## Requisitos de hardware

- VRAM estimada: 29,2 GB con contexto de 32K y caché KV en q8_0; 29,9 GB con contexto de 128K; 33,4 GB si el proyector de visión se carga en GPU.
- GPU recomendadas: tarjetas de 32 GB o más (el autor midió en un NVIDIA DGX Spark); una GPU de 32 GB es el objetivo declarado del repositorio.
- Cabe en GPU de consumo de 32 GB (por ejemplo, RTX 5090 de 32 GB) siempre que la visión se ejecute en CPU con `--no-mmproj-offload`; no cabe en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (build ggml-org del 2026-12-17 o posterior, con soporte NemoChonk, PR #35028; verificado con build 13472, commit `630552ef9`), mediante `llama-server` con `-ngl 99 -c 32768 --parallel 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`. El repositorio está etiquetado como compatible con endpoints.
- Parámetros de muestreo recomendados por Mistral: `--temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.005`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU (32K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (NemoChonk-Nano-95B-A7B-Preview-32GB-GGUF) | 95B totales / ~7B activos (50.073.255.567 en metadatos) | 32K verificado; 128K con 29,9 GB | 29,2 GB | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (1.975 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / ~7B activos | no disponible | no disponible (formato MXFP4) | mistral-5-ecosystem-open-weight-license | Hugging Face, modelo oficial de Mistral |
| unsloth UD-Q4_K_XL (sin podar) | 95B totales / ~7B activos | 32K y 128K medidos | 53,2 GB (32K); 54,0 GB (128K) | licencia de Mistral | GGUF en Hugging Face |
| unsloth UD-Q8_K_XL (sin podar) | 95B totales / ~7B activos | no disponible | no disponible | licencia de Mistral | GGUF en Hugging Face |

## Limitaciones y advertencias

- Es un modelo preview de Mistral y esta ficha describe una derivación no oficial; el autor lo advierte explícitamente.
- La poda elimina el 50 % de los expertos por capa: los expertos borrados ya no pueden ser elegidos por el router, lo que puede degradar tareas distintas del código (el texto de selección es 35 % código, 30 % chat, 17,5 % function calling y 17,5 % agentes de código).
- Solo se ha verificado código (21/25 en LiveCodeBench) y una imagen de prueba; el razonamiento agéntico completo, el tool calling, el uso de contexto más allá de 128K y otras capacidades de imagen no se han comprobado.
- Riesgo de alucinación: no disponible (no se han publicado evaluaciones de fidelidad).
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible en la model card.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license incluye un aviso de atribución (`LICENSE.md`); conviene revisar sus términos antes de uso comercial.
- Requiere una build de llama.cpp del 2026-12-17 o posterior con soporte NemoChonk (PR #35028); versiones anteriores no cargarán el modelo.
- El proyector de visión en GPU eleva el uso a 33,4 GB, por encima de una tarjeta de 32 GB; es necesario `--no-mmproj-offload` para mantenerse en 29,2 GB.
- Los benchmarks completos (LiveCodeBench de 130 problemas, HumanEval+, MBPP+) no estaban publicados en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/NemoChonk-Nano-95B-A7B-Preview-32GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/anik-jha/NemoChonk-Nano-95B-A7B-Preview-32GB-GGUF/blob/main/LICENSE.md
- Proyecto llama.cpp (PR #35028, soporte NemoChonk): https://github.com/ggml-org/llama.cpp/pull/35028
- Archivos de cuantización de referencia de unsloth: no disponible (no se enlaza URL concreta en la información proporcionada)
