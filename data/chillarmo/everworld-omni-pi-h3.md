# Chillarmo/EverWorld-Omni-pi-h3

## Resumen

EverWorld-Omni-pi-h3 es un conjunto de adaptadores LoRA no oficiales publicados por Chillarmo (bajo el nombre de Chill Armo) que permiten ejecutar el modelo de generación de vídeo y audio EverWorld-Omni 1.0 Base en 2 o 4 pasos de muestreo dentro de ComfyUI. Los adaptadores son una conversión de los LoRA pi-H3 1.5 de Lakonik, destilados originalmente para MiniMax-H3 FL2VA mediante DWD (destilación de paso reducido con guiado sin clasificador), y adaptados aquí a la definición de modelo de Omni. Su relevancia inmediata es práctica: los adaptadores originales de pi-H3 fallan al cargar en los checkpoints podados de Omni por una discrepancia en la tabla de modulación temporal (8 columnas frente a 12), y esta conversión resuelve esa incompatibilidad conservando el ajuste fino propio de Omni.

El repositorio ocupa 4,7 GB e incluye dos variantes de adaptador en formato safetensors con cuantización INT8 ConvRot de 2,37 GB cada una: una para 2 pasos y otra para 4 pasos, además del script `convert_pih3_adapter.py` que generó ambas. El proyecto es experimental y no está verificado de forma exhaustiva: la generación texto-vídeo en 4 pasos se probó con una versión no DWD del mismo método, pero la calidad final de los ficheros DWD, la generación en 2 pasos, el condicionamiento por fotogramas de referencia y la calidad del audio están pendientes de validación. La licencia aplicable es el MiniMax H3 Community License Agreement, que excluye explícitamente la Unión Europea, el Reino Unido, la República de Corea y Estados Unidos.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base de difusión fresh-to-video con condicionamiento multimodal (EverWorld-Omni 1.0); no disponible la arquitectura interna del modelo base |
| Parámetros totales | No disponible (no aplica a adaptadores; el repositorio pesa 4,7 GB) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 ConvRot para los adaptadores; el checkpoint de difusión base usa `pruned_int8_convrot` |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (excluye UE, Reino Unido, Corea del Sur y EE. UU.); acceso con control de selección de país |
| Formato de pesos | safetensors (adaptador: `pi_h3_2step_omni.safetensors`, `pi_h3_4step_omni.safetensors`; 2,37 GB cada uno) |

## Arquitectura y entrenamiento

Los adaptadores derivan de pi-H3 1.5, un modelo destilado con DWD (few-step distillation, 2 y 4 pasos) cuyo entrenamiento se realizó sobre MiniMax-H3 FL2VA. La conversión para Omni se basa en un análisis en precisión completa que mostró que Omni 1.0 es un ajuste fino ligero de FL2VA: las capas de atención y MLP cambian entre un 0,05 y un 0,2 % respecto a FL2VA, mientras que la modulación temporal cambia entre un 1,5 y un 7 %. Un adaptador pi-H3 estándar reemplaza la modulación por completo, lo que descartaría precisamente la parte más modificada por EverWorld; la conversión suma el delta de pi-H3 sobre los pesos propios de Omni.

Concretamente, el script convierte `adaln_proj` en los 50 bloques y en la capa final como Omni más (pi-H3 menos FL2VA), reajustando la tabla de 8 a 12 columnas; hace lo mismo con la norma final y las capas de salida de vídeo y audio; reajusta la norma de salida DWD a la tabla de 12 columnas; y deja sin cambios los pares LoRA, el refinador de píxeles DWD y las capas de atención/MLP de los bloques 46 a 49 (el cambio de Omni allí es menor que el redondeo de INT8). La verificación reportada da un error relativo de 3e-07 para el adaptador de 4 pasos y de 7e-07 para el de 2 pasos en la modulación temporal convertida.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación conjunta de vídeo y audio (text-to-audio-video e image-to-audio-video).
- Condicionamiento por primer y último fotograma y por imágenes de referencia (aceptados por Omni, aunque no verificados con estos adaptadores).
- Ejecución acelerada en 2 o 4 pasos de muestreo en lugar del número de pasos del modelo base.
- Integración con ComfyUI mediante los nodos de ComfyUI-piFlow (`pi-H3 Adapter (2 or 4 steps)`).
- No dispone de capacidades de razonamiento, código, tool calling ni agentes: es un adaptador de generación audiovisual.

## Casos de uso

