# master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Omni-Agent-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion GGUF de un ajuste fino multimodal del modelo Qwen3.5-9B de Alibaba, publicada por el usuario master-is-six. El modelo base cuenta con 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y esta orientado a tareas de agente visual: uso de ordenador, automatizacion de interfaces graficas (GUI agents), desarrollo web y tool calling. La distribucion se ofrece en formato GGUF con cuantizaciones que caben en GPUs de consumo de 6 a 12 GB de VRAM, lo que la hace accesible para despliegue local.

El ajuste se presenta como "uncensored" y "abliterated", es decir, con las capas de rechazo atenuadas o eliminadas, de modo que el modelo responde a peticiones que el modelo original rechazaria. Mantiene la pipeline image-text-to-text (vision-lenguaje) e incluye el proyector multimodal mmproj en F16 para que las tareas de captura de pantalla funcionen correctamente. La model card reporta resultados completos sobre ScreenSpot-v2 (94,58 %) y ScreenSpot-Pro (53,07 %), asi como un conjunto de benchmarks de texto (IFEval, GSM8K, ARC-Challenge, HumanEval+) comparados con el Qwen3.5-9B original.

Es relevante ahora porque combina en un solo paquete de menos de 6 GB (cuantizacion DP-5GB) capacidades de vision, control de interfaz y function calling, algo que hasta hace poco requeria modelos mucho mayores o servicios en la nube. El autor advierte que esta version 9B esta archivada y recomienda sus lanzamientos posteriores (Jumping-Omni y Jumping-Coder-Agent) para nuevas descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; incluye proyector de vision mmproj |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server (`-c 32768`); no se documenta un maximo oficial distinto |
| Tipos de cuantizacion | GGUF: DP-5GB (4,95 GiB), Q4_K_M, Q8_0, imatrix (archivo auxiliar, no cargable como modelo) |
| Idiomas soportados | en, zh, ja (segun tags); la model card declara en y zh en el frontmatter |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16 de origen) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-9B, un transformer denso de aproximadamente 9,2 mil millones de parametros con capacidad multimodal (image-text-to-text). El paquete GGUF incluye un proyector de vision independiente en F16 (`mmproj-F16.gguf`) que debe cargarse junto al modelo para que las tareas de captura de pantalla y comprension de imagenes funcionen. El ajuste se orienta explicitamente a uso de ordenador, agentes GUI, desarrollo web y prompt engineering, y aplica una tecnica de "abliteration" para reducir los rechazos del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La model card detalla el entorno de evaluacion (vLLM 0.34.0 en BF16, lm-evaluation-harness 0.4.13, EvalPlus 0.3.1, torch 2.14.0, transformers 5.22.2) con plantilla de chat oficial y `enable_thinking=False`, pero no describe el proceso de entrenamiento. La innovacion tecnica destacable es la cuantizacion DP-5GB, que comprime el modelo a 4,95 GiB para caber en GPUs de 6-8 GB, junto con la inclusion del proyector de vision en el mismo repositorio.

## Capacidades

- Generacion de texto y razonamiento general, con soporte de modo thinking (desactivable mediante `enable_thinking`).
- Comprension de imagenes y capturas de pantalla (pipeline image-text-to-text) mediante el proyector mmproj.
- Agente de uso de ordenador (computer-use) y GUI agent: localizacion de elementos en pantalla con coordenadas bounding box (ScreenSpot-v2 y ScreenSpot-Pro).
- Tool calling y function calling, con salida JSON orientada a agentes (la model card reporta 100 % de exito en tool-call y 0/48 rechazos).
- Desarrollo web y prompt engineering como dominios de ajuste declarados.
- Capacidades multilingues en ingles, chino y japones (segun tags).
- Respuestas sin filtros de rechazo (variante uncensored/abliterated).

## Casos de uso

