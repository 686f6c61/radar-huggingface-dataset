# AMAImediacom/Hy-MT3-7B-FP16-MLX-4bit

## Resumen

Hy-MT3-7B-FP16-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo de traduccion Hy-MT3-7B, originalmente publicado por Tencent. La conversion la firma AMAImediacom (Ilia Bolotnikov) como parte de su plataforma NOESIS de doblaje multilingue automatizado, y esta pensada para ejecucion local en macOS sobre Apple Silicon mediante MLX y Metal.

El paquete ocupa 3,9 GB en disco y contiene un unico shard `model.safetensors` con pesos cuantizados en grupos afines de 64 elementos a 4 bits, mientras que las escalas, sesgos y pesos no cuantizados se conservan en FP16. La arquitectura declarada es `HunYuanDenseV1ForCausalLM`, un transformer denso de la familia HunYuan, orientado a traduccion automatica.

Su relevancia es acotada: no es un lanzamiento oficial de Tencent, sino una conversion independiente de terceros con cero descargas y cero likes en el momento de redactar esta ficha. Resulta util unicamente para quien necesite ejecutar Hy-MT3-7B en un Mac con chip M-series sin depender de CUDA, pero la falta de documentacion sobre licencia, idiomas y benchmarks limita seriamente su evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1ForCausalLM (transformer denso) |
| Parametros totales | 7B segun el nombre del modelo; recuento no verificado |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group_size=64 (MLX); escalas y sesgos en FP16 |
| Idiomas soportados | no disponibles (el modelo upstream se presenta como traduccion multilingue, sin lista concreta) |
| Licencia | no disponible; la model card remite al fichero LICENSE y a la model card upstream, sin especificar |
| Formato de pesos | safetensors (MLX), un unico shard `model.safetensors` |
| Tamano del repositorio | 4,2 GB (3,9 GB en la carpeta local del autor) |
| Precision declarada en config.json | bfloat16 (metadatos upstream); almacenamiento real F16 y U32 |
| Runtime objetivo | MLX / Metal en macOS Apple Silicon (`mlx_lm`, `mlx_audio`) |
| Fecha de publicacion | 2026-11-21 (release); creado en HF el 2026-12-22 |

## Arquitectura y entrenamiento

La arquitectura es `HunYuanDenseV1ForCausalLM`, un transformer denso de la familia HunYuan de Tencent. La model card no aporta detalles sobre numero de capas, dimensiones de atencion, mecanismo de atencion ni funcion de activacion. Tampoco se documenta el proceso de entrenamiento del modelo original: no hay informacion sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni datos de traduccion paralela utilizados.

La innovacion tecnica de este repositorio concreto es la conversion a MLX. Segun el autor, no se trata de una conversion generica de BF16 a 4 bits: los pesos no cuantizados, las escalas y los sesgos se mantienen en FP16 alli donde la conversion upstream produjo FP16, y los tensores cuantizados se empaquetan en enteros sin signo de 32 bits (`U32`) con desquantizacion en tiempo de ejecucion en MLX. La verificacion de precision se hizo leyendo las cabeceras de safetensors: 579 tensores `F16` y 225 tensores `U32`. El `config.json` declara `torch_dtype: bfloat16`, lo cual es metadato heredado del modelo original y no refleja el almacenamiento real.

## Capacidades

- Traduccion automatica: el modelo upstream se presenta como modelo de traduccion (Hy-MT3), por lo que su tarea principal es la traduccion entre idiomas.
- Generacion de texto autoregresiva: al ser un `ForCausalLM`, puede generar texto libre, aunque no hay documentacion de capacidades generales.
- Ejecucion local en Apple Silicon: soporte nativo de MLX y Metal, con carga directa del directorio sin necesidad de GGUF ni de una segunda copia del modelo.
- Compatibilidad con `mlx_lm` y `mlx_audio`: el autor menciona ambos runtimes, lo que sugiere integracion en pipelines de audio y doblaje.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el autor describe el proyecto como plataforma de doblaje multilingue, pero no se enumeran los idiomas soportados por el modelo.
- Modo de razonamiento o vision: no disponible.

## Casos de uso

