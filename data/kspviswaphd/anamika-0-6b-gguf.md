# kspviswaphd/anamika-0.6b-gguf

## Resumen

anamika-0.6b es un modelo de lenguaje de 0,6 mil millones de parámetros especializado en la eliminación de identificadores personales (PII) de textos, devolviendo la prosa restante intacta. Lo desarrolla Viswa Kumar (bajo el sello bytebanyan) y esta versión concreta es una conversión a GGUF del adaptador LoRA original, pensada para su uso con llama.cpp y Ollama. El modelo parte de Qwen/Qwen3-0.6B con un adaptador LoRA (checkpoint-624) fusionado en fp16 y cuantizado posteriormente.

El problema que resuelve es concreto: la desidentificación de textos clínicos y prosa general antes de su uso en pipelines que exigen privacidad (cumplimiento normativo, anonimización de historiales, preprocesado de datos). Cubre 55 categorías de información personal —nombres, direcciones, teléfonos, correo, identificadores fiscales y gubernamentales, cuentas bancarias, tarjetas, credenciales, cookies, direcciones IP y MAC, y atributos sensibles como religión, ideología, etnia o sexualidad—.

La relevancia actual reside en su tamaño reducido (596 millones de parámetros, 397-639 MB en GGUF) y su licencia Apache-2.0, que permiten desplegarlo en hardware modesto o incluso en el borde. No obstante, su funcionamiento depende de un contrato de prompt muy estricto y de que los identificadores lleguen etiquetados con su categoría, lo que condiciona su aplicabilidad real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el harness de evaluación; uso recomendado `-c 4096` |
| Tipos de cuantización | Q8_0 (639 MB) y Q4_K_M (397 MB) |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 0,6 mil millones de parámetros. Sobre la base Qwen/Qwen3-0.6B se entrenó un adaptador LoRA (checkpoint-624) que posteriormente se fusionó en fp16 y se cuantizó a Q8_0 y Q4_K_M. Ambos ficheros GGUF proceden de los mismos pesos fusionados, de modo que la única diferencia entre ellos es la cuantización.

El entrenamiento se realizó sobre el dataset bytebanyan/anamika-corpus, compuesto por dos mitades con lógicas distintas. La mitad clínica se construyó añadiendo identificadores como oraciones completas, de forma que en el 99,1% de los casos clínicos de held-out la salida correcta es el pasaje con esa oración eliminada. La mitad de prosa general inserta el identificador dentro de una oración existente, enseñando la segunda operación: eliminar el valor y conservar la oración. No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO. La innovación técnica destacable es el uso de etiquetas de categoría delante de cada identificador (`postcode 00123`, `ssn 000-00-0000`), que actúan como señal de anclaje para el modelo; sin esa etiqueta, el modelo copia el pasaje sin cambios.

## Capacidades

- Reescritura de texto para eliminar identificadores personales en 55 categorías (nombres, direcciones, teléfonos, correo, identificadores fiscales, cuentas, tarjetas, credenciales, cookies, IP, MAC y atributos sensibles).
- Procesamiento de texto clínico (informes de caso) y prosa general.
- Eliminación de valores dentro de oraciones existentes conservando la estructura gramatical.
- Eliminación de oraciones completas que contienen identificadores.
- Generación de texto conversacional mediante plantilla de chat (formato Qwen3).
- Compatibilidad con endpoints tipo OpenAI (`/v1/chat/completions`) a través de llama-server.
- No soporta tool calling ni function calling según la información disponible.
- No soporta visión, audio ni modo de razonamiento (thinking desactivado por entrenamiento).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Desidentificación de informes clínicos antes de su inclusión en datasets de investigación: el modelo elimina nombres, números de historia y datos fiscales manteniendo la prosa clínica, con una tasa de fuga del 0,10% en Q8_0 sobre el conjunto clínico de held-out.
- Anonimización de correos y tickets de soporte: se puede integrar en un pipeline previo al almacenamiento o al análisis, eliminando correos, teléfonos y credenciales de la prosa general, con una tasa de fuga del 1,46% en Q8_0.
- Preprocesado para cumplimiento de privacidad (RGPD, HIPAA): al ser Apache-2.0 y ejecutable en local, permite procesar datos sensibles sin enviarlos a servicios externos.
- Limpieza de logs y trazas de aplicación: elimina direcciones IP, MAC, cookies y tokens de sesión de textos de depuración antes de compartirlos con terceros.
- Despliegue en el borde o en entornos con recursos limitados: con 397 MB en Q4_K_M y 596 millones de parámetros, cabe en CPU o en GPUs de gama baja, lo que facilita su uso en dispositivos sin acelerador dedicado.
- Filtro previo en pipelines de moderación o publicación de contenido: reduce la exposición accidental de datos personales en textos que se van a publicar o compartir internamente.
- Generación de versiones sintéticas de documentos para pruebas: permite crear copias de textos reales sin identificadores para entornos de desarrollo y test.

