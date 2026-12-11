# ekremcet/humanizer-tr

## Resumen

Humanizer TR (`ekremcet/humanizer-tr`) es un modelo compacto de reescritura editorial en turco construido sobre Qwen3-1.7B y publicado por el desarrollador ekremcet. Su proposito es transformar texto generado por IA o con formato excesivamente rigido (markdown, vinetas, cursivas, guiones largos, cliches) en prosa turca natural y fluida, preservando integramente los hechos, cifras, fechas, nombres propios y negaciones del original. No es un modelo de proposito general, sino un especialista de "humanizacion" estilistica con un contrato de fidelidad estricto.

La variante publicada bajo este ID esta pensada para inferencia 100% en el navegador: se distribuye como un unico fichero ONNX cuantizado en 4 bits (`onnx/model_q4f16.onnx`, 1,52 GB) que funciona con Transformers.js v3 sobre WebGPU, de modo que el texto nunca abandona el dispositivo del usuario. El repositorio completo ocupa 3,2 GB e incluye tambien pesos en otros formatos.

Es relevante ahora porque cubre un nicho poco atendido (edicion de estilo en turco de bajos recursos) con un enfoque de despliegue en el borde (edge): un modelo de 1.700 millones de parametros que cabe en un navegador y ofrece una calidad de reescritura medida con evaluacion automatica por LLM juez. El autor mantiene ademas una variante de mayor capacidad, `humanizer-tr-8b`, dentro de una coleccion dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a ONNX |
| Parametros totales | 1.700 millones (base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits block-32 simetrica (`MatMulNBits`), KV-cache en FP16, logits en FP32 |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero unico `model_q4f16.onnx`); repo de 3,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ha afinado para una tarea concreta de transferencia de estilo y edicion de texto. La exportacion a ONNX emplea cuantizacion de 4 bits por bloques de 32 (`MatMulNBits` simetrica), con cache KV en FP16 y logits en FP32; el resultado es un unico fichero de 1,52 GB optimizado para ejecucion en WebGPU mediante Transformers.js v3, y tambien compatible con ONNX Runtime en CPU y GPU.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El comportamiento se define principalmente mediante un system prompt en turco que instruye al modelo a conservar el 100% de hechos, numeros, fechas, nombres propios y negaciones, eliminar patrones de IA (encabezados markdown, negritas, listas, guiones largos, transiciones cliche) y devolver unicamente el texto reescrito, sin anadir informacion ni explicaciones. La evaluacion se realiza con un LLM juez (Qwen3.5-35B-A3B) sobre conjuntos retenidos de 60 muestras, con `max_new_tokens=1200` y `temperature=0.40`.

## Capacidades

- Reescritura editorial de texto turco: convierte vinetas y markdown en prosa continua y natural.
- Eliminacion de patrones de IA: encabezados, negritas, listas, guiones largos, emojis, hashtags y transiciones cliche.
- Preservacion estricta de fidelidad: mantiene cifras, fechas, nombres propios y negaciones (retencion de numeros del 99,3% en el split de desarrollo).
- Limpieza de formato: elimina markdown y emojis de publicaciones sociales sin alterar el contenido.
- Conversacional: soporta interaccion mediante prompt de sistema y generacion por streaming.
- Inferencia local en navegador con WebGPU (texto que no sale del dispositivo) y en servidor con ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Edicion de articulos generados por IA en redacciones turcas: el modelo reescribe borradores con formato markdown a prosa periodistica natural conservando cifras y nombres, ideal para publicar sin retoques manuales.
- Herramienta de escritura en el navegador: al ejecutarse en WebGPU del lado del cliente, permite integrar un boton de "humanizar" en editores web sin enviar el texto a un servidor, lo que facilita el cumplimiento de privacidad.
- Normalizacion de notas de prensa y comunicados: convierte listas de hechos y vinetas en parrafos fluidos manteniendo fechas, importes y negaciones, util para departamentos de comunicacion.
- Limpieza de publicaciones en redes sociales: elimina emojis, hashtags y formato excesivo de posts, devolviendo texto plano listo para otros canales o boletines.
- Preprocesado en pipelines de datos: como paso previo a la publicacion o al entrenamiento de otros modelos, estandariza el estilo de corpus turcos generados automaticamente.
- Prototipado rapido sin infraestructura GPU: al caber en un fichero ONNX de 1,52 GB, permite demos y pruebas de concepto en portatiles y entornos sin servidor dedicado.
- Localizacion editorial asistida: ayuda a equipos que producen contenido en turco a mantener un tono humano y coherente en textos derivados de plantillas.

## Benchmarks y rendimiento

Resultados publicados en la model card (60 muestras por split, `max_new_tokens=1200`, `temperature=0.40`, juez Qwen3.5-35B-A3B):

| Split (n=60) | Fidelidad | Turco | Humano | `all >= 4` | Fuga markdown | Puntuacion defectuosa | Bucles | Sim. E5 | Retencion numeros |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Held-out AI Dev | 4,88 | 4,58 | 4,40 | 80,0% | 0,0% | 0,0% | 0,0% | 0,980 | 99,3% |
| Trendyol LLM (no visto) | 4,72 | 4,48 | 4,33 | 78,3% | 0,0% | 0,0% | 1,7% | 0,987 | 97,7% |
| Ensayos markdown largos (no vistos) | 4,20 | 3,78 | 3,55 | 41,7% | 1,7% | 0,0% | 0,0% | 0,973 | 85,0% |
| Turco humano (n=40, identidad) | — | — | — | — | 0,0% | 0,0% | — | 0,998 | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con la cuantizacion 4-bit ONNX; el fichero pesa 1,52 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para navegador (integrada moderna o dedicada); en servidor, GPU con ONNX Runtime (por ejemplo T4, L4, A10, RTX 4090).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo reciente, e incluso en equipos integrados con WebGPU.
- Opciones de despliegue: Transformers.js v3 con WebGPU en navegador, ONNX Runtime (CPU/GPU) en servidor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ekremcet/humanizer-tr` | 1,7 B | no disponible | Humanizacion de turco, ONNX 4-bit | Apache 2.0 | Hugging Face |
| `ekremcet/humanizer-tr-8b` | 8 B (base no detallada) | no disponible | Humanizacion de turco de mayor capacidad | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | Modelo generalista multilingue | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en turco; no se ha validado su comportamiento en otros idiomas.
- Disenado para reescritura, no como asistente general: puede degradar tareas de razonamiento, codigo o matematicas.
- Riesgo de alucinacion o de alterar matices: aunque los benchmarks reportan alta fidelidad, en textos largos con markdown la retencion de numeros baja al 85% y solo el 41,7% de las muestras alcanzan `all >= 4`.
- El rendimiento se ha medido con un LLM juez (Qwen3.5-35B-A3B) y muestras limitadas (60 por split), por lo que las metricas deben tomarse como indicativas.
- Depende de un system prompt concreto; usarlo sin ese prompt puede degradar la calidad y la fidelidad.
- No se documentan sesgos especificos, pero al derivar de Qwen3-1.7B puede heredar sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B.
- La inferencia en navegador requiere WebGPU; en equipos sin soporte habria que recurrir a ONNX Runtime en CPU, con mayor latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/humanizer-tr
- Variante de mayor capacidad: https://huggingface.co/ekremcet/humanizer-tr-8b
- Coleccion Turkish Humanizer: https://huggingface.co/collections/ekremcet/turkish-humanizer-6b179d7305ad3ac5f23b8cc0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
