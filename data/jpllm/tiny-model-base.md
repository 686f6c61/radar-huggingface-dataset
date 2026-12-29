# jpllm/tiny-model-base

## Resumen

tiny-model-base es un modelo de lenguaje causal decoder-only de 2,75 millones de parametros desarrollado por el usuario jpllm y publicado en Hugging Face. Se trata de un modelo de escala reducida (SLM, small language model) de dos capas orientado a experimentacion en arquitectura y recetas de entrenamiento, no a uso en produccion. Su relevancia radica en el uso combinado de Muon para matrices 2D internas y AdamW para embeddings y normalizaciones, junto con una FFN de ReLU al cuadrado (relu²) con expansion 5x, una combinacion poco habitual que el autor emplea para validar recetas de entrenamiento sobre TPU.

El modelo ha sido entrenado en una TPU v5e-1 con unos 400 millones de tokens repartidos en tres fases, e incorpora atencion GQA (8 cabezas de consulta, 4 de clave-valor) con RoPE y embeddings atados con un vocabulario de 4096 tokens. Los resultados zero-shot reportados son propios de un modelo muy pequeno: por debajo del 32% en ARC-Easy y en torno al 21% en ARC-Challenge, lo que lo situa como pieza de investigacion y no como alternativa a modelos de chat.

El contexto maximo de entrenamiento es de 256 tokens, lo que limita drasticamente cualquier aplicacion practica. La licencia no esta declarada en los metadatos, lo que introduce una incertidumbre legal relevante para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, 2 capas, GQA (8 cabezas Q, 4 KV, head_dim 32), RoPE (theta 10000), Pre-RMSNorm, FFN relu² con expansion 5x |
| Parametros totales | 2.753.792 (1,70M sin embeddings + 1,05M embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (secuencia de entrenamiento maxima en la fase 3); 128 tokens en fases 1 y 2 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere trust_remote_code por codigo personalizado) |

## Arquitectura y entrenamiento

El modelo es un decoder-only Transformer de dos capas con hidden size de 256 y atencion por grupos de consultas (8 cabezas de query y 4 de KV, head_dim=32) con embeddings rotatorios RoPE de theta 10000. La FFN emplea la activacion relu² (ReLU elevado al cuadrado) con W2 @ relu²(W1 @ x) y una expansion de 5x hasta intermediate_size de 1280, y las normalizaciones son Pre-RMSNorm con eps 1e-5. El tokenizador es nkthebass/tinybrainbot-3m-v2-base con un vocabulario de 4096 tokens y embeddings atados a la salida.

El entrenamiento se ejecuto en TPU v5e-1 con un optimizador hibrido: Muon para las matrices 2D internas y AdamW para los embeddings atados y los RMSNorms. Se dividio en tres fases por un total aproximado de 400 millones de tokens: 25M en la fase 1 sobre jpllm/simple-dataset (3 epocas, seq=128, Muon de 0,02 a 0,004); 145M en la fase 2 mezclando FineWeb (100M), Cosmopedia v2 (20M), FineWeb-Edu (10M), Wikipedia (10M) y SimpleStories (5M), con seq=128 y Muon de 0,01 a 0,0005; y 230M en la fase 3 con Ultra-FineWeb (70M), FineWeb (50M), FineWeb-Edu (20M), DCLM-X (20M), Cosmopedia v2 (15M), Wikipedia (15M), Smol-SmolTalk (15M), SimpleStories (10M), TinyBrainBot-3M-Math (10M) y Math-Synth-400k (5M), con seq=256 y Muon de 2e-3 a 5e-5. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, condicionada al contexto de hasta 256 tokens.
- Modelado de lenguaje y continuacion de texto; es el caso de uso habitual de los modelos base.
- Conocimiento factual muy limitado, con rendimiento cercano al azar en benchmarks de sentido comun (HellaSwag 26,5%).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de vision o audio.
- Capacidades multilingues: solo ingles declarado; sin cobertura multilingue verificada.
- Capacidad de calculo matematico muy reducida; el entrenamiento incluye 15M de tokens de datos matematicos sinteticos sin resultados reportados en GSM8K.

## Casos de uso

