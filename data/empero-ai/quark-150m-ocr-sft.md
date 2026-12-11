# empero-ai/Quark-150M-OCR-SFT

## Resumen

Quark-150M-OCR-SFT es un checkpoint de ajuste fino supervisado (SFT) orientado a OCR y extraccion de documentos, perteneciente a la familia multimodal Quark-150M del autor empero-ai. Parte de empero-ai/Quark-150M-VL-Base y combina un backbone de lenguaje Quark de 165,3M de parametros con un codificador visual SigLIP2-base-patch16-384 de 93,2M y un proyector de 2,95M, sumando 261,4M de parametros totales. Su rasgo diferencial es la entrada visual AnyRes adaptativa: una miniatura global mas cuatro teselas de 384 px con solapamiento 2x2, lo que produce 720 tokens visuales para paginas densas y 144 tokens para recortes pequenos.

El modelo resuelve la conversion de imagenes de documentos en texto estructurado (JSON de recibos, tablas Markdown, codigo Python, formulas LaTeX) con un coste computacional muy bajo, lo que lo hace atractivo para pipelines de extraccion masiva donde un VLM grande resulta economicamente inviable. Es un artefacto de investigacion experimental, no evaluado para produccion ni para seguridad, y esta publicado bajo licencia Apache 2.0.

Su relevancia actual radica en demostrar que un modelo de 261M de parametros puede alcanzar coincidencia exacta del 100% en tareas estructuradas de 5 teselas (recibos JSON, tablas Markdown) y una puntuacion de 147/1000 en el benchmark oficial OCRBench, muy por encima de su checkpoint base (~110/1000). El contexto de imagenes multiples y la ventana de 128 a 256 imagenes del modelo base lo situan en el terreno de la extraccion documental por lotes con recursos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model hibrido: LLM Quark (165,3M) + ViT SigLIP2-base-patch16-384 (93,2M) + proyector (2,95M); vision AnyRes adaptativa |
| Parametros totales | 261.384.320 (261,4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, dtype bfloat16 en el ejemplo de uso) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code, trust_remote_code requerido) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador visual SigLIP2-base-patch16-384 con un LLM Quark de 165,3M de parametros, unidos por un proyector de 2,95M. La innovacion principal es el esquema Adaptive AnyRes implementado en tiling.py: si la dimension maxima de la imagen es inferior a 640 px se usa una sola tesela (144 tokens visuales); en caso contrario se emplea una miniatura global mas cuatro teselas de 384 px con solapamiento 2x2, totalizando 5 teselas y 720 tokens visuales. Este diseno permite cubrir documentos densos sin disparar el coste de atencion.

El entrenamiento parte de empero-ai/Quark-150M-VL-Base, que a su vez deriva de Quark-150M-VL-Raw (SFT de VLM de imagen unica) y del checkpoint de RL empero-ai/Quark-150M-1M-RL. Sobre esa base se aplica un ajuste fino supervisado especifico de OCR y extraccion documental. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO en esta etapa; la model card solo indica que la variante OCR-RL aplica RL sobre este mismo checkpoint.

## Capacidades

- Reconocimiento de texto regular, artistico, irregular y manuscrito en imagenes.
- Extraccion de recibos itemizados a JSON con estructura exacta.
- Conversion de tablas a Markdown preservando la estructura.
- Transcripcion de capturas de codigo Python.
- Conversion de formulas renderizadas a LaTeX.
- Extraccion de campos clave en formularios de factura (key-value QA).
- Lectura de memos A4 densos de multiples lineas.
- Manejo de texto de escena rotado o con ruido.
- Procesamiento de multiples imagenes y contexto largo de 128 a 256 imagenes (heredado del modelo base).
- Generacion de texto conversacional a partir de imagen y texto (pipeline image-text-to-text).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de recibos: el modelo convierte tickets itemizados en JSON con coincidencia exacta del 100% en la prueba de 5 teselas, lo que permite alimentar sistemas contables sin postprocesado manual.
- Extraccion de tablas de informes financieros: la conversion a Markdown con format score 1.00 facilita el volcado estructurado a bases de datos o a hojas de calculo.
- Procesamiento de facturas en back office: la tarea kv_form alcanza 95,7% de NED y 73,3% de coincidencia exacta en QA de campos, adecuada para validacion asistida con revision humana en los casos fallidos.
- Transcripcion de fragmentos de codigo desde capturas de pantalla: util en documentacion tecnica, tutoriales o incidencias donde el codigo solo existe como imagen.
- Conversion de formulas cientificas a LaTeX: permite reutilizar ecuaciones de papers escaneados en editores LaTeX o sistemas de publicacion.
- Lectura de memos y actas densas en A4: con 97,9% de NED en parrafos densos de 5 teselas, sirve para indexar o resumir documentos escaneados.
- Preprocesado en pipelines de RAG documental: al ser un modelo de 261M, puede ejecutarse en GPU de consumo para OCR previo a la indexacion vectorial.
- Prototipado de investigacion en vision-lenguaje de bajo coste: su licencia Apache 2.0 y su tamano permiten experimentar con arquitecturas AnyRes sin grandes presupuestos de computo.

