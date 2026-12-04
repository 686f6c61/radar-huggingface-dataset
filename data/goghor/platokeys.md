# Goghor/PlatoKeys

## Resumen

PlatoKeys es una coleccion de pesos de alineacion en forma cerrada (matrices ridge, en formato `.safetensors`) que permiten conectar los espacios latentes de distintos encoders de texto, vision y audio con los de varios modelos generativos. No es un modelo generativo en si mismo: es un conjunto de "llaves" de calibracion que actuan como puente entre encoders, inspirado en el trabajo Plato's Key de Stanford Hazy Research y en la hipotesis de representacion platonica. Lo desarrolla el autor independiente Goghor y se publica bajo licencia Apache 2.0.

El paquete esta disenado para dos extensiones de ComfyUI: ComfyUI-PlatoKeys y ComfyUI-PandorasWorkspace. Su utilidad practica es sustituir encoders pesados por alternativas mas ligeras (por ejemplo, cambiar el encoder Qwen3.5-9B de MOSS-Image por un Qwen3.5-2B o un Gemma 4 E2B) sin reentrenar el modelo de destino, o habilitar capacidades nuevas como vision o audio hablado en modelos que originalmente solo aceptan texto (Z-Image-Turbo).

El repositorio ocupa 2.3 GB y contiene llaves para cinco destinos: MOSS-Image, Krea 2, Z-Image, un conjunto cross-modal audio/imagen y una carpeta de ablaciones con metricas de calibracion. Cada llave se evalua con tres metricas (TokCos, CtrCos y R²) que cuantifican la fidelidad de la alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices ridge de alineacion cross-encoder y cross-modal (no es un transformer generativo) |
| Parametros totales | No aplica (pesos de alineacion de 13,1 MB a 241 MB por fichero) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo destino) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada fichero contiene una matriz de regresion ridge calibrada en forma cerrada que proyecta el espacio latente de un encoder origen sobre el de un encoder destino. Las llaves se organizan por destino: `moss_image/` alinea hacia Qwen3.5-9B (4096 dimensiones), `krea2/` hacia la pila de 12 capas de Qwen3-VL-4B (12 x 2560 dimensiones), `z_image/` hacia Qwen3-4B (2560 dimensiones) y `cross_modal/` implementa puentes audio-imagen de un solo paso forward. Algunas llaves concatenan varias capas intermedias (por ejemplo, Gemma 4 E4B usa las capas [21, 28, 35, 42]) para mejorar la fidelidad de la proyeccion.

La calibracion se realiza sin entrenamiento end-to-end del modelo destino: se ajusta la matriz ridge sobre pares de representaciones y se reportan metricas de calidad. En el caso de las llaves de Z-Image con Qwen3-VL-4B, la calibracion se hizo solo con prompts de texto, lo que habilita vision de forma zero-training. Las llaves cross-tokenizer (Gemma 4 con SentencePiece hacia modelos con tokenizer BPE de Qwen) presentan metricas inferiores, lo que refleja la dificultad de alinear vocabularios distintos. La carpeta `ablations/` incluye variantes Procrustes, normalizaciones y PCA junto con JSON de metricas de calibracion.

## Capacidades

- Sustitucion de encoders en MOSS-Image: reemplazar Qwen3.5-9B por Qwen3.5-2B o Gemma 4 E2B/E4B manteniendo la fidelidad de representacion (TokCos hasta 0,8978 en la ruta recomendada).
- Inyeccion de encoders mas potentes en Krea 2: usar Qwen3.5-9B o Qwen3.5-2B sobre la pila de 12 capas de Qwen3-VL-4B (TokCos 0,9432 y 0,9352 respectivamente).
- Vision zero-training en Z-Image / Z-Image-Turbo: la llave Qwen3-VL-4B hacia Z-Image alcanza R² de 0,9964 calibrada solo con texto.
- Audio hablado sin transcripcion hacia Z-Image mediante llaves Gemma 4 E2B/E4B (texto y audio en el mismo espacio).
- Puentes cross-modales audio ambiental a imagen e imagen a sonido en un solo paso forward, sin transcripcion ni captioning intermedio.
- Compatibilidad con ComfyUI-PlatoKeys y ComfyUI-PandorasWorkspace, con descubrimiento recursivo de llaves en `models/plato_keys/` y `models/pandora_keys/`.
- Soporte de Patch CLIP (Plato Key) y Plato Key Encode, incluyendo Visual Fusion y `CLIPTextEncode` estandar.

## Casos de uso

