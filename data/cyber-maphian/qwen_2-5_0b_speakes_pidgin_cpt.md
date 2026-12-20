# Cyber-Maphian/qwen_2.5_0b_speakes_pidgin_cpt

## Resumen

`Cyber-Maphian/qwen_2.5_0b_speakes_pidgin_cpt` es una adaptación mediante preentrenamiento continuado (continued pretraining, CPT) del modelo base `Qwen/Qwen2.5-0.5B` de Alibaba, especializada en nigerian pidgin (`pcm`) e inglés (`en`). El autor, Cyber-Maphian, ha aplicado LoRA con rango 32 y alpha 64 sobre todas las capas lineales del transformer, y posteriormente ha fusionado los pesos del adaptador en el modelo base para distribuirlo como un único checkpoint de 0.5B parámetros en formato safetensors.

El modelo resuelve un problema concreto: el nigerian pidgin es una lengua criolla ampliamente hablada en Nigeria pero con escasa representación en los corpus de preentrenamiento de los LLM generalistas. Esta adaptación amplía la cobertura lingüística del Qwen2.5-0.5B con aproximadamente 8.19 millones de tokens de entrenamiento extraídos del dataset `Tommy0201/pidgin-to-english`, manteniendo la licencia Apache 2.0 del modelo original.

