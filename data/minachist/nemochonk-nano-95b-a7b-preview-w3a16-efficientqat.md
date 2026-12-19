# Minachist/NemoChonk-Nano-95B-A7B-Preview-W3A16-EfficientQAT

## Resumen

NemoChonk-Nano-95B-A7B-Preview-W3A16-EfficientQAT es una version cuantizada del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Minachist. Se trata de un checkpoint de precision mixta que combina pesos INT3 e INT8 mediante la tecnica EfficientQAT (Quantization-Aware Training), reduciendo el tamano del repositorio a 43,95 GiB frente a los 58,94 GiB del lanzamiento original.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 100,2B parametros totales (95,2B en el modulo de lenguaje y 1,67B en el codificador de vision Pixtral), e incluye una cabeza MTP (Multi-Token Prediction). La cuantizacion mantiene el codificador de vision en BF16 y aplica INT3 (grupo 64) a los expertos enrutados, INT8 (grupo 128) a las capas lineales no expertas y al modulo MTP, logrando una media de 3,52 bits por peso en el modelo de lenguaje.

Su relevancia radica en que demuestra que es posible comprimir un MoE multimodal de ~100B parametros a menos de 44 GiB con una degradacion de calidad medida (divergencia KL de 0,0138 nats frente al modelo original), lo que facilita su despliegue en configuraciones de GPU mas modestas que las requeridas por el checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con codificador de vision Pixtral y cabeza MTP |
| Parametros totales | 100,2B (95,2B lenguaje + 1,67B vision + MTP) |
| Parametros activos | No disponible (MoE con 512 expertos por capa en 28 capas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT3 (grupo 64, simetrica) en expertos enrutados; INT8 (grupo 128, simetrica) en lineales no expertas, embeddings y lm_head; INT4 (grupo 32) en expertos MTP; BF16/FP32 en router, normas, conv1d y vision encoder |
| Idiomas soportados | No disponible (el entrenamiento de cuantizacion incluye conversaciones en japones, general, codigo y matematicas) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`), `params.json` (formato Mistral) y `tekken.json` (Tekken v15) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas que contienen 512 expertos enrutados cada una, complementado con un codificador de vision Pixtral (vision_encoder, patch_merger, pre_mm_projector_norm y vision_language_adapter) y una cabeza MTP para prediccion multi-token. La cuantizacion se aplica de forma diferenciada: los expertos enrutados (up_proj y down_proj, 90,19B parametros) pasan a INT3 con grupo 64; las lineales no expertas del lenguaje (wq, wk, wv, wo_gate, o_proj, FFN densa y expertos compartidos, 3,18B) y embed_tokens/lm_head (1,61B) pasan a INT8 con grupo 128; el router, bottlenecks latentes, indexador DSA, conv1d y normas permanecen en BF16/FP32.

El entrenamiento de cuantizacion se realizo en dos etapas con la herramienta auto-round-eqat sobre tres RTX 3090. La etapa 1 (Block-AP) entrena pesos y escalas de las capas cuantizadas con perdida MSE capa a capa frente a la salida del modelo original, usando 2.592 conversaciones de razonamiento (japones, general, matematicas y codigo, hasta 4.096 tokens) durante 3 epocas. La etapa 2 (entrenamiento end-to-end de escalas) congela los pesos enteros y ajusta solo las escalas minimizando la divergencia KL respecto al modelo original en las posiciones de respuesta, con 4.095 conversaciones adicionales y 1 epoca. El resultado reduce la KL un 84,3% frente a cuantizacion RTN con los mismos tensores y anchos de bit.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento en cuatro dominios evaluados: japones, general, codigo y matematicas.
- Capacidad de codigo y matematicas, con divergencia KL especialmente baja en esos dominios (0,0067 y 0,0057 nats respectivamente).
- Prediccion multi-token (MTP) integrada en el checkpoint, orientada a decodificacion especulativa.
- Soporte de conversaciones multi-turno en formato chat Tekken v15 de Mistral 5.
- Capacidades de agente y tool calling: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el entrenamiento de cuantizacion incluye japones, pero no se detalla el conjunto completo de idiomas del modelo base).

## Casos de uso

- Despliegue de un MoE multimodal de ~100B en infraestructura con menos memoria: al ocupar 43,95 GiB en disco (39,05 GiB el modulo de lenguaje), permite cargar el modelo en configuraciones de GPU que no podrian alojar el checkpoint original de 58,94 GiB.
- Razonamiento multimodal en produccion: el modelo procesa pares imagen-texto mediante el codificador Pixtral en BF16, adecuado para tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos.
- Generacion de codigo asistida: la baja divergencia KL en el dominio de codigo (0,0067 nats) indica que la cuantizacion preserva el comportamiento del modelo original en tareas de programacion.
- Razonamiento matematico: con KL de 0,0057 nats en matematicas, es adecuado para resolver problemas paso a paso en entornos donde el ahorro de memoria es critico.
- Atencion en japones: el dominio japones es el que mas degradacion sufre (0,0257 nats), pero sigue siendo 6,37 veces menor que RTN; util para aplicaciones en japones con requisitos de memoria ajustados.
- Servido con vLLM: el checkpoint usa `compressed-tensors` con `params.json` en formato Mistral y esta pensado para builds recientes de vLLM que soporten NemoChonk y W3A16.
- Decodificacion especulativa con MTP: la cabeza MTP incluida (cuantizada con RTN a INT4/INT8) permite acelerar la generacion en despliegues que la aprovechen.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K), sino una evaluacion de divergencia KL frente al modelo original en 984 conversaciones de prueba (245 japones, 246 general, 247 codigo, 246 matematicas):

| Metrica | Todos (4 dominios) | Japones | General | Codigo | Matematicas |
|---|---|---|---|---|---|
| Este modelo | 0,0138 | 0,0257 | 0,0172 | 0,0067 | 0,0057 |
| Solo Block-AP (antes de escalas) | 0,0150 | 0,0280 | 0,0187 | 0,0072 | 0,0062 |
| RTN mismos bits (sin entrenamiento) | 0,0879 | 0,1489 | 0,0976 | 0,0564 | 0,0489 |

EfficientQAT reduce la KL un 84,3% frente a RTN (IC 95%: 83,9-84,7%), siendo inferior en 983 de las 984 conversaciones. El percentil 95 baja de 0,1860 a 0,0346 y el percentil 99 de 0,2123 a 0,0458. La model card advierte explicitamente de no comparar estos valores de KL con los de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 47,2 GB en disco; los pesos del modelo suman 43,95 GiB (39,05 GiB lenguaje, 3,11 GiB vision, 1,79 GiB MTP). La VRAM necesaria depende de la longitud de contexto y del backend de servido.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card menciona parches opcionales para RTX 3090 (SM86) y configuraciones de 2x 24 GB, lo que sugiere compatibilidad con GPUs de 24 GB en configuracion doble.
- Cabe en consumer GPU: no disponible de forma confirmada; la referencia a 2x 24 GB y RTX 3090 indica que es el objetivo de optimizacion.
- Opciones de despliegue: vLLM (builds recientes con soporte de NemoChonk y W3A16); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que las mediciones de velocidad y ajustes de servido se anadiran mas adelante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-W3A16-EfficientQAT (este) | 100,2B totales (95,2B lenguaje) | No disponible | safetensors, compressed-tensors, INT3/INT8 | mistral-5-ecosystem-open-weight-license | 43,95 GiB, cuantizacion QAT con KL 0,0138 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 100,2B totales | No disponible | safetensors, MXFP4/BF16 | mistral-5-ecosystem-open-weight-license | 58,94 GiB (5,32 bpw) |
| Version RTN equivalentes en bits | 100,2B totales | No disponible | compressed-tensors | mistral-5-ecosystem-open-weight-license | Mismo tamano que este modelo, KL 0,0879 (6,37x peor) |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: la KL de 0,0138 nats frente al original no es cero, con mayor impacto en japones (0,0257) que en codigo o matematicas.
- El router no se entrena durante la cuantizacion (permanece en FP32 sin cambios), y los expertos MTP se cuantizan con RTN sin entrenamiento, lo que puede afectar a la calidad de la decodificacion especulativa.
- Los parches para RTX 3090 (SM86) y configuraciones de 2x 24 GB estan "en refinamiento" y no se han publicado; el despliegue en esas GPUs puede no funcionar correctamente todavia.
- La model card advierte de no comparar los valores de KL con los de otros modelos; solo son validos para comparar versiones cuantizadas de este mismo modelo.
- La licencia es mistral-5-ecosystem-open-weight-license, con restricciones que deben revisarse antes de uso comercial.
- No se dispone de datos sobre idiomas soportados, longitud de contexto, latencia ni throughput, lo que limita la planificacion de produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es un checkpoint muy reciente con poca validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Minachist/NemoChonk-Nano-95B-A7B-Preview-W3A16-EfficientQAT
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta de entrenamiento auto-round-eqat: https://github.com/Minachist/auto-round-eqat
- Licencia: LICENSE.md en el repositorio de Hugging Face
