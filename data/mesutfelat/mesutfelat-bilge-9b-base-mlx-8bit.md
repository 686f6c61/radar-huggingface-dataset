# mesutfelat/mesutfelat-Bilge-9B-base-MLX-8bit

## Resumen

mesutfelat-Bilge-9B-base-MLX-8bit es una conversión comunitaria del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, a formato MLX con cuantización de 8 bits para su ejecución en Apple Silicon. El modelo original es un transformer de 9.031.693.312 parámetros entrenado como modelo de completado de texto (base, sin plantilla de chat), orientado principalmente al turco y con soporte secundario de inglés. Esta conversión la firma mesutfelat, que declara trabajar como Lead AI Architect en Nokia y haberla realizado a título personal, sin vinculación oficial con TÜBİTAK.

La relevancia de esta ficha reside en que permite ejecutar un modelo de casi 9B parámetros en un Mac con memoria unificada razonable (unos 10 GB de asignación pico en MLX), algo que con pesos bf16 requeriría el doble de memoria. El autor documenta una evaluación de degradación por cuantización sobre tareas turcas (perplejidad, QA extractiva y clasificación de noticias), con intervalos de confianza bootstrap, lo que la convierte en una conversión poco habitual por el nivel de trazabilidad del proceso.

No es un modelo de chat: no incluye plantilla de conversación y está pensado para completado de texto y fine-tuning posterior. La licencia bilge-community-1.0 impone condiciones específicas que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tag `qwen3`), modelo base de completado de texto |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor evalua con entradas truncadas a 512 tokens; `rope_theta` = 1.000.000) |
| Tipos de cuantizacion | 8 bits afín con grupos de 64 pesos, escala y sesgo en bfloat16; embeddings y cabeza de salida tambien a 8 bits; pesos de normalizacion en bfloat16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other", con enlace a LICENSE) |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-lm 0.31.1) |
| Tamano del repo | 9.6 GB (9.60 GB decimales de pesos, 8.50 bits por parametro original incluyendo cabeceras) |
| Modelo base | BILGEM-AI/Bilge-9B-base (revision `80a1afcddd45b33cebad7924d3233316d33dde88`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 9B parámetros con tag `qwen3`, lo que sugiere una arquitectura derivada de la familia Qwen3, aunque la model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Al tratarse de un modelo base (pretrained), no incorpora plantilla de chat ni ajuste por instrucciones; su uso previsto es el completado de texto y el fine-tuning.

La aportacion tecnica de esta ficha concreta es la conversion a MLX: las proyecciones del transformer se cuantizan a 8 bits con grupos afines de 64 pesos (escala y sesgo en bfloat16), y tambien se cuantizan el embedding de tokens y la cabeza de salida, mientras que los pesos de normalizacion permanecen en bfloat16. El autor copio `rope_theta` (1.000.000) desde `rope_parameters` al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1, normalizo `eos_token_id` a lista `[1]` y anadio las entradas `quantization` y `quantization_config`. Los ficheros de tokenizer y de licencia se mantuvieron sin cambios byte a byte. La configuracion de generacion del modelo original sugiere temperatura 0.6, top-p 0.9 y penalizacion de repeticion 1.1.

## Capacidades

- Generacion y completado de texto en turco e ingles como modelo base.
- Razonamiento y conocimiento general heredados del modelo Bilge-9B-base (sin datos de benchmarks publicados en la informacion disponible).
- No dispone de plantilla de chat: no esta ajustado para seguir instrucciones ni para dialogos multi-turno sin fine-tuning adicional.
- Soporte de tool calling / function calling: no disponible de forma nativa en un modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible sin ajuste posterior.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.
- Inferencia en Apple Silicon mediante MLX (mlx-lm), con decodificacion greedy o muestreo configurable.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Fine-tuning para tareas en turco: al ser un modelo base de 9B, sirve como punto de partida para ajuste supervisado en clasificacion, extraccion o generacion de texto turco, con la ventaja de que la version MLX 8-bit permite iterar en un Mac sin GPU dedicada.
- Completado de texto asistido en herramientas de escritorio para macOS: integrable en editores o utilidades locales que necesiten autocompletado en turco, ejecutandose sobre memoria unificada con unos 10 GB de asignacion pico.
- Prototipado rapido en Apple Silicon: permite validar prompts, plantillas y estrategias de decodificacion en local antes de desplegar el modelo bf16 en infraestructura con GPU, gracias a la cercania de metricas respecto a bf16 (perplejidad 20.80 frente a 20.79).
- Evaluacion de degradacion por cuantizacion: util como referencia para estudiar el impacto de la cuantizacion 8-bit en modelos turcos, con datos publicados de KL y acuerdo de token mas probable (92,47% frente a bf16).
- Investigacion academica en PLN turca: el modelo y sus metricas de evaluacion (perplejidad sobre trmteb, QA extractiva sobre TurHistQuadRetrieval, clasificacion sobre news-cat) permiten reproducir experimentos de cuantizacion en un entorno controlado.
- Generacion de texto offline en entornos con restricciones de conectividad: al ejecutarse localmente con MLX, el modelo no requiere envio de datos a servicios externos, lo que resulta adecuado para prototipos con requisitos de privacidad.
- Educacion y experimentacion: sirve para demostrar el flujo completo de conversion de un modelo PyTorch a MLX con cuantizacion, incluyendo verificacion de tokenizer y comparacion de logits entre frameworks.

## Benchmarks y rendimiento

Evaluacion turca del autor sobre Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, comparando esta conversion 8-bit con el mismo modelo en bf16:

| Metrica | Este modelo | bf16 | Cambio [IC 95%] |
|:---|---:|---:|---:|
| Perplejidad (menor es mejor) | 20.80 | 20.79 | +0.07% [-0.13, 0.26] |
| QA exact match | 53.12 | 53.24 | -0.12 [-1.32, 1.07] |
| QA word F1 | 75.00 | 75.36 | -0.36 [-1.17, 0.49] |
| Precision en noticias | 90.00 | 89.00 | +1.00 [0.25, 2.00] |

Datos adicionales de la evaluacion:

| Metrica | Valor |
|---|---|
| KL medio (bf16 frente a este modelo) | 0.03917 nats por posicion |
| Coincidencia del token mas probable (frente a bf16) | 92,47% de posiciones |
| Coincidencia de ID de token (frente a fp32) | 81,93% de posiciones |
| Empates en primera posicion (frente a fp32) | 29,76% de posiciones |
| KL medio (fp32 frente a este modelo) | 0.03316 nats por posicion |

La evaluacion de perplejidad cubre 88.150 posiciones de 350 entradas turcas (347 entradas truncadas distintas) de trmteb/news-cat, trmteb/75haber, trmteb/scifact-tr y trmteb/tquad, con entradas limitadas a 512 tokens. La QA extractiva usa 3 demostraciones y 802 preguntas sobre 254 pasajes de mteb/TurHistQuadRetrieval. La clasificacion de noticias usa 5 demostraciones y 400 items de trmteb/news-cat. El autor advierte que los prompts y muestras difieren de la evaluacion del publicador y que el solapamiento con el entrenamiento es desconocido.

## Requisitos de hardware

- VRAM/memoria: asignacion pico de MLX de 10,04 GB con el modelo cargado; los ficheros de pesos suman 9,60 GB decimales.
- Memoria unificada recomendada: 16 GB o mas en Apple Silicon para dejar margen al sistema; el autor lo probo en un M3 Max con 128 GB.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Para GPU NVIDIA seria necesario usar la version PyTorch original del modelo base.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada suficiente (16 GB o mas recomendable). No es ejecutable directamente en GPUs consumer NVIDIA en formato MLX.
- Opciones de despliegue: mlx-lm 0.31.1 (probado), con `mlx_lm.load` y `mlx_lm.generate`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: con prompt de 402 tokens y 256 tokens greedy, mediana de 32,0 tokens/s (rango 5,3-32,0) y procesamiento de prompt de 529,9 tokens/s. En una segunda pasada en orden inverso la mediana cayo a 8,7 tokens/s (rango 7,3-27,9). El Mac estaba compartido con otras cargas, por lo que el autor advierte que las cifras pueden variar sustancialmente en un equipo inactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-8bit | 9,03B | No disponible | MLX safetensors 8-bit | bilge-community-1.0 | Conversion comunitaria para Apple Silicon |
| BILGEM-AI/Bilge-9B-base | 9,03B | No disponible | PyTorch bf16 | bilge-community-1.0 | Modelo original de TÜBİTAK BİLGEM; referencia bf16 de la evaluacion |
| Qwen3-8B (familia referenciada por el tag) | ~8B | No disponible en la informacion proporcionada | safetensors, GGUF | Apache 2.0 (segun familia Qwen3) | Alternativa multilingue mas amplia; no evaluada en este contexto |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la unica comparacion cuantitativa publicada es la del propio autor frente a la version bf16 del mismo modelo.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no sigue instrucciones ni mantiene dialogos sin fine-tuning previo.
- La conversion es no oficial: el autor declara explicitamente que no ha sido aprobada, probada, certificada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Licencia bilge-community-1.0: es una licencia "other" con condiciones especificas; debe revisarse el fichero LICENSE antes de cualquier uso comercial o redistribucion.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 9B sin ajuste por instrucciones; no se documentan mitigaciones.
- Idiomas limitados a turco e ingles; el rendimiento en castellano no esta evaluado.
- La evaluacion del autor usa prompts y muestras distintos de los del publicador, y el solapamiento con el entrenamiento es desconocido, por lo que las metricas no son directamente comparables con las oficiales.
- La cuantizacion 8-bit introduce diferencias medibles: 81,93% de coincidencia de token frente a fp32 y 29,76% de empates en primera posicion; el autor senala que la coincidencia mide el efecto de la precision y no establece correccion.
- Las cifras de velocidad se tomaron en un Mac compartido con otras cargas; el propio autor advierte que pueden cambiar sustancialmente en un equipo inactivo.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA sin reconvertir desde el modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Dataset trmteb/news-cat: https://huggingface.co/datasets/trmteb/news-cat
- Dataset trmteb/75haber: https://huggingface.co/datasets/trmteb/75haber
- Dataset trmteb/scifact-tr: https://huggingface.co/datasets/trmteb/scifact-tr
- Dataset trmteb/tquad: https://huggingface.co/datasets/trmteb/tquad
- Dataset mteb/TurHistQuadRetrieval: https://huggingface.co/datasets/mteb/TurHistQuadRetrieval
