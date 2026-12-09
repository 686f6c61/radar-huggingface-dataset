# Coldstack/agency-photo-retouch-v1

## Resumen

ColdStack `agency-photo-retouch-v1` es un adaptador LoRA de retoque fotográfico desarrollado por Coldstack sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusión de 4.000 millones de parámetros con licencia Apache-2.0. El adaptador está entrenado específicamente para corregir dominantes de color no deseadas —fundamentalmente el verde fluorescente típico de oficinas y el tungsteno cálido de interiores—, recuperar sombras subexpuestas y eliminar la neblina lavada, devolviendo la imagen a una iluminación diurna natural equilibrada.

El problema que aborda es concreto: los modelos de imagen base tienden a sobrecorregir el color y a producir resultados sobresaturados o con la estética "naranja-teal" cuando se les pide retocar fotografías con dominantes marcadas. Este LoRA se presenta como una alternativa "commercial-safe" (todo el pipeline de datos y el modelo base son Apache-2.0) que mejora métricas objetivas de fidelidad estructural y precisión de color frente al modelo base sin adaptador.

Se distribuye como un cartucho LoRA ligero (46,23 MB en formato bf16 para ComfyUI/Musubi y 92,43 MB en formato Diffusers) que se carga sobre el modelo base; no es un modelo autónomo. Su relevancia actual radica en la combinación de licencia permisiva, huella mínima y métricas de evaluación publicadas con un protocolo reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión (FLUX.2-klein-base-4B) |
| Parámetros totales | Adaptador LoRA: 240 tensores (bf16) / 160 tensores (Diffusers); modelo base: 4.000 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; resolución de evaluación 640 px lado largo) |
| Tipos de cuantización | bf16 (único formato publicado); el modelo base admite cuantizaciones de FLUX.2 |
| Idiomas soportados | No disponible (modelo de imagen, sin interfaz textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (variantes bf16 Musubi/ComfyUI y Diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA puro en `bf16` con `dim=16` y `alpha=16`, entrenado sobre el transformer de difusión de `FLUX.2-klein-base-4B`. La receta emplea una tasa de aprendizaje de `1e-4`, 150 pasos de entrenamiento con 15 pasos de calentamiento y muestreo de timesteps `flux2_shift`. El entrenamiento completo se realizó en 4,72 minutos sobre una única RTX 3090, lo que da una idea de la ligereza del ajuste.

El conjunto de datos consta de 300 pares de ejemplos con procedencia comercial segura: 180 pares de fotografías reales CC0-1.0 a las que se aplicaron fallos de iluminación simulados (dominante verde, tungsteno cálido, sombras tenues, neblina) y 120 pares del dataset Apache-2.0 `iitolstykh/NHR-Edit`. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares imagen-de-entrada / imagen-objetivo.

La innovación destacable no está en la arquitectura sino en el protocolo de evaluación: se construyen fallos de iluminación deterministas sobre fotografías reales CC0 para poder medir Delta-E y SSIM contra una verdad de referencia de cámara no manipulada, algo poco habitual en LoRAs de retoque.

## Capacidades

- Retoque fotográfico image-to-image: corrección de dominantes de color (verde fluorescente, tungsteno cálido) hacia luz diurna natural.
- Recuperación de sombras subexpuestas y eliminación de neblina o velo atmosférico.
- Mejora de fidelidad estructural global (SSIM) y de correlación de bordes de alta frecuencia frente al modelo base.
- Preservación de regiones faciales con mayor similitud que el modelo base (face SSIM 0,4705 frente a 0,4556).
- Control de saturación natural para evitar la estética sobresaturada "naranja-teal".
- Integración con pipelines de ComfyUI/Musubi y Diffusers.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM.
- Capacidades multilingües: no aplica.

## Casos de uso

- Retoque de fotografía de producto en e-commerce: corregir fotografías tomadas bajo fluorescente de oficina para que el color del producto coincida con la realidad, usando el LoRA en un pipeline image-to-image con 20 pasos y guidance 4.0.
- Normalización de fotos de catálogo inmobiliario: unificar la temperatura de color de interiores con tungsteno cálido hacia luz diurna consistente en lotes grandes, gracias a la baja huella del adaptador (46 MB) que permite cargarlo junto al base en una sola GPU.
- Postproducción de retratos corporativos: recuperar sombras subexpuestas en fotos de equipo tomadas en interiores con poca luz, manteniendo la similitud facial (métrica face SSIM validada).
- Limpieza de archivos fotográficos heredados: procesar imágenes con velo o neblina para recuperar contraste y saturación natural sin el exceso cromático típico de modelos base.
- Automatización de flujos de agencia publicitaria: integrar el LoRA en ComfyUI como paso de corrección de color previo a la entrega, con licencia Apache-2.0 que permite uso comercial sin restricciones de atribución adicionales.
- Generación de variantes de iluminación para pruebas A/B: aplicar el adaptador para producir versiones "luz diurna" de una misma escena y comparar percepción con las originales.
- Investigación en restauración de color: usar el protocolo de evaluación publicado (fallos deterministas sobre CC0) como referencia reproducible para comparar adaptadores de retoque.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 12 fotografías CC0 no vistas, con fallos de iluminación simulados, comparados contra la verdad de referencia de cámara no manipulada:

| Métrica (frente a ground truth real) | FLUX.2-klein-base-4B (stock) | agency-photo-retouch-v1 | Victorias por foto vs. stock |
|---|---:|---:|---:|
| Precisión de color (Delta-E, menor es mejor) | 41,89 | 37,10 (−4,79) | 12/12 (100,0 %) |
| Fidelidad estructural global (SSIM) | 0,5128 | 0,5437 (+0,031) | 11/12 (91,7 %) |
| PSNR (dB) | 14,28 | 15,14 (+0,86 dB) | 11/12 (91,7 %) |
| Correlación de bordes de alta frecuencia | 0,3549 | 0,3741 | 10/12 (83,3 %) |
| Saturación natural (p95 Sat, menor es menos saturado) | 0,7026 | 0,6644 | 9/12 (75,0 %; 1 empate, 2 peores) |
| SSIM de ROI de detalle / SSIM facial | 0,4500 / 0,4556 | 0,4769 / 0,4705 | Mejora en ambas |
| Fracción de "orange-teal slop" | 16,12 % | 14,45 % | 7/12 (58,3 %) |

Nota del autor: la textura de microdetalle (`lap_ratio_vs_gt`) fue de 0,51× frente a 0,64× del stock, es decir, el adaptador prioriza precisión de color y preservación estructural sobre microenfoque sintético. Los resultados se generaron a 640 px de lado largo, 20 pasos y guidance 4.0.

## Requisitos de hardware

- VRAM estimada: el adaptador añade una carga despreciable (46-92 MB); el requisito real lo marca `FLUX.2-klein-base-4B`. En bf16, el modelo base de 4B requiere aproximadamente 8-10 GB de VRAM para inferencia; con cuantizaciones de FLUX.2 puede reducirse.
- GPU recomendadas: RTX 3090 (usada para el entrenamiento), RTX 4090, A100, H100. Cualquier GPU con al menos 8-12 GB de VRAM debería poder ejecutar el base en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 y previsiblemente en RTX 4070 Ti o superiores con cuantización.
- Opciones de despliegue: Diffusers (variante `-diffusers.safetensors`), ComfyUI/Musubi (variante `-bf16.safetensors`). No se mencionan vLLM, llama.cpp ni TGI (no aplican a difusión).
- Latencia y throughput: no disponibles. El entrenamiento del LoRA requirió 4,72 minutos en una RTX 3090; la inferencia se ejecutó a 20 pasos y guidance 4.0 a 640 px, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agency-photo-retouch-v1 | LoRA de retoque sobre FLUX.2-klein-4B | 4B (base) | 640 px evaluado | Apache-2.0 | Hugging Face |
| FLUX.2-klein-base-4B (stock) | Modelo base de difusión | 4B | 640 px evaluado | Apache-2.0 | Hugging Face |
| NHR-Edit (iitolstykh) | Dataset de pares de edición | No aplica | No aplica | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros LoRAs de retoque comparables en la documentación proporcionada; la comparativa directa publicada es únicamente frente al modelo base stock.

## Limitaciones y advertencias

- El benchmark se construyó aplicando fallos de iluminación deterministas sobre fotos CC0; no cubre todos los tipos de degradación real (ruido de sensor, desenfoque, artefactos de compresión).
- El adaptador prioriza color y estructura sobre microdetalle: `lap_ratio_vs_gt` de 0,51× frente a 0,64× del stock, por lo que puede percibirse como menos nítido en texturas finas.
- `FLUX.2-klein-base-4B` puede introducir un pequeño desplazamiento de encuadre (~10 px) en ediciones image-to-image, lo que afecta a la comparación pixel a pixel.
- La heurística de conteo de caras de OpenCV igualó o superó la detección de referencia en 6 de 9 escenas con caras, pero quedó por debajo en 3; la preservación facial no es perfecta.
- La saturación natural empeoró frente al stock en 2 de 12 fotos (1 empate, 2 peores), por lo que el control de saturación no es universal.
- Riesgo de alucinación visual: como todo modelo generativo, puede inventar detalles en zonas reconstruidas; no es una herramienta de restauración forense.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los archivos `LICENSE` y `NOTICE` incluidos por el autor.
- Sin datos de sesgos demográficos ni de comportamiento en rostros de distintas etnias o condiciones de iluminación extremas.
- Modelo de imagen: no procesa texto ni instrucciones en lenguaje natural de forma directa; requiere pipeline de difusión con prompt y máscara o imagen de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/agency-photo-retouch-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset NHR-Edit: https://huggingface.co/datasets/iitolstykh/NHR-Edit
- Métricas completas: `metrics.json` dentro del repositorio
- Sumas de verificación: `SHA256SUMS` dentro del repositorio
