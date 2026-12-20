# kmewhort/finger-painting-shared-film

## Resumen

`kmewhort/finger-painting-shared-film` es un componente de renderizado para interpolación de fotogramas entre dos pinturas generadas por IA, desarrollado por Kent Mewhort como parte de su proyecto Finger Painting. No es un modelo de lenguaje, sino una red neuronal de interpolación de vídeo basada en la arquitectura FILM (Frame Interpolation for Large Motion, Reda et al., ECCV 2022) que ha sido destilada en un renderizador ligero con 51.452 parámetros entrenables.

El componente reutiliza el cálculo de movimiento y características entre múltiples fotogramas intermedios, reduciendo drásticamente el coste computacional frente a la interpolación recursiva original. En una RTX 3090 Ti, genera 15 fotogramas intermedios en 89,4 ms frente a los 836,6 ms del FILM recursivo, con una diferencia absoluta media en RGB de 1,12 sobre una escala de 0 a 255.

Es relevante en el contexto de pipelines generativos de imagen y vídeo interactivo, donde la interpolación en tiempo real entre fotogramas generados permite animaciones fluidas sin recurrir a modelos de vídeo completos. El repositorio ocupa 0,1 GB e incluye dos ficheros de pesos: `film_net_fp16.pt` (conversión del modelo preentrenado de Google Research) y `fast-2400.pt` (renderizador destilado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de interpolación de fotogramas basada en FILM (Frame Interpolation for Large Motion) |
| Parametros totales | 51.452 parámetros entrenables en el renderizador destilado (`fast-2400.pt`); el estado FP16 base (`film_net_fp16.pt`) es una conversión del modelo FILM preentrenado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre pares de fotogramas RGB del mismo tamaño) |
| Tipos de cuantizacion | FP16 (fichero `film_net_fp16.pt`); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de visión, no lingüístico) |
| Licencia | No disponible en la model card; el autor remite a los términos de los modelos y datasets subyacentes |
| Formato de pesos | PyTorch (`.pt`): `film_net_fp16.pt` y `fast-2400.pt` |

## Arquitectura y entrenamiento

El componente se apoya en la arquitectura FILM de Google Research (Reda et al., ECCV 2022), un modelo de interpolación de fotogramas diseñado para manejar movimiento de gran amplitud. Sobre esa base, el autor ha destilado un renderizador ligero (`fast-2400.pt`) con 51.452 parámetros aprendidos, entrenado durante 2.400 actualizaciones con objetivos de punto medio recursivos, recortes estacionarios y traslaciones sintéticas. El código de entrenamiento se encuentra en `engine/smoothing/film_student.py`.

La innovación principal es la reutilización del cálculo de movimiento y características entre múltiples fotogramas intermedios: en lugar de invocar el modelo recursivamente para cada par de fotogramas, se comparte el análisis del par de entrada para generar todos los intermedios. El modelo base `film_net_fp16.pt` es una conversión del estado preentrenado de Google Research al fork de PyTorch de Kent Mewhort, derivado a su vez del repositorio de dajes.

## Capacidades

- Interpolación de fotogramas entre dos imágenes RGB del mismo tamaño, generando fotogramas intermedios para visualización.
- Generación de 7 o 15 fotogramas intermedios por par de entrada con reutilización de movimiento y características.
- Preservación intacta de los fotogramas extremos originales (los intermedios son solo para visualización).
- Ejecución en FP16 sobre GPU (probado en RTX 3090 Ti).
- Integración con el runtime Dreambox del proyecto Finger Painting para su uso en un lienzo interactivo.
- Modo recursivo de comparación para casos difíciles (referencia visual del profesor FILM).
- No soporta tool calling, agentes, razonamiento multilingüe ni capacidades de lenguaje: es exclusivamente un modelo de visión para interpolación.

## Casos de uso

- Animación interactiva en lienzo digital: al pintar dos fotogramas clave en la interfaz Finger Painting, el renderizador genera 15 intermedios en 89,4 ms, permitiendo previsualizar transiciones fluidas mientras el usuario sigue pintando.
- Generación de vídeo a partir de pares de imágenes IA: en pipelines de difusión de imagen, interpolar entre dos salidas generadas para producir clips cortos sin entrenar un modelo de vídeo completo.
- Transiciones en presentaciones y prototipos: crear fundidos animados entre dos ilustraciones con un coste de cómputo mínimo (51.452 parámetros en el renderizador destilado).
- Efectos de morphing en herramientas de edición: comparar el modo rápido (destilado) frente al recursivo para elegir calidad o velocidad según el caso.
- Investigación en destilación de modelos de visión: el par `film_net_fp16.pt` / `fast-2400.pt` sirve como caso de estudio reproducible de destilación de un modelo FILM con objetivos de punto medio recursivos.
- Evaluación comparativa de interpoladores: usar el modo recursivo como referencia visual para medir la degradación del renderizador ligero en escenas con cambios fuertes de composición o líneas finas.
- Docencia y demos de interpolación de fotogramas: el reducido tamaño del repositorio (0,1 GB) y los pesos FP16 facilitan su despliegue en entornos de laboratorio con una única GPU.

