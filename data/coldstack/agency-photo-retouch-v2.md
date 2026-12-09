# Coldstack/agency-photo-retouch-v2

## Resumen

`agency-photo-retouch-v2` es un adaptador LoRA de retoque fotografico desarrollado por Coldstack sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`. Su funcion es corregir defectos de iluminacion y color en fotografias (dominantes de fluorescente verde, tungsteno calido, subexposicion, neblina, vineteado) mediante un pipeline de imagen a imagen, devolviendo una version retocada que se aproxima a la captura original de camara sin los defectos introducidos.

Se trata de la segunda version del adaptador, entrenada de forma nativa a 1024 px en bf16 sobre una unica RTX 3090 en 16,09 minutos, frente a los 640 px de la v1. El autor reporta mejoras medibles en precision de color (Delta-E), fidelidad estructural (SSIM), PSNR y correlacion de bordes de alta frecuencia sobre 12 fotografias CC0 no vistas durante el entrenamiento, comparando siempre contra el modelo base sin adaptador.

Su relevancia practica radica en dos factores: la licencia Apache-2.0 (declarada como apta para uso comercial) y su tamano reducido (44-88 MB segun el formato de pesos), lo que permite integrarlo como un paso adicional en flujos de edicion de imagen existentes con FLUX.2 sin reentrenar ni desplegar un modelo completo. No es un modelo generativo autonomo: requiere el modelo base para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusion FLUX.2-klein-base-4B |
| Parametros totales | no disponible (el adaptador pesa 44,09 MB en bf16 y 88,15 MB en formato diffusers) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | bf16 nativo; no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | no disponible (no aplica a la tarea de retoque) |
| Licencia | Apache-2.0 (marcado como `commercial_safe: true`) |
| Formato de pesos | safetensors (dos variantes: `diffusers` con claves `diffusion_model.*` y `bf16` con claves `lora_unet_*`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango que se inyecta en el modelo de difusion FLUX.2-klein-base-4B, un transformer de difusion de 4B parametros orientado a edicion de imagen. El entrenamiento se realizo a resolucion nativa de 1024 px en precision bf16, con una duracion de 16,09 minutos sobre una sola GPU RTX 3090. No se detallan en la informacion disponible el numero de pasos, el rango del LoRA, la tasa de aprendizaje ni la composicion exacta del dataset de entrenamiento.

La evaluacion del autor aplica defectos de iluminacion sinteticos controlados (dominante fluorescente verde, dominante de tungsteno calido, subexposicion, neblina y vineteado) sobre 12 fotografias CC0 no vistas, lo que permite comparar cada salida contra la fotografia original de camara sin defectos. Las metricas se calculan directamente sin post-alineacion, y el autor advierte que las salidas pueden desplazar el encuadre unos pocos pixeles respecto al recorte de origen, algo comun en todas las ejecuciones de edicion de imagen con FLUX.2-klein-base-4B.

## Capacidades

- Correccion de color: reduce dominantes de iluminacion y aproxima la salida a la verdad de camara (Delta-E de 36,35 frente a 39,51 del modelo base).
- Correccion de exposicion: recupera imagenes subexpuestas y reduce neblina.
- Reduccion de vineteado: mitiga el oscurecimiento de esquinas.
- Retoque de retrato, producto, inmobiliaria y fotografia de calle (los conjuntos de prueba cubren estos dominios).
- Preservacion de estructura: mantiene la fidelidad global de la imagen (SSIM de 0,7283 frente a 0,6780 del base).
- Nitidez de textura fina equilibrada: `lap_ratio` de 1,836, evitando el sobrenitidez del modelo base (2,990) y superando la v1 (0,51).
- No incluye tool calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un adaptador de imagen a imagen.

## Casos de uso

- Retoque de fotografia de producto en ecommerce: se aplica el LoRA sobre el modelo base en un flujo de edicion para normalizar dominantes de color de estudio y recuperar detalle en tomas subexpuestas, manteniendo la fidelidad estructural que exige una ficha de producto.
- Fotografia inmobiliaria: corrige mezclas de luz calida y fluorescente habituales en interiores y reduce el vineteado de objetivos gran angular, con salida nativa a 1024 px adecuada para listados web.
- Retrato corporativo y de agencia: normaliza la temperatura de color de oficinas con fluorescente verde sin alterar rasgos faciales, gracias a la preservacion de SSIM reportada.
- Limpieza de archivo fotografico: procesado por lotes de imagenes de camara con defectos de iluminacion conocidos, usando la variante bf16 con Musubi Tuner y un multiplicador de LoRA de 1,0.
- Preprocesado para pipelines de vision por computador: normalizar color e iluminacion antes de tareas de deteccion o segmentacion, reduciendo la variabilidad de dominio.
- Integracion en ComfyUI para estudios de diseno: nodo Load LoRA con fuerza entre 0,7 y 1,0 sobre FLUX.2-klein-base-4B, 20 pasos y `guidance_scale = 4.0`, para retoque interactivo con control fino del grado de correccion.
- Correccion de fotografia de calle y senalizacion: el conjunto de evaluacion incluye senalizacion urbana, donde el adaptador reduce la saturacion excesiva (11 de 12 fotos con menor saturacion que el base).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 12 fotografias CC0 no vistas, a 1024 px, comparando contra la verdad de camara sin defectos:

| Metrica frente a verdad de camara | FLUX.2-klein-base-4B (1024 px) | agency-photo-retouch-v2 (1024 px) | Victorias por foto |
|---|---:|---:|---:|
| Precision de color (Delta-E, menor es mejor) | 39,51 | 36,35 | 12/12 (100,0%) |
| Fidelidad estructural global (SSIM) | 0,6780 | 0,7283 | 12/12 (100,0%) |
| PSNR (dB) | 15,33 | 16,25 | 12/12 (100,0%) |
| Correlacion de bordes de alta frecuencia | 0,6644 | 0,7067 | 12/12 (100,0%) |
| Saturacion natural (p95, menor es menos saturado) | 0,762 | 0,731 | 11/12 (1 empate, 0 peor) |
| Nitidez de textura fina (`lap_ratio` vs. GT) | 2,990 | 1,836 (3,6x frente a v1: 0,51) | Detalle equilibrado, sin sobrenitidez |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un adaptador de retoque fotografico.

## Requisitos de hardware

- El adaptador en si ocupa 44,09 MB (bf16) o 88,15 MB (diffusers), por lo que el requisito real de VRAM lo determina el modelo base FLUX.2-klein-base-4B.
- VRAM estimada para el modelo base a 1024 px en bf16: no disponible en la informacion proporcionada; para un transformer de difusion de 4B parametros suele requerir del orden de 10-16 GB, pero no se confirma en la documentacion.
- GPU de referencia del autor: RTX 3090 (entrenamiento del LoRA en 16,09 minutos); se espera que la inferencia quepa en GPUs consumer de gama alta con suficiente VRAM para el modelo base.
- Opciones de despliegue documentadas: ComfyUI (nodo Load LoRA o LoraLoaderModelOnly) y Musubi Tuner CLI (`flux_2_generate_image.py` con `--model_version klein-base-4b`).
- Parametros de inferencia recomendados: 20 pasos, `guidance_scale = 4.0`, lado largo de salida 1024 px, fuerza de LoRA entre 0,7 y 1,0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion nativa | Licencia | Estado |
|---|---|---|---|---|
| Coldstack/agency-photo-retouch-v2 | LoRA sobre FLUX.2-klein-base-4B | 1024 px | Apache-2.0 | Publicado (0 descargas) |
| Coldstack/agency-photo-retouch-v1 | LoRA sobre FLUX.2-klein-base-4B | 640 px | no disponible | Version anterior |
| FLUX.2-klein-base-4B (sin adaptador) | Modelo base de difusion | 1024 px | no disponible | Modelo de referencia |

Frente a la v1, la v2 duplica la resolucion nativa, mejora la nitidez de textura fina (1,836 frente a 0,51 en `lap_ratio`) y anade evaluacion cuantitativa sobre 12 fotos. Frente al modelo base sin adaptador, mejora las cinco metricas de fidelidad reportadas, a costa de un paso adicional de inferencia. No se dispone de comparacion con otros adaptadores de retoque de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin descargas ni likes en el momento de la ficha: no hay validacion independiente de las metricas, que proceden exclusivamente del autor.
- El benchmark usa defectos de iluminacion sinteticos sobre 12 fotos; el rendimiento en condiciones reales mas variadas no esta medido.
- Desplazamiento de encuadre de unos pocos pixeles respecto al recorte de origen, comun a todas las ejecuciones de FLUX.2-klein-base-4B; las metricas no aplican post-alineacion.
- El adaptador no funciona de forma autonoma: requiere descargar y ejecutar el modelo base FLUX.2-klein-base-4B, cuya licencia y requisitos de hardware deben verificarse por separado.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede introducir o eliminar detalles finos al reconstruir la imagen; el autor no documenta una evaluacion especifica de este riesgo.
- Sesgos: no documentados; al entrenar sobre fotografia CC0, la representacion de tonos de piel y condiciones de iluminacion no occidentales puede estar infrarepresentada.
- Licencia Apache-2.0 declarada como apta para uso comercial, pero el uso comercial combinado con el modelo base depende de la licencia de FLUX.2-klein-base-4B, no verificada en esta informacion.
- No se documentan idiomas ni capacidades de texto: no es aplicable como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/agency-photo-retouch-v2
- Version anterior: https://huggingface.co/Coldstack/agency-photo-retouch-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Pesos diffusers: https://huggingface.co/Coldstack/agency-photo-retouch-v2/resolve/main/agency-photo-retouch-v2-diffusers.safetensors
- Pesos bf16: https://huggingface.co/Coldstack/agency-photo-retouch-v2/resolve/main/agency-photo-retouch-v2-bf16.safetensors
- Sumas de verificacion: https://huggingface.co/Coldstack/agency-photo-retouch-v2/resolve/main/SHA256SUMS
