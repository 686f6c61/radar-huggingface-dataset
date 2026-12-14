# aitf-komdigi/KomdigiPNP-judol-multitask-4b

## Resumen

KomdigiPNP-judol-multitask-4b es un modelo de lenguaje de 4.022 millones de parámetros derivado de Qwen/Qwen3-4B-Base mediante supervised fine-tuning (SFT) con QLoRA de 4 bits. Lo desarrolla el usuario aitf-komdigi y está especializado en una tarea muy concreta: clasificar comentarios en indonesio como apuestas online (JUDOL) o no (BUKAN_JUDOL) y extraer entidades (keywords y remarks) de esos comentarios. Es, por tanto, un modelo multitarea de extracción de información y clasificación conversacional, no un modelo de propósito general.

El modelo parte de la arquitectura transformer de Qwen3-4B y conserva sus 4.022 millones de parámetros en un checkpoint merged en FP16, con una variante GGUF Q4_K_M publicada en una rama aparte. Su relevancia es acotada pero clara: ofrece una solución empaquetada para moderación de contenido y detección de spam de apuestas en plataformas sociales en indonesio, con prompts de sistema incluidos y esquemas JSON definidos para integración vía vLLM o runtimes GGUF.

La licencia es Apache 2.0, heredada del modelo base, y el idioma declarado es únicamente indonesio (id). El modelo se publicó en diciembre de 2026 y no cuenta con descargas ni likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), fine-tuning supervisado sobre Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de vLLM usa max-model-len 2048 |
| Tipos de cuantizacion | FP16 (merged, rama main) y GGUF Q4_K_M (rama gguf) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (main) y GGUF (rama gguf) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado de Qwen3-4B-Base, un transformer denso de 4.022 millones de parámetros. El entrenamiento se realizó con QLoRA de 4 bits sobre un dataset combinado denominado v12, con identificador de run `20261213_043941`. Los pesos upstream se modificaron mediante fine-tuning y posterior merge, dando lugar al checkpoint FP16 publicado en la rama principal. La model card indica que existe una variante adicional en el repositorio `-eos` que es un checkpoint distinto, no una mera conversión de formato.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas más allá del propio pipeline de QLoRA y merge. Un detalle operativo relevante es que el modelo no es fiable terminando la generación por sí solo tras el JSON: la model card recomienda usar structured outputs de vLLM con un esquema por tarea y no confiar únicamente en el token EOS `<|im_end|>` (id 151645).

## Capacidades

- Clasificación binaria de comentarios en indonesio en las etiquetas JUDOL (apuestas online) y BUKAN_JUDOL (no apuestas), con campo de razonamiento y puntuación de confianza de 0 a 100.
- Extracción de entidades de comentarios: pares `remarks_raw`/`remarks_clean` y `keywords_raw`/`keywords_clean`, donde las versiones raw deben ser subcadenas literales del comentario original.
- Salida estructurada en JSON validable mediante esquemas (structured outputs en vLLM o modo constrained JSON en runtimes GGUF).
- Funcionamiento multitarea con prompts de sistema separados por tarea (`system_prompts.json` en el repositorio).
- Flujo combinado clasificación y extracción: la extracción se invoca solo tras una clasificación positiva de JUDOL.
- Soporte de despliegue con vLLM y con runtimes GGUF que respeten el chat template incluido.
- No dispone de capacidades declaradas de tool calling genérico, agentes, visión, audio ni modo thinking.

## Casos de uso

- Moderación de comentarios en redes sociales: clasificar automáticamente comentarios en indonesio como apuestas online o no, usando el prompt CLASSIFICATION con el header `[Platform: <platform>]` para dar contexto de plataforma al modelo.
- Detección de spam de apuestas en Instagram, TikTok u otras plataformas: el modelo acepta el nombre de la plataforma en el prompt y devuelve etiqueta, razonamiento y confianza, lo que permite priorizar revisiones humanas según el `confidence_score`.
- Extracción de entidades para enriquecimiento de datos: obtener keywords y remarks limpios de comentarios marcados como JUDOL para construir bases de datos de términos, dominios o patrones recurrentes.
- Construcción de pipelines de moderación en dos etapas: clasificar primero y ejecutar la extracción solo sobre positivos, reduciendo coste computacional y volumen de procesamiento.
- Investigación sobre fraude y apuestas ilegales: recopilar y estructurar vocabulario y expresiones empleadas en comentarios de apuestas para análisis lingüístico o de tendencias.
- Integración en servicios de backend mediante API compatible con OpenAI: el ejemplo de la model card usa el cliente `openai` contra un servidor vLLM local, lo que facilita el despliegue en infraestructura existente.
- Despliegue en entornos con recursos limitados: la variante GGUF Q4_K_M permite ejecutar el modelo en hardware sin GPU de gran capacidad, manteniendo el flujo de clasificación y extracción con JSON restringido.

