# kspviswaphd/anamika-0.6b-gguf

## Resumen

anamika-0.6b-gguf es la distribucion en formato GGUF del modelo bytebanyan/anamika-0.6b, un modelo de 0,6 mil millones de parametros especializado en la eliminacion de informacion personal identificable (PII) de textos. Lo desarrolla Viswa Kumar (ByteBanyan) partiendo de Qwen/Qwen3-0.6B mediante un adaptador LoRA fusionado en fp16 y posteriormente cuantizado. Su tarea no es clasificar ni marcar PII, sino reescribir el pasaje completo eliminando los identificadores y devolviendo la prosa restante intacta, cubriendo 55 categorias de datos personales.

El modelo aborda un problema concreto de cumplimiento y privacidad: la desidentificacion de textos clinicos y prosa general antes de su almacenamiento, comparticion o uso en pipelines de datos. Frente a aproximaciones basadas en reglas o en modelos NER, aqui se plantea un enfoque generativo de reescritura que preserva la estructura del texto eliminando los valores sensibles, con un tamano lo bastante reducido como para ejecutarse en hardware de consumo.

La relevancia actual del artefacto publicado reside en su empaquetado GGUF (Q8_0 y Q4_K_M) y en la publicacion de metricas medidas sobre los bytes efectivamente distribuidos, con tasas de fuga del 0,10% (Q8_0) y 0,17% (Q4_K_M) en el conjunto clinico de evaluacion. La licencia Apache-2.0 y la compatibilidad con llama.cpp y Ollama facilitan su despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), adaptador LoRA fusionado sobre Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en el harness de evaluacion (`-c 32768`); el ejemplo de uso recomienda 4.096 |
| Tipos de cuantizacion | Q8_0 (639 MB) y Q4_K_M (397 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen3 de 0,6B parametros al que se le aplico un adaptador LoRA (checkpoint-624) entrenado para la tarea de reescritura desidentificadora. El adaptador se fusiono en fp16 y de ahi se derivaron ambas cuantizaciones GGUF, de modo que la unica diferencia entre los dos ficheros es la precision de los pesos. El entrenamiento empleo el dataset bytebanyan/anamika-corpus, que deriva de MultiCaRe y Nemotron-PII (ambos CC-BY-4.0).

La construccion del corpus define dos comportamientos distintos: la mitad clinica se genero anadiendo identificadores como oraciones completas, de forma que en el 99,1% de los casos clinicos de held-out la salida correcta es el pasaje con esa oracion eliminada; la mitad de prosa general se construyo insertando el identificador dentro de una oracion existente, lo que ensena el segundo movimiento: eliminar el valor y conservar la oracion. El adaptador se entreno con el modo thinking desactivado, y la model card advierte de que activarlo altera la distribucion de salida. Cada pasaje de entrenamiento contiene exactamente tres identificadores.

## Capacidades

- Reescritura desidentificadora de texto: elimina nombres, direcciones, telefonos y fax, correo electronico, identificadores gubernamentales y fiscales, cuentas bancarias, numeros de tarjeta, credenciales, cookies, direcciones IP y MAC.
- Eliminacion de atributos sensibles: religion, opinion politica, etnia y sexualidad, dentro de las 55 categorias cubiertas.
- Preservacion de la prosa: mantiene el significado y la estructura del texto restante, no solo borra valores.
- Manejo de texto clinico (informes de casos) y de prosa general.
- Contrato de prompt estricto: requiere un system prompt literal y devuelve unicamente el pasaje reescrito.
- Integracion con llama.cpp y Ollama mediante API compatible con OpenAI (`/v1/chat/completions`).
- No dispone de tool calling, capacidades de agente, vision, audio ni soporte multilingue mas alla del ingles.

## Casos de uso

- Desidentificacion de informes clinicos antes de archivarlos o compartirlos: el modelo elimina identificadores de pacientes en texto de casos clinicos, ambito donde la evaluacion reporta una tasa de fuga del 0,10% con Q8_0 sobre 2.503 filas y 7.066 spans plantados.
- Preprocesamiento de corpus para entrenamiento: limpiar PII de datasets de texto antes de usarlos en pipelines de ML, con Q4_K_M como opcion de bajo coste (397 MB) para procesamiento por lotes.
- Cumplimiento de privacidad en ingestion de datos: paso previo a almacenar tickets, formularios o registros en un data lake, eliminando credenciales, cuentas e identificadores fiscales.
- Anonimizacion de registros de soporte y documentacion: reescritura de transcripciones o notas donde aparecen correos, telefonos y direcciones, conservando la descripcion del problema.
- Enmascarado de datos en entornos de desarrollo: generar copias de textos de produccion sin datos personales para pruebas y demos.
- Filtro local en el borde: al caber en hardware de consumo y ejecutarse con llama.cpp u Ollama, permite desidentificar en la propia maquina sin enviar el texto a un servicio externo.
- Limpieza de conjuntos de datos de investigacion: eliminar atributos sensibles (religion, etnia, orientacion) de textos antes de su publicacion o analisis agregado.

## Benchmarks y rendimiento

Resultados medidos sobre los ficheros GGUF distribuidos. Decodificacion greedy (temperature 0, top_k 1), 200 tokens nuevos, parada en `<|im_end|>`, plantilla de chat en crudo con thinking desactivado. Harness: llama.cpp build 13112 (commit `0a59041a3`), Apple Metal sobre M2 Pro (GPU de 16 nucleos, 16 GB de memoria unificada), macOS 26.6.2, flags `-ngl 99 -np 8 -c 32768 -t 10 --no-webui`.

Conjunto clinico held-out (2.503 filas, 7.066 spans plantados):

| Cuantizacion | Tasa de fuga | Filas limpias | Fugas/spans | Token F1 | Retencion |
|---|---|---|---|---|---|
| Q8_0 | 0,10% | 99,7% | 7/7066 | 0,9223 | 85,54% |
| Q4_K_M | 0,17% | 99,6% | 12/7066 | 0,9222 | 85,54% |

Conjunto de prosa general held-out (300 filas, 893 spans plantados):

| Cuantizacion | Tasa de fuga | Filas limpias | Fugas/spans | Token F1 | Retencion |
|---|---|---|---|---|---|
| Q8_0 | 1,46% | 95,7% | 13/893 | 0,9506 | 91,31% |
| Q4_K_M | 1,57% | 95,7% | 14/893 | 0,9489 | 91,04% |

La tasa de fuga mide la proporcion de spans plantados que sobreviven literalmente; por si sola favorece a un modelo que lo borra todo, de ahi que se acompane de token F1 contra la reescritura de referencia y de retencion. El paso de Q8_0 a Q4_K_M cuesta 5 spans fugados en el conjunto clinico y 1 en el de prosa. En 300 filas de prosa, un unico valor fugado mueve la tasa 0,11 puntos, por lo que esa columna es gruesa. La clase mas debil en prosa general son los numeros de tarjeta: 4 de 53 al 7,5%; el resto por debajo del 5%.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4 GB para Q4_K_M y 0,65 GB para Q8_0 solo en pesos; anadir el espacio de contexto KV segun la ventana configurada.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060 12 GB, RTX 4060, RTX 4090) e incluso en equipos con memoria unificada como el M2 Pro de 16 GB usado en la evaluacion.
- GPU recomendadas: cualquiera con al menos 2-4 GB libres; no requiere A100 ni H100. El harness reportado es Apple Metal; los numeros de un entorno CUDA no son intercambiables con los publicados.
- Despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/bytebanyan/anamika-0.6b-gguf:Q8_0`), y cualquier runtime compatible con GGUF. La API es compatible con OpenAI.
- Latencia y throughput: no disponibles como cifras explicitas; el modelo es de 0,6B y el harness reportado usa `-np 8` para ocho peticiones en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anamika-0.6b-gguf | 0,6B | 32.768 (harness) | Reescritura desidentificadora generativa | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en la informacion | Modelo generalista | Apache-2.0 | HF |
| bytebanyan/anamika-0.6b (original) | 0,6B | No disponible en la informacion | Mismo modelo, pesos sin cuantizar | Apache-2.0 | HF |

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos alternativos de desidentificacion (por ejemplo, aproximaciones NER o basadas en reglas) que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Solo ingles; no cubre otros idiomas.
- No elimina el riesgo de inferencia: un pasaje puede perder todos los valores plantados y aun identificar a una persona por los detalles restantes. Nada en la evaluacion mide ese riesgo.
- La evaluacion se hizo sobre informes de casos clinicos y prosa general escrita por modelos; no toca correo real, chats, tickets ni formularios.
- Los pasajes de entrenamiento llevan exactamente tres identificadores cada uno; el texto real tiene muchos mas, distribuidos de forma irregular.
- El conjunto de evaluacion de prosa general es pequeno (300 filas, 893 spans) y la metrica de fuga es gruesa en esa escala.
- Las cifras cuentan solo valores plantados; la informacion identificativa no plantada no se mide.
- La reescritura de referencia usada para token F1 es salida de programa, no edicion humana.
- El system prompt es parte del contrato del modelo y debe usarse literalmente; alterarlo degrada el comportamiento.
- Debe mantenerse el modo thinking desactivado (`enable_thinking: false`); activarlo cambia la distribucion de salida.
- Clase mas debil: numeros de tarjeta en prosa general (7,5%).
- Licencia Apache-2.0, heredada de Qwen3-0.6B; los datos de entrenamiento derivan de MultiCaRe y Nemotron-PII (CC-BY-4.0), lo que conviene verificar para uso comercial.
- Modelo con 27 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kspviswaphd/anamika-0.6b-gguf
- Modelo original (pesos sin cuantizar): https://huggingface.co/bytebanyan/anamika-0.6b
- Version GGUF del autor original: https://huggingface.co/bytebanyan/anamika-0.6b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/bytebanyan/anamika-corpus
- MultiCaRe (origen de datos): https://huggingface.co/datasets/ByteBanyan/MultiCaRe (referencia en la model card)
- Nemotron-PII (origen de datos): no disponible como enlace directo en la informacion proporcionada
