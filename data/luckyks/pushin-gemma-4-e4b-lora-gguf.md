# LuckyKS/pushin-gemma-4-e4b-lora-GGUF

## Resumen

Pushin Gemma 4 E4B LoRA GGUF es un adaptador LoRA de rango 8 publicado por LuckyKS (35 MB) que se aplica sobre el modelo base google/gemma-4-E4B-it. Su proposito es ensenar al modelo a convertir peticiones cotidianas en lenguaje natural (por ejemplo, "dentista el martes a las 3, luego dos horas de quimica") en el JSON que consume el planificador de Pushin, un calendario que ejecuta el modelo de lenguaje en local.

El adaptador esta pensado exclusivamente como componente de Pushin: la aplicacion lo descarga y lo activa de forma automatica cuando el usuario elige "Pushin Gemma 4 E4B" en la lista de modelos. No esta concebido como modelo de chat general y, segun el autor, para conversacion abierta rinde mejor el modelo base sin el LoRA.

Su relevancia actual es practica: demuestra un patron de especializacion muy ligero (35 MB) sobre un modelo pequeno con cuantizacion QAT, distribuido en GGUF para llama.cpp, que habilita una funcion concreta (extraccion de eventos a esquema JSON) en un dispositivo de consumo sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre google/gemma-4-E4B-it (arquitectura del modelo base no detallada en la informacion disponible) |
| Parametros totales | No disponible para el adaptador; rango 8 LoRA. Los parametros del modelo base no se detallan en la informacion proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LoRA en GGUF para llama.cpp; el modelo base se usa en Q4_K_XL (UD-Q4_K_XL) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (enlace a licencia de Gemma 4) |
| Formato de pesos | GGUF |
| Tamano del repo | 0.0 GB (adaptador de 35 MB segun la model card) |
| Libreria | gguf / llama.cpp |
| Modelo base | google/gemma-4-E4B-it |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 8 entrenado durante 3 epochs sobre 2.367 peticiones de ejemplo. Los datos son sinteticos: las respuestas las genero Gemma 4 12B y fueron validadas con las reglas propias de Pushin. No se indica si hubo RLHF, DPO ni otras tecnicas de alineacion adicionales.

El adaptador se aplica sobre la variante cuantizada con QAT `gemma-4-E4B-it-qat-UD-Q4_K_XL.gguf` de unsloth, y se sirve con `llama-server` mediante la bandera `--lora`, activandose por peticion con `"lora": [{"id": 0, "scale": 1.0}]` en el cuerpo de la solicitud. El autor recomienda usar escala 0.0 para cualquier peticion que no pida el esquema cotidiano de Pushin (chat abierto o gestion de jornadas densas).

## Capacidades

- Conversion de peticiones en lenguaje natural a JSON conforme al esquema "everyday" del planificador de Pushin.
- Extraccion de eventos con fecha, hora y duracion a partir de mensajes cotidianos.
- Activacion y desactivacion selectiva del adaptador por peticion (escala LoRA 1.0 o 0.0) en llama.cpp.
- No es un modelo de chat general: el autor indica que para conversacion abierta funciona mejor el modelo base sin el LoRA.
- Capacidades de generacion de texto, razonamiento, codigo o multimodalidad del modelo base no detalladas en la informacion disponible para este adaptador.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible para el adaptador.

## Casos de uso

- Creacion rapida de eventos en Pushin: el LoRA transforma una frase como "dentista el martes a las 3, luego dos horas de quimica" en el JSON que lee el planificador, evitando que el usuario rellene formularios. Es su proposito principal.
- Integracion como paso de extraccion estructurada en la aplicacion de calendario: Pushin descarga el GGUF y lo aplica automaticamente con `llama-server` cuando el usuario selecciona el modelo, con la escala activada solo en las peticiones que piden el esquema.
- Prototipado de especializacion ligera: sirve como referencia para evaluar cuanto rinde un LoRA de rango 8 y 35 MB entrenado con 2.367 ejemplos sinteticos generados por un modelo mayor y filtrados con reglas.
- Despliegue en local de un parser de peticiones cotidianas: al ejecutarse sobre un modelo cuantizado Q4_K_XL en llama.cpp, el conjunto es adecuado para equipos de consumo sin GPU dedicada, aunque no hay datos de latencia o VRAM publicados.
- Generacion de datos de entrenamiento y pruebas de regresion del planificador: los benchmarks del autor (bateria de 58 casos y mensajes reales) sirven como plantilla para evaluar cambios de esquema o de prompts en el pipeline.
- Alternancia modelo base / adaptador en una misma instancia de llama-server: permite atender peticiones de esquema (escala 1.0) y chat abierto (escala 0.0) sin cargar dos modelos distintos.