- Reduccion de VRAM en pipelines de MOSS-Image: sustituir el encoder Qwen3.5-9B por Qwen3.5-2B con la llave ridge recomendada permite liberar memoria sin reentrenar el generador, manteniendo TokCos de 0,8978.
- Acelerar inferencia en Krea 2: usar la llave Qwen3.5-2B hacia Krea 2 (121 MB, TokCos 0,9352) reduce el coste del encoder manteniendo la coherencia semantica del texto.
- Prototipado de vision en Z-Image-Turbo: con la llave Qwen3-VL-4B hacia Z-Image se puede alimentar el modelo con imagenes de referencia sin haberlo entrenado para ello, gracias a la calibracion solo-texto.
- Generacion de imagenes a partir de audio ambiental: la llave `clap_env_audio_to_zimage_basis` permite convertir sonidos del entorno en imagenes en un solo paso, util para instalaciones artisticas o demos interactivas.
- Sonorizacion automatica de imagenes: la ruta inversa imagen a sonido en `cross_modal/` sirve para generar paisajes sonoros a partir de una imagen sin captioning intermedio.
- Sustitucion de tokenizers en entornos ComfyUI: las llaves cross-tokenizer Gemma 4 hacia Qwen permiten reutilizar encoders Gemma 4 en flujos que esperan BPE de Qwen, con metricas conocidas (R² 0,54-0,59 en MOSS-Image).
- Investigacion sobre representaciones platonicas: la carpeta `ablations/` con variantes Procrustes, normalizaciones y PCA facilita reproducir experimentos de alineacion entre espacios latentes.

## Benchmarks y rendimiento

Metricas de calibracion reportadas en la model card (TokCos, CtrCos, R²):

| Ruta | TokCos | CtrCos | R² |
|---|---:|---:|---:|
| Qwen3.5-2B → Qwen3.5-9B (MOSS-Image) | 0,8978 | 0,8402 | 0,7486 |
| Qwen3.5-2B stock ComfyUI → Qwen3.5-9B | 0,8859 | 0,8333 | 0,7371 |
| Gemma 4 E4B → Qwen3.5-9B | 0,8860 | 0,7638 | 0,5936 |
| Gemma 4 E2B → Qwen3.5-9B | 0,8556 | 0,7008 | 0,4739 |
| Qwen3.5-9B → Qwen3.5-2B (inversa) | 0,9433 | 0,9008 | 0,8384 |
| Qwen3.5-9B → Krea 2 | 0,9432 | 0,8798 | 0,7723 |
| Qwen3.5-2B → Krea 2 | 0,9352 | 0,8638 | 0,7412 |
| Gemma 4 E4B → Krea 2 | — | 0,7454 | 0,5400 |
| Gemma 4 E2B → Krea 2 | — | 0,7007 | 0,4698 |
| Qwen3-VL-4B → Z-Image | 0,9565 | 0,9672 | 0,9964 |
| Gemma 4 E4B → Z-Image | 0,9448 | 0,7483 | 0,5617 |
| Gemma 4 E2B → Z-Image | 0,9314 | 0,6884 | 0,4422 |

No se han publicado resultados de benchmarks generativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica al paquete en si; el consumo depende del modelo destino y del encoder origen elegido. Las llaves individuales ocupan entre 13,1 MB y 241 MB.
- GPU recomendadas: cualquier GPU capaz de ejecutar el pipeline ComfyUI de destino (RTX 3060 en adelante para Z-Image-Turbo; A100/H100 o RTX 4090 para MOSS-Image y Krea 2 con encoders grandes).
- Cabe en GPU consumer: si, siempre que el modelo destino quepa; el uso de llaves hacia encoders ligeros (Qwen3.5-2B, Gemma 4 E2B) reduce el requisito de VRAM frente al encoder original.
- Despliegue: ComfyUI con las extensiones ComfyUI-PlatoKeys o ComfyUI-PandorasWorkspace. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatoKeys (este repo) | Llaves de alineacion ridge | No aplica (13 MB - 241 MB por fichero) | Depende del destino | Apache 2.0 | Hugging Face + GitHub |
| Adaptadores LoRA convencionales | Ajuste fino de bajo rango | Depende del modelo base | Depende del base | Segun autor | Hugging Face |
| Proyecciones MLP entrenadas (p. ej. en pipelines de difusion) | Capa de proyeccion | No disponible | Depende del base | Segun autor | Hugging Face |
| Plato's Key (Stanford Hazy Research) | Metodo de calibracion en forma cerrada | No disponible | No disponible | No disponible | Blog de referencia |

No se dispone de comparativas cuantitativas publicas con estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, imagenes ni audio por si mismo; requiere ComfyUI y un modelo destino compatible.
- Las llaves cross-tokenizer (Gemma 4 hacia Qwen) muestran metricas notablemente inferiores (R² 0,44-0,59), lo que puede degradar la calidad frente a rutas con tokenizer compartido.
- La calibracion de vision en Z-Image se hizo solo con prompts de texto; el rendimiento real con imagenes puede diferir del reportado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- No se documentan sesgos, comportamiento multilingue ni evaluaciones de robustez.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Depende de dos extensiones de ComfyUI mantenidas por terceros; cambios en esas extensiones pueden romper la compatibilidad.
- Algunas metricas de TokCos no estan disponibles para las rutas Gemma 4 hacia Krea 2.

## Enlaces

- Hugging Face: https://huggingface.co/Goghor/PlatoKeys
- ComfyUI-PlatoKeys: https://github.com/Nynxz/ComfyUI-PlatoKeys
- ComfyUI-PandorasWorkspace: https://github.com/Nynxz/ComfyUI-PandorasWorkspace
- Blog Plato's Key (Stanford Hazy Research): https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key
