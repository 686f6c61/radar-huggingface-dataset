# axiomorph-research/Axiomorph-Qwen3-14B-Text-v1-MLX-3bit

## Resumen

Axiomorph-Qwen3-14B-Text-v1-MLX-3bit es una cuantizacion de 3 bits del modelo Qwen/Qwen3-14B (Apache-2.0), empaquetada en formato MLX por axiomorph-research para su ejecucion local en Apple Silicon. Reduce el peso de los pesos en bfloat16 de 29,5 GB a 6,49 GiB (aproximadamente 4,5 veces menos), lo que permite ejecutar un modelo de clase 14B en Macs con 16 GB de memoria unificada mediante mlx-lm.

El modelo conserva el 95,8 % del rendimiento macro del modelo base en seis benchmarks publicos, con una media macro de 74,47 % frente al 77,71 % del bfloat16. Esta pensado para desarrolladores que necesitan codigo, matematicas y chat conversacional en local sin depender de la nube, con un paso de conversion cero: el paquete ya incluye pesos en dos shards safetensors, tokenizador, plantilla de chat y sumas SHA256. La relevancia actual radica en que lleva capacidades de un 14B a hardware consumer de Apple con una perdida de precision moderada y medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-14B; detalles por capa no disponibles en la informacion proporcionada) |
| Parametros totales | Clase 14B (modelo base Qwen3-14B); recuento exacto no disponible en la informacion proporcionada |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits (MLX); opcion de KV cache en 4 bits via --kv-bits 4 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (dos shards) con index; libreria mlx |

## Arquitectura y entrenamiento

El paquete es una cuantizacion a 3 bits del modelo base Qwen/Qwen3-14B, que emplea una arquitectura transformer. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones o atencion especifica del Qwen3-14B original; la cuantizacion se realiza con la libreria MLX para Apple Silicon y se distribuye como dos archivos safetensors con indice, junto con configuracion, plantilla de chat jinja y tokenizador.

No se han documentado en la informacion disponible detalles de entrenamiento adicional, datos de preentrenamiento, RLHF o DPO del modelo cuantizado. La innovacion tecnica destacable es el empaquetado listo para usar en mlx-lm (requiere mlx >= 0.33.0 y mlx-lm >= 0.32.2), que incluye SHA256SUMS y evita cualquier paso de conversion local. El modelo base Qwen3-14B soporta un modo de razonamiento controlable mediante la plantilla de chat (enable_thinking), que en el ejemplo de uso rapido aparece desactivado para generacion directa.

## Capacidades

- Generacion de texto, codigo y matematicas, con rendimiento medido en HumanEval, MBPP, GSM8K, MMLU, HellaSwag y ARC-Challenge.
- Chat conversacional multilingue: el paquete indica ingles, chino y soporte multilingue.
- Razonamiento paso a paso: la model card recomienda activar razonamiento paso a paso para tareas matematicas multi-paso.
- Modo de pensamiento controlable: el ejemplo de la model card muestra enable_thinking=False en la plantilla de chat; las etiquetas think se gestionan a traves de la plantilla del modelo base.
- Servidor API compatible con OpenAI mediante mlx_lm.server en el puerto 8080.
- Generacion por linea de comandos con mlx_lm.generate y KV cache en 4 bits (--kv-bits 4).
- Integracion directa con el ecosistema MLX para Apple Silicon, sin archivos Python personalizados.

## Casos de uso

- Asistente de programacion local en Mac: con 82,32 % en HumanEval y 75,10 % en MBPP, el modelo puede generar funciones, pruebas unitarias y refactorizaciones directamente en una Mac de 16 GB sin enviar codigo a servicios externos.
- Analisis y resolucion de problemas matematicos: con 82,26 % de coincidencia exacta en GSM8K y la recomendacion de razonamiento paso a paso, es adecuado para calculo de problemas de word math y verificacion en local.
- Chat conversacional multilingue: el soporte de ingles, chino y multilingue permite atender conversaciones en varios idiomas en entornos con requisitos de privacidad y sin conexion.
- Servidor de inferencia local compatible con OpenAI: `mlx_lm.server` expone un endpoint en el puerto 8080 que permite conectar clientes existentes de API OpenAI a un backend local en Apple Silicon.
- Prototipado y evaluacion de agentes: al ser un paquete listo para mlx-lm con plantilla de chat, puede integrarse en pipelines de pruebas de agentes y flujos multi-turno sin infraestructura GPU dedicada.
- Educacion y experimentacion: su huella de 6,49 GiB permite desplegarlo en aulas o portatiles Apple Silicon para experimentar con modelos de 14B sin costes de nube.
- Desarrollo de aplicaciones de escritorio con IA integrada: la memoria unificada disponible en Macs de 16 GB deja margen para aplicaciones de escritorio, herramientas de macOS y el modelo co-residente.

