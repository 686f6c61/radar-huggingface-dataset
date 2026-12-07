# Lifec-321/trellis2-quantized-v3

## Resumen

TRELLIS.2 Quantized v3 es una versión cuantizada del modelo image-to-3D microsoft/TRELLIS.2-4B, publicada por el usuario independiente Lifec-321. El paquete incluye los cinco modelos de flujo del pipeline original convertidos a INT4/INT8 mediante GPTQ, reduciendo el peso de 13,1 GB a 5,4 GB, junto con los decodificadores en FP16 (2,0 GB) y un script autónomo que ejecuta el pipeline completo de imagen a malla 3D texturizada en formato GLB. El objetivo es hacer viable la generación 3D en GPUs de consumo con 6-8 GB de VRAM y 6-8 GB de RAM de sistema.

El modelo base, TRELLIS.2-4B de Microsoft, es un sistema de generación 3D estructurado (structured 3D latents) que combina un transformer de flujo con decodificadores de voxels y mallas; el pipeline completo incluye dependencias como DINOv3 para extracción de features y RMBG-2.0 para segmentación de fondo. Esta versión cuantizada mantiene la licencia MIT sobre los pesos, aunque el pipeline completo hereda restricciones no comerciales de sus dependencias.

Se trata de un lanzamiento temprano ("early release"): todas las mediciones se realizaron en GPUs NVIDIA L4 en la nube y los resultados de "GPU pequeña" son límites simulados, no ejecuciones reales en hardware de consumo. La calidad medida es un LPIPS medio de 0,081 frente a FP16 sobre 40 imágenes, diferencia comparable a la que produce cambiar la semilla aleatoria en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de flow matching para 3D estructurado (trellis2), cinco modelos de flujo cuantizados + decodificadores FP16 |
| Parametros totales | No disponible (modelo base TRELLIS.2-4B, 4B nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ INT4/INT8 (modelos de flujo); decodificadores en FP16 |
| Idiomas soportados | No disponible (modelo multimodal imagen-a-3D, no orientado a texto) |
| Licencia | MIT en los pesos; pipeline completo no comercial por dependencias |
| Formato de pesos | Pesos cuantizados GPTQ + decodificadores FP16; salida en GLB, PLY |
| Tamano del repo | 7,4 GB (5,4 GB modelos de flujo cuantizados + 2,0 GB decodificadores FP16) |
| Pipeline | image-to-3d |
| Modelo base | microsoft/TRELLIS.2-4B |
| Requisitos de software | Python 3.10, PyTorch 2.6, CUDA 12.4, extensiones CUDA (flash-attn, nvdiffrast, cumesh, flexgemm, o-voxel) |

## Arquitectura y entrenamiento

El modelo base TRELLIS.2-4B emplea una representación de latentes 3D estructurados generada mediante flow matching: cinco modelos de flujo independientes producen la geometría y apariencia en distintas etapas, que después se decodifican a voxels y finalmente a malla texturizada. La versión cuantizada de Lifec-321 aplica GPTQ (INT4/INT8) a esos cinco modelos de flujo, dejando los decodificadores en FP16 para preservar la fidelidad de la malla final. El script autónomo integra el pipeline completo, incluyendo la extracción de features con DINOv3 y la segmentación con RMBG-2.0, y exporta GLB con textura horneada.

No se dispone de información sobre el dataset de entrenamiento original ni sobre procesos de RLHF/DPO, ya que la model card del autor se centra en la cuantización y no en el entrenamiento del modelo base. La innovación técnica destacable es la cuantización GPTQ de un pipeline generativo 3D completo con desquantización por capas (`--low-vram`, automática en GPUs de 13 GB o menos), lo que permite ejecutar el pipeline en memoria de GPU muy limitada. El autor reporta que la cuantización no añade diferencia medible más allá de la variación por semilla en objetos fáciles, y que en objetos difíciles la variación por semilla domina tanto en FP16 como en la versión cuantizada. No se publicaron adaptadores LoRA (el autor indica que entrenó adaptadores contra FP16 que movieron el LPIPS medio de 0,092 a 0,089 en 25 imágenes, sin mejora concluyente).

## Capacidades

- Generación de mallas 3D texturizadas a partir de una imagen de entrada (image-to-3D), con exportación a GLB y PLY.
- Segmentación automática de fondo mediante RMBG-2.0, integrada en el pipeline.
- Extracción de features visuales con DINOv3 para condicionar la generación.
- Control de pasos de muestreo (`--steps`, por defecto 12) y de resolución del pipeline (`--pipeline-type 512` frente a 1024).
- Control del presupuesto de vértices del GLB (`--decimation`, por defecto 1.000.000) y del tamaño de textura horneada (`--texture-size`, hasta 2048).
- Modo de bajo consumo de VRAM (`--low-vram`) y modo rápido (`--fast`) para desquantización por capas o completa.
- Remallado opcional (`--remesh`) para conectividad de malla más limpia, con mayor consumo de memoria.
- Procesamiento por lotes de varias imágenes en una misma sesión (`--image a.png b.png --output-dir out/`).
- Salida de atributos de voxel crudos en PLY (nube de puntos sin caras) como alternativa a la malla.
- No dispone de tool calling, agentes, modo thinking ni capacidades de audio o texto conversacional.

## Casos de uso

- Prototipado rápido de assets 3D para videojuegos: a partir de una foto o thumbnail de referencia, el modelo genera un GLB texturizado en 1-3 minutos (L4, 12 pasos) que puede importarse directamente en motores como Unity o Unreal para blockouts y iteración temprana.
- Generación de catálogo e-commerce en 3D: convertir fotos de producto en modelos 3D texturizados con segmentación de fondo automática (RMBG-2.0), útil para vistas 360 y configuradores web, con la ventaja de ejecutarse en GPUs de 6-8 GB.
- Escaneo y reconstrucción en entornos con hardware limitado: el pipeline cabe en un límite simulado de 6 GiB de VRAM y 6-8 GB de RAM, lo que permite desplegarlo en estaciones de trabajo con RTX 3060/4060 o GPUs de portátil, reduciendo costes frente a instancias cloud con A100/H100.
- Investigación en cuantización de modelos generativos 3D: el paquete incluye harness de evaluación LPIPS/SSIM/PSNR y comparativas de semilla, útil para estudiar el impacto de GPTQ INT4/INT8 en pipelines de flow matching 3D.
- Generación de assets para impresión 3D y visualización científica: la exportación a PLY con atributos de voxel permite flujos de postproceso (remallado, decimación) adaptados a impresión o análisis volumétrico.
- Docencia y demostraciones de IA generativa 3D: el script autónomo con opciones documentadas (`--low-vram`, `--fast`, `--steps`) facilita ejecutar el pipeline completo en laboratorios con hardware modesto y comparar configuraciones.
- Previsualización de conceptos en diseño industrial: a partir de un boceto o foto de referencia, generar una malla texturizada aproximada para evaluar proporciones y volumetría antes de modelado CAD detallado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| LPIPS medio v3 vs FP16 (40 imagenes) | 0,081 |
| LPIPS mediano | 0,063 |
| LPIPS peor caso | 0,224 (diferencia de pose, no de calidad) |
| SSIM / PSNR | 0,887 / 25,2 dB |
| Imagenes con LPIPS < 0,05 / < 0,10 / >= 0,15 | 16 / 25 / 5 de 40 |
| FP16 vs FP16, semillas distintas (4 imagenes) | 0,09-0,13 (todo el conjunto) |
| v3 vs FP16, misma semilla (4 imagenes) | 0,07-0,10 (todo el conjunto) |
| v3 vs FP16, semillas distintas (4 imagenes) | 0,08-0,14 (todo el conjunto) |
| FP16 semilla 43 vs 42 (12 imagenes) | 0,113 |
| v3 vs FP16 (12 imagenes) | 0,084 |
| 12 vs 20 pasos | LPIPS ~0,06 de diferencia; 30-40% mas rapido |
| Pipeline 512 vs 1024 | LPIPS ~0,05 (detalle mas suave) |
| Tiempo de generacion (L4, 12 pasos) | 1-3 min objetos tipicos; 4-5 min los mas dificiles |
| Tiempo de exportacion GLB | 0,5-5 min |
| Pico de VRAM (imagen mas dificil, simulado) | 5,6-7,0 GB (limite simulado de 6 GiB) |
| Pico de RAM de sistema | 6-8 GB |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) al no tratarse de un modelo de lenguaje. Las cifras anteriores provienen del harness de evaluación propio del autor sobre un conjunto de 40 imágenes no estandarizado.

