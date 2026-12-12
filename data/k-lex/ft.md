# k-lex/ft

## Resumen

k-lex/ft es un repositorio de artefactos de despliegue para la aplicacion movil Pocketline, no un modelo entrenado desde cero. Contiene pesos del modelo base Qwen/Qwen3-0.6B convertidos al formato LiteRT-LM con cuantizacion int8, junto con dos adaptadores LoRA de rango 32 entrenados sobre las capas de atencion (q, k, v, o) para tareas concretas de la app: el parseo de notificaciones bancarias y un chat de asesoramiento financiero con contrato de salida fijo (advisor-v3).

El modelo base Qwen3-0.6B es un transformer denso de 0,6 mil millones de parametros desarrollado por Alibaba Qwen, con licencia Apache-2.0. Sobre el se aplican adaptadores LoRA empaquetados como ficheros .tflite que el motor Google LiteRT-LM v0.20.1 carga en el dispositivo. El repositorio no contiene datos de entrenamiento ni checkpoints intermedios: solo los ficheros finales que la app descarga, verifica por tamano y SHA-256, y ejecuta localmente en el telefono.

La relevancia de esta ficha es acotada: no documenta un modelo nuevo con capacidades generales, sino un ejemplo de pipeline de inferencia on-device con adaptadores intercambiables sobre un LLM pequeno. Los datos de calidad publicados son preliminares (medidos en un Mac, no en telefono) y el modelo esta pensado exclusivamente para las dos tareas de la app Pocketline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptadores LoRA sobre atencion (q, k, v, o) |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); rango LoRA 32 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (base push) y 2048 tokens KV cache (variante advisor; entrada hasta 1792, salida hasta 256) |
| Tipos de cuantizacion | int8 en pesos (sufijo wi8); adaptadores LoRA en .tflite |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .litertlm (LiteRT-LM) y .lora.tflite (adaptadores) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer denso de la familia Qwen3. Sobre el se anaden adaptadores LoRA de rango 32 aplicados unicamente a las proyecciones de atencion (query, key, value y output), sin tocar las capas MLP ni las de embedding. Los pesos base se cuantizan a int8 y se empaquetan en formato .litertlm para el motor LiteRT-LM v0.20.1 de Google, orientado a inferencia en dispositivos moviles.

El repositorio no documenta el dataset de entrenamiento de los adaptadores, el numero de tokens utilizados ni si hubo RLHF o DPO. Solo se indica que el adaptador advisor-v3 corresponde al experimento exp-017, paso 1046, y que fue entrenado para el contrato advisor-v3 de la app (importes tal como se dicen, mes del plan nombrado, campo last_call). El adaptador push-2026-12-08 se destina al parseo de notificaciones bancarias. No se especifica composicion del dataset ni innovaciones tecnicas adicionales mas alla del uso de LoRA sobre atencion y la cuantizacion int8 para despliegue movil.

## Capacidades

- Generacion de texto y razonamiento basico heredados de Qwen3-0.6B, limitados por el tamano del modelo.
- Parseo estructurado de notificaciones bancarias mediante el adaptador push-2026-12-08.
- Chat de asesoramiento con contrato de salida fijo (advisor-v3): importes literales, mes del plan y campo last_call.
- Carga de adaptadores LoRA intercambiables sobre un mismo base en el dispositivo.
- Ejecucion on-device con verificacion de integridad (tamano y SHA-256) por parte de la app.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Parseo de notificaciones bancarias en el telefono: el adaptador push-2026-12-08 extrae importes y conceptos de las notificaciones push sin enviar datos a un servidor, aprovechando la inferencia local con pesos int8.
- Chat de asesoramiento financiero dentro de la app: el adaptador advisor-v3 genera respuestas con el contrato fijo (importes tal como se dicen, mes del plan, last_call) sobre la variante con KV cache de 2048 tokens.
- Procesamiento offline de datos sensibles: al ejecutarse en el dispositivo con LiteRT-LM, el modelo permite tratar informacion financiera personal sin salida a red.
- Prototipado de adaptadores LoRA sobre LLM pequenos: el repositorio sirve como referencia de empaquetado .litertlm + .lora.tflite para integrar en apps moviles.
- Distribucion de artefactos con verificacion de integridad: el esquema de pin a commit con SHA-256 es reutilizable en pipelines de actualizacion de modelos en produccion movil.
- Evaluacion de latencia y calidad en movil: la variante con KV cache de 2048 tokens permite medir el equilibrio entre contexto y consumo de memoria en telefonos de gama media.

## Benchmarks y rendimiento

Los unicos datos publicados son de calidad del adaptador advisor-v3, medidos en un Mac y no en telefono:

| Metrica | Resultado |
|---|---|
| MLX greedy, conjunto de test advisor-v3 agrupado | 217/312 |
| MLX greedy, conjunto de desarrollo | 141/179 |
| LiteRT CPU en Mac, respuestas identicas a MLX sobre dev | 156/179 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las mediciones en telefono no se han realizado.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero base .litertlm ocupa 636.315.456 bytes (unos 636 MB) y cada adaptador .tflite 36.765.696 bytes (unos 37 MB); el consumo en memoria debe sumar el KV cache (1024 o 2048 tokens segun variante).
- GPU recomendadas: no aplica para el objetivo movil; la inferencia se ejecuta en CPU/NPU del telefono mediante LiteRT-LM.
- Cabe en GPU de consumo: si, dado el tamano del base (0,6B en int8), aunque el formato .litertlm esta pensado para movil, no para escritorio.
- Opciones de despliegue: Google LiteRT-LM v0.20.1 (unico motor documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las mediciones de calidad se hicieron en un Mac con MLX y LiteRT CPU, sin datos de rendimiento en telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| k-lex/ft (Qwen3-0.6B + LoRA) | 0,6B | 1024 / 2048 tokens | Apache-2.0 | .litertlm + .lora.tflite, LiteRT-LM |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | Apache-2.0 | safetensors, multiples motores |
| Alternativas on-device de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generalista: los adaptadores estan entrenados para dos tareas concretas de la app Pocketline (parseo de notificaciones y chat advisor-v3); su uso fuera de ese contrato probablemente degrade la calidad.
- Los datos de calidad son preliminares: medidos en un Mac con MLX y LiteRT CPU, sin validacion en telefono.
- El contexto es muy limitado (1024 o 2048 tokens), insuficiente para conversaciones largas o documentos extensos.
- Sesgos conocidos: no documentados; al derivar de Qwen3-0.6B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: presente, especialmente en un modelo de 0,6B; el contrato advisor-v3 intenta acotar la salida, pero no se documenta una tasa de error en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no documenta condiciones adicionales sobre los adaptadores ni sobre los datos de la app.
- Dependencia de un motor concreto: LiteRT-LM v0.20.1 y el formato .litertlm limitan la portabilidad a otros runtimes.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue fiable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/k-lex/ft
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Motor Google LiteRT-LM (referencia del autor, version v0.20.1): no disponible como enlace en la informacion proporcionada.
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
