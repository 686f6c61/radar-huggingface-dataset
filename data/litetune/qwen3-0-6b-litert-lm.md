# litetune/qwen3-0.6b-litert-lm

## Resumen
`litetune/qwen3-0.6b-litert-lm` es una conversión cuantizada del modelo `Qwen/Qwen3-0.6B` de Qwen (Alibaba) preparada por litetune para el runtime LiteRT-LM 0.21.0, orientado a inferencia on-device. El repositorio empaqueta el modelo en ficheros `.litertlm`: un bundle int8 para CPU (771 MB) y cuatro builds compilados específicamente para las NPU de los SoC Qualcomm Snapdragon SM8550, SM8650, SM8750 y SM8850, usando QAIRT 2.53.0. El objetivo es ejecutar un modelo de 0,6 mil millones de parámetros con contexto de 32.768 tokens directamente en dispositivos, sin depender de infraestructura cloud.

El modelo base Qwen3-0.6B es un modelo de texto con modo de razonamiento conmutable: puede operar en modo "thinking" (por defecto) o en modo directo sin razonamiento. En esta conversión el autor reporta que la cuantización int8 no introduce una degradación clara de precisión frente al original (30,9 % frente a 31,4 % de exactitud en un test de clasificación de emociones sobre 1.000 filas de `dair-ai/emotion`), y publica métricas de prefill y decodificación en dos teléfonos con NPU (Galaxy S25 Ultra y Galaxy S23 Ultra).

Su relevancia actual radica en que demuestra un flujo completo de conversión y verificación de un LLM para NPU móvil (el repositorio se publicó el 26 de diciembre de 2026), con auditoría de pérdida de precisión, hashes y limitaciones documentadas por fichero en `convert.json`. Es, además, el primer modelo de una familia distinta a Gemma que pasa por el pipeline de litetune, según las mediciones publicadas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); el repositorio no detalla más |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; los bundles NPU compilados con caché KV de 1.024 posiciones y prefill de 128 tokens, calibrados hasta 891 tokens renderizados de prompt |
| Tipos de cuantizacion | `dynamic_wi8_afp32` (pesos int8 dinámicos, activaciones float32) para el bundle CPU; builds NPU compilados con QAIRT 2.53.0 (cuantización interna no detallada) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base Qwen3 es multilingüe, pero no se confirma en este repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM); no se publican safetensors ni GGUF |

Otros datos de empaquetado: el repo ocupa 5,5 GB; `int8/model.litertlm` pesa 771.109.808 bytes; los builds NPU pesan entre 780.636.051 y 782.208.915 bytes; el id de modelo base es `Qwen/Qwen3-0.6B` en la revisión `c1899de2`; la conversión se hizo con litetune 0.13.1 (`litetune convert litertlm`) y los builds NPU con `litert-lm-builder` y `ai-edge-litert` en versiones nightly de diciembre de 2026.

## Arquitectura y entrenamiento
El repositorio no entrena un modelo nuevo: convierte el checkpoint `Qwen/Qwen3-0.6B` (revisión `c1899de2`) a LiteRT-LM y lo cuantiza. La arquitectura subyacente es la de Qwen3-0.6B: transformer decoder-only de 0,6 mil millones de parámetros con ventana de 32.768 tokens, capacidad de conmutar entre modo de razonamiento y modo directo, y plantilla de chat embebida en el bundle. No se documentan en esta ficha el número de capas, las dimensiones ocultas, el vocabulario ni la composición del dataset de entrenamiento, porque la model card no los incluye.

Las innovaciones prácticas de esta publicación están en el pipeline de conversión y verificación: compilación específica por SoC mediante QAIRT 2.53.0, calibración con prompts de longitud conocida, registro de `sha256`, versiones de toolchain y limitaciones en cada `convert.json`, y una metodología de evaluación de la pérdida por cuantización usando respuestas emparejadas e intervalos de confianza del 95 % por McNemar. Los bundles NPU fijan prefill de 128 tokens y caché KV de 1.024 posiciones en tiempo de compilación, lo que acota su uso a prompts cortos. La librería de Qwen3 identifica el modo de razonamiento con etiquetas think, que vienen desactivadas en las pruebas de calidad y activadas por defecto en el ejemplo de código (la respuesta de razonamiento se devuelve en `reply.channels["thought"]`).

