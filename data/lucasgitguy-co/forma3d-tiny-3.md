# Lucasgitguy-co/forma3d-tiny-3

## Resumen

Forma3D Tiny 3 es un prototipo de investigación de generación de 3D a partir de una única imagen, desarrollado por Lucasgitguy-co y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (continuación) del modelo Forma3D Tiny 2, entrenado sobre el conjunto de datos ABO (Amazon Berkeley Objects) en formato GLB. El modelo predice una representación de gaussian splatting sobre una rejilla cúbica de 16 celdas por eje, con un máximo de 4.096 slots gaussianos.

La relevancia de este modelo es fundamentalmente metodológica: es una receta pequeña y reproducible (arquitectura de 306.321 parámetros, entrenamiento en un solo Mac) que sirve como banco de pruebas para supervisión mediante mallas proxy, sin renderizado diferenciable ni condicionamiento por texto. No está pensado para reconstrucción fotorrealista ni para producción, sino como punto de partida para investigar pipelines image-to-3D ligeros.

El repositorio está en estado de prototipo, con un modelo sucesor ya anunciado (Forma3D Tiny 4) y métricas de evaluación publicadas únicamente sobre vistas proxy sintéticas del propio conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de predicción de gaussian splatting sobre rejilla cúbica 16^3, ancho 64, máximo 4.096 slots gaussianos |
| Parametros totales | 306.321 según la model card (429.201 en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a 3D, sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en float estándar; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (sin condicionamiento textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`) y safetensors (`model.safetensors`), equivalentes tensor a tensor |

## Arquitectura y entrenamiento

El modelo parte de Forma3D Tiny 2 en el commit `1648582b07a0f7f9d482a8c0f4cf89e6ecd86972` y mantiene exactamente la misma arquitectura: rejilla cúbica de 16 celdas por eje, anchura de 64 canales y hasta 4.096 slots gaussianos. El entrenamiento se reinició con un optimizador AdamW nuevo y se ejecutó durante 6.000 pasos, seleccionando el checkpoint final únicamente por pérdida de validación. Toda la receta se ejecutó en un Mac, sin GPU de datacenter.

Los datos provienen de 512 objetos de ABO (revisión `c7c8293fed3b7ab122ef5d7896521a187e0962d7`), de los que se generaron 2.048 imágenes proxy ortotrográficas sobre fondo negro. Los objetivos de entrenamiento son muestras isotrópicas de la superficie de la malla, comprimidas a una gaussiana por celda ocupada de la rejilla, con color de superficie muestreado. No se emplea renderizado diferenciable ni PBR completo. La partición se realizó agrupando objetos y sus identificadores de Amazon para evitar fugas: 348 grupos de entrenamiento, 87 de validación y 77 de test. El autor advierte de que pueden quedar casi-duplicados y que el solapamiento con conjuntos ancestros no se conoce por completo. La model card indica explícitamente que no se ejecutaron, fusionaron ni destilaron MeshAnythingV2, Idol Diffusers, SHARP, Pixal3D, Idol Turbo ni Qwen3.5-4B-3D-Coder.

## Capacidades

- Generación de una representación 3D de tipo Gaussian PLY a partir de una sola imagen de un objeto centrado sobre fondo negro.
- Predicción de hasta 4.096 gaussianas sobre una rejilla cúbica 16×16×16, con color de superficie muestreado.
- Inferencia local en hardware de consumo (incluido Apple Silicon con backend MPS).
- Exportación a `.ply` y generación de vistas de previsualización mediante el comando `image3d preview`.
- Carga sin pickle mediante `model.safetensors` y `safetensors.safe_open`.
- No soporta condicionamiento por texto ni prompting en lenguaje natural.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión general ni audio.
- No se reivindica entrenamiento con fotografías naturales: solo con imágenes proxy sintéticas generadas desde ABO.

## Casos de uso

- Investigación sobre supervisión con mallas proxy: el modelo sirve como banco de pruebas reproducible para estudiar cómo la compresión a una gaussiana por celda afecta al IoU de ocupación en vistas ortotrográficas.
- Prototipado de pipelines image-to-3D ligeros: con 306.321 parámetros y soporte para MPS, permite iterar rápidamente en un portátil antes de escalar a modelos mayores.
- Evaluación de recetas de aumento de datos: el script `preparation.json` y los manifiestos de partición permiten reproducir el flujo de muestreo de superficies y comprobar su efecto en la pérdida de validación.
- Docencia y formación en visión 3D: el repositorio incluye paper, receta bloqueada en `recipe/` y scripts de calibración, lo que facilita explicar un pipeline completo de entrenamiento desde cero.
- Integración en herramientas de previsualización 3D: la salida Gaussian PLY y el comando `preview` son adecuados para visores que soporten gaussian splatting sin necesidad de malla texturizada.
- Comparación de variantes de la saga Forma3D: al compartir arquitectura con Tiny 2, permite medir de forma aislada el efecto de la continuación con AdamW fresco sobre pérdida de test e IoU de ocupación.
- Base para ajuste fino: la carpeta `training/` documenta cómo reentrenar sobre nuevos objetos ABO o datasets propios con el mismo formato de entrada.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre las mismas vistas proxy de test retenidas:

| Metrica | Forma3D Tiny 2 (inicio) | Forma3D Tiny 3 (seleccionado) |
|---|---:|---:|
| Pérdida media de test | 0.690551 | 0.544487 |
| IoU medio de ocupación por vista (umbral 0.5) | 0.286866 | 0.339860 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de lenguaje. El autor advierte explícitamente de que estas métricas no establecen reconstrucción a partir de fotos naturales, fotorrealismo, calidad de malla ni calidad de renderizado en vistas noveles, y que no se aportan intervalos de confianza.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en float32, dado que el modelo tiene 306.321 parámetros (unos 1,2 MB de pesos) más el búfer de hasta 4.096 gaussianas.
- GPU recomendadas: cualquier GPU moderna; no se documentan requisitos específicos. El autor usa Apple Silicon con backend MPS.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: el propio paquete `image3d` instalado con `pip install .` y ejecutado con `--device mps`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Estado |
|---|---|---|---|---|
| Forma3D Tiny 3 | 306.321 (model card) / 429.201 (Hub) | Gaussian splatting sobre rejilla, supervisión con malla proxy | Apache 2.0 | Disponible, sustituido por Tiny 4 |
| Forma3D Tiny 2 | Arquitectura idéntica a Tiny 3 | Mismo enfoque | Apache 2.0 | Disponible; modelo base |
| Forma3D Tiny 4 | No disponible | Sucesor anunciado | No disponible | Referenciado en la model card |
| SHARP, Pixal3D, Idol Diffusers, Idol Turbo, MeshAnythingV2 | No disponible | No empleados ni comparados por el autor | No disponible | No ejecutados en la receta |

No se han publicado comparativas con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con imágenes proxy sintéticas de ABO sobre fondo negro; el autor no reivindica reconstrucción a partir de fotos naturales.
- La salida es un fichero Gaussian PLY, no una malla GLB texturizada, lo que limita su uso directo en motores que esperan geometría poligonal.
- Las entradas deben ser objetos centrados sobre fondo negro; no hay condicionamiento por texto ni robustez documentada frente a fondos complejos.
- Las métricas publicadas (IoU de ocupación 0.339860 con umbral 0.5) son bajas y no demuestran calidad fotorrealista, de malla ni de vistas noveles.
- Posibles casi-duplicados en las particiones y solapamiento desconocido con datasets ancestros, lo que puede inflar ligeramente las métricas.
- Licencia Apache 2.0 en el código y los pesos, pero los datos ABO son CC BY 4.0 con atribución obligatoria a Amazon y a los contribuyentes de Amazon Berkeley Objects; hay que conservar `NOTICE`, `THIRD_PARTY.md` y `ATTRIBUTIONS.json`.
- El comando `image3d` sigue leyendo `model.pt`; la carga sin pickle requiere usar manualmente `safetensors` junto con la clase `Student`.
- Existe ya una versión sucesora (Forma3D Tiny 4), por lo que este modelo debe considerarse un prototipo de investigación más que una base para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-3
- Modelo base Forma3D Tiny 2: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-2
- Colección 3D models: https://huggingface.co/collections/Lucasgitguy-co/3d-models-6aec32e4523500e7a7a8cabd
- Dataset ABO GLB: https://huggingface.co/datasets/codepawl/abo-glb
- Herramienta lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Paper técnico (referenciado en el repo): `docs/paper.md`, `docs/paper.pdf`, `docs/citation.bib`
- Índice de modelos: `docs/MODEL_INDEX.md`
- Ficheros de atribución y licencias en el repo: `ATTRIBUTIONS.json`, `THIRD_PARTY.md`, `NOTICE`, `licenses/LICENSE-ABO-CC-BY-4.0.txt`
