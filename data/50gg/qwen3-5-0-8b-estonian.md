# 50gg/Qwen3.5-0.8B-Estonian

## Resumen

Qwen3.5-0.8B-Estonian es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B-Base, publicado por el usuario 50gg. Su proposito es mejorar la calidad del estonio (eesti keel) generado por el modelo base, con un enfoque principal en la generacion de resumenes cortos de textos dados. Se trata de un modelo pequeno, de aproximadamente 752 millones de parametros, disenado para ejecutarse en dispositivos de recursos limitados, incluida una Raspberry Pi.

El modelo no pretende ser un asistente general: el propio autor advierte que sus conocimientos generales son muy limitados y que su utilidad se concentra en extraer la idea principal de un texto proporcionado o reescribirlo. La relevancia actual del modelo reside en su caracter de "small model" orientado a un idioma de bajos recursos como el estonio, con licencia Apache 2.0 y pesos disponibles tanto en safetensors (bf16) como en GGUF para llama.cpp.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; los datos no presentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (~752 M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 (GGUF), Q5_K_M (GGUF con imatrix estonio) |
| Idiomas soportados | estonio (et) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0, Q5_K_M) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen3.5-0.8B-Base, un transformer decoder-only de la familia Qwen3.5, segun el tag `qwen3_5_text` de la libreria transformers. El modelo se distribuye como fine-tune del base (`base_model_relation: finetune`) y emplea el formato de chat ChatML, sin bloque de razonamiento (sin etiquetas think), segun indica la model card.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que la cuantizacion Q5_K_M se genero con una "importance matrix" (imatrix) especifica para estonio, lo que sugiere un trabajo de calibracion orientado al idioma. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto en estonio, con calidad superior al modelo base segun el autor.
- Resumen de textos: capacidad principal y mejor valorada del modelo (resumenes cortos, por ejemplo de dos frases).
- Parafraseo y reescritura de textos dados.
- Extraccion de la idea principal de un texto de entrada.
- Conversacion basica en formato ChatML (tag `conversational`).
- Ejecucion en dispositivo (on-device), incluidos dispositivos de bajos recursos como Raspberry Pi con la cuantizacion Q5_K_M.
- No dispone de bloque de razonamiento (thinking) ni se documentan capacidades de vision, audio, tool calling o agentes.

## Casos de uso

- Resumen de noticias y comunicados en estonio: el modelo toma un texto y devuelve un resumen de una o dos frases, como se muestra en el ejemplo de la model card con un texto de 127 palabras y una salida de 48 palabras.
- Resumen de documentos administrativos o institucionales: adecuado para condensar comunicados, actas o avisos municipales en estonio antes de su difusion.
- Preprocesado de textos largos en pipelines de NLP: uso del modelo para generar resumenes intermedios que alimenten etapas posteriores de un sistema.
- Procesamiento local en dispositivos de bajos recursos: la cuantizacion Q5_K_M (551 MiB) permite ejecutar el modelo en una Raspberry Pi o en equipos sin GPU dedicada, con llama.cpp.
- Asistencia de redaccion en estonio: reescritura y parafraseo de borradores para mejorar la fluidez del texto.
- Demostraciones y pruebas educativas: el Space de demostracion (Q5_K_M) permite probar el modelo en el navegador sin enviar datos a un servidor.
- Filtrado o triaje de contenido en estonio: extraccion rapida de la idea principal de entradas de texto en sistemas de clasificacion o indexacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bf16 (safetensors de 1,5 GB); unos 774 MiB para Q8_0 y 551 MiB para Q5_K_M en GGUF.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con al menos 2 GB de VRAM puede alojar la version bf16, y las cuantizaciones GGUF caben en GPU integradas o en CPU.
- Cabe en GPU consumer: si, incluida la mayoria de GPU de gama baja; la cuantizacion Q5_K_M esta pensada para dispositivos como Raspberry Pi.
- Opciones de despliegue: transformers (bf16), vLLM (segun la model card, para safetensors), llama.cpp (GGUF Q8_0 y Q5_K_M) y el Space de demostracion en el navegador.
- Latencia y throughput: no disponibles. La model card solo indica que el ejemplo de salida se genero con Q8_0 y temperature 0.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Estonian (este modelo) | ~752 M | no disponible | et | Apache 2.0 | HF: safetensors + GGUF |
| Qwen/Qwen3.5-0.8B-Base (modelo base) | ~752 M (no confirmado en la informacion) | no disponible | no disponible | no disponible | HF |
| Alternativas de resumen en estonio de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno: el autor advierte que sus conocimientos generales son "muy limitados y deficientes"; no debe usarse como asistente general.
- No se espera que genere de forma autonoma textos largos ni codigo de forma fiable, segun la propia model card.
- Riesgo de alucinacion: al ser un modelo de 0,8 B, puede inventar o distorsionar informacion fuera del texto de entrada.
- Ambito idiomatico restringido: esta orientado al estonio (et); no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con entradas muy largas.
- Sin bloque de razonamiento: el formato ChatML no incluye thinking, lo que limita tareas de razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad en produccion; conviene validar las salidas.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/50gg/Qwen3.5-0.8B-Estonian
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Demo en el navegador (Space): https://huggingface.co/spaces/50gg/Qwen3.5-0.8B-Estonian-demo