## Benchmarks y rendimiento

Pruebas propias de Pushin, ejecutadas a traves del codigo de la aplicacion, una sola pasada por prueba:

| Prueba | Resultado |
|---|---|
| Everyday requests | 511 de 513 |
| Battery | 58 de 58 |
| Real-world messages | 12 de 12 |
| Medios nuevos no usados durante la construccion | 26 de 35 |

Estos resultados corresponden al modelo junto con las reglas de Pushin, que corrigen parte de sus errores. Las reglas se escribieron teniendo en cuenta la prueba "everyday", por lo que el autor senala que los mensajes nuevos (26 de 35) son la referencia mas fiable de uso diario. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: no disponible. El adaptador pesa 35 MB; el requerimiento real lo determina el modelo base gemma-4-E4B-it con cuantizacion Q4_K_XL, cuyo consumo exacto no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; el autor no publica datos de memoria. El uso previsto es llama.cpp en el propio ordenador del usuario, lo que sugiere ejecucion en CPU o GPU de gama consumer, pero sin cifras confirmadas.
- Opciones de despliegue: `llama-server` de llama.cpp con `-m gemma-4-E4B-it-qat-UD-Q4_K_XL.gguf --lora pushin-gemma-4-e4b-everyday-lora.gguf --jinja`. No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LuckyKS/pushin-gemma-4-e4b-lora-GGUF | LoRA GGUF sobre gemma-4-E4B-it | 35 MB (adaptador) | No disponible | Apache 2.0 | Especializado en el esquema JSON de Pushin; 511/513 en pruebas propias |
| unsloth/gemma-4-E4B-it-qat-GGUF | Modelo base cuantizado QAT en GGUF | No disponible | No disponible | No disponible en la informacion | Modelo base sobre el que se aplica el LoRA; se usa sin adaptador para chat abierto |
| google/gemma-4-E4B-it | Modelo base instruct | No disponible | No disponible | No disponible en la informacion | Modelo de referencia al que se anade el adaptador |

No se dispone de datos suficientes para comparar el adaptador con otras alternativas de la misma categoria (parsers de lenguaje natural a JSON o LoRA para extraccion estructurada).

## Limitaciones y advertencias

- El adaptador no es un modelo de chat general: fuera del esquema "everyday" de Pushin debe usarse con escala 0.0, segun el propio autor.
- Los datos de entrenamiento son sinteticos (2.367 peticiones) y las respuestas proceden de Gemma 4 12B filtradas con reglas de Pushin, lo que puede introducir sesgos hacia el estilo y el esquema de esos datos.
- Riesgo de alucinacion y errores de parseo: en mensajes nuevos no usados durante el entrenamiento el resultado fue de 26 de 35; los resultados altos en "everyday" y "battery" estan influidos por reglas escritas con esa prueba en mente.
- No hay informacion sobre sesgos, idiomas soportados, contexto maximo ni restricciones de uso comercial mas alla de la licencia Apache 2.0 indicada en el repo y el enlace a la licencia de Gemma 4, que habria que revisar antes de uso comercial con el modelo base.
- El repositorio figura con tamano 0.0 GB y sin descargas ni likes en el momento de la consulta; no hay datos publicados de latencia, memoria ni rendimiento en produccion.
- El adaptador depende de una cuantizacion concreta del modelo base (Q4_K_XL con QAT de unsloth); otros GGUF del mismo modelo no han sido validados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LuckyKS/pushin-gemma-4-e4b-lora-GGUF
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-E4B-it
- Base cuantizada QAT (unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Repositorio de Pushin: https://github.com/Ilakkiyan/Pushin
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