## Capacidades
- Generación de texto en modo directo y en modo de razonamiento conmutable (la respuesta de pensamiento se entrega en un canal separado, `reply.channels["thought"]`).
- Comprensión y clasificación de texto corto: el test de calidad usa instrucciones de clasificación en seis emociones (sadness, joy, love, anger, fear, surprise).
- Plantilla de chat aplicada por el propio runtime desde el bundle, sin necesidad de aplicar la plantilla en el cliente.
- Ejecución on-device en CPU (LiteRT-LM) y en acelerador NPU de Qualcomm Snapdragon (backend NPU de LiteRT-LM).
- Integración con la API de Python `litert_lm.Engine` y `Engine.create_conversation`, y con la CLI `litert-lm run`.
- Soporte de conversaciones multi-turno a través del objeto `conversation`.
- Capacidades de tool calling, agentes, visión, audio, matemáticas o código específicas: no disponible, no se documentan en la model card.

## Casos de uso
- Clasificación e etiquetado de texto en dispositivo: el propio autor lo evalúa con instrucciones de emoción sobre `dair-ai/emotion`; serviría para moderación o triaje de mensajes en el terminal sin salida a red. Adecuado porque el error medido frente al modelo original es de −0,5 puntos porcentuales en el bundle int8 (sin diferencia clara).
- Asistente de texto embebido en aplicaciones Android: los builds `npu-SM8750/` y `npu-SM8550/` ejecutan sobre NPU con 73 y 41 tokens/s de decodificación respectivamente, suficiente para respuestas cortas en una app nativa.
- Autocompletado y redacción corta en apps móviles: cada bundle NPU precompila prefill de 128 tokens y caché KV de 1.024 posiciones, encaje exacto para prompts breves con varios turnos cortos.
- Procesamiento por lotes en un portátil Apple con CPU: el bundle `int8/` se ha probado en el CPU de un Apple M5 Pro con LiteRT-LM 0.21.0, lo que permite pruebas de integración y evaluaciones locales sin GPU.
- Generación con razonamiento explícito cuando se necesita trazar la decisión: el modo thinking devuelve el razonamiento en `reply.channels["thought"]`, útil para depurar prompts y para auditoría de respuestas en prototipos.
- Layouts de privacidad en edge: al cargar el `.litertlm` localmente con `litert_lm.Engine`, los datos no salen del dispositivo, lo que encaja con entornos sanitarios o industriales donde no se permite enviar texto a cloud.
- Integración en CI/CD para validar cuantizaciones: el flujo `litetune verify --backend npu` sobre un conjunto fijo de 1.000 filas con estadística de McNemar puede replicarse para detectar regresiones al actualizar el runtime o el toolchain.

## Benchmarks y rendimiento
El único benchmark publicado es un test propio de clasificación de emociones con `dair-ai/emotion` (1.000 filas, exactitud estricta por palabra esperada, pensamiento desactivado).

| Modelo / fichero | Exactitud | Cambio vs. original | Exactitud original en la misma ejecución | Filas |
|---|---|---|---|---|
| `int8/` (CPU) | 30,9 % | −0,5 puntos (sin diferencia clara) | 31,4 % | 1.000 |
| `npu-SM8750/` (Galaxy S25 Ultra) | 32,5 % | +0,5 puntos (sin diferencia clara) | 32,0 % | 1.000 |
| `npu-SM8550/` (Galaxy S23 Ultra) | 33,1 % | +1,1 puntos (claramente superior) | 32,0 % | 1.000 |
| `npu-SM8650/` | no disponible | no disponible | no disponible | no ejercitado en dispositivo |
| `npu-SM8850/` | no disponible | no disponible | no disponible | no ejercitado en dispositivo |

Rendimiento de los builds NPU medidos en dispositivo (medianas sobre 1.000 filas):

| Fichero | Dispositivo | ms por prompt | Tokens/s de prefill | Tokens/s de decodificación |
|---|---|---|---|---|
| `npu-SM8750/` | Galaxy S25 Ultra | 213 | 1.272 | 73 |
| `npu-SM8550/` | Galaxy S23 Ultra | 373 | 758 | 41 |

Los cambios se expresan en puntos porcentuales y los intervalos son del 95 % mediante McNemar; el autor indica «sin diferencia clara» cuando el intervalo incluye cero. No hay datos de MMLU, HumanEval, GSM8K ni de comparación con otros modelos en la información disponible.

