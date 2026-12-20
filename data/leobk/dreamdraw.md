# leobk/DreamDraw

## Resumen

DreamDraw (v40 R2) es un generador nativo de ilustraciones vectoriales en formato SVG desarrollado por leobk. A partir de un prompt en inglés, el modelo produce un SVG editable y por capas compuesto por formas vectoriales de color plano. A diferencia de los enfoques de texto-a-imagen que generan mapas de bits y luego los vectorizan, DreamDraw genera directamente las trayectorias vectoriales mediante rectified flow con un transformer permuto-equivalente de 420,5 millones de parámetros. No se emplean imágenes raster, trazado ni plantillas de dibujo en el momento de la generación.

El modelo está entrenado desde cero y su arquitectura consta de 24 bloques transformer con anchura 1024, 16 cabezas de atención, condicionamiento adaLN-single, atención cruzada sobre los tokens del prompt de CLIP y sin embeddings posicionales sobre el conjunto de trayectorias. Cada trayectoria se representa como un token de 75 dimensiones que codifica existencia, relleno o trazo, apertura o cierre, centro, tamaño logarítmico, anchura logarítmica, color RGB, 64 coeficientes PCA de forma y una capa de profundidad. Un prior aprendido decide el número de trayectorias, hasta un máximo de 256.

