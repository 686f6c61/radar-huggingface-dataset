# manavshrivastava/qwen2.5-0.5b-ticket-triage-gguf

## Resumen

`manavshrivastava/qwen2.5-0.5b-ticket-triage-gguf` es un ajuste fino del modelo base Qwen2.5-0.5B-Instruct especializado en la clasificación automática de tickets de soporte empresarial. Lo publica el usuario `manavshrivastava` como un export en formato GGUF (cuantización Q4_K_M) pensado para servir localmente con llama.cpp, Ollama o LM Studio, sin necesidad de GPU. El modelo recibe el texto de un ticket y devuelve un JSON estricto con la cola de destino (`billing`, `technical`, `account` o `feature_request`) y una razón breve.

El ajuste se ha construido a partir de un adaptador LoRA entrenado con SFT y DPO sobre Qwen2.5-0.5B-Instruct, fusionado con los pesos base y convertido posteriormente a GGUF f16 y Q4_K_M. Con 494 millones de parámetros totales y un repositorio de 0,4 GB, el modelo cabe en máquinas sin acelerador dedicado: el autor reporta 104,6 tokens/s de prompt y 18,5 tokens/s de generación en una CPU de 4 núcleos. Su relevancia radica en demostrar un pipeline completo de enrutado de tickets con un modelo pequeño, cuantizado y de licencia permisiva (Apache 2.0), aunque la evaluación publicada es un test sintético de solo 8 tickets, no una validación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajustado con LoRA (SFT + DPO) y fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (modelo denso, no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (generado reproducido de f16 GGUF de 949 MB a Q4_K_M de 380 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only denso de 494 millones de parámetros. El proceso de especialización consistió en un adaptador LoRA entrenado con ajuste supervisado (SFT) y optimización por preferencias directa (DPO) sobre el dataset `manavshrivastava/enterprise-ticket-triage`, publicado en el propio Hub. Posteriormente el adaptador se fusionó con los pesos base de Qwen2.5-0.5B-Instruct y se convirtió a GGUF en precisión f16 (949 MB), para después cuantizar a Q4_K_M (380 MB).

El autor señala que, en un modelo de este tamaño, las embeddings del vocabulario dominan el tamaño final del archivo, lo que explica la reducción limitada entre f16 y Q4_K_M. No se han publicado datos sobre número de tokens de entrenamiento ni composición detallada del dataset más allá de que los tickets son sintéticos.

## Capacidades

- Generación de texto para enrutado de tickets de soporte empresarial.
- Salida en JSON estricto con cuatro colas posibles: `billing`, `technical`, `account` y `feature_request`, más un campo `reason` de texto corto.
- Clasificación de intenciones con razonamiento breve en una sola pasada (modo single-turn en llama-cli).
- Inferencia en CPU sin GPU dedicada.
- Los vínculos de endpoints compatibility indican uso con servidores tipo API HTTP (Ollama, LM Studio, llama.cpp server).
- No se documentan capacidades de tool calling, agentes, visión, audio o modo think.
- Idiomas: solo inglés según la etiqueta del Hub; no hay evidencia de comportamiento en castellano.

## Casos de uso

- Triaje inicial de tickets en un helpdesk: clasificar automáticamente cada ticket entrante en `billing`, `technical`, `account` o `feature_request` con un JSON de salida que se puede ingerir directamente en un sistema de colas o un CRM.
- Enrutado por API con llama.cpp server o Ollama: exponer el modelo como endpoint local dentro de la infraestructura corporativa para clasificar tickets antes de pasarlos a agentes humanos, con coste marginal cero y sin enviar datos fuera.
- Clasificación masiva offline de históricos de soporte: procesar grandes volúmenes de tickets almacenados en CSV/Parquet usando un script por lotes sobre CPU y generar etiquetas con su razón para análisis posterior.
- Etiquetado de datos para entrenar clasificadores más grandes: usar las salidas del modelo como preanotaciones de colas sobre tickets no etiquetados para revisión humana y entrenamiento de modelos supervisados.
- Servicio de triaje en entornos con recursos mínimos: por su tamaño (380 MB en Q4_K_M) y rendimiento en CPU de 4 núcleos, puede desplegarse en portátiles, servidores sin GPU o边缘 edge devices donde otros modelos no caben.
- Prototipado rápido de pipelines de agentes o routing multi-cola: usar el modelo como componente determinista (temperatura 0) dentro de un flujo mayor, por ejemplo para decidir a qué subagente o prompt pasar un ticket.
- Demo o taller de ajuste fino y cuantización: reproducible como ejemplo didáctico de SFT + DPO + fusión LoRA + export GGUF sobre un modelo de 0,5 B, con el repositorio de dataset y LoRA disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato cuantificado corresponde al test sintético que reporta el autor:

| Metrica | Valor | Nota |
|---|---|---|
| Validez JSON | 8/8 | 8 tickets sintéticos held-out |
| Precision de cola | 8/8 | Adaptador antes de fusión y cuantizacion |
| Prompt throughput | 104,6 tokens/s | CPU de 4 nucleos |
| Generacion | 18,5 tokens/s | CPU de 4 nucleos |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni comparaciones contra otros modelos.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En carga (inference) el archivo Q4_K_M ocupa 380 MB y el f16 disponible en el repo ocupa 949 MB; el consumo de RAM será del orden de los cientos de MB a 1-2 GB contando contexto y runtime (no publicado un valor exacto).
- GPU recomendadas: innecesaria; cualquier CPU x86 moderna sirve (el autor lo verificó en 4 núcleos).
- Cabe en cualquier tarjeta consumer (GTX/RTX/Apple Silicon) sobrado, y en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio; también compatible con pipelines que consuman GGUF.
- Latencia y throughput: 104,6 tokens/s de prompt y 18,5 tokens/s de generación en CPU de 4 núcleos, con temperatura 0 y 48 tokens de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen2.5-0.5b-ticket-triage-gguf | 494 M | no disponible | en | Apache 2.0 | GGUF Q4_K_M | Repo HF (0 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible | multilingue segun el Hub base | Apache 2.0 | safetensors y GGUF en Hub | ampliamente disponible |
| Adaptador LoRA drama `qwen2.5-0.5b-ticket-triage-lora-dpo` | no disponible (adaptador sobre base) | hereda del base | en | Apache 2.0 | adaptador PEFT | mencionado en la model card |
| Clasificadores de tickets (XGBoost, regresion logistica, RoBERTa-base) | diverso | diverso | en | diverso | diversos | no disponible desde la informacion proporcionada |

Los modelos comparables en el Hub son la versión base y el LoRA del propio autor; no se dispone de datos de benchmarks que permitan establecer superioridad frente a alternativas.

## Limitaciones y advertencias

- La evaluación publicada se basa en 8 tickets sintéticos; el propio autor lo describe como "pipeline check, not a production claim".
- Cuatro colas gruesas y razones templadas: el espacio de salida está muy acotado y puede no cubrir matices reales de negocio.
- Dataset de entrenamiento sintético: posible sesgo y baja generalización a tickets reales con ruido, sarcasmo o multi-tema.
- Riesgo de alucinación y de generar JSON no válido fuera del formato entrenado; no hay evidencia de que el formato se mantenga ante entradas atípicas.
- Modelo en inglés únicamente; no hay datos sobre calidad en castellano u otros idiomas.
- Contexto máximo no documentado en la información disponible: hay que ceñirse al del base Qwen2.5-0.5B-Instruct.
- Licencia Apache 2.0: permite uso comercial y redistribución; no obstante, la responsabilidad sobre los datos de entrenamiento (sintéticos, según el autor) recae en quien despliega.
- Repo recién creado (2026-12-28) con 0 descargas y 0 likes: sin validación comunitaria.
- El nombre del LoRA en la model card aparece como `manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo` ligeramente tecleado de forma inconsistente en el texto original ("drama" no; literalmente "LoRA adapter manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo"); comprobar la existencia y tags del repo antes de depender de él.

## Enlaces

- Hugging Face: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-gguf
- Dataset: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
- Adaptador LoRA (mencionado en la model card): https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repo de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