## Benchmarks y rendimiento

Los resultados publicados provienen del run fuente y se midieron sobre 1.666 comentarios de clasificación y 977 de extracción, con un retest que detiene la generación tras un objeto JSON completo. La model card advierte que no son resultados de un re-test de los pesos FP16 o GGUF.

| Metrica de test | Score |
|---|---:|
| Macro F1 clasificación | 99,88% |
| F1 JUDOL | 99,88% |
| F1 BUKAN_JUDOL | 99,88% |
| F1 confidence ≥85 | 96,14% |
| Strict F1 `keywords_clean` | 95,36% |
| Strict F1 `remarks_clean` | 76,33% |
| Coincidencia completa de extracción | 65,30% |
| EOS nativo | No medido en el retest |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para pesos, más overhead de KV cache; con `max-model-len 2048` el consumo adicional es moderado.
- VRAM estimada para la variante GGUF Q4_K_M: del orden de 2,5 a 3,5 GB para pesos, apta para GPUs de consumo.
- GPU recomendadas: A100 o H100 para servicio de alto throughput en FP16 con vLLM; RTX 4090, RTX 3090 o GPUs con 8 GB o más para FP16 en un solo dispositivo; GPUs con 4-6 GB para la variante Q4_K_M.
- Cabe en GPU de consumo: sí, especialmente la variante GGUF Q4_K_M en GPUs de 6 GB o más.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype half --max-model-len 2048`), runtimes GGUF compatibles con el chat template incluido, y endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros modelos de clasificación de apuestas en indonesio en la información proporcionada. Como referencia estructural, se compara con el modelo base y con alternativas genéricas de tamaño similar:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiPNP-judol-multitask-4b | 4.022 M | No disponible (ejemplo con 2048) | Clasificación y extracción de apuestas en indonesio | Apache 2.0 | Hugging Face (main + gguf) |
| Qwen/Qwen3-4B-Base | 4.022 M | No disponible en la ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Variante `-eos` del mismo autor | 4.022 M | No disponible | Checkpoint alternativo del mismo proyecto | Apache 2.0 | Hugging Face |

No hay datos públicos de rendimiento frente a otros modelos especializados que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El modelo no termina de forma fiable la generación tras el JSON; es obligatorio usar structured outputs o constrained JSON y no confiar solo en el EOS `<|im_end|>`.
- El `confidence_score` no es una probabilidad calibrada; no debe usarse como única base para decisiones de moderación.
- La validación del esquema restringe la forma de la respuesta, no garantiza que el contenido sea correcto.
- El modelo solo está entrenado y declarado para indonesio; su uso en otros idiomas no está respaldado.
- El rendimiento en extracción es notablemente inferior al de clasificación: coincidencia completa de extracción del 65,30% y Strict F1 de `remarks_clean` del 76,33%.
- Los benchmarks publicados provienen del run fuente y no de un re-test de los pesos FP16 o GGUF publicados; no deben interpretarse como comparación entre pesos con decoding idéntico.
- El dataset de entrenamiento, las predicciones por comentario y los logs de entrenamiento no se incluyen en el repositorio, lo que limita la reproducibilidad.
- Riesgo de sesgos y alucinaciones no evaluado en la información disponible; al ser un fine-tuning especializado, puede sobrerreaccionar ante vocabulario ambiguo relacionado con apuestas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia upstream de Qwen3-4B-Base y las condiciones del dataset de entrenamiento, no publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b
- Rama GGUF: https://huggingface.co/Bjoand/KomdigiPNP-judol-multitask-4b/tree/gguf
- Variante `-eos`: https://huggingface.co/Bjoand/KomdigiPNP-judol-multitask-4b-eos
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Documentación de structured outputs de vLLM: https://docs.vllm.ai/en/stable/features/structured_outputs/
