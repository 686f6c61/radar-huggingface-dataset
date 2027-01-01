# gustine/Qwen-Image-2.1-SDNQ-4bit-dynamic-hadamard256

## Resumen

Qwen-Image-2.1-SDNQ-4bit-dynamic-hadamard256 es una version cuantizada a 4 bits del modelo de difusion Qwen-Image-2.1, publicado por el usuario gustine en Hugging Face. La cuantizacion se ha realizado con la herramienta SDNQ (UINT4 con cuantizacion dinamica y rotacion de Hadamard en grupos de 256) para reducir el espacio de memoria y el coste de inferencia respecto al modelo original. El resultado se distribuye en formato diffusers con pesos safetensors y una pipeline especifica (`QwenImage21Pipeline`), con un tamano de repositorio de 11,5 GB.

El modelo resuelve la generacion y edicion de imagenes en tareas image-to-image, manteniendo la funcionalidad del modelo base Qwen/Qwen-Image-2.1 pero con requisitos de VRAM sensiblemente menores gracias a los pesos de 4 bits. Incluye el VAE "Texture fix VAE" de Ollin Boer Bohan para mitigar artefactos de tablero de ajedrez en las salidas.

La relevancia actual de esta ficha es limitada: se trata de un repositorio recien creado (1 de enero de 2027), con 0 descargas y 0 likes, sin datos de benchmarks ni de rendimiento publicados por el autor. No dispone de modelos comparables documentados en la informacion proporcionada. La licencia qwen-research restringe el uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de difusion, Qwen-Image-2.1) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UINT4 dinamica con rotacion de Hadamard (grupo de 256); etiqueta adicional de 8-bit en el repo |
| Idiomas soportados | no disponible |
| Licencia | other (qwen-research) |
| Formato de pesos | safetensors (libreria diffusers, pipeline QwenImage21Pipeline) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que es una version cuantizada de Qwen/Qwen-Image-2.1, un modelo base de generacion y edicion de imagenes, y que la cuantizacion se ha realizado con SDNQ 0.2.0 o superior, empleando UINT4 con cuantizacion dinamica y rotacion de Hadamard a nivel de grupo (group size 256). El repositorio incluye el Texture fix VAE de Ollin Boer Bohan para evitar artefactos de tablero de ajedrez.

No se dispone de datos sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO) ni sobre tecnicas de decodificacion especulativa u optimizaciones del modelo base. La model card solo indica que la generacion se realiza con 40 pasos y proporciona un ejemplo con semilla 616477 y un prompt de retrato de guitarrista.

## Capacidades

- Generacion y edicion de imagenes en tareas image-to-image mediante la pipeline `QwenImage21Pipeline` de diffusers.
- Ejecucion con cuantizacion de 4 bits y soporte adicional 8-bit (etiqueta 8-bit en el repo).
- Requiere instalacion de Torch, Diffusers (version Git), SDNQ 0.2.0+ y Triton.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes, razonamiento multi-paso ni multilingues.
- No se documenta modo de pensamiento, audio, vision por lenguaje natural ni capacidades especiales adicionales.

## Casos de uso

- Edicion fotografica de retratos: uso de la pipeline image-to-image para modificar iluminacion, fondo y detalles de retratos, como el ejemplo de la model card (retrato de guitarrista en un parque con luz dorada), aprovechando el VAE "Texture fix" para evitar artefactos.
- Unico ejemplo documentado: la model card solo incluye un prompt de retrato de guitarrista con semilla 616477 y 40 pasos. No hay otros casos de uso documentados.
- Despliegue en entornos con VRAM limitada: la cuantizacion a 4 bits permite ejecutar el modelo en GPUs consumer que no admitirian el modelo base sin cuantizar, aunque no se especifican requisitos exactos.
- Experimentacion en investigacion sobre cuantizacion de modelos de difusion: el repo sirve como referencia de un pipeline SDNQ con rotacion de Hadamard y grupo 256.
- Integracion en pipelines diffusers: la pipeline `QwenImage21Pipeline` se puede usar en scripts de generacion por lotes de imagenes para prototipado.
- Evaluacion de calidad frente al modelo base: util para comparar visualmente los artefactos mitigados por el Texture fix VAE frente a la salida sin corregir.

No hay informacion suficiente para proponer mas casos de uso concretos ni para validar su idoneidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 11,5 GB en disco y los pesos estan cuantizados a 4 bits; el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible (no se especifica).
- Opciones de despliegue: diffusers con `QwenImage21Pipeline`, Torch, SDNQ 0.2.0+ y Triton. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponible. Solo se indica que la generacion se realiza con 40 pasos.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria ni datos de rendimiento para contrastar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- Licencia qwen-research con nombre "other" y enlace a los terminos de Qwen; no se especifica permisividad para uso comercial, por lo que debe verificarse antes de un despliegue en produccion.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la ficha: ausencia de validacion comunitaria sobre calidad y estabilidad.
- No hay benchmarks publicados que permitan evaluar la perdida de calidad frente al modelo base Qwen/Qwen-Image-2.1 sin cuantizar.
- La cuantizacion a 4 bits puede introducir degradaciones visuales no cuantificadas.
- El recuento de parametros del repo no esta verificado; no deben extraerse inferencias de tamano o VRAM a partir de el.
- La generacion requiere 40 pasos y dependencias especificas (SDNQ 0.2.0+, Triton, Diffusers Git), lo que limita la portabilidad a entornos sin dichas dependencias.
- El Texture fix VAE esta incluido para corregir artefactos de tablero de ajedrez, lo que sugiere que la cuantizacion puede agravar dichos artefactos si se omite.

## Enlaces

- Hugging Face: https://huggingface.co/gustine/Qwen-Image-2.1-SDNQ-4bit-dynamic-hadamard256
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- SDNQ: https://github.com/Disty0/sdnq
- Texture fix VAE: https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1