## Benchmarks y rendimiento

Resultados del benchmark oficial OCRBench (echo840/OCRBench, 1.000 items, tile_mode=auto):

| Categoria | Items | VL-Base | Quark-150M-OCR-SFT | Quark-150M-OCR-RL |
|---|---|---|---|---|
| Regular Text Recognition | 50 | — | 44,0% (22/50) | 44,0% (22/50) |
| Artistic Text Recognition | 50 | — | 44,0% (22/50) | 44,0% (22/50) |
| Irregular Text Recognition | 50 | — | 36,0% (18/50) | 42,0% (21/50) |
| Handwriting Recognition | 50 | — | 22,0% (11/50) | 18,0% (9/50) |
| Non-Semantic Text Recognition | 50 | — | 12,0% (6/50) | 6,0% (3/50) |
| Scene Text-centric VQA | 200 | — | 25,5% (51/200) | 26,0% (52/200) |
| Doc-oriented VQA | 200 | — | 4,5% (9/200) | 3,5% (7/200) |
| Key Information Extraction | 200 | — | 4,0% (8/200) | 3,0% (6/200) |
| Digit String / HME100K | 150 | — | 0,0% | 0,0% |
| Total OCRBench Score | 1.000 | ~110/1000 | 147/1000 | 142/1000 |

Resultados en benchmarks estructurados de 5 teselas (held-out, 15 ejemplos por tarea):

| Tarea | Teselas | NED (1 - CER) | Exact Match | Format Score |
|---|---|---|---|---|
| receipt_json (recibo itemizado a JSON) | 5 (720 toks) | 100,0% | 100,0% | 1,00 |
| markdown_table (tabla a Markdown) | 5 (720 toks) | 100,0% | 100,0% | 1,00 |
| code (captura de Python) | 1 (144 toks) | 100,0% | 100,0% | — |
| math_latex (formula a LaTeX) | 1 (144 toks) | 100,0% | 100,0% | — |
| paragraph (memo A4 denso) | 5 (720 toks) | 97,9% | 20,0% | — |
| kv_form (QA de campos de factura) | 5 (720 toks) | 95,7% | 73,3% | — |
| line (texto de escena rotado o ruidoso) | 1 (144 toks) | 92,4% | 40,0% | — |

## Requisitos de hardware

- VRAM estimada para inferencia: con 261,4M de parametros en bfloat16, los pesos ocupan aproximadamente 0,52 GB; sumando activaciones y cache de atencion para 720 tokens visuales, la inferencia cabe holgadamente en menos de 4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4-6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. El modelo esta disenado para entornos de bajo coste.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 6 GB o mas, e incluso en iGPU con memoria compartida para lotes pequenos.
- Opciones de despliegue: transformers con trust_remote_code=True (unico camino documentado en la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OCRBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quark-150M-OCR-SFT | 261,4M | no disponible | 147/1000 | Apache 2.0 | Hugging Face |
| Quark-150M-OCR-RL | 261,4M | no disponible | 142/1000 | Apache 2.0 | Hugging Face |
| Quark-150M-VL-Base | 261,4M | 128-256 imagenes | ~110/1000 | Apache 2.0 | Hugging Face |
| Alternativas de OCR de gran escala (p. ej. Qwen2-VL, InternVL) | miles de millones | decenas de miles de tokens | no disponible en esta ficha | varian | Hugging Face |

No se dispone de resultados de benchmarks de modelos comparables de terceros en la informacion proporcionada; la comparativa se limita a la propia familia Quark-150M.

## Limitaciones y advertencias

- Artefacto de investigacion experimental: el autor indica explicitamente que no ha sido evaluado para produccion ni para seguridad.
- Puntuacion global baja en OCRBench (147/1000): categorias como Digit String/HME100K (0,0%), Doc-oriented VQA (4,5%) y Key Information Extraction (4,0%) muestran un rendimiento muy limitado fuera de tareas estructuradas de 5 teselas.
- Riesgo de alucinacion en documentos densos: aunque la NED en parrafos es del 97,9%, la coincidencia exacta cae al 20%, lo que implica errores de caracteres frecuentes.
- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta documentado.
- Rendimiento pobre en texto manuscrito (22,0%) y en texto no semantico (12,0%).
- La entrada AnyRes requiere construir manualmente las teselas (tiling.py) y elegir entre 1 y 5 segun el tamano de la imagen; un uso incorrecto degrada la calidad.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del modelo desaconseja su uso en produccion sin validacion propia.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documentan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empero-ai/Quark-150M-OCR-SFT
- Modelo base VL-Base: https://huggingface.co/empero-ai/Quark-150M-VL-Base
- Modelo VL-Raw: https://huggingface.co/empero-ai/Quark-150M-VL-Raw
- Modelo OCR-RL: https://huggingface.co/empero-ai/Quark-150M-OCR-RL
- Checkpoint de RL previo: https://huggingface.co/empero-ai/Quark-150M-1M-RL
- Codificador visual SigLIP2: https://huggingface.co/google/siglip2-base-patch16-384
- Benchmark OCRBench: https://huggingface.co/echo840/OCRBench
