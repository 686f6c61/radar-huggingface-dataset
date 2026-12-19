# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw es una cuantizacion EXL3 de 2,12 bits por peso del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales con 7.000 millones activos, segun la nomenclatura A7B del identificador. La cuantizacion la ha realizado Honkware mediante su herramienta BlockQuant y esta pensada para cargarse con ExLlamaV3, la libreria de inferencia de turboderp.

El modelo base es una variante "uncensored" y "abliterated" con capacidades de vision (pipeline image-text-to-text), lo que significa que acepta imagenes y texto como entrada. El repositorio ocupa 29,7 GB y requiere aproximadamente 26,1 GiB de VRAM, lo que permite ejecutar un modelo de 95B en GPUs de consumo de gama alta o en GPUs de servidor de un solo nodo, algo inviable con los pesos en precision completa.

La relevancia de esta ficha radica en que muestra un caso extremo de cuantizacion agresiva (2,12 bpw) sobre un modelo MoE multimodal, con codebook mul1, torre de vision a 6 bits y un drafter MTP a 3 bits. Es un artefacto muy especializado, sin descargas ni likes en el momento de la consulta, orientado a usuarios que necesitan ejecutar localmente un modelo grande con requisitos de memoria minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal; el modelo base es de tipo NemoChonk, arquitectura exacta no disponible |
| Parametros totales | 95B segun el identificador del modelo; 14.825.429.727 parametros en los pesos del repositorio (metadatos del Hub, afectados por la cuantizacion) |
| Parametros activos | 7B (segun la nomenclatura A7B del identificador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 2,12 bpw (este repositorio); variantes hermanas a 2,60, 3,12, 3,60 y 4,12 bpw |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo base; la cuantizacion no anade restricciones) |
| Formato de pesos | safetensors con formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 95B parametros totales y 7B activos, con torre de vision para tareas image-text-to-text. La model card de la cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "Uncensored" y el tag "abliterated" indican que el modelo base ha sido modificado para eliminar o reducir los mecanismos de rechazo y las restricciones de contenido, presumiblemente mediante tecnicas de abliteration sobre las direcciones de rechazo en los pesos.

La cuantizacion EXL3 emplea un codebook mul1, 3 bits para las cabezas de atencion, 6 bits para la torre de vision, 3 bits para el drafter MTP (multi-token prediction) y out-scales en modo automatico, calibrada con 250 filas y 2048 columnas usando ExLlamaV3 1.7.4. La presencia de un drafter MTP sugiere soporte de decodificacion especulativa nativa en el modelo base, aunque la model card no lo describe explicitamente.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento de imagenes y texto (image-text-to-text), con torre de vision cuantizada a 6 bits.
- Razonamiento multi-turno y conversaciones con historial.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo no declara idiomas.
- Modo "uncensored"/"abliterated": el modelo base esta modificado para reducir rechazos, lo que afecta al comportamiento en contenido sensible.
- Decodificacion especulativa mediante drafter MTP (3 bits), segun la receta de cuantizacion.

## Casos de uso

- Inferencia local de un modelo de 95B en una sola GPU: con 26,1 GiB de VRAM, el modelo cabe en GPUs de 32 GB o en configuraciones de 24 GB con offload parcial, permitiendo ejecutar un MoE grande en estaciones de trabajo sin cluster.
- Analisis de imagenes en local: el pipeline image-text-to-text permite describir, clasificar o extraer informacion de imagenes sin enviar datos a servicios en la nube, util en entornos con requisitos de privacidad.
- Servidor compatible con OpenAI: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, lo que facilita integrar el modelo en aplicaciones existentes sin reescribir el codigo cliente.
- Chat conversacional en interfaz local: con text-generation-webui y el loader ExLlamaV3 se obtiene una UI de chat multi-turno para uso personal o de laboratorio.
- Investigacion sobre cuantizacion extrema: el repositorio sirve como caso de estudio de EXL3 a 2,12 bpw sobre un MoE multimodal, util para medir la degradacion de calidad frente a las variantes de 2,60 a 4,12 bpw.
- Experimentacion con modelos sin filtros: para investigadores que estudian el comportamiento de modelos abliterated en tareas de red teaming o evaluacion de seguridad, siempre dentro de los terminos de la licencia.
- Prototipado de pipelines multimodales: la API Python de ExLlamaV3 permite embeber el modelo en scripts propios para procesar lotes de imagenes y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26,1 GiB para la variante de 2,12 bpw (29,7 GB en disco). Las variantes hermanas requieren 31,4 GiB (2,60 bpw), 37,1 GiB (3,12 bpw), 42,4 GiB (3,60 bpw) y 48,1 GiB (4,12 bpw).
- GPU recomendadas: A100 40 GB, A100 80 GB, H100, L40S 48 GB o RTX 6000 Ada 48 GB para las variantes de mayor bpw. Para la de 2,12 bpw, una RTX 5090 de 32 GB o una RTX 4090 de 24 GB con offload parcial de capas.
- Cabe en consumer GPU: si, en GPUs de 32 GB sin offload; en GPUs de 24 GB requiere offload parcial o reducir contexto.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), ExLlamaV3 (API Python directa). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que el formato EXL3 solo lo carga ExLlamaV3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw | 95B totales / 7B activos | No disponible | EXL3 2,12 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw | 95B totales / 7B activos | No disponible | EXL3 4,12 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face (variante hermana) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | No disponible | Pesos originales | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,12 bpw es extremadamente agresiva y previsiblemente degrada la calidad respecto a las variantes de 3,12 bpw o superiores; no hay benchmarks publicados que cuantifiquen la perdida.
- El modelo base es "uncensored" y "abliterated": no aplica filtros de seguridad estandar, por lo que puede generar contenido sensible o inapropiado. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos cuantizados a muy bajos bits suelen aumentar la tasa de errores factuales.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento correcto fuera del idioma o idiomas de entrenamiento del modelo base.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben revisarse en el repositorio del modelo base antes de desplegarlo en produccion.
- El formato EXL3 solo es compatible con ExLlamaV3; no se puede usar con llama.cpp, vLLM, Ollama ni TGI, lo que limita las opciones de despliegue.
- El repositorio no tiene descargas ni likes en el momento de la consulta; no hay evidencia de comunidad que valide su funcionamiento.
- La torre de vision se cuantiza a 6 bits y el drafter MTP a 3 bits, lo que puede afectar a la precision en tareas visuales y a la calidad de la decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- Variante 2,60 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw
- Variante 3,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw
- Variante 3,60 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw
- Variante 4,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