- Investigacion de optimizadores hibridos: el modelo sirve para reproducir y estudiar el comportamiento de Muon en matrices 2D frente a AdamW en embeddings y normalizaciones en una configuracion de 2,75M de parametros y coste minimo de computo.
- Validacion de arquitecturas de atencion y activacion: util para comparar variantes de GQA, RoPE y activaciones relu² frente a SwiGLU en experimentos controlados con dos capas.
- Experimentos de tokenizacion de vocabulario reducido: el tokenizador de 4096 tokens con embeddings atados lo hace adecuado para estudiar el impacto del tamano de vocabulario en modelos diminutos.
- Prototipado de pipelines de entrenamiento en TPU: sirve como banco de pruebas para validar scripts de preprocesamiento, mezcla de datasets y curricula por fases antes de escalar a modelos mayores.
- Pruebas de infraestructura de inferencia: al pesar 2,75M de parametros, permite validar integracion con transformers (con trust_remote_code) y comprobar rutas de carga de pesos safetensors con codigo personalizado.
- Educacion y demostraciones de como funciona un lenguaje modelo: su tamano permite inspeccionar pesos y propagaciones completos en un portatil, con fines docentes sobre tokenizacion, atencion y perdida cross-entropy.

## Benchmarks y rendimiento

| Benchmark | acc | acc_norm |
|---|---|---|
| ARC-Easy | 30,72% | 31,10% |
| ARC-Challenge | 16,64% | 21,25% |
| HellaSwag | 26,48% | 26,66% |
| PIQA | 54,62% | 52,34% |

Estos resultados, publicados por el autor en la model card, corresponden a evaluacion zero-shot. No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparaciones frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 para los 2,75M de parametros (aproximadamente 11 MB en pesos float32 y basura adicional de activaciones), por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: ninguna minima; funciona en CPU, en GPUs consumer de gama baja, en portatiles y en GPUs de datacenter sin relevancia practica por tamano.
- Cabe en consumer GPU: si, en cualquier modelo (por ejemplo RTX 3060, RTX 4090, integradas), e incluso en CPU.
- Opciones de despliegue: transformers con AutoModelForCausalLM y trust_remote_code=True; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y los pesos safetensors con codigo personalizado complican las rutas GGUF sin conversion manual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano se espera generacion en microsegundos-milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-model-base | 2,75M | 256 tokens | ARC-Easy 30,72% acc; PIQA 54,62% acc | no disponible | Hugging Face (jpllm/tiny-model-base) |
| Starcoder/smollm-135m | 135M | mayor (no confirmado en esta ficha) | no disponible | no disponible | no disponible |
| Alternativas de 2-3M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos frente a modelos de la misma clase, por lo que la comparativa se limita a los datos del propio modelo; los valores de alternativas commerciales habituales no se han incluido para evitar afirmaciones no verificadas.

## Limitaciones y advertencias

- Sesgos: al entrenarse principalmente con corpus web en ingles (FineWeb, Ultra-FineWeb, DCLM-X), es previsible la presencia de sesgos de genero, culturales y de dominio, no evaluados por el autor.
- Riesgo de alucinacion: muy alto. Con 2,75M de parametros y 400M de tokens vistos, la capacidad de recuperar hechos fiables es minima; no debe usarse para tareas factuales.
- Limitaciones de contexto: ventana maxima de 256 tokens, insuficiente para conversaciones multi-turno, documentos o generacion de codigo en contexto.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado y previsiblemente sera pobre.
- Licencia: no declarada en los metadatos ni en la model card. Sin una licencia explicita, el uso comercial e incluso la redistribucion deben tratarse como no autorizados hasta que el autor la especifique.
- Codigo personalizado: requiere trust_remote_code=True, lo que implica ejecutar codigo del autor al cargar el modelo; en entornos de produccion debe auditarse antes.
- No es un modelo de chat ni instruido: no se documento ajuste por instrucciones (RLHF/DPO), por lo que no debe esperarse seguimiento de ordenes ni formato conversacional.
- Evaluacion limitada: solo cuatro benchmarks zero-shot publicados y sin resultados en razonamiento matematico, codigo o seguridad.
- Advertencia de produccion: este modelo no debe desplegarse en aplicaciones orientadas a usuarios sin una capa de validacion adicional; su interes es de investigacion y docencia.

## Enlaces

- Hugging Face: https://huggingface.co/jpllm/tiny-model-base
- Tokenizador: https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base
- Dataset de la fase 1: https://huggingface.co/datasets/jpllm/simple-dataset
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
