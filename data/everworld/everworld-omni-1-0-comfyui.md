# EverWorld/EverWorld-Omni-1.0-ComfyUI

## Resumen

EverWorld-Omni-1.0-ComfyUI es un paquete de pesos de difusion de un solo archivo (single-file) preparado para ComfyUI del modelo generativo multimodal EverWorld-Omni-1.0, desarrollado por EverWorld. El modelo genera video y audio estereo sincronizado de forma conjunta a partir de texto, imagenes (primer y ultimo fotograma) y referencias de personajes, objetos y escena. Se distribuye como derivado cuantizado del modelo MiniMax-H3, con variantes Base y Turbo en BF16, FP8 scaled e INT8 ConvRot.

La ficha tecnica destacable es su tamano de 33B parametros y su enfoque "Compose2VA": permite combinar un fotograma inicial o final con referencias de personajes en un mismo grafo de ComfyUI, manteniendo el mismo checkpoint cargado para generar video y sonido estereo a 32 kHz con 24 fps. El modo Turbo genera en 6 pasos frente a los 50 pasos del modo Base.

Su relevancia actual radica en la disponibilidad de flujos de trabajo listos para ComfyUI (T2VA, I2VA, FL2VA, Ref2VA) y pesos cuantizados que reducen los requisitos de memoria, ademas de un repositorio base con 30.339 descargas y 22 'likes' a fecha de la consulta. La licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales que excluyen la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (derivado de MiniMax-H3, tag minimax-h3), single-file para ComfyUI |
| Parametros totales | 33B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 scaled, INT8 ConvRot |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (single-file, integrable en ComfyUI) |

## Arquitectura y entrenamiento

El modelo se describe como un modelo de difusion derivado de MiniMax-H3 (la model card lo etiqueta como Model Derivative de MiniMax-H3 bajo la MiniMax H3 Community License Agreement). Se distribuye en un formato de un solo archivo pensado para cargarse directamente en ComfyUI. Existen dos variantes operativas, Base y Turbo: el modo Turbo reduce la inferencia a 6 pasos, frente a los 50 pasos del modo Base, lo que apunta a destilacion o entrenamiento de pocos pasos ("few-step" en los tags).

La generacion combina video a 24 fps (con resolucion de ejemplo 768 x 448 y 124 fotogramas, equivalentes a unos cinco segundos) y audio estereo a 32 kHz de forma sincronizada. El paquete incluye nodos propios de ComfyUI como MiniMaxH3ReferenceToVideo y MiniMaxH3AddGuide para condicionar referencias y fotogramas de guia (primer o ultimo) sobre el mismo grafo. No se dispone de datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Se referencia el dataset EverWorld/EverWorld-Omni-1.0-MultiRef300 como dataset asociado.

## Capacidades

- Generacion de video a partir de texto (T2VA, text-to-video con audio).
- Generacion de video a partir de imagen: primer fotograma (I2VA) y primer y ultimo fotograma (FL2VA).
- Generacion condicionada por multiples referencias (Ref2VA): personajes, objetos y escena.
- Generacion conjunta de audio estereo sincronizado con el video (synchronized-audio-video) a 32 kHz.
- "Compose2VA": combinacion de un fotograma de guia (inicial o final) con referencias de personaje en un mismo grafo, reutilizando el mismo checkpoint.
- Modos Base (50 pasos) y Turbo (6 pasos) para intercambiar calidad por velocidad.
- Cuantizaciones integradas BF16, FP8 scaled e INT8 ConvRot para ajustar el uso de memoria.
- Flujos de trabajo listos para ComfyUI (T2VA, I2VA, FL2VA, Ref2VA).
- Soporte multi-idioma: no disponible.

## Casos de uso