## Benchmarks y rendimiento

| Metrica | Renderizador destilado (`fast-2400.pt`) | FILM recursivo | Diferencia |
|---|---|---|---|
| 15 fotogramas intermedios (RTX 3090 Ti, con análisis de par, sin JPEG ni transferencias) | 89,4 ms | 836,6 ms | ~9,4x más rápido |
| 7 fotogramas intermedios | 82,1 ms | 416,5 ms | ~5,1x más rápido |
| Diferencia absoluta media en RGB frente a recursión (escala 0-255) | 1,12 | referencia | — |

No se han publicado resultados de benchmarks adicionales (PSNR, SSIM, LPIPS) en la información disponible. Las cifras anteriores miden componentes individuales según las notas de experimentos del proyecto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB y los pesos están en FP16, por lo que la huella en memoria es reducida (del orden de cientos de MB incluyendo buffers de activación, aunque no se documenta una cifra exacta).
- GPU recomendada: RTX 3090 Ti (configuración usada en las mediciones del autor); cualquier GPU con soporte FP16 debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con FP16; no se documentan pruebas en modelos concretos más allá de la RTX 3090 Ti.
- Opciones de despliegue: ejecución directa con PyTorch mediante el runtime Dreambox del proyecto Finger Painting (`python -m engine.scripts.download_models --group film`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 89,4 ms para 15 fotogramas intermedios y 82,1 ms para 7 en RTX 3090 Ti, incluyendo análisis de par y excluyendo JPEG y transferencias host.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kmewhort/finger-painting-shared-film` | Interpolador de fotogramas (FILM destilado) | 51.452 (renderizador) | Reutilización de movimiento entre intermedios | No disponible | Hugging Face (público) |
| FILM (Google Research, Reda et al.) | Interpolador de fotogramas | No disponible en la información | Interpolación recursiva para movimiento grande | No disponible en la información | GitHub de Google Research |
| Fork de dajes (`frame-interpolation-pytorch`) | Implementación PyTorch de FILM | No disponible en la información | Base del fork de Kent Mewhort | No disponible en la información | GitHub |

No se dispone de datos comparativos de benchmarks frente a otros interpoladores (RIFE, DAIN, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El profesor FILM es una referencia visual y no puede establecer ground truth para una transformación de escena; los intermedios generados son solo para visualización.
- Cambios fuertes en la composición, oclusiones (disocclusion) y líneas finas pueden provocar deformaciones (warping) o suavizado excesivo.
- Los fotogramas extremos originales permanecen intactos; el modelo no los modifica.
- La licencia no está especificada en la model card; el autor remite a los términos de los modelos y datasets subyacentes, por lo que el uso comercial requiere verificación adicional.
- No se incluyen registros de sesiones de visitantes ni imágenes de entrenamiento en el repositorio.
- El runtime integrado Dreambox y los registros de experimentos requieren acceso al checkout del proyecto en GitHub.
- El entrenamiento del renderizador destilado usó solo 2.400 actualizaciones con datos sintéticos (traslaciones y recortes estacionarios), lo que limita su generalización a escenas complejas.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingüismo.

## Enlaces

- Hugging Face: https://huggingface.co/kmewhort/finger-painting-shared-film
- Fork de Kent Mewhort (frame-interpolation-pytorch): https://github.com/kmewhort/frame-interpolation-pytorch/tree/7013a39ff0f7a490d9d0d1865034649449d7a1c2
- Repositorio de dajes: https://github.com/dajes/frame-interpolation-pytorch
- Google Research FILM: https://github.com/google-research/frame-interpolation
- Proyecto Finger Painting (rama finger-painting-revamp): https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp
- Notas de experimentos de destilación FILM: https://github.com/kmewhort/finger-painting/tree/finger-painting-revamp/docs/experiments/2026-12-16-film-distillation.md
