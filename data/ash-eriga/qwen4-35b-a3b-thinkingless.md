# Ash-Eriga/Qwen4-35B-A3B-Thinkingless

## Resumen

Qwen4-35B-A3B-Thinkingless es una variante de razonamiento acelerado del modelo Qwen/Qwen4-35B-A3B (MoE de 35B parámetros totales y 3B activos, 40 capas), desarrollada por el usuario Ash-Eriga. Su objetivo es reducir el número de tokens consumidos en tareas de razonamiento manteniendo —o incluso mejorando ligeramente— la precisión respecto al modelo base en configuraciones de bajo presupuesto de tokens.

La modificación se realizó mediante Weight-Space Programming (WSP) de rango 1 en espacio de pesos, sin ningún paso de gradiente: no hay SFT, DPO ni RL. El ajuste se aplica sobre 7 matrices `shared_expert.down_proj` (capas L = 22, 23, 24, 26, 27, 29 y 30) y se fusiona directamente en los pesos BF16, de modo que el modelo resultante es servible como reemplazo directo en vLLM, SGLang o transformers.

Es relevante porque propone una vía de bajo coste computacional para optimizar la eficiencia de razonamiento en modelos MoE grandes: en GPQA-Diamond con `reasoning_effort = high` alcanza el 84,85 % con 4.423 tokens medios totales, frente al 82,32 % con 5.670 tokens del modelo base en esfuerzo `low` (-22,0 % de tokens) y con un -36,1 % de tokens respecto a `Base · high` (87,37 % con 6.921 tokens). El repositorio incluye además adaptadores PEFT y GGUF independientes en `adapters/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas), heredada de Qwen/Qwen4-35B-A3B; ajuste WSP de rango 1 sobre 7 matrices `shared_expert.down_proj` |
| Parametros totales | 35B (según nombre del modelo y model card) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (la evaluación de GPQA-Diamond se realizó con un límite de 64k tokens) |
| Tipos de cuantizacion | no disponible de forma explícita; el repositorio incluye peso en BF16 y adaptadores GGUF en `adapters/` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado), GGUF y adaptadores PEFT/LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales, 3B activos y 40 capas, con pipeline `image-text-to-text` (capacidad de entrada de imagen y texto). Sobre esa base se aplica una edición de Weight-Space Programming de rango 1 con escalado por etapas sobre 7 matrices `shared_expert.down_proj` concretas (L = 22, 23, 24, 26, 27, 29, 30).

No se realizó ningún paso de entrenamiento: no hay SFT, DPO ni RL, y no se realizaron pasos de gradiente. El ajuste se fusiona directamente en los pesos BF16 del modelo base para permitir un despliegue directo, y también se distribuyen adaptadores PEFT y GGUF independientes en `adapters/`. La evaluación se realizó en BF16 completo con semillas emparejadas en los tres niveles nativos de esfuerzo de razonamiento (`low`, `high`, `xhigh`). La configuración recomendada es `reasoning_effort = "high"` con `temperature=1.0`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generación de texto y razonamiento en modo de esfuerzo configurable (`low`, `high`, `xhigh`), con etiquetas think heredadas del modelo base.
- Entrada de imagen y texto (pipeline `image-text-to-text`), según los metadatos del modelo base.
- Razonamiento de múltiples pasos en dominios científicos y de conocimiento avanzado (evaluado en GPQA-Diamond).
- Generación de código (evaluado en LiveCodeBench v6 según los gráficos de la model card).
- Optimización de eficiencia de tokens: reduce el consumo de tokens de razonamiento respecto al modelo base en configuraciones comparables.
- Compatibilidad con despliegue como reemplazo directo en vLLM, SGLang y transformers, y con llama.cpp vía adaptadores GGUF.
- Soporte de adaptadores PEFT/LoRA independientes para aplicar el ajuste sobre el modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación científica automatizada: el modelo puede responder preguntas de nivel experto (GPQA-Diamond) con un consumo de tokens contenido, adecuado para pipelines de evaluación o asistencia a investigadores donde el coste por consulta importa.
- Servicio de razonamiento en producción con presupuesto de tokens ajustado: al reducir un 36,1 % los tokens respecto a `Base · high` en GPQA-Diamond, es apropiado para despliegues con límites de latencia o coste por petición.
- Generación de código asistida: los datos de LiveCodeBench v6 de la model card indican que el modelo mantiene capacidad de programación, útil como backend en asistentes de código o revisión automática de parches.
- Despliegue como reemplazo directo (drop-in): al estar los pesos fusionados en BF16, puede sustituir al modelo base en infraestructuras existentes de vLLM o SGLang sin cambios de código ni reentrenamiento.
- Experimentación con adaptadores PEFT/LoRA: los adaptadores en `adapters/` permiten aplicar el ajuste WSP sobre el modelo base en flujos de investigación o fine-tuning posterior.
- Inferencia en entornos con llama.cpp: los adaptadores GGUF permiten servir el modelo en entornos de CPU/GPU mixtos o con cuantización para reducir requisitos de memoria.
- Procesamiento de entradas mixtas imagen-texto: al heredar el pipeline `image-text-to-text` del modelo base, puede usarse en tareas de comprensión de documentos con imágenes, siempre que se verifique el soporte efectivo en el modelo base.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado | Tokens medios | Comparación |
|---|---|---|---|---|
| GPQA-Diamond (n = 198, BF16, límite 64k) | `reasoning_effort = high` | 84,85 % | 4.423 | +2,53 pp y -22,0 % tokens frente a `Base · low` (82,32 %, 5.670 tokens) |
| GPQA-Diamond (n = 198, BF16, límite 64k) | `reasoning_effort = high` | 84,85 % | 4.423 | -36,1 % tokens frente a `Base · high` (87,37 %, 6.921 tokens; p = 0,359) |
| LiveCodeBench v6 | desglose publicado en la model card | datos no disponibles en el texto extraído | no disponible | no disponible |
| Benchmarks de presupuesto fijo | gráfico publicado en la model card | datos no disponibles en el texto extraído | no disponible | no disponible |

No se han publicado en la información disponible resultados numéricos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 84,5 GB, lo que es coherente con pesos BF16 de un modelo de 35B parámetros totales, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. El modelo se sirve con `vllm serve ... --dtype bfloat16`, lo que requiere GPUs con capacidad BF16 (A100, H100 o equivalentes de gama alta); el autor no especifica modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. Con 35B parámetros totales en BF16 no cabría en GPUs de consumo de 24 GB; los adaptadores GGUF en `adapters/` podrían permitir cuantización, pero no se detallan tamaños ni configuraciones.
- Opciones de despliegue: vLLM (`vllm serve Ash-Eriga/Qwen4-35B-A3B-Thinkingless --dtype bfloat16`), SGLang, transformers (`AutoModelForImageTextToText` según el fragmento de código de la model card) y llama.cpp mediante los adaptadores GGUF.
- Latencia y throughput estimados: no disponibles. La model card aporta reducciones de tokens (por ejemplo, -36,1 % frente a `Base · high` en GPQA-Diamond), que implican menor coste de decodificación, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Thinkingless | 35B totales / 3B activos (MoE) | no disponible (evaluado con límite de 64k) | 84,85 % con 4.423 tokens (`high`) | Apache 2.0 | Hugging Face (Ash-Eriga) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | 82,32 % con 5.670 tokens (`low`); 87,37 % con 6.921 tokens (`high`) | Apache 2.0 | Hugging Face (Qwen) |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base; no se incluyen datos de otros modelos comparables.

## Limitaciones y advertencias

- La evaluación publicada se limita a GPQA-Diamond (n = 198) y a los gráficos de LiveCodeBench v6 y de presupuesto fijo; no hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026: es una publicación reciente y sin validación comunitaria.
- La modificación WSP no está revisada por pares en la información disponible; los resultados provienen de la propia model card del autor.
- La diferencia frente a `Base · high` en GPQA-Diamond no es estadísticamente significativa según el propio autor (p = 0,359): la ganancia principal es de eficiencia de tokens, no de precisión.
- El modelo hereda el pipeline `image-text-to-text` del modelo base, pero no se detallan las capacidades de visión efectivas tras el ajuste.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste sin entrenamiento adicional, los sesgos del modelo base se conservan.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Los adaptadores GGUF y PEFT en `adapters/` no incluyen documentación de tamaños ni requisitos de memoria en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless/blob/main/LICENSE
