# kakkkarotto/Abomination_H3

## Resumen

Abomination_H3 es un merge personalizado ("Tri-PRISM") del modelo de generacion de video y audio MiniMax-H3, publicado por el usuario kakkkarotto en formato INT8 ConvRot podado para ComfyUI, con un peso de repositorio de 21 GB. Combina los modos Ref2VA y FL2VA del modelo base para reunir movimiento, adherencia a referencias visuales y generacion nativa de audio y video en un unico checkpoint.

El modelo se distribuye como un unico archivo `ABOMINATION_H3.safetensors` que debe colocarse en `ComfyUI/models/diffusion_models/` y funciona con los componentes Companion estandar del modelo base: el text encoder Qwen3-VL de 32B en version NVFP4 AWQ y los dos VAE (video en FP16 y audio en FP32) publicados en `Comfy-Org/MiniMax-H3`. Esta pensado para flujos de image-to-video y text-to-video con sintesis de audio sincronizada, con configuraciones recomendadas de 6 a 8 pasos y CFG 1.0.

Su relevancia es limitada pero concreta: se trata de un ajuste de la comunidad, con 0 descargas y 1 like en el momento de la consulta, orientado a usuarios de ComfyUI que quieran un checkpoint INT8 ya fusionado que reduzca el peso en VRAM respecto al BF16 y simplifique el cambio entre modos de referencia y first/last frame. No es un modelo nuevo entrenado desde cero, sino un derivado del MiniMax-H3 y sujeto a su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de MiniMax-H3; el modelo base usa un text encoder Qwen3-VL de 32B y VAE separados de video y audio) |
| Parametros totales | No disponible (repo de 21,0 GB en INT8 ConvRot podado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 ConvRot (formato nativo del checkpoint; no se debe forzar a FP8 ni BF16) |
| Idiomas soportados | No disponible |
| Licencia | other (MiniMax H3 Community License Agreement, con Acceptable Use Policy y restricciones de territorios excluidos) |
| Formato de pesos | safetensors (INT8 ConvRot, podado, para ComfyUI) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos publicados en la informacion proporcionada: la model card no describe la arquitectura interna del modelo base MiniMax-H3 ni del merge. Por los tags y la lista de componentes Companion se deduce que el sistema completo emplea un text encoder Qwen3-VL de 32B (disponible en NVFP4 AWQ, BF16 o INT8), un VAE de video en FP16 y un VAE de audio en FP32, con un pipeline de difusion para generar video y audio de forma nativa.

El checkpoint es un merge de tres componentes o ramas ("Tri-PRISM") sobre MiniMax-H3, orientado a combinar el movimiento y la adherencia a referencias de los modos Ref2VA y FL2VA con la generacion nativa de audio-video, empaquetado posteriormente por Comfy-Org en formato INT8 ConvRot podado. No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del merge.

## Capacidades

- Generacion de video a partir de imagen (image-to-video), con modo first/last frame (FL2VA) y modo de referencia (Ref2VA).
- Generacion de texto a video (T2V) mediante sintaxis estandar de MiniMax-H3.
- Generacion nativa de audio sincronizado con el video, usando el VAE de audio FP32.
- Sintaxis de referencia con etiquetas `<Picture 1>` y `<Video 1>` para condicionar la generacion con imagenes o videos de referencia.
- Ejecucion en ComfyUI con el nodo `Load Diffusion Model`, con `weight_dtype` en `default`.
- Compatibilidad con LoRAs Turbo externas (la model card indica que funciona tanto con ellas como sin ellas a 6-8 pasos).
- Soporte de tool calling / function calling: no disponible (no es una capacidad de un modelo de generacion de video).
- Capacidades multilingues: no disponibles explicitamente.

## Casos de uso

- Prototipado rapido de video a partir de imagen en ComfyUI: cargar el checkpoint en `diffusion_models/` junto con los VAE de Comfy-Org y generar clips con audio a 6-8 pasos y CFG 1.0, lo que permite iterar rapidamente en un entorno de investigacion.
- Interpolacion first/last frame para animacion de transiciones: usar el modo FL2VA para conectar dos fotogramas clave en una secuencia con movimiento coherente.
- Generacion condicionada por referencia: emplear el modo Ref2VA con `<Picture 1>` para mantener la apariencia de un personaje o producto a lo largo de la secuencia generada.
- Creacion de clips con audio integrado: aprovechar la generacion nativa de audio-video para producir piezas con pista de sonido sincronizada sin un pipeline de audio independiente.
- Evaluacion de despliegue en VRAM reducida: al estar en INT8 ConvRot podado (21 GB), sirve para probar el modelo base en GPUs donde la version BF16 no entra, manteniendo el text encoder en NVFP4 AWQ.
- Generacion de material de previsualizacion para productos: combinar imagenes de producto con referencias y generar videos cortos con audio para presentaciones o redes sociales.
- Investigacion sobre merges de modelos de video: el enfoque Tri-PRISM es un caso practico para estudiar como se comportan los merges entre modos Ref2VA y FL2VA en un modelo base de difusion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del checkpoint del modelo: 21 GB de disco; en inferencia, la model card no indica la VRAM exacta, pero al ser INT8 ConvRot podado el requisito seria inferior al de un BF16 equivalente.
- VRAM adicional: el text encoder Qwen3-VL de 32B (en NVFP4 AWQ reduce el peso, pero sigue siendo considerable) mas los VAE de video y audio, lo que eleva el total por encima de lo que indica unicamente el tamano del checkpoint.
- GPUs recomendadas: no indicadas en la model card; por tamano del checkpoint son razonables GPUs de 24 GB o mas (RTX 4090, L40S, A100/H100 para mayor margen con el text encoder).
- Cabe en GPU consumer: previsiblemente en tarjetas de 24 GB o superiores si se usa el text encoder cuantizado; no confirmado por el autor.
- Opciones de despliegue: ComfyUI (unica libreria declarada, `library_name: comfyui`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; lo unico indicado es que 6-8 pasos funcionan de forma limpia con y sin LoRAs Turbo y que se recomienda CFG 1.0, sampler `lcm`/`simple` o `euler`/`beta57`, y Flow Shift de 12 para video y 2 para audio.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion / peso | Licencia | Disponibilidad |
|---|---|---|---|---|
| Abomination_H3 | Merge MiniMax-H3 (Ref2VA + FL2VA + audio) | INT8 ConvRot, 21 GB | MiniMax H3 Community License (other) | Hugging Face, 0 descargas |
| MiniMax-H3 (MiniMaxAI/MiniMax-H3) | Modelo base de generacion de video y audio | Original del autor | MiniMax H3 Community License | Hugging Face |
| Comfy-Org/MiniMax-H3 | Empaquetado oficial para ComfyUI | NVFP4 AWQ, BF16/INT8 | MiniMax H3 Community License | Hugging Face |

No se dispone de datos detallados de parametros, contexto ni rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion se limita a la naturaleza del derivado, formato y licencia.

## Limitaciones y advertencias

- Es un merge de la comunidad sin resultados de benchmarks publicados; el autor no documenta evaluaciones cuantitativas de calidad frente al modelo base.
- El estado del repositorio (0 descargas, 1 like) indica que el checkpoint no ha sido validado por una comunidad amplia.
- No se debe cambiar `weight_dtype` de `default` a FP8 o BF16, segun la model card: hacerlo puede degradar o romper la inferencia al estar en INT8 ConvRot.
- Requiere descargar y configurar manualmente el text encoder y los dos VAE desde `Comfy-Org/MiniMax-H3`; sin ellos el checkpoint es inutilizable.
- La licencia es "other" y remite a la MiniMax H3 Community License Agreement, que incluye aceptable use policy y restricciones de territorios excluidos: es necesario revisarla antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; al tratarse de un modelo generativo de video, cabe esperar artefactos visuales y temporales propios de la familia.
- No hay datos sobre cobertura de idiomas, contexto de prompts, resolucion o duracion maxima de video en la informacion disponible.
- El nombre del checkpoint ("Abomination") y su naturaleza de merge experimental sugieren que no esta pensado como una version de produccion estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kakkkarotto/Abomination_H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Componentes Companion (text encoder y VAE): https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia MiniMax H3 Community License Agreement: https://huggingface.co/MiniMaxAI/MiniMax-H3
