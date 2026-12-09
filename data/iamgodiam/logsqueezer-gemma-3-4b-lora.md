# IAmGodIAm/logsqueezer-gemma-3-4b-lora

## Resumen

LogSqueezer es un adaptador LoRA sobre `google/gemma-3-4b-it` disenado especificamente para comprimir la salida de herramientas de desarrollo (pytest, builds, logs JSON y de terminal) preservando de forma literal cada linea de fallo. Dado un log bruto, el modelo devuelve un log comprimido acompanado de una seccion `MANIFEST` en JSON que enumera cada bloque elidido con su tipo, linea representativa, recuento exacto y clave de recuperacion. Lo desarrolla el usuario IAmGodIAm y se publica bajo los terminos de uso de Gemma.

El interes del modelo es acotado pero concreto: resuelve el problema de inflar el contexto de un agente o pipeline con logs verbosos sin perder la informacion critica de diagnostico. En la evaluacion congelada de 60 filas, el adaptador alcanza una preservacion de lineas de fallo de 1.0000 (261/261) frente a 0.0766 del modelo base, con una ratio de tokens de 0.2294 (menos de una cuarta parte del log original). El modelo base, sin ajuste, comprime mucho pero descarta casi todo el contenido relevante.

Se trata de un adaptador de 59,7 MB (LoRA r=16, alpha=32) que requiere cargar el modelo base Gemma 3 4B instruct. Es un artefacto de retrain: el adaptador original se perdio y esta version se reentreno desde la misma receta y datos, con verificacion independiente en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Gemma 3 4B instruct); task_type CAUSAL_LM |
| Parametros totales | Adaptador LoRA de 59.675.960 bytes; modelo base Gemma 3 4B (parametros totales del base no disponibles en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16, alpha 32 y dropout 0.05 sobre los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y MLP (`gate_proj`, `up_proj`, `down_proj`) de todas las capas del modelo de lenguaje de Gemma 3 4B, excluyendo el encoder visual. Se entreno con PEFT 0.22.0 mediante SFT supervisado: 2 epocas, learning rate 2e-4 con schedule coseno, warmup de 1 paso, batch efectivo de 16 (4x4) y longitud maxima de 3072 tokens sin packing. El checkpoint publicado corresponde al paso 36.

Los datos de entrenamiento son sinteticos y generados por plantillas: 300 filas en el split SFT y 60 filas en el de evaluacion, publicadas como `IAmGodIAm/logsqueezer-sft`. No se menciona uso de RLHF ni DPO. La innovacion principal no es arquitectonica sino de objetivo: el modelo aprende a emitir un formato estructurado con log comprimido mas un manifiesto JSON recuperable, manteniendo intactas las lineas de fallo. La evaluacion se realizo con temperatura 0.2 sobre semillas 617, 618 y 619, con verificacion por recuento independiente y reejecucion en GPU por un tercero (Chamberlain), que reprodujo las metricas congeladas con delta de 0.00 pp en preservacion y ratio de tokens.

## Capacidades

- Compresion de logs de herramientas con preservacion literal de lineas de fallo (pytest, builds, JSON, terminal).
- Generacion de una seccion `MANIFEST` en JSON con tipo de bloque, linea representativa, recuento exacto y clave de recuperacion.
- Formato de salida estructurado y recuperable (bloques elididos reconstruibles a partir del manifiesto).
- Compresion agresiva manteniendo informacion de diagnostico: ratio medio de 0.2294 sobre logs brutos.
- Capacidades heredadas del modelo base Gemma 3 4B instruct (generacion de texto, instrucciones), aunque el ajuste esta especializado en la tarea de compresion.
- Soporte de tool calling, agentes o vision: no documentado para el adaptador; heredado del base pero no evaluado.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Reduccion de contexto en agentes de codigo: antes de inyectar la salida de pytest o de un build en el prompt de un agente, el adaptador comprime el log a menos de una cuarta parte de sus tokens manteniendo todas las lineas de fallo, lo que libera ventana de contexto para razonamiento adicional.
- Triaje de CI/CD: en un pipeline que falla, el modelo condensa el log de build en un resumen con manifiesto recuperable, permitiendo al ingeniero ver las lineas de error exactas sin descargar el log completo.
- Analisis de logs JSON y de terminal: comprime salidas estructuradas o ruidosas de herramientas (linters, test runners, scripts) preservando los mensajes de error y las trazas relevantes.
- Alimentacion de sistemas de alertas: el log comprimido y su manifiesto pueden enviarse a un sistema de notificacion o a un LLM mayor con menos coste de tokens, manteniendo la trazabilidad via claves de recuperacion.
- Recuperacion selectiva de bloques: el manifiesto permite reconstruir bloques elididos bajo demanda, util para auditoria o para pedir el detalle completo solo cuando es necesario.
- Preprocesado en pipelines de evaluacion de modelos: util como etapa de normalizacion de logs antes de tareas de clasificacion de fallos o generacion de informes tecnicos.

## Benchmarks y rendimiento

Evaluacion congelada de 60 filas (20 pytest, 20 build, 20 fixtures JSON/terminal; 261 lineas de fallo por semilla), temperatura 0.2, semillas 617/618/619:

| Run | Preservacion | Ratio de tokens | Anomalia | Manifiesto | Invalidos | Preservacion total |
|---|---|---|---|---|---|---|
| Base (`google/gemma-3-4b-it`), media | 0.0766 (20/261) | 0.3821 | 0.0000 | 0.0000 | 0 | 0.0000 |
| Ajustado, semilla 617 | 1.0000 (261/261) | 0.2294 | 1.0000 | 0.7917 | 0 | 1.0000 |
| Ajustado, semilla 618 | 1.0000 (261/261) | 0.2294 | 1.0000 | 0.8000 | 0 | 1.0000 |
| Ajustado, semilla 619 | 1.0000 (261/261) | 0.2294 | 1.0000 | 0.7500 | 0 | 1.0000 |
| Ajustado, media | 1.0000 | 0.2294 | 1.0000 | 0.7806 | 0 | 1.0000 |
| Delta vs base medido | +0.9234 | -0.1527 | +1.0000 | +0.7806 | — | +1.0000 |

Umbral congelado: preservacion de lineas de fallo >= 0.98 y ratio de tokens <= 0.50. Veredicto: PASS. La reejecucion independiente en GPU (Chamberlain) reprodujo preservacion 1.0000 (delta 0.00 pp) y ratio 0.2294 (delta 0.00 pp; media exacta 0.2294305 frente a 0.2293623, identica a 4 decimales). El manifiesto es el punto debil (0.7806; recuentos de "compiled" en build desviados en algunas fixtures), pero no esta sujeto a umbral.

## Requisitos de hardware

- VRAM estimada: el adaptador anade ~60 MB; el grueso corresponde al modelo base Gemma 3 4B. En fp16 el base requiere aproximadamente 8 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 4 bits cabe en GPUs de 6-8 GB.
- GPU recomendadas: A100, H100 o L40S para produccion con concurrencia; RTX 4090 o RTX 3090 para desarrollo y despliegue de una sola instancia.
- Cabe en GPU de consumo: si, el modelo base Gemma 3 4B cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y superiores; con cuantizacion de 4 bits en GPUs de 8 GB.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores PEFT/LoRA; llama.cpp u Ollama requiriendo fusion del adaptador en el base y conversion a GGUF; transformers + PEFT para inferencia directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LogSqueezer (este) | LoRA sobre Gemma 3 4B | No disponible | Compresion de logs con preservacion de fallos | Gemma Terms of Use | Hugging Face |
| Gemma 3 4B instruct (base) | 4B | No disponible en la informacion | Modelo generalista de instrucciones | Gemma Terms of Use | Hugging Face, Google |
| Alternativas especializadas en compresion de logs | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros adaptadores comparables de compresion de logs en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion sobre datos sinteticos generados por plantillas (N=60 por semilla), lo que limita la generalizacion a logs reales de produccion con formatos no vistos.
- El manifiesto JSON tiene una precision media de 0.7806: los recuentos de bloques de build ("compiled") pueden desviarse en algunas fixtures; no debe usarse como fuente de verdad exacta sin verificacion.
- El adaptador solo modifica el modelo de lenguaje; no se ajusto el encoder visual de Gemma 3, por lo que las capacidades de vision no se beneficiaron del entrenamiento.
- El adaptador original se perdio; esta version es un retrain con distinto SHA256. Los numeros publicados corresponden al artefacto reentrenado, no al original.
- Sujeto a las restricciones de uso de la seccion 3.2 de los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial esta permitido bajo esos terminos pero con las restricciones indicadas.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de logs de herramientas.
- Riesgo de alucinacion en el manifiesto y en la reconstruccion de bloques: conviene validar la salida estructurada antes de usarla en automatizaciones.
- El modelo esta especializado en una unica tarea; no es adecuado como modelo generalista.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/IAmGodIAm/logsqueezer-gemma-3-4b-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/IAmGodIAm/logsqueezer-sft
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
