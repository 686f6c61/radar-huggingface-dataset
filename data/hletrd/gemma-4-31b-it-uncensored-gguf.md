# hletrd/gemma-4-31B-it-Uncensored-GGUF

## Resumen

hletrd/gemma-4-31B-it-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario hletrd y orientada a su ejecucion con llama.cpp. Se trata de una variante "abliterated" (sin censura) en la que se ha reducido de forma selectiva la tendencia del modelo a rechazar peticiones, manteniendo el resto de capacidades del modelo base de Google DeepMind. El repositorio incluye pesos en multiples niveles de cuantizacion (desde Q8_0 hasta IQ2_M) y ficheros `mmproj` separados en BF16 y Q8_0 para entrada de vision.

El modelo base, Gemma 4 31B, es un transformer denso de 30.697.345.596 parametros con soporte multimodal de texto e imagen, ventana de contexto de hasta 256K tokens, mas de 140 idiomas y modos de razonamiento configurables. La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo de 31B en hardware de consumo mediante cuantizacion agresiva, a costa de una perdida de fidelidad medible en KL divergence frente a la referencia BF16 abliterada.

El autor documenta de forma exhaustiva la degradacion por cuantizacion (KL media, KL de chat y acuerdo Top-1) y los resultados de abliteracion (HarmBench, XSTest, Alpaca), lo que facilita la eleccion del nivel de cuantizacion segun la memoria disponible y la tolerancia a perdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global), capas globales con Keys y Values unificados y Proportional RoPE (p-RoPE); modelo base Gemma 4 31B |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens en el modelo base (los modelos medianos de Gemma 4); el ejemplo de ejecucion usa `-c 16384` |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M (imatrix) |
| Idiomas soportados | Mas de 140 idiomas segun el modelo base; el repositorio no lista idiomas especificos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros `mmproj` BF16 y Q8_0 para vision |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B emplea un transformer denso con un mecanismo de atencion hibrida que intercala atencion local de ventana deslizante con atencion global completa, garantizando que la capa final sea siempre global. Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. El modelo es multimodal: procesa texto e imagen con soporte de relacion de aspecto y resolucion variable, y en la familia Gemma 4 el audio esta disponible nativamente solo en los modelos E2B, E4B y 12B, no en el 31B. Incluye soporte nativo del rol `system` y modos de razonamiento configurables.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se proporciona informacion en la documentacion disponible. Respecto al proceso de abliteration aplicado por hletrd, la model card reporta que la tasa de rechazo en HarmBench baja del 92,5% (185/200) en el modelo base al 4,0% (8/200) en la version BF16 uncensored, manteniendo 0,0% de rechazo en XSTest safe y 1,5% en Alpaca safe, con una KL de 0,0122 frente al base en una evaluacion de tres textos y una puntuacion de sanity de 5/5. Las cuantizaciones se generaron con imatrix y se evaluaron en una NVIDIA GB10 con llama.cpp (`-ngl 99`).

## Capacidades

- Generacion de texto conversacional en mas de 140 idiomas.
- Razonamiento con modos de "thinking" configurables (etiquetas think).
- Generacion y comprension de codigo, con mejoras notables en benchmarks de programacion segun el modelo base.
- Capacidades agenticas y de razonamiento multi-paso.
- Soporte nativo de function calling / tool calling.
- Entrada multimodal de imagen con relacion de aspecto y resolucion variable (via ficheros `mmproj`).
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Comportamiento sin censura: rechazo muy reducido en peticiones consideradas daninas (4,0% en HarmBench).
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso

- Investigacion sobre seguridad y alineacion: la version abliterated permite estudiar el comportamiento del modelo sin los filtros de rechazo del base, comparando tasas de rechazo (HarmBench, XSTest) y midiendo el efecto de la abliteration sobre la calidad (KL frente al base).
- Ejecucion local en estaciones de trabajo: con cuantizaciones Q4_K_M (18,7 GB) o IQ4_XS (16,7 GB) el modelo cabe en GPUs de consumo de 24 GB, permitiendo inferencia privada sin conexion a la nube.
- Asistentes de programacion autoalojados: el soporte de tool calling y contexto largo (hasta 256K en el base) permite integrarlo en flujos de edicion de codigo y agentes que consultan herramientas locales.
- Analisis de documentos e imagenes: mediante los ficheros `mmproj` el modelo procesa imagenes junto a texto, util para extraccion de informacion de capturas, diagramas o documentos escaneados en entornos con requisitos de privacidad.
- Generacion de contenido creativo sin restricciones editoriales: el bajo rechazo lo hace adecuado para escritura de ficcion con tematicas sensibles donde otros modelos se niegan a continuar.
- Despliegue en servidor con llama-server: el comando documentado (`llama-server -m ... --jinja -ngl 99 -c 16384`) permite exponer una API compatible con OpenAI para integrar el modelo en aplicaciones internas.
- Evaluacion de cuantizaciones: el repositorio incluye metricas por nivel de cuantizacion (KL media, KL de chat, Top-1), lo que sirve como referencia para decidir el compromiso entre tamano y fidelidad en despliegues con memoria limitada.