## Requisitos de hardware
- Bundle CPU `int8/model.litertlm`: 771.109.808 bytes de fichero, equivalente a unos 0,72 GiB en disco; la memoria en runtime es mayor por la caché KV y el estado del ejecutor (no cuantificada en la model card). No requiere GPU.
- Prueba documentada: CPU de un Apple M5 Pro con LiteRT-LM 0.21.0.
- Builds NPU: requieren un teléfono Qualcomm Snapdragon del SoC exacto para el que se compiló el fichero (SM8550, SM8650, SM8750 o SM8850), con el backend NPU de LiteRT-LM. Dos de los cuatro no se han llegado a ejecutar en dispositivo.
- No hay datos de VRAM ni de ejecución en GPU de consumo (RTX 4090, RTX 5090) ni en A100/H100; el backend GPU de LiteRT-LM no se ha probado.
- Opciones de despliegue: LiteRT-LM 0.21.0 (Python `litert_lm.Engine` y CLI `litetr-lm run`/`litert-lm run`), más `hf download` de `huggingface_hub` para obtener los ficheros. No se publican conversiones para vLLM, llama.cpp, Ollama ni TGI.
- Tokens/s de decodificación: 73 (SM8750) y 41 (SM8550); prefill de 1.272 y 758 tokens/s respectivamente. No hay tasas publicadas para el bundle CPU.
- El runtime exige LiteRT-LM exactamente 0.21.0 según el ejemplo y las pruebas del autor; versiones distintas no están validadas en esta ficha.

## Comparativa con modelos similares
No hay en la información disponible datos de rendimiento comparativo entre este bundle y otras conversiones para edge. La comparativa que sigue es de scope y licencia, no de calidad.

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Ejecución en dispositivo | Resultados publicados |
|---|---|---|---|---|---|---|
| `litetune/qwen3-0.6b-litert-lm` | 0,6 B | 32.768 en el base; 1.024 posiciones de caché KV y 891 tokens de prompt en los builds NPU | `.litertlm` / LiteRT-LM 0.21.0 | Apache-2.0 | CPU y NPU Snapdragon | Exactitud 30,9 % en el test de emociones; tokens/s en S25 Ultra y S23 Ultra |
| `Qwen/Qwen3-0.6B` (original) | 0,6 B | 32.768 | safetensors / Transformers, float32 en las pruebas | Apache-2.0 | No, requiere entorno Python y suficiente RAM | 31,4 % en el mismo test |
| Otras conversiones LiteRT-LM (p. ej. familia Gemma citada por el autor) | no disponible | no disponible | `.litertlm` | no disponible | no disponible | El autor menciona que esta es la primera familia distinta a Gemma en su pipeline |

La licencia Apache-2.0 es la misma en el modelo base y en la conversión; el bundle `int8/` está 0,5 puntos por debajo del original en la única tarea evaluada, sin significancia estadística.

## Limitaciones y advertencias
- Los datos de calidad provienen de un solo test, de clasificación de emociones con exactitud por palabra, sobre 1.000 filas y con el modo de pensamiento desactivado; no hay evaluación de generación abierta, código, matemáticas ni multilingüe.
- Los builds NPU están atados a un SoC concreto y a QAIRT 2.53.0; no funcionan en otro Snapdragon ni, presumiblemente, con otra versión del runtime. `npu-SM8650/` y `npu-SM8850/` no se han ejecutado en dispositivo y sus cifras son desconocidas.
- Los bundles NPU se compilaron con prefill de 128 tokens y caché KV de 1.024 posiciones; el autor indica que los prompts de más de 891 tokens renderizados quedan fuera de la calibración y que no se deben servir. Usar el contexto de 32.768 tokens del modelo base con estos ficheros no es viable.
- La evaluación de calidad se hizo con el modo de pensamiento desactivado; el comportamiento del modo thinking (activado por defecto en el runtime) no está medido.
- El runtime probado es LiteRT-LM 0.21.0 sobre el CPU de un Apple M5 Pro y el backend NPU en dos teléfonos; el backend GPU de LiteRT-LM no se ha probado.
- La codificación de pesos usada en los builds NPU no se detalla más allá del toolchain; el único parámetro publicado es `dynamic_wi8_afp32` para CPU.
- Licencia Apache-2.0: permitido el uso comercial con cumplimiento de atribución y avisos; no se documentan restricciones adicionales en la model card.
- Con 0,6 mil millones de parámetros el modelo es propenso a errores en tareas de razonamiento largo o hechos específicos; no hay datos de tasas de alucinación.
- El repositorio lleva publicado desde el 26 de diciembre de 2026 y tiene 52 descargas y 0 likes; la comunidad aún no lo ha validado de forma independiente.
- Los builds usan dependencias nightly (`litert-lm-builder` y `ai-edge-litert` de diciembre de 2026), lo que añade riesgo de incompatibilidad con versiones estables.

## Enlaces
- Hugging Face: https://huggingface.co/litetune/qwen3-0.6b-litert-lm
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Página del modelo en litetune: https://litetune.dev/models/qwen3-0-6b
- Mediciones del autor: https://litetune.dev/measurements#a-fourth-family-and-the-first-that-is-not-gemma
- Proyecto litetune (GitHub): https://github.com/DenisovAV/litetune
- Documentación de uso en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Sitio de litetune: https://litetune.dev
- Dataset de evaluación: https://huggingface.co/datasets/dair-ai/emotion
