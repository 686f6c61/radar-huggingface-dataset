# axiomorph-research/Axiomorph-Phi4-14B-Text-v1-MLX-3bit

## Resumen

Axiomorph-Phi4-14B-Text-v1-MLX-3bit es un checkpoint cuantizado a 3 bits del modelo microsoft/phi-4 (14.7B parametros, licencia MIT), empaquetado por Axiomorph Research para ejecucion en Apple Silicon mediante la libreria MLX. El paquete reduce los pesos de 27,31 GiB en bfloat16 a 6,40 GiB (4,27x de reduccion) sin requerir conversion local por parte del usuario.

El modelo conserva un 98,6 % del rendimiento del original en una bateria de seis benchmarks publicos: 73,79 % de media macro frente al 74,82 % de bfloat16, con mejoras incluso en GSM8K (79,61 % frente a 76,12 %). Se distribuye como bundle mlx-lm listo para ejecutar, con dos shards safetensors, tokenizer, plantilla de chat y sumas SHA256, sin codigo Python personalizado (trust_remote_code=False).

Su relevancia es practica: permite ejecutar un modelo de 14B con capacidades de codigo, matematicas y conversacion en Macs con 16 GB o mas de memoria unificada, algo inviable con los pesos en bfloat16, dentro del ecosistema de inferencia local de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo phi3 (campo model_type: phi3), derivada de microsoft/phi-4 |
| Parametros totales | 14,7B (modelo base); recuento del checkpoint cuantizado no verificado |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX); KV cache configurable (ejemplo con --kv-bits 4) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards) con index; formato MLX, libreria mlx |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura de microsoft/phi-4: un transformer denso de 14,7B parametros, identificado en la configuracion con model_type phi3. Axiomorph Research no ha reentrenado el modelo; su aportacion es la cuantizacion a 3 bits y el empaquetado en formato MLX para Apple Silicon, con pesos divididos en dos shards safetensors, configuracion, plantilla de chat Jinja, tokenizer y sumas de verificacion SHA256.

No se dispone de informacion sobre el numero de tokens, composicion del dataset, uso de RLHF/DPO o innovaciones de atencion de este checkpoint. Los unicos datos de evaluacion publicados son los resultados de los seis benchmarks que se recogen mas abajo.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat incluida.
- Generacion y finalizacion de codigo (HumanEval, MBPP), con ejemplo explicito de funciones Python y tests unitarios.
- Razonamiento matematico de varios pasos (GSM8K).
- Conocimiento general y razonamiento logico (MMLU, ARC-Challenge, HellaSwag).
- Servidor local compatible con la API de OpenAI mediante mlx_lm.server.
- Inferencia local en Apple Silicon con KV cache cuantizable por bits.
- No hay informacion sobre soporte de tool calling, agentes, vision ni audio en la documentacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: generacion de funciones Python con tests unitarios usando el ejemplo oficial del autor (max_tokens=512, --kv-bits 4), aprovechando el rendimiento de 81,71 % en HumanEval y 72,76 % en MBPP para tareas de desarrollo diario sin enviar codigo a la nube.
- API local compatible con OpenAI: despliegue con mlx_lm.server --port 8080 para servir aplicaciones internas, plugins de editor o scripts propios contra un endpoint local sin coste por token.
- Resolucion de problemas matematicos: el modelo obtiene 79,61 % en GSM8K (superior al base en bfloat16), lo que lo hace adecuado para tutoria de aritmetica de varios pasos en una workstation personal.
- Prototipado de chatbots en ingles: la plantilla de chat Jinja incluida permite conversaciones multi-turno con una integracion directa en Python mediante mlx_lm.
- Aplicaciones de escritorio sin conexion en entornos de privacidad estricta: con 6,40 GiB de pesos, se puede integrar en herramientas de analisis de documentos o asistencia que no deben salir de una Mac de 16 GB o mas.
- Evaluacion e investigacion academica: uso del bundle como modelo de referencia cuantizado para estudiar efectos de la cuantizacion a 3 bits, con los resultados comparativos bfloat16/3 bits ya publicados en la model card.