- Automatizacion de escritorio y RPA: el modelo puede interpretar capturas de pantalla y devolver coordenadas de elementos (formato xywh/xyxy) para que un script haga clic o escriba, gracias a su entrenamiento en ScreenSpot.
- Agente de navegacion web: con tool calling y vision, puede rellenar formularios, extraer datos de paginas renderizadas y encadenar pasos multi-turno dentro de una ventana de 32k tokens.
- Asistente de desarrollo web local: genera y revisa HTML, CSS y JavaScript, y puede integrarse en un editor via function calling para proponer cambios de codigo.
- Atencion al cliente con imagenes: al ser multimodal, puede recibir capturas de pantalla del usuario (errores, facturas, interfaces) y responder en ingles, chino o japones.
- Despliegue en portatiles y equipos de gama media: la cuantizacion DP-5GB (4,95 GiB) permite ejecutarlo en GPUs de 6-8 GB con Ollama o llama.cpp, util para prototipos sin conexion.
- Evaluacion de agentes GUI en investigacion: sirve como modelo local de referencia para comparar tasas de acierto en localizacion de elementos sin depender de APIs externas.
- Generacion de contenido sin restricciones de rechazo: para tareas creativas o de red teaming donde se necesita que el modelo no bloquee peticiones (con las advertencias legales correspondientes).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el 100 % del split oficial, comparados con el Qwen3.5-9B original en el mismo entorno:

| Benchmark | Qwen3.5-9B base | Este modelo | Delta |
|---|---|---|---|
| IFEval (N=541) | 84,47 % | 78,19 % | -6,28 pp |
| GSM8K (N=1.319) | 83,85 % | 88,32 % | +4,47 pp |
| ARC-Challenge (N=1.172) | 56,06 % | 63,91 % | +7,85 pp |
| EvalPlus HumanEval+ (N=164) | 79,88 % | 75,61 % | -4,27 pp |
| ScreenSpot-v2 (N=1.272) | 93,24 % | 94,58 % | +1,34 pp |
| ScreenSpot-Pro (N=1.581) | 52,88 % | 53,07 % | +0,19 pp |

El ajuste mejora en matematicas (GSM8K) y razonamiento cientifico (ARC), y en localizacion de elementos GUI, pero pierde en seguimiento de instrucciones (IFEval) y en codigo (HumanEval+). Los resultados corresponden a la version BF16 del ajuste, no a las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada: DP-5GB requiere unos 4,95 GiB (6-8 GB de GPU); Q4_K_M esta pensado para 8 GB; Q8_0 para 12 GB o mas.
- GPU recomendadas: RTX 3060/4060 (8 GB) para Q4_K_M, RTX 4070/4080 o superiores para Q8_0; A100/H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con DP-5GB o Q4_K_M, y en Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio; vLLM solo para el modelo BF16 original.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de la model card usa `-ngl 99 -c 32768 -fa on` (descarga completa en GPU y flash attention).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 | Licencia | Formato |
|---|---|---|---|---|---|
| Omni-Agent-Qwen3.5-9B-Uncensored | 9,2 B | 32k (ejemplo) | 94,58 % | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-9B (base) | 9,2 B | no disponible | 93,24 % | Apache 2.0 | safetensors |
| Jumping-Omni-Qwen3.5-9B-Uncensored | 9 B | no disponible | 94,42 % | Apache 2.0 | GGUF |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored | 9 B | no disponible | no disponible | Apache 2.0 | GGUF |

Las dos alternativas son del mismo autor y sustituyen a esta version archivada: Jumping-Omni prioriza el rendimiento multimodal global y Jumping-Coder-Agent el tool calling para entornos de codigo (Claude Code, Cline). No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Version archivada: el autor recomienda usar Jumping-Omni o Jumping-Coder-Agent para nuevas descargas.
- La variante uncensored/abliterated elimina filtros de rechazo, lo que puede producir contenido inapropiado, peligroso o ilegal; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion inherente a modelos de 9 B, especialmente en tareas de vision con capturas de baja resolucion o interfaces poco comunes.
- Perdida de rendimiento en IFEval (-6,28 pp) y HumanEval+ (-4,27 pp) respecto al base: no es la mejor opcion para seguimiento estricto de instrucciones ni para generacion de codigo de alta precision.
- Idiomas limitados a en, zh y ja; el rendimiento en castellano no esta documentado.
- Las cuantizaciones GGUF pueden degradar ligeramente las capacidades de vision y tool calling frente al BF16 evaluado.
- El archivo `.imatrix.gguf` no debe cargarse como modelo; solo el `.gguf` principal junto con `mmproj-F16.gguf`.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de rechazo exige revision legal y de cumplimiento propia.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo BF16 de origen: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Alternativa Jumping-Omni: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Alternativa Jumping-Coder-Agent: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Trazas de evaluacion: https://huggingface.co/master-is-six/Omni-Agent-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts/full_benchmarks
