# leobk/DreamDraw

## Resumen

DreamDraw v40 R1 (denominado "LayeredFlow-L, v37-LE weights") es un generador nativo de ilustraciones vectoriales desarrollado por Bo-Kai Liao (Departamento de Acuicultura, National Taiwan Ocean University). A partir de un prompt en ingles, el modelo produce directamente un SVG editable y por capas, compuesto por regiones de color rellenas y trazos de pluma. No emplea imagenes raster, trazado (tracing) ni plantillas de dibujo en el momento de la generacion.

El modelo es un transformer permutacionalmente equivariante de 420,5 millones de parametros que genera las trayectorias vectoriales directamente mediante rectified flow (flow matching). La arquitectura consta de 24 bloques transformer con anchura 1024, 16 cabezas, condicionamiento adaLN-single, atencion cruzada sobre los tokens del prompt de CLIP ViT-B/32 y sin embeddings posicionales sobre el conjunto de trayectorias. Cada token de trayectoria tiene 75 dimensiones (existencia, relleno o trazo, abierto o cerrado, centro, log-tamano, log-ancho, color RGB, 64 coeficientes PCA de forma y capa de profundidad), y un prior aprendido decide el numero de trayectorias, hasta 256.

Su relevancia radica en que resuelve la generacion de graficos vectoriales editables de forma nativa, algo poco comun frente a los modelos de difusion raster. El repo pesa 1,7 GB y el modelo puede ejecutarse en CPU (aproximadamente 40 s por dibujo con la configuracion por defecto de 4 candidatos x 60 pasos) o en GPU CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer permutacionalmente equivariante con rectified flow (flow matching), 24 bloques, anchura 1024, 16 cabezas, adaLN-single, atencion cruzada a tokens CLIP, sin embeddings posicionales |
| Parametros totales | 420.468.811 (420,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionado por tokens del prompt CLIP ViT-B/32) |
| Tipos de cuantizacion | No disponible (pesos en fp32) |
| Idiomas soportados | Ingles (prompts en ingles; no hay traductor en el codigo publico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model.safetensors, 1,68 GB, EMA, fp32; count_prior.safetensors; codec.npz) |

## Arquitectura y entrenamiento

DreamDraw es un transformer de 24 bloques con anchura 1024 y 16 cabezas que opera sobre un conjunto de tokens de trayectoria de 75 dimensiones cada uno. La generacion se realiza mediante rectified flow: el modelo predice las trayectorias vectoriales directamente, sin pasar por una imagen raster intermedia. La condicion se inyecta mediante adaLN-single y atencion cruzada sobre los tokens del prompt codificados con CLIP ViT-B/32 (open_clip `ViT-B-32-quickgelu`, pesos OpenAI). Un prior aprendido (`count_prior.safetensors`) selecciona el numero de trayectorias (hasta 256) en funcion del texto y del nivel de detalle, y un codec PCA (`codec.npz`, 64 puntos, 64 modos) codifica la forma de cada trayectoria.

El entrenamiento se hizo desde cero durante 100k pasos sobre el conjunto de datos limpio (v32c-L), seguido de seis fine-tunes que suman otros 100k pasos sobre datos de refuerzo para conceptos dibujados deficientemente o ausentes (personas, lugares, banderas, festivales, comida, materias escolares, oficios y lugares de trabajo, y redibujados de conceptos que seguian mal). Los ultimos fine-tunes muestrearon el 30% de cada batch del ultimo 20% del recorrido de denoising y, para v37-LE, otro 10% del primer 10%. El split de entrenamiento tiene 265.804 filas (84.802 imagenes en tres niveles de detalle): el 99,8% son imagenes generadas por Z-Image-Turbo (Apache-2.0) y vectorizadas offline, y el resto son 520 filas de dibujos CC0 de Openclipart. Cada fila registra su teacher, prompt, semilla y licencia.

La configuracion de muestreo por defecto usa 60 pasos Euler con classifier-free guidance de 6, 4 candidatos clasificados por similitud CLIP de su propio renderizado vectorial, ajuste de encuadre (`fit_frame`: si el dibujo se sale del lienzo se escala hasta no menos del 80% y se desplaza para encajar, sin evaluacion adicional del modelo) y eliminacion de motas sueltas.

## Capacidades

- Generacion nativa de SVG vectorial editable y por capas a partir de texto en ingles.
- Generacion de regiones de color rellenas y trazos de pluma (paths abiertos y cerrados).
- Control del numero de trayectorias mediante prior aprendido (hasta 256 paths).
- Clasificacion de candidatos por similitud CLIP del propio renderizado vectorial.
- Ajuste automatico de encuadre para evitar que el dibujo se salga del lienzo.
- Generacion de multiples niveles de detalle (el dataset de entrenamiento incluye tres niveles).
- Ejecucion en CPU (aproximadamente 40 s por dibujo con configuracion por defecto) y en GPU CUDA.
- Interfaz de estudio web local (`python -m dreamdraw studio`) y CLI (`python -m dreamdraw generate`).
- No soporta tool calling, agentes, vision, audio ni modo thinking segun la informacion disponible.

## Casos de uso

