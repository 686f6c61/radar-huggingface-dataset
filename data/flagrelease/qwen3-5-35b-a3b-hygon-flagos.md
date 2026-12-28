# FlagRelease/Qwen3.5-35B-A3B-hygon-FlagOS

## Resumen

Qwen3.5-35B-A3B-hygon-FlagOS es la variante de despliegue del modelo Qwen3.5-35B-A3B adaptada por la comunidad Zhongzhi FlagOS al hardware Hygon (aceleradores DCU). El modelo base, publicado por Alibaba Cloud Qwen, es un modelo multimodal MoE de 35.951.822.704 parámetros totales con 3.000 millones de parámetros activos y una ventana de contexto nativa de 262.144 tokens.

La adaptación FlagOS permite ejecutar el modelo sobre aceleradores Hygon mediante una pila de software unificada (FlagTree, FlagGems y el plugin de vLLM para FlagOS), con una imagen Docker lista para usar y scripts de inferencia preconfigurados. El propósito no es solo portar el modelo, sino ofrecer una validación de consistencia frente al stack nativo NVIDIA en benchmarks públicos de visión y razonamiento.

Es relevante ahora porque demuestra que los modelos MoE multimodales de gran contexto pueden desplegarse sobre alternativas de silicio no NVIDIA con resultados de evaluación cercanos a la línea base original, lo que reduce la dependencia de cuota y precio de un único proveedor de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida: Gated Delta Networks + sparse Mixture-of-Experts, con fusión temprana de tokens multimodales |
| Parametros totales | 35.951.822.704 (~35,95B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (el despliegue documentado usa BF16) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tipo de modelo en Hub: qwen3_5_moe) |

## Arquitectura y entrenamiento

El modelo combina capas de Gated Delta Networks (familia de modelos de estado lineal-delta) con bloques sparse Mixture-of-Experts, de modo que el cómputo activo por token se limita a 3.000 millones de parámetros sobre un total de 35,95B. La entrada multimodal se procesa con fusión temprana de tokens, lo que permite un único tronco para texto, imagen y vídeo en lugar de codificadores separados desacoplados.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El repositorio documenta únicamente el marco de despliegue: vLLM 0.32.0 sobre DCU BW1000 × 4, dtype BF16, tensor-parallel-size 4, max-model-len 262.144, parser de razonamiento qwen3 y compilación en modo graph con cudagraph PIECEWISE para tamaños de captura de 1, 2, 4, 8, 16 y 32.

## Capacidades

- Comprensión conjunta de texto e imagen y vídeo mediante fusión temprana de tokens multimodales.
- Razonamiento y modo de razonamiento explícito, con parser dedicado (`--reasoning-parser qwen3`) en el servidor vLLM.
- Generación de código y tareas de agente, según declara la model card del modelo base.
- Contexto largo nativo de 262.144 tokens, útil para documentos extensos y conversaciones multi-turno prolongadas.
- Multilingüe limitado a chino e inglés.
- Despliegue con API compatible con OpenAI (`/v1/chat/completions`) para texto e imagen en base64.
- No se documenta soporte de tool calling ni de audio en la información disponible.

## Casos de uso

- Atención al cliente con conversaciones multi-turno extensas: la ventana de 262.144 tokens permite arrastrar historial completo y documentos de producto sin truncado agresivo, y la integración con AnythingLLM facilita una puesta en marcha rápida.
- Análisis documental con imágenes: informes escaneados, planos o capturas se envían como `image_url` en base64 junto a la pregunta, aprovechando la fusión temprana para responder sobre el contenido visual y el texto en una sola pasada.
- Revisión de código en pipelines internos: el modelo base declara capacidades de código y agente; con 3B parámetros activos el coste por token es bajo para tareas de autocompletado, resumen de diffs y explicación de errores.
- Despliegue en infraestructura Hygon existente: la imagen `vllm-plugin-fl:qwen3.5-35b-a3b-hygon-20261220` y los parámetros preconfigurados permiten levantar el servicio en minutos sobre DCU BW1000 × 4 sin reescribir el stack.
- Orquestación de agentes con razonamiento largo: el parser `qwen3` separa el razonamiento de la respuesta final, lo que simplifica el postprocesado en flujos multi-paso donde se descarta el rastro de razonamiento.
- Evaluación comparativa de stacks hardware: sirve como banco de pruebas para medir cuánto se degrada un MoE multimodal al cambiar de NVIDIA a Hygon en tareas como MMBench, GPQA o ERQA.
- Resumen de vídeo o secuencias de frames: el soporte multimodal de la arquitectura permite condensar contenido audiovisual sin encadenar varios modelos.

