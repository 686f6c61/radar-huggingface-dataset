# btbtyler09/shrew-ocr-preview

## Resumen

shrew-ocr-preview v0.6 es un modelo de vision-lenguaje especializado en inteligencia documental, desarrollado por el usuario btbtyler09 como un fine-tune completo de ibm-granite/granite-vision-5.0-4b. Su proposito es convertir una imagen de pagina de documento en un unico objeto JSON estructurado que contiene metadatos, un resumen, fragmentos semanticos autocontenidos dimensionados para RAG, y figuras y tablas con sus cajas delimitadoras y representacion HTML. En modo texto, acepta HTML, Markdown o texto plano y devuelve el mismo esquema.

El modelo tiene aproximadamente 4.000 millones de parametros (3.997.203.904 segun los metadatos del Hub), usa la arquitectura nativa `granite4_vision` de transformers y se distribuye con pesos en bf16 fusionados. Su relevancia actual radica en que resuelve un cuello de botella concreto de los pipelines de RAG documental: la extraccion estructurada y la segmentacion semantica de paginas complejas (tablas, formulas, figuras) sin necesidad de encadenar varios modelos de OCR, deteccion de layout y chunking.

La version v0.6 cambia de modelo base respecto a v0.5 y mejora los resultados en OmniDocBench de 83,39 a 85,04 puntos globales. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `granite4_vision` (vision-lenguaje, nativa de transformers) |
| Parametros totales | 3.997.203.904 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bf16) |
| Idiomas soportados | ingles (declarado); chino simplificado evaluado con rendimiento inferior |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de pesos completos sobre ibm-granite/granite-vision-5.0-4b, fusionado a bf16. Utiliza la arquitectura `granite4_vision` nativa de transformers, por lo que no requiere `--trust-remote-code` al servirse con vLLM. El pipeline declarado es `image-text-to-text` y el modelo acepta una imagen de pagina por peticion (el ejemplo de despliegue limita a una imagen por prompt con `--limit-mm-per-prompt '{"image":1}'`).

Los datos de entrenamiento incluyen renders sinteticos de documentos y paginas originales de libros de OpenStax (Rice University y coautores) bajo licencia CC BY 4.0, rasterizadas a 200 dpi. Los renders sinteticos usan pasajes re-tipografiados con tablas, layout y contenido circundante propios; las paginas originales se incluyen sin modificar salvo el rasterizado, con atribucion por fila. No se usaron fotografias ni figuras de terceros acreditadas. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Extraccion estructurada de documentos: una imagen de pagina entra y sale un objeto JSON con metadatos, resumen, fragmentos semanticos para RAG, y figuras y tablas con cajas delimitadoras y HTML.
- Modo texto: acepta HTML, Markdown o texto plano y devuelve el mismo esquema JSON.
- OCR y reconocimiento de layout: deteccion de texto, tablas (TEDS 78,36) y formulas (CDM 84,80) segun OmniDocBench.
- Deteccion de figuras y tablas con cajas delimitadoras (F1 de 0,742 en figuras y 0,819 en tablas).
- Generacion de chunks semanticos autocontenidos dimensionados para RAG.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Soporte multilingue limitado: ingles como idioma principal; chino simplificado evaluado con puntuacion inferior (90,45 frente a 94,63 en ingles).
- No se declara soporte de tool calling, function calling ni modo de razonamiento extendido (thinking).

## Casos de uso

- Pipelines de RAG documental: el modelo genera directamente fragmentos semanticos autocontenidos con titulos, resumen y palabras clave, eliminando la necesidad de un paso separado de chunking y enriqueciendo cada fragmento con metadatos utiles para la recuperacion.
- Digitalizacion de formularios y documentos administrativos: extrae texto, tablas y campos estructurados en JSON a partir de imagenes de pagina, con deteccion de tablas (F1 0,819) que permite reconstruir la estructura tabular en HTML.
- Procesamiento de articulos cientificos y libros tecnicos: reconoce formulas (CDM 84,80) y tablas, y las devuelve en HTML, lo que facilita la conversion de PDFs academicos a formatos consultables.
- Servidores de conversion de PDF a JSON: el proyecto shrew-server (version 0.6.0 o superior) usa el modelo servido en vLLM para exponer un endpoint `/v1/convert` que acepta un PDF y devuelve el JSON estructurado, ensamblando documentos multipagina aguas abajo.
- Extraccion de figuras para analisis posterior: las cajas delimitadoras generadas permiten recortar figuras y tablas; el autor recomienda expandir las cajas hacia fuera al recortar porque provienen de etiquetas generadas por el modelo.
- Indexacion de corpus heterogeneos: al aceptar tanto imagenes como HTML, Markdown o texto plano con el mismo esquema de salida, permite unificar la indexacion de documentos escaneados y nativos digitales en un unico pipeline.
- Automatizacion de ingestion en sistemas de gestion documental: la salida JSON con metadatos y resumen reduce el trabajo manual de catalogacion de documentos escaneados.