## Benchmarks y rendimiento

Resultados medidos sobre los bytes GGUF enviados, con decodificación greedy (temperatura 0, top_k 1), 200 tokens nuevos, parada en `<|im_end|>`, plantilla de chat en crudo con `enable_thinking=False`. Harness: llama.cpp build 13112 (commit `0a59041a3`), Apple Metal en M2 Pro (GPU de 16 núcleos, 16 GB de memoria unificada), macOS 26.6.2, flags `-ngl 99 -np 8 -c 32768 -t 10 --no-webui`.

Conjunto clínico de held-out, 2.503 filas, 7.066 spans plantados:

| Cuantización | Tasa de fuga | Filas totalmente limpias | Fugas/spans | Token F1 | Retención |
|---|---|---|---|---|---|
| Q8_0 | 0,10% | 99,7% | 7/7066 | 0,9223 | 85,54% |
| Q4_K_M | 0,17% | 99,6% | 12/7066 | 0,9222 | 85,54% |

Conjunto de prosa general de held-out, 300 filas, 893 spans plantados:

| Cuantización | Tasa de fuga | Filas totalmente limpias | Fugas/spans | Token F1 | Retención |
|---|---|---|---|---|---|
| Q8_0 | 1,46% | 95,7% | 13/893 | 0,9506 | 91,31% |
| Q4_K_M | 1,57% | 95,7% | 14/893 | 0,9489 | 91,04% |

La tasa de fuga es la proporción de spans plantados que sobreviven literalmente. La cuantización cuesta 5 spans fugados en el conjunto clínico y 1 en el de prosa al pasar de Q8_0 a Q4_K_M. En 300 filas de prosa, un único valor fugado mueve la tasa 0,11 puntos, por lo que esa columna es gruesa. La clase más débil en prosa general es la de números de tarjeta, con 4 de 53 al 7,5%; el resto está por debajo del 5%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB para Q4_K_M y 0,7 GB para Q8_0, más el overhead del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el harness de referencia usa una GPU integrada Apple M2 Pro de 16 núcleos con 16 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/bytebanyan/anamika-0.6b-gguf:Q8_0`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles de forma explícita; el harness reporta tiempos de evaluación pero no cifras de latencia o tokens por segundo.
- Configuración recomendada del servidor: `-ngl 99 -c 4096` para uso general; el harness de evaluación usó `-c 32768`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| anamika-0.6b-gguf | 596 M | 32.768 (harness) | Eliminación de PII en 55 categorías | Apache-2.0 | GGUF |
| Qwen3-0.6B (base) | 596 M | 32.768 | Generación de texto general | Apache-2.0 | safetensors, GGUF |
| Modelos NER genéricos (p. ej. spaCy, Presidio) | variable | no aplica | Detección de entidades, no reescritura | variable | variable |

La comparación directa con modelos de la misma categoría (desidentificación mediante reescritura) no está disponible en la información proporcionada. Frente a su modelo base Qwen3-0.6B, anamika añade la capacidad específica de reescritura con eliminación de PII a costa de perder generalidad. Frente a herramientas de NER como Presidio, la diferencia es que anamika reescribe el texto en lugar de solo etiquetar entidades, aunque depende de que los identificadores lleguen etiquetados con su categoría.

## Limitaciones y advertencias

- El modelo no elimina el riesgo de inferencia: un pasaje puede perder todos los valores plantados y seguir identificando a una persona por los detalles restantes. Nada en la evaluación mide esto.
- La etiqueta de categoría es imprescindible: cada identificador del entrenamiento llega con su categoría delante (`postcode 00123`, `ssn 000-00-0000`). Si se elimina esa etiqueta, el modelo copia el pasaje sin cambios.
- Solo inglés: no soporta otros idiomas.
- Evaluado únicamente sobre informes clínicos y prosa general escrita por modelos; no se ha probado con correos reales, chats, tickets ni formularios.
- El conjunto de evaluación de prosa general es pequeño (300 filas, 893 spans), por lo que las métricas son gruesas.
- Los pasajes de entrenamiento contienen exactamente tres identificadores cada uno; el texto real tiene muchos más, distribuidos de forma desigual.
- La clase de números de tarjeta es la más débil en prosa general (4 de 53 al 7,5%).
- El gold rewrite usado para token F1 es salida de un programa, no una edición humana.
- El adaptador se entrenó con thinking desactivado; dejar `enable_thinking` activo cambia la distribución de salida.
- La mitad clínica se construyó añadiendo identificadores como oraciones completas, lo que puede hacer que el modelo elimine oraciones enteras en lugar de valores incrustados en contextos clínicos reales.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kspviswaphd/anamika-0.6b-gguf
- Modelo principal (adaptador original): https://huggingface.co/bytebanyan/anamika-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/bytebanyan/anamika-corpus
