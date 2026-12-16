# Bjoand/KomdigiPNP-ekstraksi-judol

## Resumen

KomdigiPNP-ekstraksi-judol es un modelo de extracción de entidades en indonesio, especializado en identificar nombres de operadores o sitios de apuestas online (`keywords`) y términos de apuestas, llamadas a la acción, ofertas o afirmaciones promocionales (`remarks`) en comentarios de usuarios. Lo desarrolla el usuario Bjoand como un fine-tuning de Qwen/Qwen3-4B-Base mediante QLoRA 4-bit, y su propósito es servir como componente de preprocesado en pipelines de moderación de contenido, no como clasificador binario.

El modelo devuelve, para cada categoría, dos arrays paralelos: `*_raw` con citas literales del comentario y `*_clean` con la forma normalizada, de modo que el consumidor puede auditar la extracción y decidir aguas abajo si un comentario constituye promoción o simplemente una queja que menciona un operador. Con 4.022 millones de parámetros y una ventana de entrenamiento de 2.048 tokens, está pensado para desplegarse con vLLM (FP16 fusionado) o llama.cpp (GGUF Q4_K_M) en infraestructura modesta.

Su relevancia actual es acotada pero clara: es un ejemplo de fine-tuning de extracción estructurada sobre un modelo base reciente, con métricas de evaluación explícitas (F1 strict de 94,57% en `keywords_clean` y 77,49% en `remarks_clean` sobre 977 ejemplos de test) y artefactos reproducibles en tres formatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud de secuencia de entrenamiento; el modelo base Qwen3-4B soporta más, pero la inferencia recomendada es `--max-model-len 2048`) |
| Tipos de cuantización | FP16 fusionado (safetensors), GGUF Q4_K_M, adaptador LoRA para PEFT |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 (con `LICENSE.upstream` del modelo base) |
| Formato de pesos | safetensors (tres shards en `main`), GGUF (branch `gguf`), LoRA (branch `lora`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de 4.022 millones de parámetros, y se ajusta con SFT mediante QLoRA 4-bit: rank 16, alpha 32, 2 épocas, learning rate `2e-4` y longitud de secuencia de entrenamiento de 2.048 tokens. El run de entrenamiento (`qwen3_4b_base_sft_splits_90_10_v12`) utilizó 8.296 ejemplos de entrenamiento, 1.084 de validación y 977 de test.

La exportación para vLLM fusiona el adaptador LoRA con el modelo base en FP16, produciendo un modelo autónomo. El tokenizer del repositorio es obligatorio: mapea `<|im_end|>` al EOS `151643` y no debe sustituirse por el del modelo base. El GGUF incluye plantilla ChatML y el modelo espera un `system_prompt.txt` específico del repositorio en el mensaje `system`, con un único comentario por sesión en el mensaje `user` para evitar contaminación de contexto entre ejemplos.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable no está en la arquitectura, sino en el formato de salida: extracción estructurada con pares raw/clean indexados, validable contra un esquema JSON.

## Capacidades

- Extracción de entidades en indonesio: identifica nombres de sitios u operadores de apuestas online en `keywords` y términos de apuestas, llamadas a la acción, ofertas o afirmaciones promocionales en `remarks`.
- Salida estructurada en JSON con cuatro arrays (`keywords_raw`, `keywords_clean`, `remarks_raw`, `remarks_clean`), con correspondencia por índice entre raw y clean.
- Distinción entre mención y promoción: una queja que cita un operador puede aparecer en `keywords` sin que la queja se marque como `remarks`.
- Generación de texto conversacional en formato ChatML, con soporte de mensajes `system` y `user`.
- Compatibilidad con vLLM, llama.cpp, GGUF y PEFT (LoRA).
- No es un clasificador: no emite una etiqueta binaria de spam/no spam.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Moderación de comentarios en plataformas de contenido indonesias: el modelo extrae nombres de operadores y términos promocionales de cada comentario, y un servicio aguas abajo aplica las reglas de negocio para decidir ocultar, marcar o revisar. Es adecuado porque separa la cita literal (`*_raw`) de la forma normalizada (`*_clean`), lo que permite auditoría y falsos positivos revisables.
- Construcción de un índice de operadores de apuestas mencionados en redes sociales: procesando lotes de comentarios con `temperature=0` y `max_tokens=384`, se agregan los `keywords_clean` para detectar qué sitios aparecen y con qué frecuencia, sin necesidad de etiquetado manual.
- Detección de campañas de promoción encubierta: los `remarks_clean` capturan llamadas a la acción y ofertas, lo que permite priorizar comentarios para revisión humana antes de aplicar sanciones.
- Enriquecimiento de datasets de moderación: el modelo puede preetiquetar corpus de comentarios en indonesio para entrenar o validar clasificadores binarios posteriores, reduciendo el coste de anotación.
- Monitorización de quejas y reclamaciones: al no marcar automáticamente las quejas como promoción, el modelo permite separar el volumen de reclamaciones legítimas (que mencionan operadores) del volumen de promoción activa.
- Despliegue en infraestructura limitada: la variante GGUF Q4_K_M con llama.cpp permite ejecutar la extracción en una máquina sin GPU dedicada o con GPU de consumo, integrándola en un pipeline batch de moderación.
- Servicio de extracción vía API compatible con OpenAI: el modelo se sirve con `vllm serve ... --dtype half --max-model-len 2048` y se expone en `/v1/chat/completions`, lo que facilita su integración en arquitecturas existentes que ya consumen endpoints compatibles.

## Benchmarks y rendimiento

Métricas del run de entrenamiento sobre 977 ejemplos de test (según `evaluation/metrics.json`; no son resultados de re-test del export FP16 ni del GGUF):

| Métrica | Valor |
|---|---:|
| JSON válido | 99,80% |
| Esquema válido | 99,80% |
| Pares raw/clean alineados | 97,65% |
| Coincidencia completa | 66,94% |
| F1 strict `keywords_clean` | 94,57% |
| F1 strict `remarks_clean` | 77,49% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para FP16: los pesos solos ocupan aproximadamente 8 GB; el runtime de vLLM necesita VRAM adicional para caché KV y computación (el autor no da una cifra cerrada).
- VRAM para GGUF Q4_K_M: no disponible en la información proporcionada; por el tamaño de los pesos cuantizados de un modelo de 4B, cabe en GPUs de consumo, pero no se documenta una cifra exacta.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Con 8 GB de pesos en FP16, el despliegue en vLLM requiere GPUs con más de 8 GB de VRAM; el GGUF Q4_K_M está pensado para llama.cpp y permite ejecución en hardware más modesto.
- Opciones de despliegue: vLLM (`vllm serve Bjoand/KomdigiPNP-ekstraksi-judol --dtype half --max-model-len 2048`), llama.cpp (`llama-cli` con el GGUF de la branch `gguf`), PEFT con el adaptador LoRA de la branch `lora` sobre el modelo base, y TGI (el tag `text-generation-inference` está presente en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de inferencia recomendados: `temperature=0`, `max_tokens=384`, un comentario por sesión, y tokenizer del repositorio (no el del modelo base).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base Qwen/Qwen3-4B-Base comparte arquitectura y tamaño (4.022 millones de parámetros) pero no está especializado en extracción de entidades en indonesio ni produce la salida JSON raw/clean. No se han identificado en la información disponible otros modelos de extracción de entidades de apuestas en indonesio con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo no es un clasificador: devuelve entidades extraídas, no una decisión de moderación. El autor advierte explícitamente de que no debe usarse como única base para decisiones de moderación.
- La coincidencia completa es del 66,94% en test, y el F1 strict de `remarks_clean` es del 77,49%: la extracción de términos promocionales es notablemente menos fiable que la de nombres de operadores (94,57%).
- Las métricas provienen del run de entrenamiento y no de un re-test de los exports FP16 o GGUF; el rendimiento real de los artefactos distribuidos puede diferir.
- No se incluyen datos crudos ni predicciones por comentario, por lo que la evaluación no es reproducible a partir del repositorio.
- El modelo está entrenado y evaluado únicamente en indonesio (`id`); no hay evidencia de comportamiento en otros idiomas.
- La ventana de inferencia recomendada es de 2.048 tokens y se recomienda un comentario por sesión; introducir historial de conversación contamina el contexto.
- Es obligatorio usar el tokenizer del repositorio (`<|im_end|>` mapeado a EOS `151643`); sustituirlo por el del modelo base puede degradar la generación.
- El autor recomienda rechazar salidas truncadas o JSON que no cumplan el esquema, y validar la alineación de pares raw/clean antes de almacenar resultados.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el `LICENSE.upstream` del modelo base Qwen3-4B.
- No se documentan sesgos específicos del modelo en la información disponible, más allá de los heredados del modelo base y del corpus de entrenamiento, que no se describe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bjoand/KomdigiPNP-ekstraksi-judol
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- GGUF Q4_K_M (branch `gguf`): https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b/blob/gguf/Qwen3-4B-Base.Q4_K_M.gguf
- Adaptador LoRA (branch `lora`): https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b/tree/lora
- Repositorio alternativo del autor: https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b
- Archivos de evaluación y prompt del sistema: `evaluation/metrics.json`, `evaluation/training.json`, `system_prompt.txt` y `LICENSE.upstream` dentro del repositorio del modelo.