- Doblaje automatizado de video: el modelo forma parte de la plataforma NOESIS de doblaje multilingue, donde se usaria como motor de traduccion de guiones y subtitulos antes de la sintesis de voz. Su empaquetado en 4 bits permite ejecutarlo en un Mac sin GPU dedicada.
- Traduccion de subtitulos en local: para estudios pequenos o creadores de contenido que trabajan en macOS, la conversion MLX evita depender de servicios en la nube y mantiene los datos en la maquina.
- Prototipado de pipelines de traduccion en Apple Silicon: desarrolladores que quieran evaluar Hy-MT3-7B en un M1 Max o similar pueden cargar este directorio directamente con `mlx_lm` sin convertir pesos ellos mismos.
- Investigacion sobre cuantizacion en MLX: el repositorio documenta la verificacion de precision por cabeceras de safetensors y la estrategia de mantener escalas en FP16, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion 4-bit en modelos de traduccion.
- Integracion en flujos de postproduccion: al ser un unico shard de 3,9 GB, se puede versionar y distribuir con facilidad dentro de un equipo que ya use MLX.
- Evaluacion comparativa de traduccion local: util para comparar la calidad de Hy-MT3-7B cuantizado frente a modelos de traduccion mas pequenos en el mismo hardware, siempre que se asuma la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de BLEU, COMET, MMLU, HumanEval ni de ningun otro conjunto de evaluacion, ni para el modelo original ni para esta conversion cuantizada. Tampoco se documentan latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El paquete pesa 3,9 GB en disco (4,2 GB de repositorio), por lo que el pico de memoria en inferencia sera del orden de ese tamano mas la cache KV, cuyo valor no se puede calcular sin conocer la longitud de contexto.
- GPU recomendadas: el autor indica que la conversion esta pensada para Apple Silicon (menciona explicitamente M1 Max y otros chips M-series) mediante MLX y Metal. No se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: si, en el sentido de que cabe en la memoria unificada de cualquier Mac con chip M-series de gama media o alta; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx_lm` y `mlx_audio` sobre macOS con Apple Silicon. No se proporciona soporte GGUF ni instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-7B-FP16-MLX-4bit (este) | 7B (no verificado) | no disponible | MLX safetensors 4-bit | no disponible | HF, 0 descargas |
| tencent/Hy-MT3-7B (upstream) | 7B | no disponible | safetensors BF16 | no disponible en la informacion | HF, repositorio oficial |
| Otros modelos de traduccion de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa solida que permite la informacion disponible es frente al modelo upstream `tencent/Hy-MT3-7B`: misma arquitectura y mismo origen de pesos, pero este repositorio aplica cuantizacion 4-bit affine con group_size=64 y almacenamiento FP16 para escalas y sesgos, lo que reduce el tamano a 3,9 GB a costa de una perdida de precision no cuantificada. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: la model card remite al fichero `LICENSE` y a la model card upstream sin indicar el tipo de licencia. Antes de cualquier uso comercial hay que verificar la licencia del modelo original de Tencent, ya que los autores upstream retienen todos los derechos sobre los pesos y la arquitectura.
- Conversion no oficial: es una conversion independiente de AMAImediacom, no un lanzamiento de Tencent. No hay garantia de que el proceso de cuantizacion haya sido validado por los autores originales.
- Sin benchmarks: no hay ninguna metrica publicada de calidad de traduccion ni de degradacion por cuantizacion 4-bit. El autor afirma que se preserva "casi la calidad original", pero no aporta evidencia numerica.
- Sin documentacion de idiomas: no se enumeran los idiomas soportados, lo que impide saber si cubre los pares que necesita un caso de uso concreto.
- Sin documentacion de contexto: se desconoce la longitud maxima de secuencia, dato critico para traducir documentos largos o subtitulos de peliculas.
- Riesgo de alucinacion: no evaluado. En modelos de traduccion cuantizados a 4 bits es habitual observar omisiones y deriva en frases largas, pero no hay datos especificos para este modelo.
- Metadatos inconsistentes: `config.json` declara `torch_dtype: bfloat16` mientras que el almacenamiento real es F16/U32, lo que puede confundir a herramientas de carga que lean ese campo.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de mantenimiento ni de comunidad.
- Plataforma restringida: solo funciona en macOS con Apple Silicon via MLX; no hay conversion GGUF ni soporte CUDA en este repositorio.
- Contenido promocional en la model card: buena parte del README es un banner de donaciones y enlaces a redes sociales del autor, no documentacion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImediacom/Hy-MT3-7B-FP16-MLX-4bit
- Modelo original upstream: https://huggingface.co/tencent/Hy-MT3-7B
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Boosty (donaciones): https://boosty.to/amaimediacom
- DonateX: https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- DonationAlerts: https://www.donationalerts.com/r/djbionicl
