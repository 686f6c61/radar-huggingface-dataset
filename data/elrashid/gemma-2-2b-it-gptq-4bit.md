# elrashid/gemma-2-2b-it-GPTQ-4bit

## Resumen

`elrashid/gemma-2-2b-it-GPTQ-4bit` es una cuantizacion GPTQ de 4 bits del modelo instruct `google/gemma-2-2b-it`, publicado por el usuario elrashid. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos para reducir el espacio en disco y la memoria necesaria en inferencia, manteniendo la licencia Gemma del modelo original. El repositorio ocupa 2,3 GB y contiene 2.614.341.888 parametros en formato safetensors cuantizado.

Gemma 2 es la familia de modelos abiertos de Google DeepMind, disenada para cargas de trabajo de generacion de texto y conversacion. La variante de 2B es la mas pequena de la segunda generacion y esta pensada para despliegues con recursos limitados, incluyendo GPU de consumo. Esta version cuantizada busca facilitar ese despliegue reduciendo el peso del checkpoint a aproximadamente una cuarta parte del original en precision completa.

La relevancia de esta ficha es practica: permite evaluar si una cuantizacion GPTQ de 4 bits de Gemma 2 2B IT es adecuada para un pipeline concreto. La model card es muy escueta y no aporta datos de rendimiento, benchmarks ni evaluaciones de degradacion por cuantizacion, por lo que buena parte de las especificaciones tecnicas se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), pesos cuantizados con GPTQ |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 2B IT soporta 8.192 tokens) |
| Tipos de cuantizacion | GPTQ de 4 bits, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | safetensors (cuantizado GPTQ) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-2-2b-it` es un transformer decoder-only de la familia Gemma 2, afinado para instrucciones. Esta publicacion no entrena nada: aplica cuantizacion post-entrenamiento con GPTQModel 7.12.2 sobre torch 2.13.0 y transformers 5.20.2, con group size 128 y calibracion sobre el corpus `allenai/c4` en la revision `1588ec454efa1a09f29cd18ddd04fe05fc8653a2`, semilla 0. El autor incluye un fichero `calibration_record.txt` con el numero de piezas de calibracion y la hora de la cuantizacion.

No se detallan en la informacion disponible los datos de preentrenamiento del modelo base (numero de tokens, composicion del dataset) ni las etapas de RLHF o DPO aplicadas por Google. Tampoco se documentan innovaciones de decodificacion especulativa ni cambios de atencion introducidos por la cuantizacion. La unica innovacion tecnica documentada es el propio proceso GPTQ con group size 128, que agrupa pesos en bloques para limitar el error de cuantizacion.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada del modelo base.
- Razonamiento basico y respuesta a preguntas de dominio general.
- Generacion de codigo y resolucion de problemas matematicos sencillos, segun las capacidades del modelo base.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Gemma 2.
- Capacidades multilingues: no documentadas en esta publicacion; dependen del modelo base.
- Tool calling y function calling: no documentado en esta publicacion.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta publicacion.
- Modo thinking, vision o audio: no disponible en esta variante.

## Casos de uso

- Prototipado local en portatil con GPU de consumo: la cuantizacion de 4 bits reduce el checkpoint a 2,3 GB, lo que permite cargar el modelo en GPUs con 8 GB o menos y probar flujos conversacionales sin infraestructura dedicada.
- Asistentes de texto embebidos en aplicaciones de escritorio: el tamano reducido facilita distribuir el modelo junto con la aplicacion y ejecutar inferencia offline.
- Clasificacion y etiquetado de texto por lotes: usar el modelo para tareas de extraccion o categorizacion en pipelines donde el coste por token importa y la precision extrema no es critica.
- Generacion de borradores y resumenes en herramientas internas: adecuado para resumir documentos cortos o redactar respuestas base que luego revisa un humano.
- Chat de soporte de baja complejidad: respuestas a preguntas frecuentes con contexto limitado, siempre con supervision y fallback a un modelo mayor.
- Evaluacion comparativa de cuantizaciones: servir como referencia para medir la degradacion de GPTQ 4 bits frente al checkpoint original en tareas concretas antes de adoptarlo en produccion.
- Educacion e investigacion: experimentos de ajuste fino ligero o de evaluacion de sesgos sobre un modelo pequeno y de licencia abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones de perplejidad tras la cuantizacion, por lo que no es posible cuantificar la degradacion respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3,5 GB para los pesos de 4 bits mas overhead de activaciones y cache KV; el valor exacto depende de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque las de gama alta quedan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: vLLM y TGI para GPTQ, AutoGPTQ, GPTQModel y transformers con kernels GPTQ; llama.cpp y Ollama solo si se convierte a GGUF, ya que no cargan safetensors GPTQ directamente.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| elrashid/gemma-2-2b-it-GPTQ-4bit | 2,61 B | no disponible (base: 8.192) | Gemma | safetensors GPTQ 4 bits | Cuantizacion de terceros, sin benchmarks |
| google/gemma-2-2b-it | 2,61 B | 8.192 | Gemma | safetensors bf16 | Modelo base oficial, precision completa |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 | safetensors | Alternativa de tamano similar con licencia permisiva |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Llama 3.2 Community | safetensors | Menor y con contexto mucho mayor |

La comparacion de rendimiento entre estos modelos no esta disponible en la informacion proporcionada; no se han publicado metricas para la variante cuantizada.

## Limitaciones y advertencias

- La cuantizacion GPTQ de 4 bits introduce degradacion respecto al modelo en bf16; no se ha documentado su magnitud.
- Riesgo de alucinacion inherente a un modelo de 2B: no es fiable para tareas que exijan precision factual alta sin verificacion.
- La model card no documenta idiomas soportados ni evaluaciones multilingues; el comportamiento en castellano no esta verificado.
- La licencia Gemma impone condiciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Google antes de desplegar en produccion.
- El repositorio no tiene descargas ni likes y fue creado recientemente; no hay evidencia de uso en produccion ni de validacion por terceros.
- No se documenta soporte de tool calling, agentes ni plantilla de chat; el integrador debe aplicar manualmente el formato de Gemma 2.
- La calibracion se realizo sobre `allenai/c4`, un corpus web en ingles; el sesgo de calibracion puede afectar a otros dominios o idiomas.
- No se ofrecen garantias de mantenimiento ni actualizaciones del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/gemma-2-2b-it-GPTQ-4bit
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- GPTQModel: https://github.com/ModelCloud/GPTQModel
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
