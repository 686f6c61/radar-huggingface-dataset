# Mathrix9008/MOSS-Image-Lora-SemirealismXuanDao

## Resumen

MOSS-Image-Lora-SemirealismXuanDao es un adaptador LoRA para el modelo de difusion texto-a-imagen MOSS-Image, desarrollado por el usuario Mathrix9008 y publicado en Hugging Face. Su proposito es aplicar un estilo visual concreto, denominado "guofeng semirealism" (fantasia china semi-realista), sobre la base OpenMOSS-Team/MOSS-Image-Base. El adaptador se distribuye en formato safetensors y esta pensado para su uso en ComfyUI junto al checkpoint MOSS-Image-SFT.

El LoRA se entrena sobre un conjunto de datos propio de 1.329 imagenes con descripciones en ingles, extraidas de videos generados por IA de varios creadores y sometidas a un proceso de curacion y "desensibilizacion" de prompts. Se publican tres checkpoints (EP5, EP7 y EP10); el autor recomienda EP7 con una intensidad de 1.0 como mejor equilibrio entre rostros expresivos en primeros planos y detalle de tejidos y profundidad en planos amplios.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de curacion de datos y entrenamiento LoRA para modelos de difusion open source, con comparativas visuales publicadas y configuraciones de entrenamiento trazables, aunque el modelo no cuenta aun con descargas ni validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MOSS-Image-Base, modelo de difusion texto-a-imagen |
| Parametros totales | No disponible (adaptador LoRA; rango 32 y alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16; el modelo base usa variantes int8 y GPTQ segun la model card) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 entrenado en BF16 sobre MOSS-Image-Base mediante una version modificada de KohakuMoss. Se uso el optimizador AdamW con tasa de aprendizaje constante de 1e-4, un 1% de warmup y un area objetivo de 1024² pixeles. El conjunto de datos, llamado final4, contiene 1.329 imagenes emparejadas con descripciones en ingles. Cada epoca recorre las 1.329 imagenes en 665 actualizaciones (lote de 2, con 664 pares y una imagen final).

El proceso de curacion consta de seis pasos: seleccion manual de videos y extraccion de fotogramas (casi 2.000 candidatas); generacion de descripciones con Florence-2-large-PromptGen-v2.0 en ComfyUI; filtrado por calidad con GPT (se conserva aproximadamente el 90% superior); eliminacion de marcas de agua mediante inpainting con OpenCV; revision y ampliacion de descripciones con GPT-6.2 Sol; y reescritura de plantillas repetitivas y palabras poco frecuentes con DeepSeek Flash para reducir la dependencia de formulas concretas. Los datos de entrenamiento no se distribuyen.