La relevancia actual del modelo radica en que aborda la generación de gráficos vectoriales editables de forma nativa, un nicho donde los modelos de difusión raster convencionales no ofrecen salidas directamente manipulables. La versión R2 (publicada el 19 de diciembre de 2026) añade 20.000 pasos de entrenamiento sobre datos limpios con descripciones más largas y detalladas de las partes de cada dibujo, lo que mejora el seguimiento de prompts largos sin cambiar la arquitectura, el formato de archivo ni el código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer permuto-equivalente de 24 bloques, anchura 1024, 16 cabezas, condicionamiento adaLN-single, atención cruzada a tokens CLIP, sin embeddings posicionales sobre el conjunto de trayectorias |
| Parametros totales | 420.468.811 (420,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionado por los tokens del prompt de CLIP ViT-B/32) |
| Tipos de cuantizacion | No disponible (pesos en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (los prompts de entrenamiento y evaluación son en inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (model.safetensors en fp32, 1,68 GB; count_prior.safetensors; codec.npz) |

## Arquitectura y entrenamiento

DreamDraw emplea un transformer permuto-equivalente que genera directamente conjuntos de trayectorias vectoriales mediante rectified flow. El modelo tiene 24 bloques con anchura 1024 y 16 cabezas de atención, usa condicionamiento adaLN-single y atención cruzada sobre los tokens del prompt codificados con OpenAI CLIP ViT-B/32 (`open_clip` `ViT-B-32-quickgelu`, `openai`). No utiliza embeddings posicionales sobre el conjunto de trayectorias, lo que permite tratar las trayectorias como un conjunto no ordenado. Cada trayectoria se codifica en un token de 75 dimensiones: existencia, relleno o trazo, apertura o cierre, centro, tamaño logarítmico, anchura logarítmica, color RGB, 64 coeficientes PCA de forma y una capa de profundidad. Un prior aprendido (`count_prior.safetensors`) determina el número de trayectorias, hasta 256.

El entrenamiento se realizó desde cero durante 100.000 pasos sobre el conjunto de datos limpio v32c-L, seguido de seis ajustes finos que suman otros 100.000 pasos sobre datos adicionales de conceptos que el modelo dibujaba mal o no dibujaba (personas, lugares, banderas, festivales, comida, materias escolares, oficios y lugares de trabajo, y redibujados de conceptos que seguían fallando). El resultado fue v37-LE (los pesos R1). Posteriormente se añadieron 20.000 pasos para v40-D1 (R2) sobre una versión limpiada y parcialmente reetiquetada de esos datos, con algunas imágenes revisadas de temáticas taiwanesas. En los últimos ajustes finos, el 30% de cada lote se extrajo del último 20% de la trayectoria de denoising y, desde v37-LE, otro 10% del primer 10%. El split de entrenamiento contiene 84.873 imágenes con hasta tres niveles de detalle: 265.580 filas con subtítulo corto y 151.427 filas que repiten un dibujo con un subtítulo más largo ("title, with ..."), generado offline por Qwen3-VL-8B. El 99,8% de las filas son imágenes dibujadas por Z-Image-Turbo (Apache-2.0) y vectorizadas offline; el resto son 517 dibujos CC0 de Openclipart. Cada fila registra su profesor, prompt, semilla y licencia.

## Capacidades

- Generación de texto a SVG: produce ilustraciones vectoriales por capas, editables, compuestas por formas de color plano a partir de un prompt en inglés.
- Generación nativa de trayectorias vectoriales: no genera imágenes raster ni realiza trazado; las trayectorias se producen directamente mediante rectified flow.
- Control del número de trayectorias: un prior aprendido selecciona el número de trayectorias (hasta 256) en función del texto y el nivel de detalle.
- Representación por capas: cada trayectoria incluye una capa de profundidad, lo que permite editar y reorganizar los elementos del SVG.
- Seguimiento de prompts largos y detallados: la versión R2 mejora el rendimiento con descripciones largas que detallan las partes de la ilustración.
- Encuadre automático: si el dibujo elegido se sale del lienzo, se escala (hasta un mínimo del 80%) y se desplaza para ajustarse, sin evaluación adicional del modelo (`"fit_frame": true` en `config.json`; `--no-fit-frame` lo desactiva).
- Eliminación de motas dispersas: se eliminan pequeños artefactos sueltos del SVG generado.
- Selección entre candidatos: se generan 4 candidatos por prompt y se clasifican según la similitud CLIP de su propio renderizado vectorial.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación de iconos e ilustraciones para interfaces: el modelo produce SVG editables y por capas que pueden integrarse directamente en proyectos web o de diseño, sin necesidad de vectorizar mapas de bits, lo que simplifica el flujo de trabajo y reduce el tamaño de los recursos.
- Creación de material editorial y educativo: con prompts en inglés que describen partes concretas, el modelo genera ilustraciones de conceptos (materias escolares, oficios, lugares) que pueden editarse posteriormente en herramientas vectoriales.
- Prototipado rápido de logotipos y marcas: la salida SVG por capas permite modificar colores, formas y disposición directamente en el editor, algo imposible con una imagen raster.
- Automatización de gráficos para documentación técnica: el modelo puede generar diagramas simples de conceptos cotidianos a partir de descripciones textuales, útiles en manuales y guías.
- Generación de ilustraciones para impresión a cualquier escala: al ser vectorial, el SVG resultante se escala sin pérdida de calidad, adecuado para cartelería y material impreso.
- Experimentación en investigación sobre generación vectorial: el modelo, con pesos y código abiertos, sirve como base para estudiar rectified flow aplicado a conjuntos de trayectorias y arquitecturas permuto-equivalentes.
- Creación de galerías y catálogos de dibujos: el modo estudio local (`python -m dreamdraw studio`) permite generar y revisar ilustraciones de forma interactiva en un entorno web local.

## Benchmarks y rendimiento

Los datos de evaluación disponibles provienen de la model card y comparan la versión R2 con R1, OmniSVG-8B y el pipeline offline de profesor + vectorizador. La métrica es el porcentaje de dibujos juzgados como claros por un juez de visión-lenguaje (Qwen3-VL-8B).

| Conjunto de evaluación | DreamDraw v40 R2 | v40 R1 | OmniSVG-8B | Profesor + vectorizador (offline) |
|---|---|---|---|---|
| Suite de 174 imágenes de temas cotidianos de los autores | 86% | 86% | 18% | 91% |
| Prompts de MMSVG-Bench (300) | 32% | 27% | 15% | 70% |

Resultados adicionales de la comparación R2 frente a R1:

- Prueba ciega por pares de 180 pares: el evaluador prefirió R2 en 29 ocasiones y R1 en 16 (p = 0,07); los otros 135 pares fueron "igual" o "ninguno".
- En 40 prompts largos: 14 a 3 a favor de R2 (p = 0,013); en 140 prompts cortos: 15 a 13.
- Prompts largos (120 frases no vistas): 29% de dibujos claros para R2 frente al 17% de R1. R2 no sigue de forma medible mejor las partes, los recuentos y las posiciones indicadas.
- Prompts cortos (448): 40% claros para R2 frente al 39% de R1.
- El encuadre se adoptó tras una prueba ciega de 48 pares en la que el evaluador no prefirió ninguno de los dos lados; redujo los dibujos que tocan el borde del lienzo de 44 a 13.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos están en fp32 (1,68 GB para `model.safetensors`); el tamaño total del repositorio es de 3,4 GB. No se documenta la VRAM exacta necesaria, pero con pesos fp32 y el codificador CLIP ViT-B/32 el consumo previsible se sitúa en el rango de pocos GB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en CPU (unos 40 s por dibujo con la configuración por defecto: 4 candidatos × 60 pasos) y en GPU CUDA con `--device cuda`.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo (420,5 M de parámetros) y la disponibilidad de ejecución en CPU; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: el código oficial del repositorio GitHub (`python -m dreamdraw generate` y `python -m dreamdraw studio` para un estudio web local). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 40 s por dibujo en CPU con la configuración por defecto (4 candidatos × 60 pasos). No se proporcionan cifras de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite 174 imágenes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamDraw v40 R2 | 420,5 M | No disponible | 86% claros | CC-BY-4.0 | Pesos y código abiertos (Hugging Face y GitHub) |
| OmniSVG-8B | 8.000 M (según nombre) | No disponible | 18% claros | No disponible | No disponible en la información proporcionada |
| Profesor + vectorizador (offline) | No disponible | No disponible | 91% claros | No disponible | Pipeline offline, no es un modelo único |

La comparativa se limita a los datos de la model card. DreamDraw v40 R2 supera ampliamente a OmniSVG-8B en la suite de 174 imágenes (86% frente a 18%) y en MMSVG-Bench (32% frente a 15%), con un tamaño de parámetros muy inferior. El pipeline offline de profesor + vectorizador obtiene mejores resultados (91% y 70% respectivamente), pero no es un modelo generativo único y requiere un proceso offline.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. El entrenamiento se basa mayoritariamente en imágenes generadas por Z-Image-Turbo y vectorizadas offline (99,8%), lo que puede introducir los sesgos del modelo profesor.
- Riesgo de alucinación: no se documenta explícitamente, pero el modelo puede generar dibujos incorrectos o poco claros; la propia model card incluye ejemplos de dibujos débiles y tipos de prompts que el modelo suele fallar.
- Limitaciones de contexto o idioma: los prompts de entrenamiento y evaluación son en inglés; no se documenta soporte multilingüe. La longitud de contexto no está disponible (depende de los tokens del prompt de CLIP ViT-B/32).
- Seguimiento de instrucciones detalladas: R2 no sigue de forma medible mejor las partes, los recuentos y las posiciones indicadas en prompts largos, aunque mejora la claridad general.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir las condiciones de atribución de la licencia.
- Caveats para producción: el código debe ser de la versión del 16 de diciembre de 2026 o posterior, ya que versiones anteriores ignoran el ajuste de encuadre de `config.json`. El codificador de texto CLIP se descarga por separado mediante `open_clip`. La generación en CPU es lenta (aproximadamente 40 s por dibujo con la configuración por defecto). No se documentan cuantizaciones ni optimizaciones para despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/leobk/DreamDraw
- Repositorio de código: https://github.com/LBK888/DreamDraw
- Galería de ejemplos SVG: https://github.com/LBK888/DreamDraw/tree/main/docs/gallery
- Paper arXiv (referencia en tags): arxiv:2505.10558 (el enlace al paper se añadirá en la model card; no se proporciona URL directa en la información disponible)
- Revisión R1: `6106621c11a14c1c9fcd66fae58f9d9b985f4358` (disponible mediante `--revision` en la línea de comandos)
