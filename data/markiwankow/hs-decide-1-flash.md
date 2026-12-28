# markiwankow/hs-decide-1-flash

## Resumen

hs-decide-1-flash es un modelo de decisión de 0,8B parámetros desarrollado por Hindsight AI y distribuido en el Hub a través del espejo `markiwankow/hs-decide-1-flash`. Se construye sobre el base model Qwen/Qwen3.5-0.8B y su función no es generar texto, sino devolver probabilidades sobre un conjunto de opciones tipificadas: elección entre 2 y 255 alternativas (`choice`), puntuación en 2 a 10 niveles ordenados (`score`) y respuesta binaria sí/no (`noul`). Todas las preguntas asociadas a un mismo estado se resuelven en un único forward pass.

El modelo está pensado para integrarse en Hindsight (github.com/vectorize-io/hindsight) como capa de decisión sobre memoria de agente y reordenación (reranking): recibe un estado compuesto por texto e imágenes (documentos, consultas, capturas, páginas escaneadas) y devuelve una probabilidad por opción junto a una medida de confianza. Soporta peticiones de hasta 131.072 tokens y ocho idiomas (inglés, español, francés, alemán, portugués, japonés, coreano y chino).

Su relevancia radica en la combinación de tamaño reducido (0,8B parámetros, repo de 1,7 GB), licencia Apache-2.0, entrenamiento con contexto muy largo y despliegue múltiple (vLLM con GPU CUDA, MLX en Apple Silicon y Transformers en CPU o GPU PyTorch). Todo ello lo hace viable en entornos de producción con requisitos de latencia bajos y sin capacidad de generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-0.8B (modelo de decisión; pesos completos en safetensors) |
| Parámetros totales | 852.985.920 (≈0,8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens por petición (entrenado) |
| Tipos de cuantización | bfloat16 en el checkpoint; cuantización fp8 en vLLM (`--quantization fp8`); 8 bits en MLX (`--bits 8`) |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers; también utilizable en vLLM y MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ha ajustado (`finetune`) como modelo de decisión con preguntas tipificadas de tres clases: `choice`, `score` y `noul`. En una única pasada devuelve distribución de probabilidad sobre las opciones más una confianza, sin producir texto libre. Las entradas incluyen texto e imágenes (fotos, capturas y páginas) tanto en el estado como en las instrucciones y en las opciones.

Según la model card, el entrenamiento cubre peticiones de hasta 131.072 tokens, y el checkpoint corresponde a la revisión `1127` (la anterior `1103` está disponible en la etiqueta de revisión `1103`). La tarjeta no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esa información no está disponible. La precisión de referencia es bfloat16.

## Capacidades

- Decisión tipificada con tres tipos de pregunta: `choice` (de 2 a 255 opciones), `score` (escala ordenada de 2 a 10 niveles) y `noul` (sí/no).
- Respuesta probabilística por opción en un solo forward pass, sin generación de texto.
- Múltiples preguntas sobre un mismo estado resueltas en la misma pasada.
- Entrada multimodal: texto e imágenes (fotos, capturas de pantalla, páginas) en el estado, las instrucciones o las opciones.
- Contexto largo: peticiones de hasta 131.072 tokens.
- Multilingüe en en, es, fr, de, pt, ja, ko, zh.
- Orientado a memoria de agente y reranking (tags `agent-memory`, `reranker`, `decision-model`).
- Compatibilidad con endpoints (`endpoints_compatible`) y servidores propios para vLLM, MLX y Transformers.

## Casos de uso

- Desambiguación en memoria de agente: dado un estado con varios documentos recuperados y una consulta, el modelo asigna una `score` a cada documento para elegir cuál responde realmente a la consulta, evitando generación de texto y reduciendo latencia.
- Reranking dentro de un pipeline RAG: con preguntas tipo `choice` sobre 2 a 255 candidatos, se obtiene una probabilidad por documento y una confianza, útil para truncar antes de la etapa generativa.
- Clasificación de tickets de soporte: con preguntas `noul` del estilo «¿es un problema de facturación?» sobre el texto del ticket, el modelo devuelve probabilidad directa sin necesidad de un prompt generativo.
- Resolución de contradicciones en fuentes: con el ejemplo de la model card (dos documentos con fechas distintas), la pregunta `choice` devuelve qué documento indica la fecha vigente y la pregunta `noul` confirma si el dato cambió.
- Evaluación de calidad de respuestas: una pregunta `score` con criterios del tipo «habla de otro tema / mismo tema sin ayuda / ayuda / responde» califica cada candidato generado sin coste de un LLM evaluador.
- Análisis de capturas y páginas escaneadas: al aceptar imágenes en estado, instrucciones y opciones, el modelo puede decidir sobre formularios, informes o capturas de interfaz.
- Gestión de contexto largo en agentes: hasta 131.072 tokens por petición permiten cargar historiales o lotes de documentos extensos sin trocear la decisión.

## Benchmarks y rendimiento

La model card incluye dos gráficos (`assets/results.png` y `assets/other-decision-models.png`) comparando hs-decide-1-flash con el checkpoint del 11/03 y con otros modelos de decisión de 0,8B. Los valores numéricos no están publicados en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en bfloat16 ocupa 1,7 GB en el repositorio; en inferencia con vLLM conviene reservar varios GB adicionales para KV cache y activaciones, pero la model card no publica cifras exactas.
- GPU recomendadas: cualquiera con soporte CUDA para vLLM; también es viable en CPU mediante Transformers, o en Apple Silicon mediante MLX (macOS 14 o superior y Python 3.12 nativo arm64).
- Cabe en GPUs de consumo: al ser de 0,8B parámetros, es plausible en tarjetas con 8-12 GB de VRAM; la documentación no detalla modelos concretos.
- Opciones de despliegue:
  - vLLM con GPU CUDA: `docker run --gpus all --ipc=host -p 8000:8000 ghcr.io/vectorize-io/hs-decide-1-flash:1127 --api-key <key>` o `hindsight-decision serve <ruta> --port 8000` con `pip install vllm==0.34.0 ./serving`.
  - MLX para Apple Silicon: `hindsight-decision serve <ruta> --engine mlx --port 8000 --api-key <key>` (con `--bits 8` para capas lineales a 8 bits).
  - Transformers en CPU o GPU PyTorch: `hindsight-decision serve <ruta> --engine transformers --port 8000 --api-key <key>`.
  - Docker Compose de Hindsight con hs-decide-1-flash, hs-embed-1 y hs-rerank-1.
- Latencia y throughput: la model card indica que `--quantization fp8` aporta aproximadamente un 20% más de peticiones por segundo en vLLM; no se publican cifras absolutas. Los servidores Transformers y MLX atienden una petición a la vez; para evitar timeouts existe `--max-request-tokens`, que rechaza peticiones más largas con `max_tokens_exceeded` para que Hindsight las divida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hs-decide-1-flash (este) | 0,8B (852.985.920) | 131.072 tokens | Decisión y reranking sobre texto e imagen | Apache-2.0 | HF (espejo y upstream `hindsight-ai/hs-decide-1-flash`) |
| hs-decide-1-flash (checkpoint 1103) | 0,8B | 131.072 tokens | Igual | Apache-2.0 | Etiqueta de revisión `1103` |
| Modelos de decisión de 0,8B comparados en la model card | 0,8B | No disponible | Decisión | No disponible | Referenciados en gráfico `assets/other-decision-models.png` |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible en esta ficha | Modelo generativo multimodal | No disponible en esta ficha | HF (base model) |

La comparativa queda condicionada a los datos publicados: no hay tabla numérica de rendimiento, por lo que solo se puede contrastar parámetro y licencia, no resultados.

## Limitaciones y advertencias

- El modelo no genera texto: devuelve únicamente probabilidades por opción y confianza. No sirve para tareas generativas.
- Riesgo de calibración: la confianza es una salida del propio modelo y no está garantizada su calibración; conviene monitorizarla en producción.
- La model card no detalla tokens de entrenamiento, composición del dataset ni procedimiento de alineación (RLHF/DPO), por lo que no se pueden evaluar sesgos ni riesgos de alucinación derivados del entrenamiento.
- Sesgos heredados de Qwen/Qwen3.5-0.8B sobre los ocho idiomas soportados; no hay análisis publicado por idioma en la información disponible.
- Los servidores Transformers y MLX atienden una petición a la vez; los timeouts pueden aparecer con peticiones largas y exigen ajustar `--max-request-tokens` o cambiar a vLLM.
- Esta publicación es un espejo del upstream `hindsight-ai/hs-decide-1-flash`; la documentación indica que el repositorio canónico es el upstream, por lo que los enlaces de descarga y parámetros deben tomarse de allí cuando cambie la revisión.
- Licencia Apache-2.0: permite uso comercial con las obligaciones estándar de atribución y aviso de licencia. La model card no recoge restricciones adicionales.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/markiwankow/hs-decide-1-flash
- Hugging Face (upstream): https://huggingface.co/hindsight-ai/hs-decide-1-flash
- Repositorio Hindsight: https://github.com/vectorize-io/hindsight
- Docker Compose de ejemplo: https://github.com/hindsightai/hindsight/tree/main/docker/docker-compose/hs-decide
- Imagen Docker: ghcr.io/vectorize-io/hs-decide-1-flash:1127