## Benchmarks y rendimiento

Evaluado sobre splits publicos estandar (ARC-Challenge, MMLU, HellaSwag, HumanEval, MBPP, GSM8K):

| Benchmark | Metrica | Qwen/Qwen3-14B bfloat16 (29,5 GB) | Axiomorph-Qwen3-14B-Text-v1-MLX-3bit (6,49 GiB) |
|---|---|---|---|
| ARC-Challenge (1.172) | Accuracy | 60,58 % | 59,04 % |
| MMLU (14.042) | Accuracy | 76,22 % | 72,27 % |
| HellaSwag (10.042) | Accuracy | 78,03 % | 75,83 % |
| HumanEval (164) | pass@1 | 87,20 % | 82,32 % |
| MBPP (257) | pass@1 | 80,54 % | 75,10 % |
| GSM8K (1.319) | Exact Match | 83,70 % | 82,26 % |
| Media macro de 6 benchmarks | Media | 77,71 % | 74,47 % |

## Requisitos de hardware

- VRAM/memoria unificada: el paquete ocupa 6,49 GiB; la model card indica que cabe comodamente en Apple Silicon de 16 GB con margen para macOS y aplicaciones co-residentes. No se ha inferido VRAM adicional a partir del recuento de parametros.
- Hardware objetivo: Apple Silicon (Macs de 16 GB en adelante); no se indican GPU NVIDIA recomendadas porque el paquete es especifico de MLX.
- Capacidad en GPU consumer: disenado para memoria unificada de Apple Silicon de 16 GB; no hay datos de ejecucion en GPUs consumer NVIDIA en la informacion proporcionada.
- Opciones de despliegue: mlx-lm (requiere mlx >= 0.33.0 y mlx-lm >= 0.32.2), con `mlx_lm.generate` por linea de comandos, `mlx_lm.server` como servidor compatible con OpenAI y la API de Python `mlx_lm.load`/`generate`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solicita mediciones reales de velocidad a la comunidad.

## Comparativa con modelos similares

No hay en la informacion proporcionada una comparativa con otros modelos cuantizados de la misma categoria; los unicos datos disponibles son frente al modelo base sin cuantizar:

| Modelo | Formato | Tamano | Media macro (6 benchmarks) | Licencia |
|---|---|---|---|---|
| Qwen/Qwen3-14B | bfloat16 | 29,5 GB | 77,71 % | Apache-2.0 |
| Axiomorph-Qwen3-14B-Text-v1-MLX-3bit | MLX 3 bits, safetensors | 6,49 GiB | 74,47 % | Apache-2.0 |

No disponible la comparacion con otras alternativas cuantizadas de 14B en MLX, GGUF u otros formatos.

## Limitaciones y advertencias

- Compromiso de precision: la cuantizacion a 3 bits reduce de forma moderada la precision frente al bfloat16 del modelo base (por ejemplo, MMLU cae de 76,22 % a 72,27 % y HumanEval de 87,20 % a 82,32 %).
- Razonamiento matematico directo: la model card recomienda activar razonamiento paso a paso para tareas de aritmetica multi-paso, lo que implica mayor latencia y longitud de salida.
- Limitaciones heredadas del modelo base Qwen/Qwen3-14B, incluyendo sesgos y riesgos de alucinacion no detallados en la informacion proporcionada.
- Cobertura de idiomas: se declaran ingles, chino y multilingue, sin evaluacion especifica publicada por idioma en la informacion disponible.
- Restricciones de licencia: Apache-2.0, permite uso comercial y modificaciones con las condiciones de la licencia; no se indican restricciones adicionales por parte del empaquetador.
- Entorno de ejecucion: requiere mlx >= 0.33.0 y mlx-lm >= 0.32.2 y esta orientado unicamente a Apple Silicon; no es un paquete GGUF ni compatible con vLLM o TGI.
- En produccion: al ser un paquete comunitario con 51 descargas y cero likes en el momento de la consulta, se recomienda validar el rendimiento y la calidad en el dominio concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-14B-Text-v1-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Benchmark hub del autor: https://github.com/axiomorph-research/benchmarks
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Contacto de evaluacion: evals@axiomorph-research.org
- Contacto de feedback: feedback@axiomorph-research.org
- X: https://x.com/Axiomorph_AI
- Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social
- Datasets de evaluacion citados: allenai/ai2_arc, cais/mmlu, Rowan/hellaswag, openai/openai_humaneval, google-research-datasets/mbpp, openai/gsm8k (disponibles en Hugging Face)