## Requisitos de hardware

- VRAM estimada: 5,6-7,0 GB de pico en la imagen más difícil (límite simulado de 6 GiB); modo `--low-vram` automático en GPUs de 13 GB o menos.
- RAM de sistema: 6-8 GB de pico; `--keep-models` añade ~6 GB adicionales para mantener los modelos en RAM entre imágenes.
- GPU recomendadas: NVIDIA L4 (usada para las mediciones), y por extrapolación del límite simulado, GPUs de consumo con 8 GB o más (RTX 3060 Ti, 4060 Ti, 3070). `--remesh` requiere ~15 GB en objetos grandes.
- Cabe en GPU de consumo: sí, según los límites simulados del autor; no se ha verificado en hardware real de consumo.
- Opciones de despliegue: script autónomo `trellis2_quantized_inference.py` incluido en el repo, con dependencia del repositorio TRELLIS.2 de Microsoft y sus extensiones CUDA (flash-attn, nvdiffrast, cumesh, flexgemm, o-voxel). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de pipeline).
- Latencia y throughput: 1-3 min por objeto típico y 4-5 min para los más difíciles en L4 con 12 pasos, más 0,5-5 min de exportación GLB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2 Quantized v3 (este) | Base 4B, cuantizado INT4/INT8 | No aplica | LPIPS 0,081 vs FP16; 5,6-7,0 GB VRAM | MIT pesos; pipeline no comercial | Hugging Face (140 descargas) |
| microsoft/TRELLIS.2-4B (FP16) | 4B | No aplica | Referencia de calidad; 13,1 GB de pesos | No disponible en la informacion | Hugging Face (oficial) |
| Otros modelos image-to-3D | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas como TripoSR, InstantMesh o Hunyuan3D en la información proporcionada, por lo que la comparativa se limita al modelo base FP16.

