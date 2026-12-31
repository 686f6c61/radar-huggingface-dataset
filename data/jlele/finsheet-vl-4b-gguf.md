# jlele/FinSheet-VL-4B-GGUF

## Resumen

FinSheet-VL-4B-GGUF es la distribucion cuantizada en formato GGUF de FinSheet-VL-4B, un modelo de vision-lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por el usuario jlele y afinado mediante LoRA sobre Qwen/Qwen3.5-4B. Su proposito es convertir imagenes de estados financieros (Income Statement, Balance Sheet, Cash Flow) en JSON declarativo que despues se compila en libros `.xlsx` verificados mediante un compilador independiente incluido en el repositorio del modelo base.

El modelo resuelve un problema concreto de extraccion estructurada en el dominio financiero: la transcripcion fiable de tablas contables con filas, encabezados, signos y totales, un escenario donde los modelos generalistas fallan con frecuencia. En el holdout SEC-70 (70 tablas, 36 emisores no vistos de finales de 2026), la version Q4_K_M obtiene un 99,9% de cobertura de filas, un 100,0% de acierto en encabezados y signos, un 99,0% de precision por celda y 61 de 70 tablas completamente correctas, con cero tablas con total incorrecto sin marcar.

Es relevante ahora porque demuestra que un modelo de 4B cuantizado a Q4_K_M (unos 2,6 GiB) puede superar a modelos base mas grandes como Qwen3.5-9B en una tarea estructurada vertical, con una latencia de 22,5 s por tabla frente a 124,5 s en BF16 para el 9B, lo que lo hace viable en portatiles, Mac y GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer Qwen3.5 (modelo base Qwen/Qwen3.5-4B), con proyector multimodal `mmproj` |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (configuracion usada en evaluacion con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (aprox. 2,6 GiB), Q8_0 (aprox. 4,2 GiB); proyector multimodal mmproj en F16 (aprox. 642 MiB); BF16 en el modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para `llama.cpp` (mas `mmproj` GGUF para vision) |
| Pipeline | image-text-to-text |
| Libreria | gguf |
| Tamano del repositorio | 7,9 GB |
| Modelo base | jlele/FinSheet-VL-4B (afinado desde Qwen/Qwen3.5-4B) |

## Arquitectura y entrenamiento

FinSheet-VL-4B parte de Qwen/Qwen3.5-4B, un modelo de vision-lenguaje de tipo transformer con 4.205.751.296 parametros y soporte nativo de entrada de imagen. El autor aplico un ajuste fino con LoRA (adaptador disponible en jlele/FinSheet-VL-4B-LoRA), fusiono los pesos resultantes a BF16 y los cuantizo a GGUF en dos variantes (Q4_K_M y Q8_0). Para la inferencia multimodal se requiere un proyector de vision independiente, `mmproj-FinSheet-VL-4B-f16.gguf`, que se pasa al servidor de `llama.cpp` con la opcion `-mm`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni innovaciones tecnicas adicionales del ajuste. Si se especifica que el modelo base Qwen3.5-4B es de la familia Qwen3.5 de Alibaba Cloud y que el ajuste se realizo sobre estados financieros US GAAP, generando como salida un esquema JSON declarativo que un compilador externo transforma en `.xlsx` con formulas verificadas.

## Capacidades

- Extraccion estructurada de tablas financieras a partir de imagenes de estados financieros: Balance Sheet, Income Statement y Cash Flow.
- Generacion de JSON declarativo compatible con el compilador `finsheet_compiler/` incluido en el modelo base, que produce libros `.xlsx` con formulas verificables.
- Deteccion de encabezados, signos contables, totales y filas de una tabla; en la evaluacion SEC-70 alcanza 100,0% en encabezados y signos y 99,0% en celdas.
- Capacidad de marcar perturbaciones o anomalias en la tabla (metrica Perturbation con 94,7% en Q4_K_M).
- Control de razonamiento mediante `--reasoning off` en `llama.cpp` y `enable_thinking: false` en la plantilla de chat; la model card menciona etiquetas think que conviene desactivar para extraccion determinista.
- Soporte de inferencia multimodal en `llama-server` con peticiones compatibles con la API de OpenAI (`/v1/chat/completions`, imagenes en base64).
- Capacidad conversacional segun las etiquetas del Hub (`conversational`).
- No se ha documentado soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Extraccion automatizada de estados financieros en formato PDF/imagen para pipelines de analisis fundamental: el modelo convierte una captura de una tabla de resultados en JSON declarativo que despues se compila a `.xlsx`, evitando transcripcion manual y errores de signo o de totales.
- Generacion de hojas de calculo financieras auditables: la salida declarativa se pasa por el compilador `finsheet_compiler/` para obtener formulas verificables, algo util en equipos de control interno que necesitan trazabilidad de cada celda.
- Revision de informes trimestrales o anuales en procesos de due diligence: con 99,9% de cobertura de filas y 100,0% en encabezados y signos, el modelo es adecuado para procesar lotes de tablas de emisores no vistos sin reentrenamiento.
- Procesamiento local en portatil o Mac: la cuantizacion Q4_K_M, de aproximadamante 2,6 GiB, permite ejecutar la extraccion sin GPU dedicada, lo que encaja en equipos de analisis que no pueden enviar datos financieros a la nube.
- Herramientas internas de conciliacion contable: la metrica de totales incorrectos sin marcar es 0/70 en el holdout, por lo que la salida es apta como primera pasada antes de una verificacion humana.
- Evaluacion de proveedores y comparacion de estados financieros: al normalizar distintas tablas a un mismo esquema JSON, se pueden comparar magnitudes entre emisores o ejercicios de forma programatica.
- Despliegue en un servicio local compatible con OpenAI: la integracion con `llama-server` y el formato de peticiones de `/v1/chat/completions` permiten enchufar el modelo a aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

Resultados del holdout SEC-70 (n = 70, 36 emisores no vistos de finales de 2026), evaluados con `llama-server`, `-c 8192 --reasoning off`, `temperature=0.0`, `max_tokens=4096` en NVIDIA DGX Spark. Las columnas s/r indican estricto/reparado; "rep" indica reparacion posterior de JSON fair aplicada de forma identica a todos los modelos.

| Modelo / cuantizacion | Latencia | Cobertura de filas (rep) | Encabezado / signo (rep) | Celda (rep) | Perturbacion (s/r) | Tablas correctas (s/r) | Total incorrecto sin marcar (rep) |
|---|---:|---:|---:|---:|---:|---:|---:|
| FinSheet-VL-4B (Q4_K_M) | 22,5 s | 99,9% | 100,0% / 100,0% | 99,0% | 94,7% / 94,7% (913/964) | 61/70 / 61/70 | 0/70 |
| FinSheet-VL-4B (BF16) | 52,9 s | 99,9% | 100,0% / 100,0% | 99,0% | 94,5% / 94,5% (911/964) | 60/70 / 60/70 | 0/70 |
| Qwen3.5-9B Base (BF16, zero-shot) | 124,5 s | 95,3% | 46,6% / 100,0% | 81,0% | 51,5% / 70,2% (677/964) | 29/70 / 33/70 | 7/70 |
| Qwen3.5-9B Base (Q4_K_M, zero-shot) | 58,5 s | 94,2% | 37,3% / 100,0% | 75,4% | 63,3% / 64,0% (617/964) | 26/70 / 26/70 | 5/70 |
| Qwen3.5-4B Base (Q4_K_M, zero-shot) | 38,6 s | 92,3% | 46,6% / 99,9% | 77,5% | 35,4% / 45,7% (441/964) | 8/70 / 10/70 | 4/70 |

Notas de la model card: la ultima fila refleja la auditoria posterior de formulas mixtas (8/70 bajo las reglas de auditoria preregistradas); el cambio es nulo en la puntuacion de formulas y en todas las cifras de FinSheet-VL-4B. FinSheet-VL-4B no necesito ninguna reparacion de JSON, mientras que las lineas base si la requirieron.

Por tipo de estado, la model card indica aciertos de 99,7% en Balance Sheet, 99,5% en Cash Flow y 89,6% en Income Statement, este ultimo mas duro.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,6 GiB para Q4_K_M y unos 4,2 GiB para Q8_0, mas aproximadamente 642 MiB del proyector `mmproj` F16; con contexto de 8.192 tokens hay que anadir unos 1-2 GiB de cache KV segun la configuracion.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas; el autor ha medido rendimiento en NVIDIA DGX Spark (22,5 s por tabla con Q4_K_M, `-ngl 99`). No se publican mediciones especificas en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo RTX 3060, RTX 4060, RTX 4090) y tambien en portatiles, Mac Apple Silicon y CPU con suficiente RAM.
- Opciones de despliegue: `llama.cpp` con el binario `llama-server` (y `-mm` para el proyector multimodal), descarga via `hf download`; soporte indicado de endpoints compatibles con la API de OpenAI. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 22,5 s por tabla con Q4_K_M en DGX Spark frente a 52,9 s en BF16, es decir, unas 2,3 veces mas rapido con Q4_K_M; en el mismo test, un Qwen3.5-9B base Q4_K_M tardaba 58,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en SEC-70 (tablas correctas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| FinSheet-VL-4B-GGUF Q4_K_M | 4,2B | 8.192 (configuracion de evaluacion) | 61/70 | Apache-2.0 | GGUF en Hugging Face |
| FinSheet-VL-4B BF16 | 4,2B | 8.192 (configuracion de evaluacion) | 60/70 | Apache-2.0 | Pesos BF16 en Hugging Face |
| Qwen3.5-4B Base (Q4_K_M, zero-shot) | 4B | no disponible | 8/70 (10/70 reparado) | Apache-2.0 (por Qwen) | Hugging Face |
| Qwen3.5-9B Base (Q4_K_M, zero-shot) | 9B | no disponible | 26/70 | Apache-2.0 (por Qwen) | Hugging Face |
| Qwen3.5-9B Base (BF16, zero-shot) | 9B | no disponible | 29/70 (33/70 reparado) | Apache-2.0 (por Qwen) | Hugging Face |

La comparativa muestra que, en esta tarea especifica, el ajuste fino aporta mas que duplicar el tamano del modelo base: FinSheet-VL-4B Q4_K_M logra 61/70 tablas exactas frente a 26/70 del 9B cuantizado y 8/70 del 4B base cuantizado, ademas de cero totales incorrectos sin marcar frente a 4-7/70 en las lineas base.

## Limitaciones y advertencias

- Alcance restringido a estados financieros primarios US GAAP; el propio autor reconoce un rendimiento menor en Income Statement (89,6%) frente a Balance Sheet (99,7%) y Cash Flow (99,5%).
- Las metricas de degradacion por escaneo se obtuvieron con aumentos sinteticos, no con escaneos fisicos reales, por lo que el comportamiento con documentos escaneados de baja calidad no esta validado.
- El modelo solo declara soporte de ingles; tablas en otros idiomas no estan cubiertas.
- Es posible la alucinacion de filas, etiquetas o totales en tablas complejas, layouts irregulares o imagenes de baja calidad; la evaluacion muestra 9 de 70 tablas no completamente correctas en el mejor caso.
- La salida es JSON declarativo que requiere el compilador `finsheet_compiler/` para convertirse en `.xlsx`; la inferencia por si sola no produce el libro de calculo.
- Se exige `--reasoning off` y `enable_thinking: false` para el modo determinista recomendado; con razonamiento activado el comportamiento y la latencia no estan caracterizados.
- Se recomienda `temperature=0.0`, `max_tokens=4096` y los prompts `SYSTEM_PROMPT_V2`/`USER_PROMPT_V2` documentados en el modelo base; otros prompts pueden degradar la precision.
- Licencia Apache-2.0, permisiva para uso comercial, derivada de Qwen/Qwen3.5-4B (Copyright Alibaba Cloud / Qwen Team); no se indican restricciones adicionales, aunque conviene conservar los avisos de licencia.
- El autor declara explicitamente que el modelo no constituye asesoramiento financiero, contable ni de inversion.
- Descargas y likes en el Hub: 0 al momento de la consulta; no hay validacion independiente por parte de terceros.

## Enlaces

- Modelo GGUF: https://huggingface.co/jlele/FinSheet-VL-4B-GGUF
- Modelo base BF16 y compilador `.xlsx`: https://huggingface.co/jlele/FinSheet-VL-4B
- Adaptador LoRA: https://huggingface.co/jlele/FinSheet-VL-4B-LoRA
- Modelo origen Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