- Generación rápida de clips de vídeo en ComfyUI: cargar el adaptador de 2 pasos con el checkpoint Omni Base a 448×256, 22 fotogramas, sampler `euler` con BasicGuider y sigma shift de 12 para vídeo y 3 para audio.
- Prototipado de flujos texto-a-vídeo con audio en pipelines de generación de contenido: permite iterar en 2 o 4 pasos con una sola pasada del modelo, reduciendo el coste computacional frente al modelo sin destilar.
- Generación de imagen a vídeo con audio integrado para piezas cortas de redes sociales: el modelo base Omni acepta imagen de entrada y produce audio y vídeo en una sola inferencia.
- Evaluación de técnicas de destilación DWD sobre checkpoints ajustados: el script `convert_pih3_adapter.py` sirve como referencia reproducible para trasladar adaptadores few-step entre checkpoints de la misma familia.
- Reproducción de comparativas de calidad entre 2 y 4 pasos: el repositorio incluye ambos adaptadores con la misma metodología, lo que permite medir el compromiso velocidad/fidelidad en un mismo checkpoint.
- Base para desarrollo de workflows en ComfyUI-piFlow: el JSON `pi-H3-1_5-DWD.json` y los ajustes documentados (fuerza 1.0, `max_raw_t` 1.0, `final_step_size_scale` 0.5) sirven de plantilla para pipelines personalizados.
- Investigación sobre alineación de tablas de modulación temporal entre checkpoints podados: el método de suma de deltas frente al reemplazo directo está documentado y medido con errores relativos por debajo de 1e-06.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas reportadas son verificaciones técnicas: error relativo de 3e-07 (4 pasos) y 7e-07 (2 pasos) en la modulación temporal convertida, carga correcta de ambos ficheros en ComfyUI-piFlow sobre la definición de Omni, y una generación texto-a-vídeo coherente en 4 pasos a 448×256 y 22 fotogramas con una versión no DWD del mismo método. La calidad de los ficheros DWD, la generación en 2 pasos, el condicionamiento por fotogramas de referencia y la calidad del audio figuran como no verificados.

## Requisitos de hardware

- VRAM estimada para los adaptadores: 2,37 GB por fichero en INT8; el checkpoint de difusión base Omni (`everworld_omni_1.0_pruned_int8_convrot.safetensors`) y el codificador de texto `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` dominan el consumo real, no disponible la cifra exacta.
- El repositorio incluye además el VAE de audio `minimax_h3_audio_vae_fp32.safetensors` y el VAE de vídeo `minimax_h3_video_vae_int8_convrot.safetensors`.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; con los pesos INT8 ConvRot y el codificador de texto de 32B en NVFP4/AWQ el despliegue en consumo no está documentado.
- Opciones de despliegue: ComfyUI 0.50.0 con ComfyUI-piFlow 1.4.4 (verificado); librería `minimax-h3` según los metadatos del repositorio.
- Latencia y throughput: no disponibles; el beneficio documentado es la reducción a 2 o 4 pasos frente al modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EverWorld-Omni-pi-h3 (este) | Adaptador few-step para Omni 1.0 Base | 2 o 4 | MiniMax H3 Community License | Hugging Face, experimental | Conserva el ajuste fino de Omni; sin verificar calidad DWD |
| pi-H3 1.5 original (Lakonik) | Adaptador few-step para MiniMax-H3 FL2VA | 2 o 4 | MiniMax H3 Community License | Hugging Face | No carga en Omni por la tabla de 8 columnas |
| EverWorld-Omni Turbo | Modelo destilado a 6 pasos | 6 | No disponible | Hugging Face | Incompatible con estos adaptadores |
| MiniMax-H3 FL2VA | Modelo base estándar | No disponible | MiniMax H3 Community License | Hugging Face (Comfy-Org/MiniMax-H3) | El adaptador original de pi-H3 se aplica aquí, no estos ficheros |

## Limitaciones y advertencias

- Proyecto no oficial y experimental: no está respaldado por Lakonik, EverWorld ni MiniMax.
- Calidad de los ficheros DWD, generación en 2 pasos, condicionamiento por primer y último fotograma, imágenes de referencia y calidad de audio: todos marcados como no verificados.
- Incompatible con EverWorld-Omni Turbo, con MiniMax-H3 FL2VA (para este último deben usarse los adaptadores originales de pi-H3) y con otros LoRA de velocidad o turbo.
- Cada adaptador funciona únicamente con su número de pasos correspondiente; el de 2 pasos modifica más los últimos bloques que el de 4, por lo que puede alejarse más del aspecto original de Omni.
- pi-H3 se destiló sobre FL2VA y nunca entrenó con imágenes de referencia; los resultados con referencias son la parte menos predecible.
- La licencia MiniMax H3 Community License Agreement no cubre la Unión Europea, el Reino Unido, la República de Corea ni Estados Unidos, y la descarga requiere aceptación y selección de país; no debe usarse en esos territorios ni para fines contrarios a la política de uso aceptable.
- Riesgo de alucinación y sesgos del modelo base: no documentado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Chillarmo/EverWorld-Omni-pi-h3
- Modelo base: https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- Checkpoint ComfyUI de Omni: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI
- pi-H3 original: https://huggingface.co/Lakonik/pi-H3
- ComfyUI-piFlow: https://github.com/Lakonik/ComfyUI-piFlow
- Workflow pi-H3 1.5 DWD: https://github.com/Lakonik/ComfyUI-piFlow/blob/main/workflows/pi-H3-1_5-DWD.json
- Codificador de texto y VAE de audio: https://huggingface.co/Comfy-Org/MiniMax-H3
