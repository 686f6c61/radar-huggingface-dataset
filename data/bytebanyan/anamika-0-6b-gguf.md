# bytebanyan/anamika-0.6b-gguf

## Resumen

anamika-0.6b-gguf es la distribucion en formato GGUF de anamika-0.6b, un modelo de 0,6 mil millones de parametros especializado en la eliminacion de informacion personal identificable (PII) de textos. Lo desarrolla Viswa Kumar bajo la organizacion ByteBanyan, y parte de Qwen/Qwen3-0.6B afinado mediante un adaptador LoRA (checkpoint-624) fusionado a fp16 y posteriormente cuantizado. Su proposito es concreto: reescribir un pasaje de forma que ningun dato personal sobreviva, preservando el significado y la prosa restante.

El modelo cubre 55 categorias de informacion personal, entre ellas nombres, direcciones, telefonos y fax, correo electronico, identificadores fiscales y gubernamentales, cuentas bancarias, numeros de tarjeta, credenciales, cookies, direcciones IP y MAC, y atributos sensibles como religion, opinion politica, etnia y sexualidad. Esta orientado tanto a texto clinico como a prosa general, lo que lo hace relevante para pipelines de desidentificacion en entornos sanitarios y de tratamiento documental.

La relevancia actual reside en que ofrece una tarea de anonimizacion muy acotada con un modelo diminuto (596 millones de parametros) que cabe en hardware de consumo y se despliega con llama.cpp u Ollama. Incluye dos cuantizaciones publicadas (Q8_0 y Q4_K_M) con metricas medidas sobre los bytes distribuidos, lo que permite evaluar el coste real de la cuantizacion en esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), adaptador LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el harness de evaluacion; ejemplo de despliegue con `-c 4096` |
| Tipos de cuantizacion | Q8_0 (639 MB) y Q4_K_M (397 MB) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 596 millones de parametros, sobre el que se aplico un adaptador LoRA (checkpoint-624) entrenado para la tarea de reescritura con eliminacion de PII. El adaptador se fusiono a fp16 y de ahi se generaron ambas cuantizaciones GGUF, de modo que la unica diferencia entre Q8_0 y Q4_K_M es la cuantizacion. El adaptador se entreno con el modo thinking desactivado, y la model card advierte que activarlo cambia la distribucion de salida.

Los datos de entrenamiento provienen de un corpus propio (bytebanyan/anamika-corpus) derivado de MultiCaRe y Nemotron-PII, ambos con licencia CC-BY-4.0. La mitad clinica se construyo anadiendo identificadores como oraciones completas, de forma que en el 99,1% de los casos held-out clinicos la salida correcta es el pasaje con esa oracion eliminada. La mitad de prosa general se construyo insertando el identificador dentro de una oracion existente, lo que ensena un segundo movimiento: eliminar el valor y conservar la oracion. Cada pasaje de entrenamiento contiene exactamente tres identificadores.

## Capacidades

- Reescritura de texto para eliminar informacion personal identificable en 55 categorias (nombres, direcciones, telefonos, correo, identificadores fiscales, cuentas bancarias, tarjetas, credenciales, cookies, IP y MAC, atributos sensibles).
- Desidentificacion de texto clinico: elimina oraciones completas que contienen identificadores.
- Desidentificacion de prosa general: elimina el valor dentro de la oracion y conserva la estructura gramatical.
- Generacion de texto conversacional mediante plantilla de chat (formato Qwen3, con etiquetas think desactivadas por defecto en el uso recomendado).
- Compatibilidad con endpoints tipo OpenAI a traves de llama-server (`/v1/chat/completions`).
- Soporte de decodificacion greedy recomendada (temperature 0, top_k 1) para resultados deterministas.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo thinking funcional segun la model card.

## Casos de uso

- Desidentificacion de informes clinicos antes de almacenarlos o compartirlos: el modelo elimina las oraciones que contienen identificadores manteniendo el resto del informe intacto, con una tasa de fuga del 0,10% en Q8_0 sobre el conjunto held-out clinico de 2.503 filas.
- Anonimizacion de tickets de soporte y correos de clientes: al operar sobre prosa general, elimina nombres, correos y numeros de cuenta dentro de la frase conservando la narracion del problema, util para entrenar o analizar conversaciones sin exponer datos.
- Preprocesado en pipelines de cumplimiento (RGPD): integrado como paso previo a la persistencia de logs o a la exportacion de datasets, con un modelo de 0,6B que puede ejecutarse en local sin enviar datos a terceros.
- Redaccion de documentacion interna: eliminacion de credenciales, cookies y direcciones IP de runbooks y notas de incidentes antes de publicarlas en wikis internas.
- Generacion de corpus sinteticos o de evaluacion: uso del modelo para producir versiones desidentificadas de textos que luego se emplean en pruebas de otros sistemas, manteniendo la prosa original.
- Despliegue en el borde o en portatiles: con 397 MB en Q4_K_M, puede ejecutarse con Ollama o llama.cpp en equipos sin GPU dedicada para tareas de desidentificacion por lotes.
- Filtro previo a la indexacion en motores de busqueda internos: paso de desidentificacion sobre documentos antes de vectorizarlos, reduciendo el riesgo de que PII quede embebida en indices.

