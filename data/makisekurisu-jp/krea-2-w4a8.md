# makisekurisu-jp/Krea-2-w4a8

## Resumen

Krea-2-w4a8 es una cuantizacion de pesos de 4 bits con activaciones de 8 bits (esquema w4a8) del modelo de difusion Krea-2-Turbo, publicada por el usuario makisekurisu-jp el 24 de diciembre de 2026. El modelo original, desarrollado por el laboratorio Krea, es un generador de imagenes de tipo diffusion transformer disenado para inferencia rapida: segun la tabla del autor, Turbo opera con CFG 1 y solo 8 pasos de muestreo, frente a los 52 pasos del modelo RAW de la misma familia.

La ficha resulta relevante porque ofrece una version comprimida de un modelo de generacion de imagenes de ultima generacion, empaquetada como archivo unico compatible con ComfyUI mediante el nodo comfyui-native-quantizer. El repositorio ocupa 29,1 GB, lo que sugiere que la cuantizacion no reduce drasticamente el tamano frente al modelo base, algo habitual cuando las activaciones o ciertos componentes se mantienen en mayor precision; aun asi, la cuantizacion w4a8 busca reducir la huella de VRAM y acelerar la inferencia en GPUs de consumo.

Se trata de un modelo de generacion de imagenes, no de texto: no dispone de ventana de contexto, parametros activos ni capacidades de razonamiento o tool calling. Los datos disponibles sobre el modelo base (arquitectura interna, numero de parametros, dataset de entrenamiento) no estan detallados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (modelo base Krea-2-Turbo, segun categoria diffusion-single-file); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion para imagenes, no aplica) |
| Tipos de cuantizacion | w4a8 (pesos 4 bits, activaciones 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (otra) |
| Formato de pesos | archivo unico para ComfyUI (diffusion-single-file) |

## Arquitectura y entrenamiento

Krea-2-Turbo es un modelo de difusion para generacion de imagenes que, segun los parametros recomendados por el autor, funciona con CFG 1 y 8 pasos de muestreo con sampler euler y scheduler simple, con un maximo de 4 megapixeles, borde mas largo de 2048 px y dimensiones multiplo de 16. El modelo RAW de la misma familia emplea CFG 3,5 y 52 pasos con euler y simple, limitado a 1 MP y 1024 px de borde; la variante Turbo, por tanto, esta destilada o afinada para converger en muy pocos pasos.

La version w4a8 aplica cuantizacion de pesos a 4 bits y de activaciones a 8 bits al modelo base, generada para su uso con el nodo comfyui-native-quantizer. No se dispone de informacion sobre el dataset de entrenamiento del modelo original, el numero de tokens de imagen utilizados, si hubo tecnicas de refinamiento como RLHF/DPO (no aplicables en el mismo sentido que en modelos de lenguaje) ni innovaciones tecnicas especificas mas alla de la destilacion a 8 pasos implicita en la variante Turbo. El repositorio es un archivo unico derivado, no un entrenamiento nuevo.

## Capacidades

- Generacion de imagenes fotorrealistas e ilustrativas a partir de descripciones de texto, hasta 4 megapixeles y 2048 px de borde mas largo con la configuracion recomendada de Turbo.
- Generacion en muy pocos pasos (8) con CFG 1, lo que reduce el coste computacional por imagen.
- Integracion directa en ComfyUI mediante archivo unico y el nodo comfyui-native-quantizer.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso textual.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin capacidades especiales documentadas como modo thinking, vision de entrada o audio.

## Casos de uso

- Generacion de imagenes en ComfyUI: cargar el archivo unico con el nodo comfyui-native-quantizer y usar la configuracion de Turbo (CFG 1, 8 pasos, euler/simple, maximo 4 MP, borde 2048 px, multiplo 16) para obtener imagenes en un numero reducido de pasos en una GPU de consumo.
- Iteracion rapida de conceptos artisticos: al requerir solo 8 pasos y CFG 1, permite probar variaciones de prompts y estilos con una latencia baja, adecuada para sesiones interactivas de diseno.
- Prototipado de assets para videojuegos o aplicaciones: generar personajes, fondos y elementos visuales de hasta 4 MP antes de refinar con herramientas de imagen o modelos RAW de mayor calidad.
- Pruebas de despliegue en entornos con VRAM limitada: comparar la version w4a8 frente al modelo base para evaluar el equilibrio calidad/memoria en cuadernos o servidores de gama media.
- Creacion de contenido para redes sociales y maquetacion: producir imagenes de resolucion suficiente (hasta 2048 px de borde) para formatos digitales sin necesidad de reescalado posterior.
- Evaluacion tecnica de cuantizaciones: servir como referencia para estudios de cuantizacion w4a8 en modelos de difusion, midiendo perdida de calidad frente al original Turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye parametros operativos recomendados (CFG, pasos, sampler, scheduler, limite de pixeles) para distintos modelos de difusion, no metricas de calidad como FID, CLIP score o comparativas humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 29,1 GB en disco, por lo que el peso descargable ronda esa cifra. La carga en VRAM dependera del formato y del runtime de ComfyUI; en general requerira GPUs con al menos 16-24 GB para sesiones comodas, aunque esta estimacion no esta confirmada por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del repo, GPUs de 24 GB o superiores (RTX 4090, RTX 3090, A100, H100) son candidatas razonables, pero el autor no documenta cifras.
- Cabe en consumer GPU: no confirmado; el tamano de 29,1 GB sugiere que no cabe holgadamente en GPUs de 8-12 GB.
- Opciones de despliegue: ComfyUI con el nodo comfyui-native-quantizer (formato single-file). No se indican vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponibles; 8 pasos con CFG 1 y euler/simple son la configuracion recomendada, pero no hay cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | CFG | Pasos | Sampler | Scheduler | Max pixeles | Borde maximo | Multiplo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|---|
| Krea-2-w4a8 (este) | 1 | 8 | euler | simple | 4 MP | 2048 px | 16 | krea-2-community-license | Repo de cuantizacion (25 descargas) |
| Krea 2 Turbo | 1 | 8 | euler | simple | 4 MP | 2048 px | 16 | krea-2-community-license | Modelo base en Hugging Face |
| Krea 2 RAW | 3,5 | 52 | euler | simple | 1 MP | 1024 px | 16 | no disponible | Modelo base en Hugging Face |
| Z-Image-Turbo | 1 | 8 | res_multistep | simple | 4 MP | limitado por pixeles | 16 | no disponible | Hugging Face |
| Qwen-Image-2.1-Turbo | 1 | 8 | euler | ManualSigmas | 4 MP | 2752 px | 32 | no disponible | Hugging Face |
| MOSS-Image-SFT | 3 | 50 | euler | sgm_uniform | 4 MP | limitado por pixeles | 16 | no disponible | Hugging Face |

La comparativa se limita a parametros de inferencia; no hay datos de parametros totales, VRAM ni calidad para los modelos listados. Este modelo se posiciona como una cuantizacion del base Turbo, con los mismos parametros de generacion que el original.

## Limitaciones y advertencias

- Licencia krea-2-community-license ("other"): conviene revisar el PDF enlazado en el repo del modelo base antes de cualquier uso comercial, ya que impone restricciones comunitarias no detalladas en esta informacion.
- Al ser una cuantizacion w4a8, es esperable cierta perdida de calidad frente al modelo Turbo original en precision completa; no hay mediciones publicadas que cuantifiquen esa degradacion.
- Repositorio con solo 25 descargas y 0 likes, creado el 24 de diciembre de 2026: sin validacion comunitaria ni garantias de mantenimiento.
- No hay informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos de representacion.
- Riesgo de alucinacion visual en prompts ambiguos o detallados mas alla de la capacidad del modelo; es un comportamiento conocido de los modelos de difusion, no especifico de esta cuantizacion.
- La resolucion recomendada esta limitada a 4 MP y 2048 px de borde; superarla puede degradar la coherencia de la imagen.
- Requiere dependencias externas (ComfyUI y el nodo comfyui-native-quantizer) para un funcionamiento correcto; no es un archivo autonomo fuera de ese ecosistema.
- No es un modelo de lenguaje: no debe usarse para tareas de texto, agentes, razonamiento o tool calling.

## Enlaces

- [Repositorio en Hugging Face: makisekurisu-jp/Krea-2-w4a8](https://huggingface.co/makisekurisu-jp/Krea-2-w4a8)
- [Modelo base: krea/Krea-2-Turbo](https://huggingface.co/krea/Krea-2-Turbo)
- [Licencia krea-2-community-license (PDF)](https://huggingface.co/krea/Krea-2-Turbo/blob/main/LICENSE.pdf)
- [Nodo comfyui-native-quantizer](https://github.com/NidAll/comfyui-native-quantizer)
- [Krea 2 Raw](https://huggingface.co/krea/Krea-2-Raw)
- [Z-Image](https://huggingface.co/Tongyi-MAI/Z-Image)
- [Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)
- [MOSS-Image-Base](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base)
- [MOSS-Image-SFT](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT)
- [Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1)
- [Qwen-Image-2.1-Turbo](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo)
- [MiniMax-H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image)
- [Ideogram 4.6 dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)
