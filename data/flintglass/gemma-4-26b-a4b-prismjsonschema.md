# flintglass/Gemma-4-26B-A4B-PrismJSONSchema

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismJSONSchema` es un ajuste fino mediante LoRA SFT del modelo `google/gemma-4-26b-a4b-it` de Google, especializado en la generacion de salidas JSON conformes a esquemas JSON Schema Draft 2020-12. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, lo que elimina las restricciones de uso comercial habituales de la familia Gemma original.

El modelo resuelve un problema concreto: hacer que un LLM produzca payloads JSON validos frente a esquemas complejos, incluyendo casos limite y entradas adversariales, sin necesidad de un motor de validacion externo ni de reintentos costosos. Se ha entrenado exclusivamente sobre un corpus sintetico verificado por ejecucion (`flintglass/PrismJSONSchema-Hard-Corpus`) que cubre 14 dominios de entrenamiento.

Segun la model card, el ajuste mejora la tasa de exito de validacion All-12 Pass@1 del 58,60% del modelo base al 75,00%, con un 80,20% en payloads visibles y un 77,20% en payloads ocultos, reduciendo ademas el numero medio de tokens generados de 950,2 a 424,6. Es relevante para pipelines de agentes y tool calling donde la salida estructurada debe ser fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, presumiblemente MoE segun el sufijo A4B; arquitectura interna no detallada) |
| Parametros totales | 26B (segun el identificador del modelo; no verificado) |
| Parametros activos | 4B (segun el sufijo A4B del identificador; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF disponible en repo separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); tambien GGUF en repo `flintglass/Gemma-4-26B-A4B-PrismJSONSchema-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26b-a4b-it`, un modelo de la familia Gemma 4 con 26B de parametros totales y 4B activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) aunque la model card no detalla la configuracion interna. El ajuste se realizo mediante LoRA SFT sobre el corpus sintetico `flintglass/PrismJSONSchema-Hard-Corpus`, que contiene tareas de generacion y validacion de JSON Schema Draft 2020-12 verificadas por ejecucion con `jsonschema.Draft202012Validator`.

El corpus de entrenamiento es 100% sintetico y se genero mediante un pipeline oraculo de doble modelo (Gemma-4-26B-A4B-IT y GPT-OSS-120B) bajo licencia Apache-2.0. Cubre 14 dominios de entrenamiento y distribuye las tareas en particiones con dominios estrictamente disjuntos. El checkpoint seleccionado fue el de la epoca 1, elegido unicamente sobre `validation.jsonl` (300 tareas) con un mejor All-12 Pass@1 del 65,00%. No se detalla si hubo RLHF, DPO u otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto y conversacion en ingles con salidas estructuradas JSON.
- Generacion de payloads JSON conformes a JSON Schema Draft 2020-12, incluyendo validacion de esquemas complejos.
- Manejo de casos limite y entradas adversariales invalidas (evaluado con 3 payloads validos visibles, 3 invalidos visibles, 3 validos ocultos y 3 invalidos adversariales ocultos por tarea).
- Capacidad de razonamiento orientado a validacion: el modelo debe distinguir payloads validos de invalidos segun el esquema.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card, aunque el ajuste en salidas JSON lo hace util para este fin.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de payloads JSON validos en pipelines de API: el modelo produce respuestas conformes a un esquema Draft 2020-12 dado, reduciendo la necesidad de reintentos y validacion externa en integraciones con servicios REST.
- Tool calling y function calling en agentes: al generar argumentos de herramientas en JSON estricto, el modelo encaja en frameworks de agentes que requieren salidas estructuradas para invocar funciones.
- Validacion automatizada de datos de entrada: el modelo puede clasificar payloads como validos o invalidos frente a un esquema, util en puertas de calidad de datos y formularios.
- Extraccion de informacion estructurada de texto libre: convertir documentos o mensajes en objetos JSON con campos definidos por un esquema, por ejemplo en procesamiento de facturas o registros.
- Generacion de esquemas JSON a partir de requisitos: el modelo puede ayudar a redactar esquemas Draft 2020-12 a partir de descripciones en lenguaje natural, aunque no se detalla su rendimiento en esta tarea.
- Pruebas de contrato en CI/CD: generar payloads validos e invalidos para validar que un servicio rechaza correctamente entradas mal formadas, aprovechando la capacidad de producir casos adversariales.
- Sistemas de configuracion y formularios dinamicos: generar configuraciones JSON conformes a esquemas de aplicacion, reduciendo errores de sintaxis en produccion.

## Benchmarks y rendimiento

Evaluacion sobre `PrismJSONSchema-Hard` (`hard_test`, n = 500 tareas / 6.000 payloads JSON, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=1536` y validacion mediante `jsonschema.Draft202012Validator`:

| Modelo | All-12 Exec Pass@1 | Visible-6 | Hidden-6 | Valid Schema | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismJSONSchema` (Ep 1) | 75,00% | 80,20% | 77,20% | 88,80% | 424,6 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 58,60% | 62,60% | 60,60% | 80,40% | 950,2 |
| `Gemma-4-31B-IT` | 70,60% | 77,00% | 72,40% | 93,20% | 850,8 |
| `Qwen3.8-27B` | 55,20% | 59,60% | 57,20% | 69,40% | 881,7 |
| `DeepSeek-V3.2` | 52,80% | 58,20% | 56,00% | 76,20% | 717,8 |
| `Qwen3.6-35B-A3B` | 31,40% | 36,40% | 33,40% | 53,20% | 964,7 |
| `GPT-OSS-120B` | 13,60% | 15,00% | 13,60% | 21,60% | 943,6 |

Nota de la model card: todas las particiones usan dominios estrictamente disjuntos sintetizados por el mismo pipeline oraculo Draft 2020-12 (Gemma-4-26B-A4B-IT + GPT-OSS-120B). Los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. El repo pesa 51,6 GB en BF16, lo que orienta a un consumo de memoria elevado en precision completa.
- GPU recomendadas: no especificadas por el autor. Por tamano del repo (51,6 GB en BF16), se requiere al menos una GPU con 80 GB (A100/H100) para cargar los pesos completos en BF16.
- Cabe en GPU consumer: no disponible de forma confirmada; con cuantizaciones GGUF del repo separado podria reducirse el requisito, pero no se aportan cifras.
- Opciones de despliegue: se ofrece una version GGUF en `flintglass/Gemma-4-26B-A4B-PrismJSONSchema-GGUF`, compatible con llama.cpp y Ollama. No se mencionan vLLM ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. La model card si reporta el numero medio de tokens generados (424,6 frente a 950,2 del base), lo que reduce el coste de inferencia por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismJSONSchema` | 26B (4B activos, no verificado) | No disponible | 75,00% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| `google/gemma-4-26b-a4b-it` | 26B (4B activos, no verificado) | No disponible | 58,60% | Licencia Gemma (no Apache-2.0) | Hugging Face |
| `google/gemma-4-31b-it` | 31B | No disponible | 70,60% | Licencia Gemma (no Apache-2.0) | Hugging Face |
| `qwen/qwen3.8-27b` | 27B | No disponible | 55,20% | No disponible | Hugging Face |
| `deepseek/deepseek-v3.2` | No disponible | No disponible | 52,80% | No disponible | Hugging Face |

La ventaja diferencial del modelo ajustado es la licencia Apache-2.0 (frente a la licencia Gemma del modelo base y de Gemma-4-31B-IT) combinada con el mejor Pass@1 en la tarea de validacion JSON Schema de la comparativa.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea inferior.
- El corpus de entrenamiento es 100% sintetico y generado por un pipeline oraculo; puede no cubrir la distribucion de esquemas reales de produccion.
- La evaluacion se realizo sobre dominios sinteticos disjuntos generados por el mismo pipeline, lo que puede sobreestimar el rendimiento en esquemas del mundo real.
- El modelo base es `google/gemma-4-26b-a4b-it`, con licencia Gemma; aunque el autor declara Apache-2.0 para el ajuste, conviene revisar la compatibilidad legal de la licencia del modelo base antes de uso comercial.
- Riesgo de alucinacion en esquemas muy complejos o con restricciones no vistas durante el entrenamiento; la tasa de exito All-12 es del 75,00%, por lo que un 25% de tareas falla.
- La validacion de esquemas requiere un validador externo (`jsonschema.Draft202012Validator`) para confirmar el resultado; el modelo no garantiza validez por si mismo.
- No se detalla la longitud de contexto soportada, lo que limita la planificacion de casos con esquemas o payloads extensos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El alcance del recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJSONSchema
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJSONSchema-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo de comparacion Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31b-it