Se publican tres checkpoints: EP5 (5 epocas, 3.325 pasos, 6.645 muestras vistas), EP7 (7 epocas, 4.655 pasos, 9.303 muestras) y EP10 (10 epocas, 6.650 pasos, 13.290 muestras). El autor recomienda EP7. El entrenamiento se reanudo desde EP5 en el paso 3.325 hasta EP10.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con estilo de fantasia china semi-realista.
- Representacion de personajes de fantasia oriental (xianxia) en interaccion con el entorno, con rostros de inspiracion anime en primeros planos.
- Conservacion de detalles en planos amplios: pliegues de tejidos, iluminacion de faroles y profundidad de escena.
- Soporte de prompts en chino e ingles para describir escenas.
- Integracion en ComfyUI mediante el nodo LoraLoaderModelOnly entre el cargador de modelo y el muestreador.
- Ajuste de intensidad del adaptador (strength_model), con 1.0 recomendado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Ilustracion de portadas y escenas de fantasia china: el adaptador permite generar escenas con personajes xianxia y entornos detallados usando prompts descriptivos en chino o ingles, manteniendo un estilo coherente entre imagenes.
- Creacion de arte conceptual para videojuegos o animacion de ambientacion oriental: el LoRA reproduce rostros expresivos en primeros planos y detalle de vestuario y arquitectura en planos generales, util para explorar direcciones visuales antes de produccion.
- Generacion de imagenes para narrativa visual o novelas ligeras: con prompts que describan punto de vista, distancia y accion, se obtienen composiciones centradas en el personaje con fondo elaborado.
- Prototipado rapido en ComfyUI: el flujo de trabajo API incluido (EP7-api.json) permite automatizar la generacion por lotes de escenas con parametros fijos (25 pasos, CFG 3.0, resolucion 1536x1024).
- Comparacion y seleccion de checkpoints: el repositorio incluye 40 imagenes de comparativa entre EP0, EP3, EP5, EP7 y EP10 con el mismo prompt y semilla, util para evaluar el efecto del numero de epocas antes de fijar una version.
- Personalizacion de estilo en proyectos creativos: al ser un LoRA de rango 32, puede combinarse con otros adaptadores en el mismo modelo base para mezclar estilos, siempre que la compatibilidad de pesos lo permita.
- Investigacion sobre curacion de datos para difusion: la documentacion detalla el pipeline de seleccion, generacion de descripciones y reescritura, sirviendo como referencia metodologica para entrenar LoRAs de estilo con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta comparativas visuales cualitativas (8 grupos de imagenes con el mismo prompt, semilla y ajustes de muestreo entre EP0, EP3, EP5, EP7 y EP10), pero no metricas cuantitativas como FID, CLIP score o evaluaciones humanas normalizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio del adaptador ocupa 0.5 GB; el modelo base MOSS-Image-SFT y el codificador de texto qwen3.5_9b en GPTQ determinan el grueso del consumo.
- GPU recomendadas: no disponible. La model card cita resolucion de 1536x1024 y un codificador de texto de 9B en cuantizacion w4a8 GPTQ, lo que sugiere GPU con memoria amplia, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (flujo documentado con LoraLoaderModelOnly y nodo ResolutionSelector); no se documentan vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-Lora-SemirealismXuanDao | LoRA de estilo sobre MOSS-Image-Base | Rango 32 / alpha 32 (adaptador) | No disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| MOSS-Image-Base (OpenMOSS-Team) | Modelo base texto-a-imagen | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| MOSS-Image-SFT (OpenMOSS-Team) | Checkpoint ajustado del modelo base | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de otros LoRAs comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador de estilo; su calidad depende del modelo base MOSS-Image-SFT y de la configuracion de muestreo (25 pasos, CFG 3.0, Euler/simple).
- Los datos de entrenamiento provienen de videos generados por IA de varios creadores; el autor no distribuye el dataset y no se detalla la licencia de las imagenes originales.
- La "desensibilizacion de prompts" (reduccion de dependencia de formulas concretas) es un objetivo de diseno no cuantificado mediante experimentos independientes, segun el propio autor.
- Se documenta al menos un fallo cualitativo: en la escena 4 ("杏花小酌") EP5 genera un rostro duplicado; el autor conserva el resultado en la comparativa.
- El adaptador solo soporta prompts en chino e ingles; no se documenta soporte para otros idiomas.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No se especifican sesgos conocidos ni tasas de alucinacion (en generacion de imagenes, artefactos visuales) mas alla del caso documentado.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del codificador de texto asociados.
- El flujo de trabajo API requiere el nodo ResolutionSelector, que no forma parte de la instalacion estandar de ComfyUI.

## Enlaces

- Hugging Face: https://huggingface.co/Mathrix9008/MOSS-Image-Lora-SemirealismXuanDao
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Checkpoint SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Comparativa visual (carpeta comparisons/ del repositorio): https://huggingface.co/Mathrix9008/MOSS-Image-Lora-SemirealismXuanDao/tree/main/comparisons
- Flujo de trabajo API (workflows/EP7-api.json): https://huggingface.co/Mathrix9008/MOSS-Image-Lora-SemirealismXuanDao/blob/main/workflows/EP7-api.json
- Configuracion de entrenamiento EP5: https://huggingface.co/Mathrix9008/MOSS-Image-Lora-SemirealismXuanDao/blob/main/training/config-ep5.json
- Configuracion de entrenamiento EP10: https://huggingface.co/Mathrix9008/MOSS-Image-Lora-SemirealismXuanDao/blob/main/training/config-ep10.json
- Metricas de entrenamiento: https://huggingface.co/Mathrix9008/MOSS-Image-Lora-SemirealismXuanDao/blob/main/training/metrics.jsonl
- Sumas SHA-256: https://huggingface.co/Mathrix9008/MOSS-Image-Lora-SemirealismXuanDao/blob/main/SHA256SUMS.txt
