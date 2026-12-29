# AMAImediacom/Qwen3.5-9B-Uni-Merge-DomainMix-16in1-FP16-MLX-4bit

## Resumen

Qwen3.5-9B-Uni-Merge-DomainMix-16in1-FP16-MLX-4bit es una cuantización en 4 bits (afín, `group_size=64`) en formato MLX del modelo `inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1`, publicada por AMAImediacom el 29 de diciembre de 2026. El modelo base fusiona 16 especialistas open source (10 generalistas y 6 verticales) sobre `Qwen/Qwen3.5-9B` mediante CalibFlow (λ_gen=1.0, 2-Pass) sin reentrenamiento, y está orientado a tareas de imagen-texto a texto con arquitectura multimodal (torre visual más modelo de lenguaje con atención lineal por capas).

La relevancia de esta ficha reside en que ofrece el checkpoint completo (775 claves, incluidas `model.visual.*` y `mtp.*`) en un único artefacto de 5,6 GB repartido en dos shards, útil para ejecutar el modelo en Apple Silicon con MLX manteniendo el pilar multimodal del original. El pipeline declarado es `image-text-to-text`, con soporte para inglés, chino y multilingüe, bajo licencia Apache-2.0.

Es importante señalar que el autor solo ha realizado la conversión: no se han publicado resultados de generación, ni pruebas de inferencia con la torre visual mediante `mlx-vlm`, ni benchmarks propios de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre visual y capas de atención lineal (según nomenclatura `linear_attn` y `model.visual.*`; detalles completos del base no disponibles en esta ficha) |
| Parametros totales | No disponible (el identificador indica 9B, dato no verificado en la información proporcionada) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín MLX (`group_size=64`, `bits=4`, `mode=affine`) sobre pesos F16; claves 1D, normas, bias y conv en F16 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX (2 shards, F16 + U32 empaquetado), `config.json`, `model.safetensors.index.json`, tokenizador |

Datos adicionales del artefacto: 775 claves base, 342 cuantizadas, 1.459 entradas de cabecera, 5.627.177.688 bytes totales, shards de 4.981.520.184 y 645.657.504 bytes.

## Arquitectura y entrenamiento

El modelo base `inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1` se construye sobre `Qwen/Qwen3.5-9B` y fusiona 16 especialistas open source (10 generales y 6 verticales) mediante la técnica CalibFlow con λ_gen=1.0 y 2-Pass, sin reentrenamiento adicional. El checkpoint resultante conserva pesos de la torre visual (`model.visual.*`, 333 claves), del modelo de lenguaje y `lm_head` (431 claves) y de predicción multi-token (`mtp.*`, 11 claves), lo que confirma arquitectura multimodal con cabeza MTP y capas de atención lineal (`linear_attn`).

Esta versión concreta no ha sido entrenada ni fine-tuneada: es una conversión local realizada a partir del commit `6c0c31ddae55f740830950fbd1ec57f3d6f0252c` del repositorio fuente (BF16, 19.329.637.118 bytes, verificado 17/17 con manifiesto). La cuantización aplica `mlx.core.quantize` en modo afín con grupo de 64 sobre tensores 2D+ cuya última dimensión es divisible entre 64 (342 claves), empaquetando en U32 con `scales` y `biases` en F16; el resto de claves quedan en F16. Se verificó ausencia de desbordamientos BF16→F16 a Inf y de valores no finitos en el origen.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Comprensión de imagen junto a texto (`image-text-to-text`), con torre visual conservada en los pesos.
- Capacidad multimodal prevista por el checkpoint original; su funcionamiento efectivo no se ha probado en esta cuantización con `mlx-vlm`.
- Soporte multilingüe declarado (inglés, chino y multilingüe).
- Perfil de fusión de 16 especialistas de dominio, orientado a cobertura generalista y vertical.
- Cabeza de predicción multi-token (`mtp.*`) conservada, si bien `mlx_lm` la descarta en `sanitize()`.
- No se dispone de información sobre tool calling, modo de razonamiento (etiquetas think), agentes o visión avanzada en esta cuantización.

## Casos de uso

