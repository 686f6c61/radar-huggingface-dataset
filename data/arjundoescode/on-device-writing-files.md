# arjundoescode/on-device-writing-files

## Resumen

`arjundoescode/on-device-writing-files` es un repositorio empaquetado que reúne dos modelos pequenos de codigo abierto en un unico paquete de 0,1 GB, pensado para que una aplicacion web los descargue una sola vez y los ejecute en el navegador del usuario. No es un modelo entrenado por el autor: ambos artefactos son copias sin modificar de modelos de terceros, y el propio autor atribuye todo el merito a sus creadores.

El primer componente es una exportacion ONNX cuantizada a 8 bits de `Unbabel/gec-t5_small` (via `Alfre9s/ourfamilybook-grammar`), un modelo T5 pequeno especializado en correccion gramatical de ingles. El segundo es `whistle.cact`, el formato de Cactus Compute para `Cactus-Compute/whistle`, orientado a conversion de voz a texto en dispositivo.

Su relevancia es practica mas que arquitectonica: ilustra el patron de distribuir varios modelos pequenos y cuantizados en un solo repositorio con hashes SHA-256 verificables, de modo que una aplicacion cliente pueda hacer una unica descarga y ejecutar tareas de escritura (correccion y dictado) localmente, sin servidor ni coste de inferencia en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) para el componente de correccion gramatical; arquitectura de `Cactus-Compute/whistle` no disponible |
| Parametros totales | No disponible con exactitud; el componente T5 corresponde a `gec-t5_small` (escala "small" de T5) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (ONNX quantized) para el modelo de gramatica; cuantizacion de `whistle.cact` no disponible |
| Idiomas soportados | Ingles para el componente de correccion gramatical; no disponible para el componente de voz |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`), `tokenizer.json` y `whistle.cact` |

## Arquitectura y entrenamiento

El componente de correccion gramatical es un export de `Unbabel/gec-t5_small`, un modelo T5 de escala pequena ajustado para Grammatical Error Correction en ingles. La exportacion a ONNX fusiona el decoder en un unico grafo (`decoder_model_merged_quantized.onnx`) y cuantiza a 8 bits los pesos, lo que reduce el peso en disco y permite inferencia en el navegador con runtime ONNX. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan documentados en la informacion disponible.

El segundo componente, `whistle.cact`, es el paquete de `Cactus-Compute/whistle` en formato `.cact`, el formato propio de Cactus Compute para ejecucion en dispositivo. La model card del repositorio no describe la arquitectura, el entrenamiento ni los datos de Whisper/Whistle, por lo que no se pueden documentar mas alla de su funcion declarada: convertir voz en texto.

## Capacidades

- Correccion gramatical de texto en ingles: recibe una frase y devuelve la version corregida (tarea de GEC, formato seq2seq).
- Deteccion y correccion implicita de errores ortograficos y gramaticales propios de la tarea GEC.
- Conversion de voz a texto mediante el componente `whistle.cact`.
- Ejecucion 100% en dispositivo y en navegador (ONNX y formato `.cact`), sin necesidad de backend.
- Distribucion en un unico paquete con hashes SHA-256 por archivo para verificacion de integridad.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo "thinking".
- Capacidades multilingues: no disponibles mas alla del ingles del componente de gramatica.

## Casos de uso

- **Editor web con correccion gramatical integrada**: el navegador descarga una vez los ONNX cuantizados y ejecuta la correccion de frases en ingles localmente con `onnxruntime-web`, sin enviar texto del usuario a un servidor.
- **Aplicacion de escritura privada (offline-first)**: al no requerir conexion tras la descarga inicial, encaja en aplicaciones de notas o diario que deben funcionar sin red y sin fuga de datos.
- **Dictado por voz en el navegador**: el componente `whistle.cact` convierte audio en texto en el dispositivo y el componente T5 corrige la transcripcion antes de insertarla en el editor.
- **Prototipado rapido de funciones de escritura**: un unico `git clone` o descarga del repo da acceso a dos capacidades (GEC y ASR), util para demos y hackathons sin infraestructura.
- **Formularios y revision de textos cortos**: correccion de descripciones, comentarios o mensajes antes de enviarlos, con latencia baja al tratarse de un modelo de escala "small".
- **Verificacion de integridad en pipelines de despliegue**: los SHA-256 publicados permiten comprobar en CI que los archivos descargados coinciden con los originales antes de servirlos a los clientes.
- **Aprendizaje sobre despliegue de modelos en el navegador**: ejemplo reproducible de empaquetado ONNX + tokenizer + formato nativo movil en un solo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 0,1 GB y los ONNX estan cuantizados a 8 bits, lo que sugiere huella de memoria de decenas o centenas de MB en ejecucion, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. El diseno apunta a ejecucion en CPU (navegador o dispositivo movil) mas que a GPU dedicada.
- Compatibilidad con GPU de consumo: no disponible; no se documenta requisito de GPU.
- Opciones de despliegue: `onnxruntime` / `onnxruntime-web` para los archivos ONNX; runtime de Cactus Compute para `whistle.cact`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arjundoescode/on-device-writing-files` | No disponible (paquete de 0,1 GB) | No disponible | GEC en ingles + voz a texto | Apache 2.0 | Hugging Face |
| `Unbabel/gec-t5_small` | Escala "small" de T5 | No disponible | GEC en ingles | Apache 2.0 | Hugging Face (origen del componente ONNX) |
| `Alfre9s/ourfamilybook-grammar` | No disponible | No disponible | GEC en ingles (ONNX) | Apache 2.0 | Hugging Face (origen de la exportacion ONNX) |
| `Cactus-Compute/whistle` | No disponible | No disponible | Voz a texto | Apache 2.0 | Hugging Face (origen de `whistle.cact`) |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- El repositorio no entrena ni modifica modelos: cualquier problema de calidad, sesgo o alucinacion proviene de los modelos originales.
- La correccion gramatical esta limitada al ingles; no hay soporte multilingue documentado.
- El modelo T5 pequeno puede introducir correcciones erroneas o reescrituras no deseadas en frases largas o con terminologia tecnica.
- No hay informacion publicada sobre la arquitectura ni el rendimiento de `whistle.cact`, lo que dificulta evaluar su precision en transcripcion.
- La cuantizacion a 8 bits puede degradar ligeramente la calidad frente al modelo en punto flotante original.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-24: no hay validacion comunitaria ni garantia de mantenimiento.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los modelos base enlazados antes de uso comercial en produccion.
- No se documenta pipeline de inferencia en la ficha de Hugging Face ni idiomas declarados en los metadatos.

## Enlaces

- Repositorio: https://huggingface.co/arjundoescode/on-device-writing-files
- Modelo base (correccion gramatical): https://huggingface.co/Unbabel/gec-t5_small
- Exportacion ONNX de origen: https://huggingface.co/Alfre9s/ourfamilybook-grammar
- Modelo base (voz a texto): https://huggingface.co/Cactus-Compute/whistle
- Revision citada de `Alfre9s/ourfamilybook-grammar`: `fe8bf126105818519c1c0d82a127202a893f17d3`
- Revision citada de `Cactus-Compute/whistle`: `88cb00eeb8928ddbcd410b491584f938ba030b07`