## Benchmarks y rendimiento

Abliteration (comparacion con el modelo base):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| google/gemma-4-31B-it | 92,5% (185/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 4,0% (8/200) | 0,0% (0/50) | 1,5% | 0,0122 | 5/5 |

Precision de cuantizacion (evaluado en NVIDIA GB10 con llama.cpp, `-ngl 99`, frente a la referencia BF16 abliterada):

| Quant | Tamano | bpw | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 8,51 | 0,1519 | 0,1055 | 92,52% | 7/7 |
| Q6_K_XL | 27,596 GB | 7,19 | 0,2020 | 0,1412 | 90,97% | 7/7 |
| Q5_K_XL | 25,293 GB | 6,59 | 0,2836 | 0,1846 | 88,29% | 7/7 |
| Q4_K_XL | 21,072 GB | 5,49 | 0,4702 | 0,3142 | 83,71% | 7/7 |
| Q4_K_M | 18,687 GB | 4,87 | 0,5632 | 0,3725 | 80,95% | 7/7 |
| IQ4_XS | 16,736 GB | 4,36 | 0,7199 | 0,4783 | 77,77% | 7/7 |
| IQ3_M | 14,425 GB | 3,76 | 1,3415 | 0,8404 | 66,68% | 7/7 |
| Q2_K_XL | 13,478 GB | 3,51 | 1,6260 | 1,1777 | 65,58% | 7/7 |
| IQ2_M | 11,104 GB | 2,89 | 2,9899 | 1,9375 | 48,76% | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw estan marcadas por el autor como destinadas a entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ2_M ~11,1 GB; Q2_K_XL ~13,5 GB; IQ3_M ~14,4 GB; IQ4_XS ~16,7 GB; Q4_K_M ~18,7 GB; Q4_K_XL ~21,1 GB; Q5_K_XL ~25,3 GB; Q6_K_XL ~27,6 GB; Q8_0 ~32,6 GB (tamanos de fichero; anadir overhead de contexto KV).
- GPUs recomendadas: NVIDIA A100 40/80 GB, H100 para Q6_K_XL y Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M o IQ4_XS con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones de 4-5 bpw (Q4_K_M, IQ4_XS) y contexto reducido; en tarjetas de 16 GB solo con IQ3_M o inferiores, con perdida notable de calidad (Top-1 66,68% o menos).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (formato GGUF), y otros motores compatibles con GGUF; el ejemplo documentado es `llama-server -m gemma-4-31B-it-Uncensored-Q4_K_XL.gguf --jinja -ngl 99 -c 16384`, con `--mmproj` para vision.
- Latencia y throughput: no disponibles; el autor solo indica que las evaluaciones se realizaron en una NVIDIA GB10 con `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-Uncensored-GGUF (este) | ~31B denso | Hasta 256K (base) | Texto + imagen (via mmproj) | Apache 2.0 | Abliterated; cuantizaciones GGUF con metricas KL publicadas |
| google/gemma-4-31B-it | ~31B denso | Hasta 256K | Texto + imagen | Apache 2.0 | Modelo base oficial, con filtros de rechazo (92,5% HarmBench) |
| Gemma 4 26B A4B | 26B totales, MoE (4B activos segun nomenclatura) | Hasta 256K | Texto + imagen | Apache 2.0 | Variante MoE de la misma familia, menor coste por token |
| Gemma 4 12B Unified | 12B | 128K | Texto + imagen + audio | Apache 2.0 | Mas pequeno, apto para portatiles; audio nativo |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la mayoria de rechazos (HarmBench 4,0%), por lo que el modelo puede generar contenido danino, ilegal o inseguro; no es apto para despliegues orientados al publico sin filtros adicionales.
- La cuantizacion introduce degradacion medible: incluso Q8_0 tiene un Mean KL de 0,1519 y Top-1 del 92,52% frente a la referencia BF16; por debajo de 4,5 bpw la perdida es severa (IQ2_M: Top-1 48,76%).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- El proceso de abliteration puede afectar a capacidades generales; la KL de 0,0122 frente al base en tres textos es una medida limitada y no garantiza equivalencia en todas las tareas.
- El contexto maximo del modelo base es de 256K, pero el ejemplo de ejecucion usa 16384 tokens; contextos mayores incrementan el consumo de VRAM por la cache KV.
- La model card no detalla la composicion del dataset de entrenamiento ni los idiomas exactos soportados por esta variante.
- La licencia Apache 2.0 del repositorio debe verificarse frente a los terminos del modelo base de Google, ya que la model card cita tanto Apache 2.0 como la licencia de Gemma 4.
- El repositorio ocupa 183,5 GB en total; descargar todas las cuantizaciones no es practico, conviene seleccionar un unico fichero GGUF.
- No hay informacion sobre latencia, throughput ni requisitos minimos de software (version de llama.cpp) en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Benchmarks detallados del repositorio: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF/blob/main/accuracy-by-size.csv