Es relevante porque demuestra un flujo de trabajo reproducible y de bajo coste (47 minutos de entrenamiento, ~2.2e16 FLOPs) para adaptar modelos pequeños a lenguas de bajos recursos, algo útil para desarrolladores que necesitan inferencia local en entornos con recursos limitados y para investigadores que estudian transferencia lingüística en modelos de menos de 1B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) |
| Parametros totales | 0.5B (modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento); el contexto nativo del Qwen2.5-0.5B no se especifica en la información disponible |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizaciones estándar de transformers (fp16, bf16, int8, int4 vía bitsandbytes) |
| Idiomas soportados | Nigerian pidgin (`pcm`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer causal decoder-only con atención estándar y 0.5B parámetros. Sobre él se aplicó un adaptador LoRA con rango `r=32`, `lora_alpha=64`, dirigido a todas las capas lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El adaptador se fusionó posteriormente en los pesos base, de modo que el checkpoint distribuido se carga directamente con `AutoModelForCausalLM` sin necesidad de cargar el adaptador por separado.

El entrenamiento consistió en 2 épocas (216 pasos totales) sobre aproximadamente 8.19 millones de tokens del dataset `Tommy0201/pidgin-to-english`, con una longitud máxima de secuencia de 512 tokens. La pérdida de entrenamiento bajó de 3.1324 (época 1) a 2.6861 (época 2), con una pérdida de validación final de 3.0294 y una perplejidad de validación de 20.69. La precisión media por token se mantuvo en torno a 0.424. El entrenamiento completo consumió 2.208e16 FLOPs y tardó 2.858,85 segundos (aproximadamente 47 minutos y 39 segundos). No se menciona el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un CPT puro de modelado de lenguaje.

## Capacidades

- Generación de texto en nigerian pidgin e inglés, con continuación de texto coherente en el estilo de la lengua criolla.
- Modelado de lenguaje causal: el modelo continúa prompts en lugar de seguir instrucciones, ya que no ha pasado por un ajuste de instrucciones (instruction tuning).
- Capacidad multilingüe limitada a `pcm` y `en`; el resto de idiomas del Qwen2.5-0.5B original no están verificados tras el CPT.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explícito ni capacidades de visión o audio.
- No se documenta soporte de agentes ni razonamiento multi-paso; al ser un modelo base, estas capacidades requerirían un ajuste adicional.
- La etiqueta `conversational` aparece en los tags de Hugging Face, pero la model card no describe un formato de chat ni plantilla de conversación.

## Casos de uso

- Generación de texto en nigerian pidgin para contenidos divulgativos: el modelo puede continuar prompts en `pcm` con vocabulario y estructuras propias de la lengua, útil para redactar borradores de artículos, publicaciones o guiones dirigidos a hablantes de pidgin.
- Prototipado de asistentes conversacionales en pidgin: sirve como base para un ajuste posterior con instrucciones (SFT) que permita construir un chatbot que responda en pidgin, aprovechando que el modelo ya ha absorbido ~8.19M tokens de esa lengua.
- Investigación en transferencia lingüística de bajos recursos: el checkpoint permite estudiar cómo un modelo de 0.5B adapta su distribución de probabilidad a una lengua criolla con un presupuesto de entrenamiento mínimo (47 minutos, 2.2e16 FLOPs), como referencia reproducible para comparar técnicas de CPT.
- Traducción asistida pidgin-inglés: aunque no está entrenado específicamente como traductor, el dataset `pidgin-to-english` y la naturaleza bilingüe del modelo permiten usarlo como base para tareas de traducción tras un ajuste supervisado ligero.
- Inferencia local en dispositivos con recursos limitados: con 0.5B parámetros y pesos safetensors de 2.5 GB en el repositorio, el modelo cabe en GPU de consumo (por ejemplo, RTX 3060 o superiores) y puede desplegarse con transformers, vLLM o llama.cpp tras conversión a GGUF, para aplicaciones de generación de texto en pidgin sin conexión.
- Educación y preservación lingüística: generación de ejemplos de texto en pidgin para materiales didácticos o corpus de referencia, dado que el modelo produce continuaciones naturales en esa lengua.
- Evaluación comparativa de CPT con LoRA: el checkpoint sirve como caso de estudio para medir el efecto de fusionar adaptadores LoRA en modelos pequeños frente a otras estrategias de adaptación lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento y validación:

| Metrica | Epoca 1 | Epoca 2 |
|---|---|---|
| Training loss | 3.1324 | 2.6861 |
| Validation loss | 3.0624 | 3.0294 |
| Entropía | 3.0938 | 2.7735 |
| Precisión media por token | 0.4241 | 0.4247 |
| Tokens procesados | 4.658.688 | 8.186.880 |

Métricas finales: pérdida media de entrenamiento 2.9360, pérdida de validación 3.0294, perplejidad de validación 20.69. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks específicos de pidgin.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1-1.5 GB para los pesos de 0.5B más el overhead de activaciones y KV cache; en cuantización int4, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; funcionan RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas, aunque estas últimas están sobredimensionadas para un modelo de 0.5B.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers (carga directa con `AutoModelForCausalLM`, como indica la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en los tags), vLLM y llama.cpp tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El tamaño del repositorio es de 2.5 GB, lo que incluye pesos y posibles artefactos adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Maphian/qwen_2.5_0b_speakes_pidgin_cpt | 0.5B | 512 (entrenamiento) | pcm, en | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0.5B | No disponible en esta ficha | Multilingüe (según Qwen) | Apache 2.0 | Hugging Face |
| Otros modelos CPT en pidgin de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con el modelo base `Qwen/Qwen2.5-0.5B`: mismo tamaño y licencia, pero sin el ajuste específico en nigerian pidgin. No se han identificado en la información disponible otros modelos comparables de 0.5B especializados en pidgin.

## Limitaciones y advertencias

- Es un modelo de preentrenamiento continuado, no ajustado por instrucciones: no sigue instrucciones ni mantiene formatos de chat de forma fiable; las respuestas son continuaciones de texto.
- Longitud de contexto de entrenamiento limitada a 512 tokens, lo que restringe el uso en tareas que requieran contexto largo.
- Riesgo de alucinación inherente a un modelo de 0.5B parámetros; la precisión factual no está evaluada.
- Sesgos conocidos: no se documentan análisis de sesgo; al derivar de Qwen2.5-0.5B y de un dataset bilingüe concreto, puede heredar sesgos del modelo base y del dataset.
- Cobertura lingüística limitada a `pcm` y `en`; el comportamiento en otros idiomas del Qwen2.5-0.5B original puede haberse degradado tras el CPT.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset `Tommy0201/pidgin-to-english` para usos derivados.
- El recuento de parámetros no está verificado según la información de Hugging Face; el tamaño de 0.5B procede del modelo base declarado.
- El modelo tiene 75 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada; no hay evidencia de pruebas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyber-Maphian/qwen_2.5_0b_speakes_pidgin_cpt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Tommy0201/pidgin-to-english