## Limitaciones y advertencias

- Lanzamiento temprano: todos los resultados de "GPU pequeña" son límites simulados en una L4; no se ha ejecutado en hardware de consumo real.
- El pipeline completo es no comercial por sus dependencias (DINOv3 y RMBG-2.0 son modelos con acceso restringido y licencias propias), aunque los pesos cuantizados sean MIT.
- Requiere acceso autenticado a Hugging Face para DINOv3 y RMBG-2.0 (modelos gated).
- Dependencia de extensiones CUDA que deben compilarse manualmente; TRELLIS.2 no está en PyPI, lo que complica el despliegue reproducible.
- La calidad varía mucho con la semilla: en objetos difíciles el LPIPS entre semillas (0,15-0,25) supera la diferencia por cuantización; el peor caso (0,224) es una diferencia de pose de ~90°, no un defecto de calidad.
- El script autónomo no es bit-idéntico al harness de evaluación (diferencia de 0,060 por cómputo FP16 vs BF16).
- Riesgo de alucinación geométrica: el modelo puede generar poses o detalles no presentes en la imagen de entrada, como demuestra la variación por semilla.
- No se han publicado adaptadores LoRA; el fine-tuning contra FP16 no mostró mejora concluyente (LPIPS 0,092 a 0,089).
- Sin soporte de texto, tool calling ni agentes; es exclusivamente image-to-3D.
- El conjunto de evaluación es pequeño (40 imágenes) y no estandarizado, por lo que las cifras de calidad no son directamente comparables con benchmarks públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lifec-321/trellis2-quantized-v3
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Repositorio TRELLIS.2: https://github.com/microsoft/TRELLIS.2
- DINOv3 (dependencia): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- RMBG-2.0 (dependencia): https://huggingface.co/briaai/RMBG-2.0
