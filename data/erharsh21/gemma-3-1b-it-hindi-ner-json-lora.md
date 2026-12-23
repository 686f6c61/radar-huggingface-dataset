# erharsh21/gemma-3-1b-it-hindi-ner-json-lora

## Resumen

`erharsh21/gemma-3-1b-it-hindi-ner-json-lora` es un adaptador LoRA para el modelo base `google/gemma-3-1b-it` (1.000 millones de parametros) especializado en reconocimiento de entidades nombradas (NER) en hindi con salida en JSON estricto. Lo desarrolla el usuario independiente erharsh21 y resuelve un problema muy concreto: extraer entidades de tipo PER (persona), ORG (organizacion) y LOC (localizacion) de frases en hindi devolviendo un objeto JSON valido, sin texto adicional ni bloques de codigo.

El adaptador se entrena sobre 15.000 filas limpiadas del split de entrenamiento en hindi del corpus naamapadam (ai4bharat/naamapadam), con un filtrado previo de ruido en las etiquetas y eliminacion de solapamientos con el split de test. Sobre el test humano de naamapadam (867 frases) alcanza un micro F1 de 0,755 con solo un 0,5% de JSON invalido, frente a 0,479 F1 y un 16,0% de JSON invalido del modelo base con prompt de 4 ejemplos. Es relevante porque demuestra que un adaptador de 13 millones de parametros entrenable en una T4 puede convertir un modelo generalista de 1B en un extractor estructurado fiable para una tarea y un idioma de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `google/gemma-3-1b-it`) |
| Parametros totales | 1.000 millones en el modelo base; 13,0 millones entrenables en el adaptador (r=16, alpha=32, dropout 0,05 en q/k/v/o/gate/up/down) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length de 320 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador LoRA PEFT; tamano del repo 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-1b-it`, un transformer decoder-only de 1.000 millones de parametros (cargado en la practica desde la copia sin gate `unsloth/gemma-3-1b-it`, con pesos identicos). El metodo es LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down, lo que da 13,0 millones de parametros entrenables. La perdida es entropia cruzada calculada unicamente sobre los tokens de la respuesta, de modo que el modelo aprende a producir el JSON y no a reconstruir el prompt.

Los datos proceden de `erharsh21/naamapadam-hi-ner-json-clean`: 15.000 filas muestreadas de 793.185 filas que superaron las reglas de filtrado de ruido de etiquetas, tras eliminar cualquier fila de entrenamiento que solapara con el split de test (de forma exacta o como casi duplicado). El entrenamiento fue de 1 epoca (933 pasos), AdamW con lr 2e-4, scheduler coseno con 3% de warm-up, batch efectivo 16 y longitud maxima de 320 tokens, en fp32 sobre una unica NVIDIA T4 con gradient checkpointing (77 minutos, pico de 8,05 GB). El checkpoint final es el paso 900 de 933, seleccionado por F1 estricto sobre 300 filas de validacion sin solapamiento con test. El repositorio incluye ademas una segunda semilla (`runs/filtered_s1234`), una ablacion con etiquetas originales sin filtrar (`runs/unfiltered_s42`) y un control posterior con orden de batches aleatorio (`runs/filtered_s42_nogroup`).

## Capacidades

- Extraccion de entidades nombradas en hindi con tipos PER, ORG y LOC.
- Salida en JSON estricto con el esquema `{"entities": [{"text": "...", "type": "PER"}]}` y `{"entities": []}` cuando no hay entidades.
- Copia literal del texto de la entidad tal como aparece en la frase (sin normalizacion ni traduccion).
- Generacion de texto condicionada a una unica instruccion zero-shot; el prompt de entrenamiento debe reproducirse exactamente.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido (el adaptador esta entrenado solo para la tarea NER).
- Capacidad multilingue limitada al hindi; el modelo base es multilingue, pero el adaptador solo se ha entrenado en hindi.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el adaptador convierte cada frase en un JSON con personas, organizaciones y lugares, listo para indexar en una base de datos o en un motor de busqueda.
- Construccion de grafos de conocimiento: al procesar corpus hindi frase a frase se obtienen menciones normalizadas (NFC, sin caracteres de ancho cero, espacios colapsados) que se pueden agregar por entidad y tipo.
- Enriquecimiento de pipelines de datos para entrenamiento: etiquetado automatico de entidades en grandes volumenes de texto hindi para alimentar modelos de NER supervisados o sistemas de recuperacion.
- Analisis de medios y monitorizacion: deteccion de menciones de personas y organizaciones en noticias hindi para seguimiento de temas o alertas.
- Preprocesado para sistemas de traduccion o resumen: marcar entidades antes de traducir permite preservar nombres propios y toponimos.
- Anonimizacion y cumplimiento: localizar nombres de personas en documentos hindi para redactarlos antes de compartir datos.
- Prototipado en entornos con recursos limitados: el adaptador corre en una unica GPU consumer (el entrenamiento cupo en una T4 con 8 GB de pico) y se integra con `transformers` y `peft` en pocas lineas.

## Benchmarks y rendimiento

Evaluacion sobre el split de test humano de naamapadam `hi` (867 frases), con parseo estricto de JSON y coincidencia exacta sobre (texto normalizado, tipo) por frase:

| Sistema | JSON invalido | Precision | Recall | Micro F1 [IC 95% bootstrap] | PER | ORG | LOC |
|---|---|---|---|---|---|---|---|
| gemma-3-1b-it, prompt 4-shot sin fine-tuning | 16,0% | 0,463 | 0,496 | 0,479 [0,453; 0,505] | 0,568 | 0,371 | 0,457 |
| Este adaptador (datos limpios, semilla 42) | 0,5% | 0,737 | 0,775 | 0,755 [0,729; 0,781] | 0,788 | 0,678 | 0,782 |
| `runs/filtered_s1234` (mismos datos, semilla 1234) | 0,4% | 0,735 | 0,780 | 0,757 [0,735; 0,779] | 0,797 | 0,679 | 0,775 |
| `runs/unfiltered_s42` (etiquetas ruidosas, ablacion) | 0,2% | 0,724 | 0,758 | 0,741 [0,717; 0,764] | 0,765 | 0,665 | 0,777 |
| `runs/filtered_s42_nogroup` (control, orden aleatorio) | 0,2% | 0,747 | 0,798 | 0,771 [0,749; 0,793] | 0,812 | 0,690 | 0,792 |

La mejora sobre el modelo base con prompt 4-shot es de +0,276 F1 (IC 95% bootstrap emparejado [+0,244; +0,307]). El filtrado de ruido de etiquetas aporta +0,014 F1 frente a la ablacion sin filtrar (0,755 frente a 0,741). El control con orden de batches aleatorio obtiene 0,771 F1 (+0,016, IC 95% [-0,005; +0,037]), pero no se eligio como adaptador principal porque se ejecuto despues de conocer las puntuaciones de test.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp32 ronda los 4 GB de pesos; en bf16/fp16 unos 2 GB; con cuantizacion de 4 bits por debajo de 1,5 GB. El adaptador anade aproximadamente 0,2 GB en el repositorio (13 millones de parametros entrenables).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16/bf16; el entrenamiento se realizo en una NVIDIA T4 con pico de 8,05 GB en fp32.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el adaptador), vLLM y llama.cpp/Ollama para el modelo base fusionado en GGUF; TGI no esta documentado para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento de 933 pasos con batch efectivo 16 tardo 77 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 NER hindi (naamapadam test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (gemma-3-1b-it + LoRA) | 1B + 13M | no disponible | 0,755 | gemma | Hugging Face (47 descargas, 0 likes) |
| gemma-3-1b-it con prompt 4-shot | 1B | no disponible | 0,479 | gemma | Hugging Face |
| Adaptador con orden de batches aleatorio (`runs/filtered_s42_nogroup`) | 1B + 13M | no disponible | 0,771 | gemma | Incluido en el mismo repo |
| Modelos NER hindi clasicos (p. ej. basados en XLM-R o MuRIL) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos NER en hindi en la informacion proporcionada; la unica comparacion documentada es frente al modelo base sin fine-tuning y frente a las variantes del propio autor.

## Limitaciones y advertencias

- Aproximadamente el 25% de los desacuerdos restantes con el gold en una muestra revisada a mano corresponden a errores del gold o a convenciones discutibles.
- Entre los errores claros del modelo destacan: etiquetar sustantivos genericos o titulos (por ejemplo, terminos como "primer ministro" o "escuela"), omitir parte de un nombre largo y mantener titulos religiosos dentro de los spans de PER.
- Las listas muy largas de nombres pueden alcanzar el limite de 256 tokens de generacion y producir JSON truncado; se recomienda usar `max_new_tokens=512`.
- Las etiquetas de entrenamiento proceden de una proyeccion automatica desde el ingles y siguen conteniendo ruido.
- El prompt debe ser exactamente el de entrenamiento (zero-shot, un unico turno de usuario); variaciones en la instruccion pueden degradar la salida.
- La licencia `gemma` impone las Gemma Terms of Use, con restricciones de uso comercial y requisitos de atribucion que deben revisarse antes de desplegar en produccion.
- El adaptador solo cubre hindi y solo los tipos PER, ORG y LOC; no es un modelo generalista.
- El repositorio tiene un uso muy bajo (47 descargas, 0 likes) y no cuenta con validacion de la comunidad.
- El modelo base `google/gemma-3-1b-it` requiere aceptar la licencia en Hugging Face; el autor sugiere usar la copia sin gate `unsloth/gemma-3-1b-it` con pesos identicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erharsh21/gemma-3-1b-it-hindi-ner-json-lora
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Copia sin gate del modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/erharsh21/naamapadam-hi-ner-json-clean
- Dataset original naamapadam: https://huggingface.co/datasets/ai4bharat/naamapadam
- Codigo, informe y resultados: https://github.com/erharsh2104/hindi-ner-json
- Paper de naamapadam: https://arxiv.org/abs/2212.10168
