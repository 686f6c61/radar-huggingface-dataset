# Lucasgitguy-co/Unlimited-Vector-Text-ONNX

## Resumen

Unlimited-Vector-Text-ONNX · LvW-SVG es un paquete de cabecera ONNX (`head.onnx`) del proyecto Unlimited-Vector, desarrollado por el usuario Lucasgitguy-co, que convierte prompts cortos en ingles en iconos SVG editables y marcas geometricas. El modelo no es un generador de texto libre: es un selector de arte vectorial preexistente. El decodificador elige entre 254 sujetos de icono y 4 marcas, predice un ID de grupo y lo expande en arte editable ya almacenado, con reglas explicitas para insignias, colores y texto entrecomillado.

El paquete complementa al modelo base Lucasgitguy-co/Unlimited-Vector (del que depende; el repo de `head.onnx` ocupa 0,0 GB) y se publica en varias cuantizaciones (float32, FP16 e INT8). Se evaluo mediante una compuerta de 300 prompts reales extraidos de nombres de iconos Tabler, con resultados de 300/300 SVG validos y un CLIP cosine de 0,22828, frente a 214/300 y 0,16266 de Qwen3.5-2B BF16 como linea base.

Su relevancia es acotada pero concreta: es una pieza barata (147.520 parametros entrenables con LoRA de rango 32 sobre el decodificador congelado) para incorporar generacion de iconos editables en pipelines de diseno, siempre que se asuma que el espacio de sujetos es finito y que los prompts fuera de catalogo pueden devolver simbolos no relacionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 32 sobre el decodificador congelado (pesos MLX 8 bits) del modelo base Unlimited-Vector; cabeza ONNX que toma features float32 de ancho 3072 y devuelve 258 puntuaciones (254 sujetos de icono + 4 marcas) |
| Parametros totales | No disponible (el adaptador LoRA tiene 147.520 parametros entrenables; no se indica el tamano total del decodificador) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (presupuesto de 512 tokens usado en las lineas base comparadas) |
| Tipos de cuantizacion | float32 (`head.onnx`), FP16 (`head-fp16.onnx`), INT8 (`head-int8.onnx`); el adaptador principal, la version MLX y GGUF usan formatos propios (`adapter.safetensors`, `head-mlx.safetensors`, `head.gguf`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (cabecera del decodificador); safetensors en la variante principal y MLX; GGUF con tensores personalizados (requiere `head.py`) |

## Arquitectura y entrenamiento

El modelo se compone de una cabecera ONNX que recibe features float32 de 3072 dimensiones y produce 258 puntuaciones, correspondientes a 254 sujetos de icono y 4 marcas. La salida no es geometria generativa: se predice un ID de grupo que se expande en arte SVG editable almacenado, con una bonificacion de puntuacion cuando la consulta coincide con el nombre del sujeto y reglas explicitas para insignias, colores, formas y texto entrecomillado. El decodificador MLX congelado y el compositor en Python se comparten en todos los formatos (principal, MLX, GGUF y ONNX), y los tres formatos ONNX producen 300/300 SVG identicos usando features en cache. FP16 e INT8 comprimen solo los pesos de la matriz manteniendo computo en float32, por lo que pueden alterar decisiones ajedrezadas entre puntuaciones cercanas.

El entrenamiento se baso en 1.000 pares (manifiesto `pairs.jsonl`) con arte de Lucide (incluidas derivadas de Feather, 344 pares), Tabler (248) y Heroicons (55), entre otras fuentes con licencias ISC y MIT; la lista de permitidos excluye logos de marca. Las descripciones se generaron con Qwen3.5-2B (Apache-2.0), incluyendo parafrasis de pistas revisadas, complementadas con nombres, categorias y etiquetas de Tabler. La actualizacion LoRA de rango 32 afecta la proyeccion descendente del experto compartido final y las filas de salida restringidas. La epoca 10, con tasa de aprendizaje de 3e-05 para el experto compartido, gano la seleccion sobre la media de foreground IoU y RGB SSIM a 256 px en 20 prompts de desarrollo, con una puntuacion de 0,45263.

## Capacidades

- Seleccion de sujeto de icono entre 254 catalogados y 4 tipos de marca a partir de prompts cortos en ingles.
- Generacion de SVG editables (trazo o relleno, variantes de dos colores, viewBox de 24 unidades).
- Aplicacion de reglas explicitas para insignias, colores, formas y texto entrecomillado; por ejemplo, prompts de color y marca con nombre entrecomillado.
- Composicion de elementos: la model card cita un caso de bandera con llama generado como composicion; no es composicion libre general.
- Recoloreado de imagenes raster en un entorno CUDA separado con `requirements.txt`, ejecutando codigo personalizado confiable del modelo base fijado; no interpreta ediciones geometricas arbitrarias.
- Generacion de bocetos oscuros centrados con `--sketch sketch.png`, previa instalacion de Cairo.
- La variante GGUF emplea tensores personalizados y necesita `head.py`; no es cargable como modelo independiente en llama.cpp estandar.
- Tool calling, agentes, modo de razonamiento, vision y audio: no disponibles; el modelo es un clasificador/selector con salida SVG determinista.

## Casos de uso

- Generacion rapida de iconos para interfaz: con prompts como "red and teal lamp" se obtiene un SVG editable, util para prototipado porque el arte es vectorial y se puede recolorear o ajustar en Figma o Illustrator.
- Creacion de wordmarks e insignias simples: pequenas marcas geometricas con texto entrecomillado, como el ejemplo `teal orbit logo "Nuviro"`, donde las reglas de insignias, color y texto cubren el caso de uso sin composicion libre.
- Recoloreado de arte raster existente: en un entorno CUDA con el modelo base fijado, `predict.py --image input.png` conserva el contenido y ajusta la paleta; la compuerta reporta 32/32 coincidencias base en el prompt de preservar colores con IoU de primer plano de 0,96919.
- Bocetos monocromos: `--sketch` renderiza sketches oscuros centrados con Cairo, util para generar imagenes de previsualizacion o ilustraciones simples de baja complejidad.
- Generacion masiva de activos en CI: cada salida puede pasar por multipaso SVGO conservando al menos 0,99 RGB SSIM (minimo 0,99881 en los 300 prompts), lo que permite optimizacion automatica sin perdida perceptual apreciable.
- Prototipado de kits de iconos tematicos: la salida por ID de grupo vincula cada prompt a un sujeto de catalogo, lo que permite filtrar por sujeto, recapitular y sustituir arte en bloque, siempre que los sujetos esten dentro de los 254 permitidos.
- Experimentos de evaluacion de alineamiento texto-imagen: la compuerta de 300 prompts Tabler, con CLIP ViT-B/32 sobre fondo blanco y exclusion de arte asociado, sirve como referencia reproducible para comparar modelos generativos con Qwen3.5-2B y baselines reglados.

## Benchmarks y rendimiento

Compuerta de 300 prompts con nombres reales de iconos Tabler; CLIP ViT-B/32 sobre fondo blanco; SVG invalidos o en blanco puntuan cero; presupuesto de 512 tokens en ambas lineas base:

| Sistema | SVG seguros visibles | CLIP cosine | Foreground IoU | RGB SSIM |
|---|---:|---:|---:|---:|
| LvW-SVG | 300/300 | 0,22828 | 0,23845 | 0,61643 |
| Mismas reglas sin LoRA | 300/300 | 0,22764 | 0,23398 | 0,60217 |
| Qwen3.5-2B BF16 | 214/300 | 0,16266 | 0,11410 | 0,40785 |
| Unlimited-Vector raw text | 0/300 | 0,00000 | 0,00000 | 0,00000 |

Notas de la evaluacion: el cosine medio de Qwen solo sobre salidas validas fue de 0,22803, por lo que buena parte de la mejora sobre Qwen se debe a la mayor tasa de SVG validos; los umbrales exigidos eran cosine de 0,19266 y validez del 97 %. El LoRA cambio 190 salidas respecto a la misma gramatica sin actualizacion, con una mejora media de CLIP de +0,00064. El numero mediano de paths fue 2 con un limite de 12. La preservacion de imagenes se verifico por replay (32/32) con un duplicado de la compuerta en CPU; una ejecucion end-to-end fresca en CUDA estaba sin verificar. Los tres formatos ONNX coinciden en 300/300 SVG usando features en cache.

## Requisitos de hardware

- El repo de este paquete ocupa 0,0 GB; los requisitos reales dependen del modelo base Unlimited-Vector (pesos MLX 8 bits) y de la cabecera ONNX (matriz 3072 x 258, trivial en float32, FP16 o INT8).
- No se publican cifras de VRAM, GPU recomendadas ni throughput; "no disponible".
- Apple Silicon: la ruta documentada usa Python 3.12, `uv`, `hf download` y el entorno MLX (`.mlx/bin/python`).
- Raster/recoloreado: requiere un entorno CUDA separado con `requirements.txt`; una pasada CUDA end-to-end fresca no estaba verificada en la fecha de la model card.
- Bocetos: requiere Cairo y `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/lib` en Homebrew.
- Despliegue: no es compatible con llama.cpp estandar por usar tensores personalizados; la variante GGUF exige `head.py`. No se documentan integracion con vLLM, TGI, Ollama ni latencias estimadas.

## Comparativa con modelos similares

| Modelo | Tipo | Validez SVG en la compuerta | CLIP cosine | Foreground IoU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| LvW-SVG (este paquete, ONNX) | Selector sobre catalogo con LoRA | 300/300 | 0,22828 | 0,23845 | MIT | Hugging Face, ONNX/MLX/GGUF/safetensors |
| Mismas reglas sin LoRA | Ablacion de reglas y gramatica | 300/300 | 0,22764 | 0,23398 | MIT | No como paquete independiente |
| Qwen3.5-2B BF16 | LLM generativo de proposito general | 214/300 | 0,16266 | 0,11410 | Apache-2.0 | Amplia |
| Unlimited-Vector raw text (base) | Modelo base sin cabecera entrenada | 0/300 | 0,00000 | 0,00000 | MIT | Hugging Face |

## Limitaciones y advertencias

- Sujetos fuera de catalogo: con un prompt desconocido puede devolver simbolos no relacionados; la model card lo documenta con ejemplos explicitos (la bandera con llama se compuso, pero "horse" devolvio un croissant y la bolsa de playa devolvio una lampara).
- Idiomas: solo ingles. Cualquier otro idioma queda fuera de la evaluacion y del catalogo de descripciones.
- Cobertura de la compuerta: los 300 prompts son nombres de iconos Tabler; descripciones largas, logos, matching de bocetos y la herramienta aparte Convert word-vote quedan fuera de la evaluacion. El solapamiento del pretraining del modelo base es desconocido, aunque los nombres completos y las mascaras de arte se excluyeron del ajuste fino.
- Riesgo de alucinacion de sujeto: el modelo siempre elige uno de los 258 grupos; un prompt irreconocible no produce rechazo por diseno, sino una seleccion arbitraria.
- Restricciones de licencia: MIT, con arte fuente bajo ISC/MIT y lista de permitidos que excluye logos de marca; el uso comercial es viable, pero la licencia de arte de terceros debe revisarse por fuente.
- Formatos compactos: FP16 e INT8 comprimen solo pesos y pueden cambiar decisiones cercanas; se recomienda `head.onnx` en float32 para precision completa.
- GGUF: no es un modelo autocontenido en llama.cpp estandar; requiere `head.py`.
- Ruta CUDA: el recolorado de raster ejecuta codigo personalizado confiable del modelo base fijado y no interpreta ediciones geometricas arbitrarias; la pasada CUDA end-to-end no estaba verificada al publicarse.
- Reproducibilidad: la ejecucion documentada se apoya en Apple Silicon y en el commit fijado `1867ee80a6f5f6554b47a7ce79d5b4ccc84a41e1` del modelo base.

## Enlaces

- Hugging Face (paquete ONNX): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante principal: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-MLX
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-GGUF
- Codigo fuente y CI: https://github.com/Gitguy268/lvw-svg
- Guia de reproduccion: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/REPRODUCE.md
- Puntuaciones por prompt: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/candidate-scores.json
- Informe de imagenes: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/image-report.json
- Manifiesto de entrenamiento: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/pairs.jsonl
