# Anivarth/diffusion-twigs-pixeldit

## Resumen

Diffusion Twigs on PixelDiT (SPROUT) es un conjunto de pesos auxiliares para el modelo de difusion texto-a-imagen PixelDiT-1.3B de NVIDIA Labs (NVlabs). Lo desarrolla el usuario Anivarth y no constituye un modelo autonomo: el tronco PixelDiT-1.3B permanece congelado y se descarga desde su publicacion original, mientras que este repositorio contiene unicamente lo entrenado, es decir, un adaptador LoRA de rango 8 y tres "twigs" (cabezas ligeras) que predicen segmentacion, profundidad relativa y presencia de objetos.

La innovacion principal es SPROUT (self-prompting): la twig de presencia lee las caracteristicas del tronco en los pasos de muestreo 6, 10 y 14, y la lista de objetos predicha se convierte automaticamente en el prompt de generacion. Segun la model card, sobre 200 imagenes reservadas de COCO esto reduce KID de 5,47 a 3,64 (un 33 %) y mejora la legibilidad medida por un VLM en +0,22 puntos.

Es relevante para investigadores interesados en control y auto-prompting sobre modelos de difusion, y en el uso de senales auxiliares (segmentacion, profundidad) como realimentacion durante el muestreo, sin reentrenar el modelo base. El repositorio es de tamano practicamente nulo (0,0 GB reportados), lo que confirma que solo aloja pesos ligeros y no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion texto-a-imagen sobre tronco PixelDiT-1.3B (congelado) + LoRA rango 8 + twigs auxiliares |
| Parametros totales | Tronco PixelDiT-1.3B (1,3 mil millones); pesos entrenados en este repo: no disponible (LoRA rango 8 y tres twigs ligeros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`pixeldit_lora.safetensors`, `pixeldit_twigs.safetensors`) y `config.json` |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas. Primero, un LoRA de rango 8 aplicado a la atencion de PixelDiT-1.3B, entrenado durante 8.000 actualizaciones con batch 32 a 512 px sobre 15.000 imagenes del split train2017 de COCO. Segundo, tres twigs entrenados sobre una copia con stop-gradient del ultimo bloque de parches: `seg.*` (segmentacion de 133 clases), `depth.*` (profundidad relativa) y `presence.*` (presencia de objeto en 133 categorias, la que usa SPROUT). Tercero, el mecanismo SPROUT, que en los pasos de muestreo 6, 10 y 14 lee las caracteristicas del tronco con la twig de presencia y convierte la lista de objetos predicha en el prompt efectivo.

La mezcla de prompts de entrenamiento fue: 30 % prompts vacios, 35 % listas de objetos y 35 % captions. La model card documenta ademas tres modelos de ablacion: un adaptador residual que realimenta la segmentacion predicha en el flujo de tokens en lugar de via el prompt (sin cambios significativos: legibilidad +0,01), una twig de presencia entrenada 15.000 pasos sobre el tronco con LoRA congelado (KID de SPROUT 4,45 frente a 3,64 de la twig principal) y una twig de presencia de 3.000 pasos sobre PixelDiT totalmente congelado a 1024 px sin adaptador (legibilidad 2,16 → 2,67). No se detalla en la informacion disponible la composicion completa del dataset mas alla de COCO train2017, ni si hubo RLHF o DPO (no aplicable en un modelo de difusion de este tipo).

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image) usando el tronco PixelDiT-1.3B con el LoRA entrenado.
- Auto-prompting mediante SPROUT: generacion de imagenes a partir de un prompt vacio, ya que la twig de presencia infiere la lista de objetos y la usa como prompt.
- Prediccion auxiliar de segmentacion semantica de 133 clases.
- Prediccion auxiliar de profundidad relativa.
- Prediccion de presencia de objeto en 133 categorias.
- Realimentacion de senales auxiliares durante el muestreo (pasos 6, 10 y 14) para mejorar la fidelidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio en la informacion disponible.

## Casos de uso

