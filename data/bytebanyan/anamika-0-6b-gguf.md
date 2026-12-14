# bytebanyan/anamika-0.6b-gguf

## Resumen

Anamika-0.6b-gguf es la distribucion en formato GGUF del modelo bytebanyan/anamika-0.6b, un modelo de 0,6 mil millones de parametros especializado en la eliminacion de informacion personal identificable (PII) de textos. Lo desarrolla Viswa Kumar bajo el sello bytebanyan y se construye sobre Qwen/Qwen3-0.6B mediante un adaptador LoRA fusionado en fp16 y posteriormente cuantizado. Resuelve un problema concreto: reescribir un pasaje para que ningun dato personal sobreviva, conservando el significado y la prosa, en lugar de limitarse a enmascarar o borrar valores.

El modelo cubre 55 categorias de informacion personal, desde nombres, direcciones, telefonos, correo electronico, identificadores fiscales y bancarios, hasta atributos sensibles como religion, ideologia politica, etnia o sexualidad. Esta pensado tanto para texto clinico como para prosa general, y su interes practico radica en que cabe en hardware modesto (397-639 MB segun cuantizacion) y se ejecuta con llama.cpp u Ollama, lo que facilita su despliegue en entornos con requisitos de privacidad estrictos.

La version GGUF mantiene el contrato de uso del modelo original: requiere un system prompt literal y la desactivacion del modo de razonamiento (enable_thinking a false). Su rendimiento medido sobre los propios bytes distribuidos muestra tasas de fuga del 0,10 % (Q8_0) y 0,17 % (Q4_K_M) en el conjunto clinico, con una retencion de prosa en torno al 85 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens en el harness de evaluacion; ejemplo de despliegue con 4.096 |
| Tipos de cuantizacion | Q8_0 (639 MB) y Q4_K_M (397 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos base en fp16 fusionados |
| Modelo base | Qwen/Qwen3-0.6B |
| Checkpoint del adaptador | checkpoint-624 |
| Dataset de entrenamiento | bytebanyan/anamika-corpus |
| Categorias de PII cubiertas | 55 |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, al que se le aplica un adaptador LoRA entrenado sobre el corpus bytebanyan/anamika-corpus. El checkpoint resultante (checkpoint-624) se fusiona en fp16 y se convierte a GGUF en dos cuantizaciones, Q8_0 y Q4_K_M, generadas desde los mismos pesos fusionados, por lo que la unica diferencia entre ambas es la cuantizacion. El entrenamiento se realizo con el modo de razonamiento desactivado, de ahi la exigencia de mantener enable_thinking a false en tiempo de inferencia.

El corpus de entrenamiento tiene una estructura particular que condiciona el comportamiento del modelo. La mitad clinica se construyo anadiendo identificadores como oraciones completas, de modo que en el 99,1 % de los casos clinicos de held-out la salida correcta consiste en el pasaje con esa oracion eliminada. La mitad de prosa general se construyo insertando el identificador dentro de una oracion existente, lo que ensena el segundo movimiento: eliminar el valor y conservar la oracion. Cada pasaje de entrenamiento contiene exactamente tres identificadores. Una innovacion destacable, y a la vez una dependencia critica, es que cada identificador llega precedido de su categoria (por ejemplo, "postcode 00123" o "ssn 000-00-0000"), etiqueta sobre la que el modelo hace clave: si se elimina, el modelo copia el pasaje sin cambios.

## Capacidades

- Reescritura de texto para eliminar informacion personal identificable conservando el significado y la prosa.
- Cobertura de 55 categorias de PII: nombres, direcciones, telefonos y fax, correo electronico, identificadores gubernamentales y fiscales, cuentas bancarias, numeros de tarjeta, credenciales, cookies, direcciones IP y MAC.
- Tratamiento de atributos sensibles: religion, ideologia politica, etnia y sexualidad.
- Procesamiento de texto clinico (informes de caso) y de prosa general.
- Generacion de texto conversacional mediante plantilla de chat compatible con la API de OpenAI.
- Ejecucion local en llama.cpp y Ollama, con soporte de servidor HTTP y endpoints compatibles.
- No dispone de tool calling, function calling, vision, audio ni modo de agentes.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Desidentificacion de informes clinicos antes de compartirlos con investigadores o de almacenarlos en repositorios secundarios: el modelo elimina nombres, identificadores y datos de contacto manteniendo la narrativa clinica, con una tasa de fuga medida del 0,10 % en Q8_0 sobre 2.503 filas de held-out.
- Anonimizacion de tickets de soporte y correos de atencion al cliente antes de enviarlos a sistemas de analitica o a terceros: la variante de prosa general conserva la oracion y elimina el valor, con un 95,7 % de filas completamente limpias en Q8_0.
- Preprocesamiento de registros para cumplimiento normativo (RGPD, HIPAA): el modelo puede insertarse como paso previo a la exportacion de datos, revisando pasajes con multiples identificadores y devolviendo texto reescrito listo para auditoria.
- Limpieza de datasets de entrenamiento: eliminar PII de corpus textuales antes de usarlos en el ajuste de otros modelos, reduciendo el riesgo de memorizacion de datos personales.
- Despliegue en el borde o en entornos air-gapped: con 397 MB en Q4_K_M, el modelo corre en CPU o en GPU de consumo sin conexion, lo que permite procesar texto sensible sin sacarlo de la infraestructura propia.
- Filtro previo en pipelines de publicacion de contenido: revision automatica de textos generados por usuarios o por modelos antes de su publicacion, eliminando datos personales que pudieran haberse colado.
- Redaccion de documentacion interna: reescritura de notas y actas que contienen datos de empleados o clientes antes de su difusion dentro de la organizacion.

## Benchmarks y rendimiento

Resultados medidos sobre los bytes GGUF distribuidos. Decodificacion greedy (temperatura 0, top_k 1), 200 tokens nuevos, parada en `<|im_end|>`, plantilla de chat en crudo con enable_thinking a false. Harness: llama.cpp build 13112 (commit 0a59041a3), Apple Metal sobre M2 Pro (GPU de 16 nucleos, 16 GB de memoria unificada), macOS 26.6.2, flags `-ngl 99 -np 8 -c 32768 -t 10 --no-webui`. Son cifras de un harness Metal; una ejecucion CUDA constituye un harness distinto y sus numeros no son intercambiables.

Conjunto clinico de held-out: 2.503 filas, 7.066 spans plantados.

| Cuantizacion | Tasa de fuga | Filas totalmente limpias | Spans fugados | Token F1 | Retencion |
|---|---|---|---|---|---|
| Q8_0 | 0,10 % | 99,7 % | 7/7066 | 0,9223 | 85,54 % |
| Q4_K_M | 0,17 % | 99,6 % | 12/7066 | 0,9222 | 85,54 % |

Conjunto de prosa general de held-out: 300 filas, 893 spans plantados.

| Cuantizacion | Tasa de fuga | Filas totalmente limpias | Spans fugados | Token F1 | Retencion |
|---|---|---|---|---|---|
| Q8_0 | 1,46 % | 95,7 % | 13/893 | 0,9506 | 91,31 % |
| Q4_K_M | 1,57 % | 95,7 % | 14/893 | 0,9489 | 91,04 % |

La cuantizacion cuesta 5 spans fugados en el conjunto clinico y 1 en el de prosa al pasar de Q8_0 a Q4_K_M. En las 300 filas de prosa, un unico valor fugado mueve la tasa 0,11 puntos, por lo que esa columna es gruesa. La clase mas debil en prosa general es la de numeros de tarjeta, con 4 de 53 (7,5 %); el resto esta por debajo del 5 %.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4 GB para Q4_K_M y 0,65 GB para Q8_0; con contexto de 4.096 tokens el consumo adicional por KV cache es minimo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el harness de referencia uso una GPU integrada Apple M2 Pro de 16 nucleos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF. El ejemplo del autor usa `llama-server -m anamika-Q8_0.gguf --host 127.0.0.1 --port 8080 -ngl 99 -c 4096`.
- Throughput y latencia: no se han publicado cifras de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anamika-0.6b-gguf | 0,6B | hasta 32.768 | Eliminacion de PII por reescritura | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Modelos de enmascaramiento NER genericos | variable | variable | Deteccion y sustitucion de entidades | variable | variable |

No se dispone de datos publicados de benchmarks comparativos con alternativas especificas de desidentificacion en la informacion proporcionada. El modelo base Qwen3-0.6B no esta especializado en PII y no ofrece garantias de eliminacion.

## Limitaciones y advertencias

- No elimina el riesgo de inferencia: un pasaje puede perder todos los valores plantados y seguir identificando a una persona por los detalles restantes. Nada en la evaluacion mide ese riesgo.
- La etiqueta de categoria es critica: cada identificador debe llegar precedido de su categoria (por ejemplo, "postcode 00123"). Si se elimina la etiqueta, el modelo copia el pasaje sin cambios.
- Solo ingles. No hay soporte para otros idiomas.
- Evaluado sobre informes clinicos y prosa general escrita por modelos; no se ha probado con correos reales, registros de chat, tickets ni formularios.
- El conjunto de evaluacion de prosa general es pequeno (300 filas, 893 spans) y la tasa de fuga es sensible a un unico valor.
- Los pasajes de entrenamiento contienen exactamente tres identificadores cada uno; el texto real tiene muchos mas, distribuidos de forma irregular.
- La reescritura de referencia para el token F1 es una salida de programa, no una edicion humana.
- La clase de numeros de tarjeta es la mas debil en prosa general (7,5 %), por lo que conviene revisar manualmente ese tipo de contenido.
- Requiere mantener enable_thinking a false; activarlo cambia la distribucion de salida.
- El system prompt es parte del contrato del modelo y debe usarse literalmente.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad para cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bytebanyan/anamika-0.6b-gguf
- Modelo principal (no cuantizado): https://huggingface.co/bytebanyan/anamika-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/bytebanyan/anamika-corpus
