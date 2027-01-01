# MisterMF/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF

## Resumen

MisterMF/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF es la version cuantizada en formato GGUF del modelo huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated, que a su vez deriva de Qwen2.5-Coder-7B-Instruct de Alibaba Qwen. La variante "abliterated" elimina las capas de rechazo del modelo original mediante tecnicas de abliteracion, de modo que el modelo responde a solicitudes que la version oficial rechazaria. El repositorio de MisterMF redistribuye cuantizaciones creadas por bartowski con llama.cpp y el metodo imatrix, pensadas para ejecucion local en CPU y GPU de consumo.

El modelo resuelve el problema de desplegar un asistente de codigo de 7.600 millones de parametros en hardware modesto, con tamanos de archivo desde aproximadamente 4,2 GB en cuantizaciones IQ4_XS hasta 15,24 GB en F16, manteniendo el formato de chat de Qwen con etiquetas `im_start` e `im_end`. Es relevante para desarrolladores que necesitan inferencia local sin censura, con licencia Apache-2.0 y sin dependencia de servicios en la nube.

La informacion disponible no detalla la longitud de contexto, los idiomas mas alla del ingles declarado ni resultados de benchmarks. La arquitectura subyacente es la del transformer de Qwen2.5-Coder sobre el que se ha construido toda la cadena de derivaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 (7,62 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_0, Q4_0_8_8, Q4_0_4_8, Q4_0_4_4, IQ4_XS, Q3_K_XL, Q3_K_L (lista parcial) |
| Idiomas soportados | Ingles (segun etiqueta de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.615.616.512 parametros segun los metadatos del Hub. Sobre el modelo base oficial se aplico un proceso de abliteracion por parte de huihui-ai, que modifica los pesos para reducir la probabilidad de rechazo ante determinadas peticiones, y despues una cuantizacion con llama.cpp (release b4058) empleando cuantizacion con matriz de importancia (imatrix). No se dispone de informacion sobre el corpus de calibracion mas alla del enlace a un gist de bartowski citado en la model card.

El formato de prompt documentado es el de Qwen:

```
<|im_start|>system
{system_prompt}<|im_end|>
<|im_start|>user
{prompt}<|im_end|>
<|im_start|>assistant
```

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas de esta derivacion.

## Capacidades

- Generacion de texto y conversacion en formato chat con las etiquetas propias de Qwen.
- Generacion y explicacion de codigo, herencia del modelo Qwen2.5-Coder.
- Razonamiento paso a paso y matematicas, capacidades habituales del modelo base Qwen2.5-Coder-Instruct.
- Comportamiento "uncensored": la abliteracion reduce los rechazos del modelo original, por lo que responde a peticiones que la version oficial declinaria.
- Ejecucion local mediante llama.cpp, LM Studio y formatos compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de programacion local: el modelo completa, explica y refactoriza codigo en el editor mediante un backend GGUF (llama.cpp o LM Studio), con archivos de entre 4,2 y 6,5 GB segun cuantizacion.
- Autocompletado en entornos con restricciones de red o de datos: al ejecutarse en local no se envia codigo a terceros, lo que resulta util para bases de codigo propietarias.
- Prototipado de chatbots tecnicos: el formato de chat con etiquetas `im_start` e `im_end` permite integrarlo en pipelines conversacionales multi-turno.
- Evaluacion de respuestas sin filtros: util para investigar el comportamiento de modelos abliterated frente a prompt engineering y seguridad.
- Generacion de documentacion a partir de codigo fuente en flujos por lotes, con inferencia en CPU o GPU de consumo.
- Agente de soporte a desarrolladores en torno a APIs y bibliotecas, gestionando preguntas tecnicas en ingles.
- Laboratorio de investigacion sobre alineacion y abliteracion: permite comparar la salida de la variante sin rechazo con la del Qwen2.5-Coder-7B-Instruct original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (una cuantizacion de 7.600 millones de parametros): entre 4,2 GB y 5,1 GB en IQ4_XS, Q4_0 y Q4_K, entre 4,5 y 5,8 GB en Q4_K_S a Q5_K_L, entre 6,2 y 6,5 GB en Q6_K y Q6_K_L, 8,1 GB en Q8_0 y 15,24 GB en F16. A esta cifra hay que sumar la memoria para la cache KV, que depende de la longitud del contexto.
- GPU recomendadas: las cuantizaciones Q4 y Q5 caben en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070; las Q6 y Q8 se acomodan en Atena de 16 a 24 GB; para F16 se recomiendan GPU de 24 GB como RTX 4090 o A100/H100.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ4_XS y Q4_K_S de aproximadamente 4,2 a 4,5 GB, en tarjetas de 6 a 8 GB.
- Opciones de despliegue: llama.cpp, LM Studio (recomendado por el autor de las cuantizaciones), Ollama, y cualquier runtime que cargue GGUF; vLLM y TGI no estan documentados para este repositorio.
- Latencia y throughput: no disponible. Las variantes ARM (Q4_0_4_4, Q4_0_4_8, Q4_0_8_8) estan optimizadas para chips ARM con soporte SVE/i8mm y no deben usarse en Mac ni Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| MisterMF/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF | 7,62 mil millones | no disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) | GGUF |
| huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated | 7,62 mil millones (heredado) | no disponible | Apache-2.0 | Hugging Face | safetensors / originales |
| Qwen2.5-Coder-7B-Instruct (modelo base) | 7,62 mil millones | no disponible en esta ficha | Apache-2.0 | Hugging Face | safetensors |
| bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF | 7,62 mil millones | no disponible | Apache-2.0 | Hugging Face | GGUF |

La diferencia principal entre el repositorio de MisterMF y el de bartowski es que este ultimo es el origen de las cuantizaciones; MisterMF las redistribuye. El modelo base de Qwen mantiene los filtros de rechazo, mientras que las dos variantes abliterated los eliminan.

## Limitaciones y advertencias

- La abliteracion elimina los filtros de rechazo: el modelo puede generar contenido sensible o inapropiado, lo que implica riesgo en despliegues automaticos.
- Riesgo de alucinacion sin cuantificar: no hay benchmarks publicados para esta variante que permitan medir la degradacion respecto al modelo original.
- La card declara unicamente ingles como idioma; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- No se documenta la longitud de contexto maxima; las cuantizaciones acompresadas pueden degradar la calidad mas alla de ciertas ventanas.
- Las cuantizaciones inferiores a Q4_K_S revisanely pierden calidad; las variantes ARM estan restringidas a chips con SVE/i8mm.
- La licencia Apache-2.0 permite uso comercial, pero la modificacion del comportamiento de seguridad del modelo original puede afectar a las obligaciones de responsabilidad en produccion.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad mas alla de las cuantizaciones de bartowski.
- El tamano del repositorio (121,1 GB) excede con creces el de cualquier cuantizacion individual; debe descargarse un archivo concreto, no la rama completa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MisterMF/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- Modelo base de la derivacion: https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated
- Licencia: https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated/blob/main/LICENSE
- Repositorio de cuantizaciones de origen: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- Dataset de calibracion imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- llama.cpp release b4058: https://github.com/ggerganov/llama.cpp/releases/tag/b4058
- LM Studio: https://lmstudio.ai/
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp/