## Benchmarks y rendimiento

| Benchmark | v0.6 | v0.5 |
|---|---|---|
| OmniDocBench (1.651 paginas) global | 85,04 | 83,39 |
| OmniDocBench texto | 91,97 | 89,56 |
| OmniDocBench tabla (TEDS) | 78,36 | 76,50 |
| OmniDocBench formula (CDM) | 84,80 | 84,10 |
| Deteccion de figuras F1 (541 paginas) | 0,742 | 0,681 |
| Deteccion de tablas F1 (541 paginas) | 0,819 | 0,762 |

Condiciones de medida: pesos bf16, 4x AMD MI100, tensor parallel 4, vLLM 0.27.2 (build gfx908), shrew-server build de desarrollo ab857e2 con rotacion de pagina activada, temperatura 0,4, presence penalty 0,3, semilla fija y un reintento en paginas fallidas. El global es la media de 100 x (1 - distancia de edicion de texto), TEDS y CDM. La mejora en OmniDocBench de v0.6 sobre v0.5 es de +1,66 puntos (IC bootstrap pareado al 95 %: +0,14 a +3,10, 1.641 paginas puntuadas en ambas ejecuciones). En chino simplificado el texto puntua 90,45 frente a 94,63 en ingles (OmniDocBench, rotacion activada).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~4B parametros en bf16 los pesos ocupan aproximadamente 8 GB, mas la cache KV para un contexto de hasta 32.768 tokens.
- GPU recomendadas: el autor probo con 4x AMD MI100 en tensor parallel 4; no se publican pruebas en GPU NVIDIA.
- Cabe en GPU de consumo: no se confirma en la informacion disponible, aunque por tamano (~4B en bf16) seria viable en GPUs de consumo con VRAM suficiente; no hay datos de pruebas.
- Opciones de despliegue: vLLM 0.27.2 (build gfx908, imagen `btbtyler09/vllm-rocm-gfx908:v0.28.0rc10.dev-q38fn`), con `--served-model-name shrew-ocr-preview --max-model-len 32768 --limit-mm-per-prompt '{"image":1}' --no-enable-prefix-caching`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Parametros de generacion recomendados: temperatura 0,4 y presence_penalty 0,3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shrew-ocr-preview v0.6 | ~4B | 32.768 | OCR y extraccion estructurada a JSON para RAG | Apache-2.0 | Hugging Face (59 descargas) |
| ibm-granite/granite-vision-5.0-4b (modelo base) | ~4B | no disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| Otros modelos OCR/VLM de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Fallos en paginas densas: en v0.6 con rotacion activada fallaron 19 de 1.651 paginas de OmniDocBench tras reintento (17 por salida repetida o truncada, 2 por otros errores). Cada pagina fallida se marca en la salida. La mayoria de fallos corresponden a escaneos densos de periodico y formularios administrativos densos.
- Rendimiento inferior en chino simplificado: 90,45 frente a 94,63 en ingles.
- Rotacion de pagina: una pagina vertical con un bloque lateral grande (por ejemplo, un bloque de firma) puede girarse incorrectamente.
- Cirilico y arabe no evaluados: deben considerarse no soportados.
- Escritura manuscrita: sin puntuacion publicada.
- Cajas delimitadoras generadas por el modelo: deben expandirse hacia fuera al recortar figuras.
- Una pagina por peticion: los documentos multipagina deben ensamblarse aguas abajo (shrew-server lo hace).
- Riesgo de alucinacion en extraccion: no se publican tasas especificas; el autor documenta fallos de salida repetida o truncada en paginas complejas.
- Restricciones de licencia: Apache-2.0 permite uso comercial; la atribucion de los libros OpenStax (CC BY 4.0) debe respetarse en los datos derivados.
- Versionado: v0.6 usa un modelo base distinto de v0.5 y anteriores; para mantener v0.5 hay que fijar `--revision v0.5`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btbtyler09/shrew-ocr-preview
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Repositorio shrew-server: https://github.com/btbtyler09/shrew-server
- Licencia CC BY 4.0 (atribucion OpenStax): https://creativecommons.org/licenses/by/4.0/
- Libros OpenStax citados: https://openstax.org/details/books/algebra-and-trigonometry, https://openstax.org/details/books/american-government, https://openstax.org/details/books/anatomy-and-physiology, https://openstax.org/details/books/astronomy, https://openstax.org/details/books/biology, https://openstax.org/details/books/chemistry, https://openstax.org/details/books/college-algebra