## Benchmarks y rendimiento

Evaluacion sobre particiones de test publicas (allenai/ai2_arc, cais/mmlu, Rowan/hellaswag, openai/openai_humaneval, google-research-datasets/mbpp y openai/gsm8k):

| Benchmark | Metrica | microsoft/phi-4 (bfloat16, 27,31 GiB) | Axiomorph-Phi4-14B-Text-v1-MLX-3bit (6,40 GiB) |
|---|---|---|---|
| ARC-Challenge (1.172 ejemplos) | Accuracy | 55,89 % | 54,95 % |
| MMLU (14.042 ejemplos) | Accuracy | 76,23 % | 74,38 % |
| HellaSwag (10.042 ejemplos) | Accuracy | 81,24 % | 79,34 % |
| HumanEval (164 ejemplos) | pass@1 | 83,54 % | 81,71 % |
| MBPP Sanitized (257 ejemplos) | pass@1 | 75,88 % | 72,76 % |
| GSM8K (1.319 ejemplos) | Exact Match | 76,12 % | 79,61 % |
| Media macro de los 6 benchmarks | Media | 74,82 % | 73,79 % |

## Requisitos de hardware

- Pesos: 6,40 GiB en disco (tamano del repo: 6,9 GB).
- Memoria unificada: recomendado 16 GB o mas en Apple Silicon, segun el propio autor, para convivir con aplicaciones de escritorio y la KV cache.
- GPU: la libreria MLX solo funciona en Apple Silicon (chips de la serie M); no es compatible con GPUs NVIDIA ni AMD.
- Conveniencia: no cabe en GPUs de consumo con arquitectura CUDA a traves de este paquete, porque el formato es MLX, aunque puede usarse en Macs base de 16 GB.
- Despliegue: mlx-lm >= 0.32.2 y mlx >= 0.33.0; generacion mediante mlx_lm.generate, API local con mlx_lm.server y uso programatico con mlx_lm.load/generate.
- KV cache: cuantizable con --kv-bits (el ejemplo usa 4 bits).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-Phi4-14B-Text-v1-MLX-3bit | 14,7B (3 bits) | no disponible | 73,79 % media macro (6 benchmarks) | MIT | Hugging Face, formato MLX |
| microsoft/phi-4 | 14,7B | no disponible en la informacion facilitada | 74,82 % media macro (6 benchmarks) | MIT | Hugging Face, safetensors |
| Axiomorph-Phi4-14B-Text-v1-MLX-3bit vs. otros cuantizados de phi-4 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 3 bits rebaja la precision frente a bfloat16 entre 0,9 y 3,1 puntos en cinco de los seis benchmarks; solo GSM8K mejora.
- Solo soporta ingles; hereda cobertura linguistica, corte de conocimiento y limitaciones generales de microsoft/phi-4.
- La longitud de contexto no se documenta en la ficha, por lo que debe verificarse en config.json antes de uso en produccion.
- Solo ejecutable en Apple Silicon mediante MLX; en GPUs NVIDIA o AMD habria que acudir al modelo base o a otra cuantizacion con llama.cpp, vLLM o TGI.
- El consumo real de memoria y la velocidad dependen de la longitud de contexto, version de macOS, aplicaciones en segundo plano y configuracion del equipo.
- Riesgo de alucinacion propio de los modelos de lenguaje de 14B; no hay documentacion de mitigaciones adicionales.
- No se declara soporte verificado de tool calling ni de modo agente; debe validarse experimentalmente.
- Licencia MIT heredada del modelo base, permisiva para uso comercial, con la obligacion habitual de mantener la atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Phi4-14B-Text-v1-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de benchmarks de Axiomorph Research: https://github.com/axiomorph-research/benchmarks
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm
- Contacto de evaluacion: evals@axiomorph-research.org
- Contacto de feedback: feedback@axiomorph-research.org
- X: https://x.com/Axiomorph_AI
- Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social