## Benchmarks y rendimiento

| Métrica | Qwen3.5-35B-A3B-Nvidia-Origin | Qwen3.5-35B-A3B-Hygon-FlagOS |
|---|---:|---:|
| MMBench_en | 91,0 | 91,7 |
| MmStar | 79,67 | 79,53 |
| ERQA | no disponible | 55,96 |
| GPQA_Diamond | no disponible | 75,76 |

La línea base NVIDIA procede de FlagEval (evaluación id 3906). Para ERQA y GPQA_Diamond no se publica el valor del stack nativo en la información disponible, por lo que no se puede cuantificar la diferencia.

## Requisitos de hardware

- Despliegue documentado: 4 × DCU BW1000 (Hygon), tensor-parallel-size 4, dtype BF16, `--gpu-memory-utilization 0.9`, `--max-num-seqs 32`, `--max-num-batched-tokens 32768`. El repo pesa 71,9 GB en safetensors.
- VRAM estimada: no disponible como cifra exacta; con 35,95B parámetros en BF16 el peso ocupa aproximadamente 72 GB, repartidos en 4 aceleradores (~18 GB de pesos por tarjeta más caché KV y activaciones).
- GPU NVIDIA recomendadas: no disponible para esta variante; el stack documentado es específicamente Hygon.
- Cabe en GPU de consumo: no disponible. Por volumen de pesos y dependencia del stack FlagOS/HCU, el despliegue de referencia no es de consumo.
- Opciones de despliegue: vLLM 0.32.0 con plugin FL, FlagTree 0.7.0+hcu3.6, FlagGems 0.0+g81cbbb978 y plugin-FL 0.5.0-dev@e9c5e03a; contenedor Docker desde `harbor.baai.ac.cn`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Ajustes relevantes del servidor: modos graph (PIECEWISE con captura de cudagraph 1/2/4/8/16/32) o eager (`--enforce-eager` quitando `--compilation-config`), `VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=7200` y `VLLM_ENGINE_ITERATION_TIMEOUT_S=7200`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-hygon-FlagOS | 35,95B | 3B | 262.144 | Apache 2.0 | Hugging Face y ModelScope (FlagRelease) |
| Qwen3.5-35B-A3B-Nvidia-Origin | 35,95B | 3B | 262.144 | Apache 2.0 | Línea base referenciada en FlagEval |
| Qwen3.5 397B MoE | no disponible | no disponible | no disponible | no disponible | Citado en la model card como release previo |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (MoE multimodal de ~35B con 3B activos) ni de resultados de Qwen3.5 397B MoE.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo tiene modo de razonamiento, pero la model card no publica tasas de alucinación.
- Idiomas: solo chino e inglés de forma declarada; el rendimiento en castellano y otras lenguas no está garantizado.
- Rendimiento multimodal: ERQA se sitúa en 55,96 y GPQA_Diamond en 75,76, cifras modestas para tareas de razonamiento visual y científico; conviene validar en el dominio concreto antes de producción.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo del que deriva y los componentes del stack FlagOS deben revisarse por separado.
- Dependencia fuerte de hardware Hygon: la imagen, las variables de entorno (`VLLM_PLUGINS=fl`, `GEMS_VENDOR=hygon`, `USE_FLAGGEMS=1`, blacklist de `silu`) y los parámetros de compilación están calibrados para DCU; migrar a otra plataforma exige otro stack.
- Los tiempos de espera configurados (7200 s) indican arranques y compilaciones lentos; planificar la puesta en frío del servicio.
- Popularidad mínima en el Hub (23 descargas, 0 likes) y fecha de creación reciente: no hay evidencia comunitaria amplia de estabilidad en producción.
- No se documentan cuantizaciones oficiales; el despliegue de referencia consume ~72 GB de pesos en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.5-35B-A3B-hygon-FlagOS
- FlagEval (línea base NVIDIA, evaluación id 3906): https://flageval.baai.ac.cn/#/eval/detail?id=3906
- AnythingLLM: https://anythingllm.com/
- Imagen Docker FlagOS: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.5-35b-a3b-hygon-20261220
- Descarga de pesos vía ModelScope: `modelscope download --model FlagRelease/Qwen3.5-35B-A3B-hygon-FlagOS`
