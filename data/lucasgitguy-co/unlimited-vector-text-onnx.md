# Lucasgitguy-co/Unlimited-Vector-Text-ONNX

## Resumen

Unlimited-Vector-Text-ONNX (tambien denominado LvW-SVG) es un adaptador de decodificacion SVG restringido, distribuido en formato ONNX, que genera borradores editables de iconos y logotipos tipograficos a partir de prompts cortos en ingles. Lo desarrolla el usuario Lucasgitguy-co y se apoya en el checkpoint base Unlimited-Vector, que es obligatorio para su funcionamiento: el archivo `head.onnx` recibe una matriz oculta float32 de forma [N, 1280] y devuelve logits de grupo de forma [N, 257].

El modelo no es un transformer completo, sino una cabeza decodificadora de 8 bits (en su variante MLX) que predice un ID de grupo SVG; un LoRA de rango 32 actualiza las filas de tokens numericos legales de la cabeza de lenguaje. El renderizador expande el grupo elegido en geometria editable a partir de un vocabulario fijo de 253 sujetos de icono y cuatro marcas geometricas. El transformer base y el compositor SVG son componentes separados.

Su relevancia es limitada pero concreta: demuestra un enfoque de decodificacion restringida por gramatica para generar SVG seguros y validos (300 de 300 salidas validas en evaluacion, frente a 0 del modelo base sin bypass de vision). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza decodificadora ONNX sobre el checkpoint base Unlimited-Vector; LoRA de rango 32 sobre la cabeza de lenguaje; decodificador MLX de 8 bits en la variante Apple Silicon |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de 512 tokens en las lineas base de evaluacion) |
| Tipos de cuantizacion | Decodificador MLX de 8 bits; ONNX (precision del head ONNX no especificada) |
| Idiomas soportados | Ingles (prompts cortos en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (`head.onnx`); variantes adicionales en MLX y GGUF del modelo de texto |

## Arquitectura y entrenamiento

El sistema se compone de tres piezas: el transformer base Unlimited-Vector (checkpoint obligatorio, revision `1867ee80a6f5f6554b47a7ce79d5b4ccc84a41e1`), la cabeza decodificadora `head.onnx` que mapea una matriz oculta [N, 1280] a 257 logits de grupo, y un compositor SVG que expande el grupo seleccionado en geometria editable. La cabeza predice un ID de grupo SVG; un LoRA de rango 32 ajusta las filas de tokens numericos legales de la cabeza de lenguaje. El renderizador trabaja sobre un vocabulario fijo de 253 sujetos de icono y cuatro marcas geometricas, con reglas explicitas de composicion para insignias, colores y logotipos entrecomillados. Nombres de forma como orbit, rings, peaks o tiles seleccionan directamente un diseno de logo.

El entrenamiento usa 996 pares con tres o cuatro descripciones por sujeto, con Qwen3.5-2B como profesor principal de descripciones y reemplazos curados. Los datos son arte normalizado de 24 unidades procedente de Lucide (ISC), Tabler, Heroicons, Phosphor e Iconoir (MIT), mas marcas sinteticas; la lista de permitidos excluye logos de marca. La epoca 10 se selecciono sobre 20 prompts de validacion usando solo la media de IoU de primer plano y SSIM RGB a 256 px. El codigo de entrenamiento y la guia de reproduccion incluyen caches de caracteristicas congeladas, manifiestos de datos y el procedimiento de puntuacion.

## Capacidades

- Generacion de SVG editable a partir de prompts cortos en ingles (iconos y logotipos tipograficos).
- Seleccion de sujeto de icono dentro de un vocabulario fijo de 253 sujetos y cuatro marcas geometricas.
- Composicion de insignias, colores y logotipos entrecomillados mediante reglas explicitas.
- Seleccion directa de diseno de logo mediante nombres de forma (orbit, rings, peaks, tiles).
- Generacion de bocetos centrados en fondo oscuro con `--sketch sketch.png` (requiere Cairo).
- Vectorizacion raster con recoloreado opcional mediante el checkpoint original en un entorno Python 3.11 con CUDA (ejecuta codigo personalizado del checkpoint).
- Salidas seguras y validas: 300 de 300 SVGs validos y supervivientes a SVGO multipaso con SSIM minimo de 0.9954.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Generacion rapida de borradores de iconos para interfaces: el modelo produce SVG editables a partir de prompts como "red and teal lamp", utiles como punto de partida en diseno de UI antes de refinado manual.
- Creacion de logotipos tipograficos preliminares: prompts con texto entrecomillado (por ejemplo `teal orbit logo "Nuviro"`) generan marcas con reglas de composicion explicitas para color y forma.
- Prototipado de identidad visual en pipelines de diseno automatizado: la salida SVG es geometria editable y sobrevive a optimizacion con SVGO, por lo que puede integrarse en flujos de build de assets.
- Vectorizacion de imagenes raster existentes: la ruta con el checkpoint original y `--image input.png` permite convertir imagenes a SVG con recoloreado opcional, util para digitalizar bocetos.
- Generacion de conjuntos de iconos coherentes: el vocabulario fijo de 253 sujetos y las reglas de composicion facilitan lotes de iconos con estilo homogeneo para documentacion tecnica o paneles de administracion.
- Evaluacion de decodificacion restringida por gramatica: el modelo sirve como referencia reproducible (codigo, caches y puntuaciones por prompt publicados) para investigar generacion estructurada de SVG con garantias de validez.
- Bocetos visuales de apoyo en documentacion: la opcion `--sketch` genera una representacion centrada en fondo oscuro para previsualizar el resultado antes de exportar el SVG final.

## Benchmarks y rendimiento

Evaluacion sobre 300 prompts retenidos (256 nombres compuestos y 44 nombres de una sola palabra), con nombres de icono completos y mascaras de primer plano excluidos de las fuentes de entrenamiento:

| Sistema | SVGs seguros visibles | Similitud coseno CLIP sobre todos los prompts |
|---|---:|---:|
| LvW-SVG | 300 | 0.2850 |
| Misma gramatica sin LoRA | 300 | 0.2820 |
| Qwen3.5-2B BF16 zero-shot | 257 | 0.2314 |
| Unlimited-Vector con vision desactivada, SVG crudo | 0 | 0.0000 |

Metricas adicionales: CLIP ViT-B/32 sobre fondo blanco; los vectores incompletos, inseguros o en blanco puntuan cero; ambas lineas base crudas tenian un presupuesto de 512 tokens; solo sobre salidas validas, Qwen puntuo 0.2701. El LoRA cambio 107 de las 300 salidas frente a la misma gramatica sin adaptacion. Las 300 salidas sobrevivieron a SVGO multipaso con SSIM minimo de 0.9954; la mediana de recuento de paths fue 2. La IoU media de primer plano de referencia en la tarea de texto fue 0.2669.

Para confirmacion de imagen, los 32 candidatos del decodificador original se reprodujeron mediante un codificador y selector de graficos en CPU con prompt de preservar colores: los 32 coincidieron con los SVG archivados de Unlimited-Vector, con 0.96919 de IoU de primer plano y 0.98119 de SSIM RGB. La regeneracion completa en CUDA y las ediciones arbitrarias de bocetos siguen sin verificar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el head ONNX opera sobre una matriz oculta de 1280 dimensiones y el checkpoint base es obligatorio, por lo que el consumo depende del transformer base.
- GPU recomendadas: no disponible; la ruta documentada de inferencia usa Apple Silicon (MLX) y la ruta de vectorizacion original requiere CUDA.
- Cabe en GPU consumer: si, en Apple Silicon mediante MLX con Python 3.12; la ruta CUDA original usa Python 3.11.
- Opciones de despliegue: `onnxruntime` para el head ONNX, MLX para Apple Silicon, y variantes GGUF del modelo de texto; el modelo base se descarga con la CLI de Hugging Face.
- Latencia y throughput estimados: no disponible.
- Nota de entorno: en Apple Silicon con Homebrew y Cairo, definir `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/lib`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (CLIP coseno, 300 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LvW-SVG (Unlimited-Vector-Text-ONNX) | Decodificador SVG restringido + LoRA | no disponible | no disponible | 0.2850 (300/300 validos) | MIT | Hugging Face (ONNX, MLX, GGUF) |
| Misma gramatica sin LoRA | Decodificador SVG restringido | no disponible | no disponible | 0.2820 (300/300 validos) | MIT | Incluido como linea base |
| Qwen3.5-2B BF16 zero-shot | LLM generalista | 2B (aproximado por nombre) | no disponible | 0.2314 (257/300 validos) | no disponible | no disponible |
| Unlimited-Vector con vision desactivada | Modelo base sin adaptador | no disponible | 512 tokens en evaluacion | 0.0000 (0/300 validos) | MIT | Hugging Face |

La comparativa muestra que la ventaja del adaptador no esta en la similitud semantica (0.2850 frente a 0.2820 sin LoRA), sino en la validez estructural de las salidas: 300 de 300 SVGs seguros frente a 0 del modelo base sin bypass de vision.

## Limitaciones y advertencias

- Conceptos fuera del vocabulario pueden producir simbolos no relacionados: el ejemplo documentado es que el concepto retenido "feather" se convirtio en un circulo.
- Las puntuaciones aplican a un pipeline restringido con vocabulario y reglas de prompt propios, no a generacion libre.
- Solo admite prompts en ingles; no hay soporte multilingue documentado.
- El checkpoint base Unlimited-Vector es obligatorio y sus datos de preentrenamiento son desconocidos.
- La ruta de vectorizacion raster ejecuta codigo personalizado del checkpoint original: usar una copia fiable y fijada por revision.
- La regeneracion completa en CUDA y las ediciones arbitrarias de bocetos no estan verificadas.
- Las salidas son borradores: revisar visualmente antes de usar; la IoU media de primer plano de referencia en la tarea de texto es baja (0.2669).
- Licencia MIT, pero las obras derivadas deben conservar los avisos de los pesos originales y de los conjuntos de iconos (Lucide ISC; Tabler, Heroicons, Phosphor e Iconoir MIT).
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni fecha de creacion coherente (2026-12-16), lo que sugiere un proyecto muy reciente o poco adoptado; valorar madurez antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante texto principal: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-MLX
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-GGUF
- Variante ONNX de texto: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Codigo fuente original: https://github.com/Gitguy268/unlimited-vector
- Guia de reproduccion: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/REPRODUCE.md
- Puntuaciones por prompt: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/candidate-scores.json