## Benchmarks y rendimiento

Resultados medidos sobre los bytes distribuidos, decodificacion greedy (temperature 0, top_k 1), 200 tokens nuevos, parada en `<|im_end|>`, plantilla de chat en crudo con `enable_thinking=False`. Harness: llama.cpp build 13112 (commit `0a59041a3`), Apple Metal sobre M2 Pro (GPU de 16 nucleos, 16 GB de memoria unificada), macOS 26.6.2, flags `-ngl 99 -np 8 -c 32768 -t 10 --no-webui`. Son cifras de un harness Metal y no son intercambiables con las de un harness CUDA.

Conjunto clinico held-out, 2.503 filas y 7.066 spans plantados:

| Cuantizacion | Tasa de fuga | Filas totalmente limpias | Fugas/spans | Token F1 | Retencion |
|---|---|---|---|---|---|
| Q8_0 | 0,10% | 99,7% | 7/7066 | 0,9223 | 85,54% |
| Q4_K_M | 0,17% | 99,6% | 12/7066 | 0,9222 | 85,54% |

Conjunto de prosa general held-out, 300 filas y 893 spans plantados:

| Cuantizacion | Tasa de fuga | Filas totalmente limpias | Fugas/spans | Token F1 | Retencion |
|---|---|---|---|---|---|
| Q8_0 | 1,46% | 95,7% | 13/893 | 0,9506 | 91,31% |
| Q4_K_M | 1,57% | 95,7% | 14/893 | 0,9489 | 91,04% |

La tasa de fuga es la proporcion de spans plantados que sobreviven literalmente. La cuantizacion cuesta 5 spans fugados en el conjunto clinico y 1 en el de prosa al pasar de Q8_0 a Q4_K_M. En las 300 filas de prosa, un solo valor fugado mueve la tasa 0,11 puntos, por lo que esa columna es gruesa. La clase mas debil en prosa general es la de numeros de tarjeta, con 4 de 53 al 7,5%; el resto esta por debajo del 5%.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4 GB para Q4_K_M y 0,65 GB para Q8_0, mas el overhead del contexto y del runtime.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU; el harness de referencia uso una GPU integrada Apple M2 Pro de 16 nucleos con 16 GB de memoria unificada.
- Despliegue con llama.cpp (`llama-server`), Ollama (`ollama run hf.co/bytebanyan/anamika-0.6b-gguf:Q8_0`) o cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Configuracion de servidor de referencia: `-ngl 99 -np 8 -c 32768 -t 10 --no-webui`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos de desidentificacion en la informacion disponible. Como referencia de la familia base, el modelo parte de Qwen/Qwen3-0.6B (Apache-2.0, 596 millones de parametros, ingles y multilingue en su version original); anamika restringe el uso al ingles y anade la tarea de eliminacion de PII mediante LoRA. No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No elimina el riesgo de inferencia: un pasaje puede perder todos los valores plantados y aun asi identificar a una persona por los detalles restantes. Nada en la evaluacion mide ese riesgo.
- La evaluacion se hizo sobre informes de casos clinicos y prosa general escrita por modelos; no se ha probado con correo real, registros de chat, tickets ni formularios.
- El conjunto de evaluacion de prosa general es pequeno (300 filas, 893 spans), por lo que sus tasas son gruesas.
- Los pasajes de entrenamiento contienen exactamente tres identificadores cada uno; el texto real tiene muchos mas, distribuidos de forma desigual.
- Solo ingles. Cualquier informacion identificativa que no se haya plantado no se mide.
- La reescritura de referencia usada para el token F1 es una salida de programa, no una edicion humana.
- El prompt de sistema forma parte del contrato del modelo y debe usarse literalmente; desviarse de el puede degradar el comportamiento.
- Debe mantenerse `enable_thinking` desactivado: el adaptador se entreno con thinking desactivado y activarlo cambia la distribucion de salida.
- La decodificacion recomendada es greedy (temperature 0, top_k 1) para resultados deterministas.
- Licencia Apache-2.0 heredada de Qwen3-0.6B, sin restricciones adicionales para uso comercial indicadas en la model card; los datos de entrenamiento derivan de MultiCaRe y Nemotron-PII, ambos CC-BY-4.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bytebanyan/anamika-0.6b-gguf
- Modelo principal (no cuantizado): https://huggingface.co/bytebanyan/anamika-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: bytebanyan/anamika-corpus (referenciado en la model card)
- Cita: Kumar, Viswa. anamika-0.6b: personal information removal by small-model rewrite. ByteBanyan, 2026.