- Investigacion en auto-prompting para difusion: permite estudiar como una senal auxiliar (presencia de objetos) puede sustituir al prompt textual en los primeros pasos del muestreo, con una mejora medida de KID de 5,47 a 3,64 sobre 200 imagenes de COCO.
- Generacion de imagenes sin prompt detallado: con SPROUT, el modelo puede partir de un prompt vacio y dejar que la twig de presencia determine los objetos, util en prototipado rapido de escenas.
- Control de composicion por categorias: la lista de objetos de 133 clases puede forzarse o inspeccionarse para dirigir que entidades aparecen en la imagen.
- Segmentacion y profundidad como subproducto: las twigs `seg.*` y `depth.*` permiten obtener mapas de segmentacion y profundidad relativa de las imagenes generadas, utiles para pipelines de datos sinteticos con anotaciones.
- Evaluacion de legibilidad con VLM: el incremento de +0,22 en legibilidad segun un VLM sirve como caso de estudio de metricas de calidad percibida en generacion condicionada.
- Reproduccion de ablaciones: los tres modelos de ablacion permiten comparar estrategias de realimentacion (adaptador residual frente a prompt) y de congelacion del tronco en experimentos controlados.
- Fine-tuning ligero sobre difusion: el LoRA de rango 8 demuestra un flujo de adaptacion de bajo coste sobre un tronco congelado de 1,3 mil millones de parametros.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes (200 imagenes reservadas de COCO):

| Metrica | Twig principal (SPROUT) | Twig larga (15k pasos) | Twig a 1024 px congelada |
|---|---|---|---|
| KID | 3,64 (frente a 5,47 sin SPROUT) | 4,45 | no disponible |
| Legibilidad VLM | +0,22 sobre linea base | no disponible | 2,16 → 2,67 |
| Adaptador residual (ablacion) | legibilidad +0,01, no significativo | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tronco PixelDiT-1.3B sugiere un consumo moderado, pero no se documentan cifras.
- GPU recomendadas: no disponible; por tamano del tronco (1,3 mil millones de parametros) es plausible que quepa en GPU de consumo, aunque no se confirma en la informacion.
- Cabe en GPU de consumo: no confirmado; el entrenamiento se hizo a 512 px con batch 32, lo que sugiere requisitos moderados, pero no se detalla el hardware usado.
- Opciones de despliegue: carga mediante `scripts/ada/tb_eval.py` (clase `PixelDiTTB`) del repositorio de GitHub `diffusion-twigs-image-video`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion en este contexto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffusion Twigs (este) | Tronco 1,3B + LoRA rango 8 + twigs | no aplica | KID 3,64 en COCO (200 imgs) | MIT | Hugging Face (pesos auxiliares) + GitHub |
| PixelDiT-1.3B (NVlabs) | 1,3B | no aplica | no disponible en esta ficha | no disponible | Publicacion original de NVlabs |
| Alternativas de difusion texto-a-imagen de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio tronco base.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar el tronco PixelDiT-1.3B desde su publicacion original; sin el, los pesos de este repositorio no son utilizables.
- Entrenado exclusivamente sobre COCO train2017 (15.000 imagenes) y a 512 px; el dominio y la resolucion estan acotados y no se documenta generalizacion fuera de COCO.
- Las categorias de segmentacion y presencia estan fijadas a 133 clases de COCO; objetos fuera de ese vocabulario no se predicen.
- Las metricas reportadas (KID, legibilidad VLM) provienen de solo 200 imagenes reservadas de COCO; la significancia estadistica fuera de ese conjunto no esta documentada.
- Riesgo de sesgo heredado del tronco y del dataset COCO (distribucion de categorias, sesgos sociales y geograficos no analizados en la model card).
- Riesgo de alucinacion visual: la twig de presencia puede predecir objetos incorrectos y convertirlos en prompt, condicionando la generacion hacia entidades no deseadas.
- La licencia MIT se declara en la model card, pero no se aclara la interaccion con la licencia del tronco PixelDiT de NVlabs; conviene verificar la licencia del modelo base antes de uso comercial.
- No se documentan cuantizaciones, idiomas soportados ni requisitos de hardware, lo que limita la planificacion de despliegue en produccion.
- El repositorio reporta 0,0 GB de tamano, coherente con pesos ligeros, pero no se detalla el tamano exacto de los safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/Anivarth/diffusion-twigs-pixeldit
- Modelo base: https://huggingface.co/NVlabs/PixelDiT
- Repositorio GitHub: https://github.com/AryamaVMurthy/diffusion-twigs-image-video
- Script de carga: `scripts/ada/tb_eval.py` (clase `PixelDiTTB`) dentro del repositorio anterior.