- Generacion de iconografia y logotipos vectoriales: el modelo produce SVG editables directamente, sin necesidad de rasterizar ni vectorizar, lo que simplifica el flujo de trabajo en diseno grafico y permite editar paths y colores en herramientas como Inkscape o Illustrator.
- Ilustracion de articulos y documentacion tecnica: al generar SVG por capas con regiones rellenas y trazos, los resultados se integran en paginas web y documentacion con escalado infinito y peso reducido, y pueden retocarse a mano.
- Prototipado rapido de escenas simples: para objetos individuales, animales, comida y escenas sencillas, el modelo ofrece una alternativa ligera que corre en CPU, adecuada para entornos sin GPU.
- Automatizacion de material educativo: el modelo fue afinado especificamente con materias escolares, oficios y lugares de trabajo, por lo que puede generar ilustraciones para fichas didacticas y presentaciones.
- Generacion de assets para videojuegos y aplicaciones: los SVG por capas con capa de profundidad permiten separar elementos (fondo, sujeto) y animarlos o recolorearlos en pipelines de produccion.
- Exploracion creativa por lotes: la generacion de 4 candidatos clasificados por CLIP permite obtener varias variantes por prompt y seleccionar automaticamente la mas fiel, util para brainstorming visual.
- Integracion en pipelines de CI/CD para generacion de diagramas o ilustraciones de documentacion: el CLI (`python -m dreamdraw generate`) facilita la generacion reproducible con semilla registrada.

## Benchmarks y rendimiento

Los datos de evaluacion provienen de un juez vision-language (Qwen3-VL-8B) segun el paper citado en la model card:

| Benchmark | DreamDraw | OmniSVG-8B |
|---|---|---|
| Suite propia del autor (174 imagenes), dibujos claros | 86% | 18% |
| MMSVG-Bench (300 prompts), dibujos juzgados claros | 27% | 15% (p < .001) |
| MMSVG-Bench (300 prompts), sujeto nombrado correctamente | 42% | 17% |

Ademas, el ajuste de encuadre se adopto tras un test ciego por pares de 48 pares en el que el evaluador no prefirio ningun lado, y redujo los dibujos que tocan el borde del lienzo de 44 a 13. Cada fine-tune se adopto tras un test ciego por pares con un unico evaluador frente al valor por defecto anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 1,68 GB; con overhead de activaciones y el encoder CLIP ViT-B/32, se estima un uso de VRAM de aproximadamente 3-4 GB en GPU (estimacion propia, no confirmada en la model card).
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM; el modelo no requiere GPU de gama alta.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores con 4 GB o mas de VRAM.
- Opciones de despliegue: codigo propio del repositorio GitHub (`python -m dreamdraw studio` para estudio web local, `python -m dreamdraw generate` para CLI, flag `--device cuda`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: aproximadamente 40 s por dibujo en CPU con la configuracion por defecto (4 candidatos x 60 pasos); en GPU CUDA la latencia no esta publicada, pero sera sustancialmente menor.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Contexto | Rendimiento (MMSVG-Bench, claro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DreamDraw v40 R1 | 420,5 M | SVG vectorial nativo | No disponible | 27% | CC BY 4.0 | Hugging Face + GitHub |
| OmniSVG-8B | 8 B (aproximado, segun nombre) | SVG vectorial | No disponible | 15% | No disponible | No disponible |
| Z-Image-Turbo (teacher) | No disponible | Imagen raster | No disponible | No aplica (raster) | Apache-2.0 | No disponible |

Nota: OmniSVG-8B es el unico comparador directo citado en la model card; los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada. Z-Image-Turbo se incluye como referencia por ser el teacher del dataset de entrenamiento, no como competidor directo.

## Limitaciones y advertencias

- Solo acepta prompts en ingles; no hay traductor en el codigo publico.
- Es mas debil en personas y en varias figuras interactuando, en herramientas finas, y en iconos, texto y graficos.
- Es mas fuerte en objetos individuales, animales, comida y escenas simples.
- Riesgo de alucinacion y de dibujos poco claros: en MMSVG-Bench solo el 27% de los dibujos se juzgaron claros y el sujeto se nombro correctamente en el 42%.
- Todas las decisiones de desarrollo se tomaron con tests ciegos por pares con un unico evaluador, lo que limita la robustez estadistica de las conclusiones (salvo el test de encuadre con 48 pares).
- Algunas banderas nacionales restringen el uso comercial; debe comprobarse antes de desplegar.
- La licencia CC BY 4.0 permite uso comercial con atribucion e indicacion de cambios; el encoder CLIP (OpenAI, MIT) no forma parte del repositorio y se descarga por separado.
- Es necesario usar el codigo del 2026-12-16 o posterior: versiones anteriores ignoran el ajuste de encuadre de `config.json`.
- El modelo no tiene soporte de tool calling, agentes, vision ni audio; su ambito es exclusivamente text-to-SVG.
- El numero de descargas (2) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/leobk/DreamDraw
- GitHub (codigo y estudio): https://github.com/LBK888/DreamDraw
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper arXiv: enlace pendiente de publicacion segun la model card (no disponible)
- Contacto del autor: Bo-Kai Liao, liaobk@email.ntou.edu.tw