- Prototipado rapido de shots publicitarios: con el modo Turbo (6 pasos) se generan unos cinco segundos a 768 x 448 con audio estereo, utiles para validar ideas antes de producir a mayor calidad.
- Generacion de video con audio sincronizado para redes sociales: el modelo produce video y sonido juntos en una sola pasada, evitando un pipeline separado de audio y sincronizacion posterior.
- Animacion de fotografias (I2VA): a partir de un primer fotograma (por ejemplo, un retrato) se genera movimiento con camara y audio asociado.
- Interpolacion de principio a fin (FL2VA): dados dos fotogramas inicial y final se sintetiza el movimiento intermedio para transiciones planificadas.
- Direccion de personajes con referencias (Ref2VA): se fijan personajes, objetos y escena mediante imagenes de referencia, util para mantener consistencia entre tomas.
- Compose2VA para casting y framing: combinar un primer fotograma con una referencia de personaje permite encuadrar una toma mientras se introduce un personaje nuevo en el plano.
- Integracion en ComfyUI para artistas y equipos creativos: los workflows JSON predefinidos permiten montar un pipeline sin escribir codigo.
- Generacion de escenas con sonido de ambiente y locucion: el modelo aporta audio estereo directamente, adecuado para brolls narrados o animaticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Turbo INT8 ConvRot ocupa 31,70 GiB, lo que marca un piso de memoria en torno a esos 32 GiB para cargar los pesos mas el margen de activaciones y latentes.
- Variantes: existen BF16, FP8 scaled e INT8 ConvRot; el INT8 es la mas compacta y la recomendada para hardware con menor VRAM.
- GPU de centro de datos: A100 80 GB, H100 80 GB o H200 141 GB son adecuadas para modelos de 33B en BF16 y para el modo Base de 50 pasos.
- GPU de consumo: las RTX 4090 (24 GB) no pueden cargar el archivo INT8 de 31,70 GiB completo en VRAM sin mecanismos de offload o estrategias de intercambio; no disponible si existen variantes mas pequenas.
- Opciones de despliegue: ComfyUI (con workflows T2VA, I2VA, FL2VA, Ref2VA) y CLI (el autor referencia un ejemplo CLI "Turbo CLI example"). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible, salvo la referencia del modo Turbo a 6 pasos frente a 50 del Base. La demo T2VA en Turbo INT8 produce unos cinco segundos (124 fotogramas a 24 fps, 768 x 448).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EverWorld-Omni-1.0 (BD ComfyUI) | 33B | no disponible | 6 pasos Turbo / 50 Base | MiniMax H3 Community License (excluye UE, UK, Corea del Sur y USA) | Hugging Face, 30.339 descargas |
| MiniMax-H3 | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (MiniMaxAI/MiniMax-H3) |
| Modelos de video-audio open source alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restriccion territorial de licencia: la licencia MiniMax H3 Community License Agreement excluye la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos. Al descargar se debe confirmar pertenencia al territorio aplicable.
- Licencia "other": no es una licencia permisiva estandar; es imprescindible revisar LICENSE y NOTICE, y existe una Acceptable Use Policy.
- Es un derivado cuantizado de MiniMax-H3, sujeto a las condiciones de licencia del modelo base.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de calidad o sesgo.
- Riesgo de alucinacion visual y sonora: como modelo de difusion, puede generar contenido inconsistente con las referencias.
- Sin datos publicados sobre el dataset de entrenamiento ni sobre evaluaciones de seguridad.
- Limitacion de memoria: con 31,70 GiB en INT8, el despliegue en GPU de consumo requiere offload y puede degradar la latencia.
- El workflow Ref2VA de ejemplos acepta dos imagenes; para combinar referencias y fotogramas de guia hay que anadir el nodo MiniMaxH3AddGuide (Compose2VA no tiene JSON propio entre los cuatro flujos iniciales).
- El filtro territorial impide su uso en produccion en la UE, el Reino Unido, Corea del Sur y EE. UU.

## Enlaces

- Hugging Face: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI
- Modelo base: https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- Modelo base cuantizado: https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- Variante Turbo: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/blob/main/LICENSE
- NOTICE: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/blob/main/NOTICE
- GitHub: https://github.com/everworld-games/EverWorld-Omni
- Dataset MultiRef300: https://huggingface.co/datasets/EverWorld/EverWorld-Omni-1.0-MultiRef300
- Dataset MultiRef-Compass: https://huggingface.co/datasets/zxhhhhhh/MultiRef-Compass
- Reproductor del proyecto: https://everworld.games/en/omni/#film
- Video de introduccion (EN): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.en.mp4
- Pesos Turbo INT8: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/diffusion_models/everworld_omni_1.0_turbo_int8_convrot.safetensors
- Workflow T2VA: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_t2va.json?download=true
- Workflow I2VA: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_i2va.json?download=true
- Workflow FL2VA: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_fl2va.json?download=true
- Workflow Ref2VA: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI/resolve/main/workflows/everworld_omni_ref2va.json?download=true
