# ChloeHayes111/gemma2-2b-ja-keigo-lora

## Resumen

gemma2-2b-ja-keigo-lora es un adaptador LoRA publicado por ChloeHayes111 que se aplica sobre el modelo base google/gemma-2-2b-it. Su proposito concreto es convertir frases en japones coloquial (casual) a una formulacion en keigo, el registro cortes de negocios del japones. Se trata, por tanto, de un ajuste fino especializado en una unica tarea linguistica de transformacion de estilo, no de un modelo generalista.

El modelo base, Gemma 2 2B instruct, es un transformer decoder-only de Google con 2.600 millones de parametros y una ventana de contexto de 8.192 tokens, entrenado sobre una mezcla multilingue de datos web, codigo y matematicas, con un post-entrenamiento orientado a instrucciones. El adaptador anade una capa de pesos de bajo rango (LoRA) que modifica el comportamiento de generacion del modelo base sin reentrenar sus pesos originales.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia MIT y con un unico dato de rendimiento reportado (eval loss de 0,81). Resulta util como ejemplo de ajuste fino ligero sobre un modelo pequeno para una tarea de normalizacion de registro linguistico, pero no dispone de evaluaciones publicas que permitan validar su calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only (Gemma 2) |
| Parametros totales | No disponible (el adaptador LoRA es de bajo rango; el modelo base tiene 2.600 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Gemma 2 2B soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (tarea especifica); el resto de idiomas del modelo base no se detalla |
| Licencia | MIT |
| Formato de pesos | Pesos PEFT/LoRA (libreria peft); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador se implementa con la libreria PEFT como un LoRA sobre google/gemma-2-2b-it. Esto implica que congela los pesos del modelo base e inyecta matrices de bajo rango en determinadas capas, de modo que la inferencia requiere cargar el modelo base completo (2.600 millones de parametros) mas el adaptador. La model card no detalla el rango del LoRA, las capas objetivo, la tasa de aprendizaje ni el numero de pasos de entrenamiento.

Respecto a los datos de entrenamiento, la unica informacion disponible es que el adaptador se entrena para convertir japones casual en keigo de negocios, y que reporta una eval loss de 0,81. No se especifica el tamano del dataset, su procedencia, la composicion de pares casual-keigo, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio ajuste LoRA.

## Capacidades

- Transformacion de registro: convierte frases en japones coloquial a keigo cortes de negocios.
- Generacion de texto en japones heredada del modelo base Gemma 2 2B instruct.
- Instruccion y seguimiento de prompts basicos, al estar construido sobre una variante instruct.
- No se documenta soporte de tool calling ni function calling especifico para este adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no detalladas; la tarea declarada es exclusivamente en japones.

## Casos de uso

- Normalizacion de correos corporativos: el adaptador reescribe mensajes internos en japones coloquial a un registro keigo adecuado para comunicacion con clientes o superiores.
- Atencion al cliente en japones: se puede aplicar como paso de post-procesado sobre respuestas generadas por un modelo mayor, elevando el registro antes de enviarlas al usuario final.
- Generacion de plantillas de negocio: convertir borradores informales en textos de presentacion, disculpas o solicitudes con el nivel de cortesia esperado en el entorno empresarial japones.
- Formacion linguistica interna: herramienta de apoyo para empleados no nativos que necesitan revisar el tono de sus mensajes antes de enviarlos.
- Localizacion de contenido: adaptar material traducido automaticamente al japones para que suene natural en contextos formales.
- Preprocesado en pipelines de documentacion: normalizar transcripciones o notas internas al registro formal antes de incorporarlas a bases de conocimiento corporativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es una eval loss de 0,81, que no es comparable directamente con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: al requerir el modelo base Gemma 2 2B (2.600 millones de parametros) mas el adaptador, la inferencia en fp16 ronda los 5-6 GB; en cuantizacion de 4 bits puede situarse en torno a 2-3 GB, aunque el adaptador no documenta cuantizaciones probadas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para fp16; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: transformers con peft para cargar el adaptador; llama.cpp u Ollama requeririan fusionar y convertir el adaptador a GGUF, paso no documentado por el autor; vLLM y TGI son viables tras fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma2-2b-ja-keigo-lora | Adaptador sobre 2.600 M | No disponible (base: 8.192) | Conversion a keigo | MIT | Hugging Face (0 descargas) |
| google/gemma-2-2b-it | 2.600 M | 8.192 | Instrucciones generales | Gemma Terms of Use | Hugging Face (ampliamente usado) |
| Adaptadores de estilo japones en PEFT | Variable | Depende del base | Normalizacion de registro | Variable | No disponible |

No se dispone de informacion sobre adaptadores equivalentes de keigo con los que comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste de estilo, puede reproducir sesgos de cortesia y genero presentes en los datos de entrenamiento.
- Riesgo de alucinacion: heredado del modelo base; al reescribir frases puede alterar el contenido semantico original si el prompt no esta bien acotado.
- Limitaciones de contexto o idioma: la tarea declarada es solo en japones; el comportamiento en otros idiomas no esta evaluado.
- Restricciones de licencia: el adaptador se publica bajo MIT, pero el modelo base Gemma 2 se rige por los Gemma Terms of Use, que deben respetarse en uso comercial.
- Caveat de produccion: con cero descargas y sin evaluaciones publicas, no hay evidencia externa de calidad; conviene validar el adaptador con un conjunto propio antes de desplegarlo.
- El unico metrica reportada (eval loss 0,81) no permite inferir calidad en tareas reales de reescritura.

## Enlaces

- Hugging Face: https://huggingface.co/ChloeHayes111/gemma2-2b-ja-keigo-lora
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Libreria PEFT: https://github.com/huggingface/peft