- Atención al cliente multimodal en Apple Silicon: servir conversaciones con adjuntos de imagen mediante MLX en equipos Mac con memoria unificada, aprovechando el formato 4-bit para reducir huella de memoria.
- Prototipado de asistentes de dominio: la fusión de 16 especialistas permite evaluar cobertura en tareas verticales sin entrenar un modelo propio.
- Descripción y extracción de información de imágenes: usar el pipeline `image-text-to-text` para generar captions o responder preguntas sobre imágenes en aplicaciones locales.
- Investigación sobre cuantización MLX: el artefacto documenta de forma verificable el esquema de cuantización afín, con hashes y comprobaciones de error relativo, útil como referencia para reproducibilidad.
- Evaluación de fusión de modelos (model merging): permite comparar el comportamiento del original Qwen3.5-9B frente a la fusión DomainMix en un entorno de memoria limitada.
- Despliegue en desarrollo local en macOS: cargar con `mlx_lm` (parte textual) para pruebas de generación e integración en scripts y herramientas.
- Base para pipelines de doblaje o generación de contenido multilingüe (el autor lo enmarca en su plataforma NOESIS), siempre que se valide la calidad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización. El autor remite a la model card del modelo base (`inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1`) para tablas de benchmarks, lista de especialistas y el paper asociado (arXiv:2612.38977), pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- Tamaño en disco: 5,6 GB (dos shards, 5.627.177.688 bytes totales), por lo que el checkpoint 4-bit cabe cómodamente en discos de portátiles y Mac con memoria unificada de 8 GB o superior.
- Memoria en inferencia: no disponible de forma explícita; al tratarse de un 4-bit MLX de ~9B, encaja típicamente en Mac con 8-16 GB de memoria unificada, aunque el dato exacto no se ha verificado en la información proporcionada.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M). No se indica compatibilidad con NVIDIA.
- Cabe en GPU consumer: sí en Apple Silicon; no hay datos para GPU NVIDIA en este formato.
- Opciones de despliegue: `mlx_lm` (versión 0.32.2 reportada, arquitectura `qwen3_5`, carga verificada con `lazy=True`); `mlx-vlm` no probado; vLLM, llama.cpp, Ollama y TGI no son compatibles directamente con MLX sin conversión del checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uni-Merge-DomainMix-16in1-FP16-MLX-4bit (este) | No disponible (ID 9B) | No disponible | 4-bit MLX afín | Apache-2.0 | HF, AMAImediacom |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (base) | No disponible (ID 9B) | No disponible | BF16 | Apache-2.0 | HF, inclusionAI |
| Qwen/Qwen3.5-9B (origen) | No disponible (ID 9B) | No disponible | No disponible | No disponible en esta ficha | HF, Qwen |

Datos de rendimiento comparativos: no disponibles.

## Limitaciones y advertencias

- Solo se ha realizado la conversión: no hay pruebas de generación de texto, ni de inferencia multimodal, ni de evaluación de calidad.
- `mlx_lm 0.32.2` descarta las claves `model.visual.*` y `mtp.*` en `sanitize()` al cargar, por lo que la ejecución con `mlx_lm` es solo textual; la torre visual conservada requiere `mlx-vlm`, cuya inferencia **no** se ha probado.
- Error de cuantización medido: `lm_head.weight` con error relativo máximo de 0,0412088 y `embed_tokens.weight` con 0,0500519 tras `mx.dequantize`; puede afectar a tareas sensibles a precisión.
- Riesgo de alucinación: no cuantificado en esta cuantización; es una fusión de modelos sin reentrenamiento posterior y sus sesgos proceden de los 16 especialistas originales.
- Idiomas: el soporte declarado es inglés, chino y multilingüe; la calidad específica en español no está documentada.
- Licencia Apache-2.0 heredada del origen, con autoría y términos que siguen siendo de `inclusionAI` y de los 16 modelos base; conviene revisar condiciones de los modelos originales si se planea uso comercial.
- El repositorio contiene un archivo `.mhtml` añadido por un proceso externo que no forma parte del artefacto del modelo.
- El modelo base remite a un paper (arXiv:2612.38977) no verificado aquí; los datos de benchmarks del origen no deben asumirse equivalentes en la versión 4-bit.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImediacom/Qwen3.5-9B-Uni-Merge-DomainMix-16in1-FP16-MLX-4bit
- Modelo base en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Paper referenciado: arXiv:2612.38977
- Organización: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- Telegram: https://t.me/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Donaciones: https://boosty.to/amaimediacom , https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6 , https://www.donationalerts.com/r/djbionicl
