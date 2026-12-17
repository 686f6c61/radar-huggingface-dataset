# multimodal-ai-engineering/cardinal-vlm

## Resumen

Cardinal v0.3.2 es un modelo de vision-lenguaje (VLM) de 461 millones de parametros desarrollado por multimodal-ai-engineering. Combina un codificador visual SigLIP 2 base patch16-512 con un modelo de lenguaje SmolLM2-360M mediante un conector MLP de dos capas, y esta disenado para leer documentos, graficos y fotos y responder preguntas sobre ellos en ingles. Su propuesta principal es la eficiencia: el autor indica que puede ejecutarse en un portatil, incluido un Apple M3 con 8 GB de memoria.

El modelo se distribuye bajo licencia Apache-2.0 y toda la cadena de entrenamiento (datasets, configuraciones, registros de ejecucion y costes) esta publicada en el repositorio de GitHub del proyecto, lo que permite reconstruirlo desde cero. El entrenamiento completo costo 68,85 dolares en horas de A100 (21,1 horas), lo que lo convierte en un caso de estudio de VLM de bajo presupuesto con trazabilidad total.

Es relevante ahora porque demuestra que un VLM util para lectura de documentos y graficos puede entrenarse por menos de 100 dolares y desplegarse en hardware de consumo, con un pipeline de datos auditado y sin depender de datos generados por modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: SigLIP 2 base patch16-512 (codificador visual) + conector MLP de 2 capas + SmolLM2-360M (LLM) |
| Parametros totales | 460.974.144 (461,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El pipeline visual divide la imagen en tiles de 512 px (hasta 9, en cualquier forma) mas una vista global. Cada vista produce 1.024 parches con SigLIP 2 base patch16-512, que se reducen a 64 tokens mediante pixel shuffle 4x4. Un conector MLP de dos capas, entrenado desde cero, proyecta esos tokens al espacio del LLM SmolLM2-360M, que esta fine-tuneado. El formato de prompt es `[image] Question: <question>\nAnswer:` y la respuesta termina en un salto de linea. El codificador visual se fine-tunea a 0,1x la tasa de aprendizaje del resto.

El entrenamiento se estructuro en cinco etapas: (1) solo conector con pares imagen-caption (1.730 pasos, 0,4 h de A100); (2) conector y LLM con captions, preguntas y conversaciones (7.576 pasos, 1,6 h); (3) documentos, tablas, graficos, opcion multiple y datos solo texto, con los 4 bloques superiores del codificador (10.204 pasos, 3,4 h); (3b) 180.000 paginas escaneadas sinteticas para lectura exacta, con los 12 bloques del codificador (18.667 pasos, 9,4 h); y (3c) texto en fotos a resolucion de tile, graficos sinteticos mas amplios y replay de 3b (12.468 pasos, 6,4 h). En total, 21,1 horas de A100 y 68,85 dolares.

Los datos de entrenamiento incluyen pares imagen-caption (COCO, Localized Narratives, TextCaps), VQA visual (TextVQA, CLEVR, PlotQA y otros conjuntos con licencias permisivas), documentos y layouts (DocLayNet, TAT-DQA), paginas escaneadas y graficos sinteticos generados por el propio repositorio, texto en fotos (TextVQA, TextOCR, TextCaps) y conversaciones solo texto escritas por humanos (Dolly, OpenAssistant, HelpSteer2). Se excluyeron deliberadamente conjuntos basados en COCO, DocVQA, datos con terminos no comerciales o poco claros y texto generado por modelos de IA propietarios. Las imagenes y preguntas de evaluacion se eliminaron del entrenamiento por sha256, hash perceptual y solapamiento de 13-gramas.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes en ingles.
- Comprension de documentos: lectura de facturas, informes y paginas escaneadas, con tiling automatico para documentos y graficos.
- Comprension de graficos y tablas: extraccion de valores y comparaciones en graficos sinteticos y conjuntos como PlotQA.
- Descripcion de imagenes (image captioning) con resultados de CIDEr competitivos.
- Razonamiento visual basico y preguntas de opcion multiple.
- Texto en fotos: lectura de texto presente en fotografias a resolucion de tile.
- Conversacion multi-turno en modo chat mediante la CLI `cardinal read report.pdf --chat`.
- Capacidad solo texto (evaluada en ARC con 53,1 de precision normalizada media).
- No dispone de tool calling, function calling ni modo de razonamiento extendido documentados.
- No soporta audio ni video.

## Casos de uso

- Extraccion de datos de facturas: el modelo lee facturas en PDF o imagen y responde preguntas como "What is the total due?"; el tiling de hasta 9 tiles de 512 px permite procesar documentos densos. Es adecuado por su entrenamiento especifico en paginas escaneadas sinteticas, aunque conviene verificar cadenas largas de digitos.
- Procesamiento de informes financieros o tecnicos: con `cardinal read report.pdf --chat` se pueden mantener conversaciones sobre un documento concreto; el modo chat y el contexto del LLM permiten preguntas sucesivas sobre el mismo informe.
- Analisis de graficos y tablas: el modelo obtiene 50,9 en su conjunto held-out de graficos y tablas (relajado), por delante de SmolVLM-256M (38,8) y SmolVLM-500M (43,5), lo que lo hace util para extraer tendencias y valores de graficos de barras o lineas.
- Clasificacion y respuesta a preguntas de opcion multiple sobre imagenes: su entrenamiento incluye preguntas de opcion multiple y MMBench (24,2 circular), util para tareas de seleccion entre alternativas en documentos.
- Descripcion automatica de imagenes en catalogos: con CIDEr de 81,0 en COCO captions, es adecuado para generar descripciones de productos o contenidos visuales en ingles.
- Despliegue en portatiles y entornos sin red: la CLI `cardinal` funciona sin acceso a red en tiempo de ejecucion y el modelo cabe en 8 GB de memoria (Apple M3), lo que permite procesar documentos localmente en entornos con requisitos de privacidad.
- Punto de partida para investigacion reproducible: al publicarse todos los datasets, configuraciones y costes, sirve como base para experimentos de VLM de bajo presupuesto o para fine-tuning sobre dominios propios.

## Benchmarks y rendimiento

| Eval | Cardinal v0.3.2 | SmolVLM-256M | SmolVLM-500M |
|---|---:|---:|---:|
| Paginas escaneadas, exact match (held out) | 61,3 | 69,0 | 78,7 |
| Paginas escaneadas 1536 px, exact match | 69,6 | 63,2 | 76,2 |
| Graficos y tablas, relajado (held out) | 50,9 | 38,8 | 43,5 |
| TextVQA | 35,0 | 39,7 | 45,3 |
| ChartQA, relajado | 27,7 | 22,5 | 60,2 |
| VQAv2 | 55,4 | 60,6 | 64,4 |
| COCO captions, CIDEr | 81,0 | 14,6 | 81,0 |
| MMBench, circular | 24,2 | 26,0 | 43,9 |
| CV-Bench | 47,1 | 43,0 | 47,2 |
| ARC, solo texto (acc_norm mean) | 53,1 | 42,5 | 47,1 |

Cardinal v0.3.2 supera a SmolVLM-256M en 6 de 10 evaluaciones. Los conjuntos de paginas escaneadas y graficos son propios y held-out del autor, por lo que pueden favorecer a Cardinal; ChartQA, TextVQA, VQAv2, MMBench y CV-Bench son benchmarks publicos. El bajo CIDEr de SmolVLM refleja su estilo de caption ("In this image we can see..."), no la calidad de la descripcion. Una semilla por modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB en bf16 para los pesos (tamano del repo: 0,9 GB), mas overhead de activaciones y KV cache; cabe holgadamente en 8 GB de memoria unificada.
- GPU recomendadas: cualquier GPU consumer con al menos 4-8 GB de VRAM (RTX 3060, RTX 4070, RTX 4090); en datacenter, A100 o H100 para entrenamiento o lotes grandes.
- Cabe en GPU consumer: si, incluido un Apple M3 con 8 GB de memoria segun el autor.
- Opciones de despliegue: libreria `transformers` con `trust_remote_code=True` (el codigo del modelo esta en el repo); CLI `cardinal` (paquete `cardinal-vlm`) con ejecucion sin red; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Cardinal v0.3.2 | 461,0 M | No disponible | Apache-2.0 | Graficos y tablas held-out 50,9; COCO CIDEr 81,0; CV-Bench 47,1 |
| SmolVLM-256M | ~256 M | No disponible | Apache-2.0 | Paginas escaneadas 69,0; VQAv2 60,6; supera a Cardinal en 4 de 10 evals |
| SmolVLM-500M | ~500 M | No disponible | Apache-2.0 | ChartQA 60,2; MMBench 43,9; VQAv2 64,4; mejor en benchmarks publicos generales |

Cardinal v0.3.2 se posiciona entre SmolVLM-256M y SmolVLM-500M en tamano, con ventajas en graficos/tablas propios, CV-Bench y ARC solo texto, pero por detras en VQAv2, MMBench, TextVQA y ChartQA. Frente a SmolVLM-500M pierde en la mayoria de benchmarks publicos, aunque con menos parametros y un coste de entrenamiento documentado de 68,85 dolares.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas.
- Misreading de cadenas largas de digitos: puede devolver un numero de factura con un digito anadido o cambiado; hay que verificar valores exactos.
- En preguntas generales sobre fotos (VQAv2, MMBench) queda por detras de SmolVLM-256M.
- No fue entrenado ni evaluado para uso critico de seguridad, documentos medicos o legales, ni escritura manuscrita.
- No debe usarse para identificar personas: no fue entrenado para reconocimiento facial y la aplicacion Cardinal no lo hace.
- Los conjuntos de evaluacion propios (paginas escaneadas y graficos) pueden favorecer al modelo; los resultados en benchmarks publicos son mas conservadores.
- Una sola semilla por modelo en las evaluaciones, sin intervalos de confianza.
- Requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo del repositorio; el autor recomienda leerlo antes.
- Algunos conjuntos de entrenamiento son CC BY 4.0 o CC BY-SA (MapQA, CLEVR-Math, Dolly), con atribuciones en LICENSES.md; los pesos son Apache-2.0.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia estandar (vLLM, llama.cpp, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/multimodal-ai-engineering/cardinal-vlm
- Repositorio GitHub: https://github.com/multimodal-ai-engineering/cardinal
- LICENSES.md: https://github.com/multimodal-ai-engineering/cardinal/blob/main/LICENSES.md
- Modelo base visual: https://huggingface.co/google/siglip2-base-patch16-512
- Modelo base de lenguaje: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
