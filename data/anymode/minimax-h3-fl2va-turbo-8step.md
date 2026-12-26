# anyMODE/minimax-h3-fl2va-turbo-8step

## Resumen

`anyMODE/minimax-h3-fl2va-turbo-8step` es una coleccion de LoRAs de destilacion (pasos y CFG) para el modelo base **MiniMax-H3-FL2VA**, orientadas a generacion de video texto-a-video en ComfyUI. El objetivo es reducir el coste de inferencia a 8 pasos de muestreo con `CFG=1.0`, manteniendo la adherencia al prompt y la coherencia temporal del modelo base. El autor publica varias variantes con distintos compromisos entre calidad, adherencia, tamano de descarga y tolerancia al apilado de otras LoRAs.

El repositorio ocupa 9.2 GB en total y contiene siete ficheros LoRA en formato `safetensors` (los pesos del modelo base se distribuyen aparte). Las variantes van de 156 MB (version compactada al 90 % de energia de Frobenius) a 677 MB (variantes full-rank). El modelo base es MiniMax-H3-FL2VA y se recomienda ejecutarlo con el VAE `minimax_h3_video_vae_degrid_r4_fp16.safetensors`.

La relevancia practica esta en el ajuste de inferencia: 8 pasos con `CFG=1.0` simplifica mucho el grafo en ComfyUI y reduce el tiempo de generacion frente a un flujo con CFG y decenas de pasos, a cambio de depender estrictamente de los parametros recomendados (muestreador, scheduler y sigma shift).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MiniMax-H3-FL2VA (modelo base de generacion de video texto-a-video) |
| Parametros totales | No disponible (adaptadores LoRA de 156 a 677 MB por fichero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor referencia base en `pruned_int8_convrot` y `bf16`; los LoRA se publican en `safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (adaptadores LoRA) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de adaptadores LoRA de bajo rango sobre el modelo base **MiniMax-H3-FL2VA**, disenados para destilar tanto el numero de pasos de muestreo como la guia libre de clasificador: la inferencia se realiza en 8 pasos con `CFG=1.0`, lo que elimina la segunda pasada de cada paso necesaria cuando CFG > 1. Las variantes se distinguen por rango, estrategia de destilacion y recorte:

- `v2.5_longmot_full` (668 MB): pulido sobre `v2.4` con foco en movimiento largo y acabado "all-steps", con menos artefactos en manos y rejillas.
- `v2.3_balanced` (615 MB): variante recomendada por el autor por consistencia y suavidad de movimiento.
- `v2.4_sharp_full` (676 MB): full-rank, enfocada en adherencia al prompt y detalle limpio.
- `v2.2_self_distill_soup_a115_full` (677 MB): destilacion propia con "soup" de pesos y boost alfa 1.15.
- `v2_full_quality` (677 MB): turbo de 8 pasos sin boost, como referencia cruda de detalle.
- `v2_motion_soup_compact` (156 MB): poda al 90 % de energia de Frobenius para descarga y carga mas rapidas.
- `v1.0a_lora_stacking` (321 MB): orientada a apilado de LoRAs de sujeto/estilo y reduccion del estrobismo cada 4 fotogramas.

No se detallan en la model card el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO; el proceso declarado es destilacion de pasos y CFG sobre el modelo base. Ajustes recomendados de inferencia: `steps = 8`, `CFG = 1.0`, muestreador `euler`, scheduler `simple`, `MiniMaxH3SigmaShift` con `shift_video = 6.0` y `shift_audio = 3.0`, y fuerza de LoRA `1.0`.

## Capacidades

- Generacion de video texto-a-video en resoluciones de prueba 480p, 1152x640 (73 fotogramas a 30 fps) y 768p (22 fotogramas).
- Destilacion a 8 pasos de muestreo con CFG 1.0, reduciendo el coste computacional por generacion.
- Movimiento largo y coherente (variante `v2.5_longmot_full`).
- Adherencia al prompt reforzada en la variante full-rank `v2.4_sharp_full`.
- Compatibilidad con ComfyUI como flujo principal, incluido el nodo `MiniMaxH3SigmaShift`.
- Apilado con LoRAs de sujeto o estilo, con orden prescrito (primero la LoRA de sujeto, despues la turbo) y mitigacion de estrobismo con `v1.0a_lora_stacking`.
- Soporte de audio implicito en los ajustes de inferencia (`shift_audio = 3.0`), aunque no se detalla la salida de audio en la model card.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni vision general mas alla del pipeline video.

## Casos de uso

- Generacion rapida de prototipos de video en ComfyUI: con 8 pasos y CFG 1.0 el grafo se simplifica y el tiempo por iteracion baja, lo que permite explorar prompts y semillas en sesiones de diseno.
- Produccion de clips cortos para redes sociales: la resolucion de prueba 1152x640 a 30 fps (73 fotogramas, unos 2.4 segundos) encaja con piezas breves y permite reencolar varias generaciones en una sola GPU.
- Iteracion sobre estilo o sujeto con LoRAs adicionales: la variante `v1.0a_lora_stacking` esta pensada para apilar LoRAs de sujeto/estilo cuando aparecen estrobismos cada 4 fotogramas.
- Despliegue en entornos con VRAM o ancho de banda limitados: la variante compacta de 156 MB (poda al 90 % de energia de Frobenius) reduce descarga y tiempos de carga en maquinas con disco o memoria ajustados.
- Generacion de video con movimiento largo: `v2.5_longmot_full` incorpora entrenamiento especifico para secuencias con movimiento sostenido y menos degradacion de detalle.
- Integracion en pipelines automatizados de contenido: el flujo con CFG 1.0 elimina la doble pasada de inferencia, lo que abarata procesar lotes de prompts en segundo plano.
- Linea base para destilacion adicional o investigacion: las variantes full-rank (677 MB) y sin boost (`v2_full_quality`) sirven como referencia de calidad cruda al comparar tecnicas de destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base MiniMax-H3-FL2VA y del VAE, no del LoRA (los adaptadores suman 156-677 MB en disco y se pueden fusionar o cargar en memoria).
- GPU recomendadas: no disponibles; el autor solo cita compatibilidad con ComfyUI y pruebas a 480p, 1152x640 (73f @ 30fps) y 768p (22f).
- Cabe en GPU de consumo: no disponible; no se especifica VRAM minima ni maxima para las resoluciones de prueba.
- Opciones de despliegue: ComfyUI (flujo declarado), con base `minimax_h3_fl2va_pruned_int8_convrot.safetensors` o `bf16`, y VAE `minimax_h3_video_vae_degrid_r4_fp16.safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de video).
- Latencia y throughput: no disponibles; la reduccion a 8 pasos con CFG 1.0 implica aproximadamente la mitad de evaluaciones del modelo por paso respecto a CFG > 1, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| anyMODE/minimax-h3-fl2va-turbo-8step | LoRA turbo 8 pasos sobre MiniMax-H3-FL2VA | No disponible (156-677 MB por LoRA) | No disponible | No se publican benchmarks | No disponible | Hugging Face, ComfyUI |
| MiniMax-H3-FL2VA (base) | Modelo texto-a-video | No disponible | No disponible | No disponible | No disponible | Modelo base referenciado |
| Otras LoRAs turbo para video | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: antes de uso comercial es imprescindible verificar los terminos del repositorio y, sobre todo, la licencia del modelo base MiniMax-H3-FL2VA.
- Los resultados dependen de usar exactamente los parametros recomendados (8 pasos, CFG 1.0, `euler`, `simple`, sigma shift 6.0/3.0, fuerza 1.0); desviarse puede degradar calidad o producir artefactos.
- Solo se debe usar una LoRA turbo a la vez; combinaciones no previstas pueden romper la coherencia temporal.
- Al apilar LoRAs de sujeto o estilo puede aparecer estrobismo cada 4 fotogramas; el autor propone `v1.0a_lora_stacking` o reducir la fuerza de la LoRA de sujeto.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue del pipeline.
- No hay benchmarks publicados que permitan comparar calidad objetiva frente al modelo base sin destilar ni frente a otras LoRAs turbo.
- El repositorio no incluye los pesos del modelo base ni el VAE; el usuario debe obtenerlos por separado y asumir sus propios requisitos de licencia y hardware.
- La model card no detalla el dataset de destilacion, por lo que no es posible evaluar riesgos de memorizacion ni de contenido indeseado.
- El proyecto tiene 0 likes y 952 descargas en el momento de la consulta, y las variantes `v2.5` se publicaron apenas dos dias antes de la ultima actualizacion: es material reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anyMODE/minimax-h3-fl2va-turbo-8step
- Modelo base MiniMax-H3-FL2VA: no se proporciona URL en la informacion disponible.
- Paper, blog, repositorio o demo adicionales: no disponibles.
