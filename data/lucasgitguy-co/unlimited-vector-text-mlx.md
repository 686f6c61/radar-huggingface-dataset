# Lucasgitguy-co/Unlimited-Vector-Text-MLX

## Resumen

Unlimited-Vector-Text-MLX (también denominado LvW-SVG) es un adaptador de decodificación para generación de iconos y logotipos SVG editables a partir de prompts cortos en inglés. Lo publica el usuario Lucasgitguy-co como fine-tuning sobre el modelo base Unlimited-Vector, y está empaquetado específicamente para MLX, el framework de Apple Silicon. No es un modelo generativo de texto completo: añade una cabeza (head) y un adaptador LoRA que seleccionan, entre 254 sujetos de icono y 4 tipos de marca, un identificador de grupo que se expande en arte vectorial preexistente y editable.

Su relevancia radica en la arquitectura: en lugar de generar tokens SVG libres (con alta tasa de salidas inválidas), el decodificador restringe la salida a un conjunto de 258 puntuaciones que el compositor Python traduce a SVG válido y sanitizado. Según la model card, esto permite obtener 300/300 SVGs válidos en el conjunto de prueba, frente a 214/300 de Qwen3.5-2B en BF16 y 0/300 del baseline de texto crudo de Unlimited-Vector.

El paquete contiene únicamente `head-mlx.safetensors` y requiere el checkpoint base `Lucasgitguy-co/Unlimited-Vector`. El repositorio ocupa 0,0 GB y el modelo está publicado bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador congelado de Unlimited-Vector (MLX, pesos de 8 bits) más cabeza de clasificación y adaptador LoRA de rango 32 sobre la proyección down del experto compartido final |
| Parámetros totales | No disponible (el adaptador LoRA entrena 147.520 parámetros; el total del checkpoint base no se indica) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (los baselines de comparación usaron un presupuesto de 512 tokens) |
| Tipos de cuantización | Pesos del decodificador en 8 bits MLX; el adaptador se distribuye en safetensors (los formatos ONNX companions ofrecen FP16 e INT8, no aplicables a este paquete) |
| Idiomas soportados | Inglés (prompts cortos) |
| Licencia | MIT |
| Formato de pesos | safetensors (`head-mlx.safetensors`) |
| Librería | MLX |
| Modelo base | Lucasgitguy-co/Unlimited-Vector (revisión fijada 1867ee80a6f5f6554b47a7ce79d5b4ccc84a41e1) |
| Entradas/salidas de la cabeza | Entrada: características float32 de anchura 3072; salida: 258 puntuaciones (254 sujetos y 4 marcas) |

## Arquitectura y entrenamiento

El sistema combina un decodificador congelado de Unlimited-Vector con pesos MLX de 8 bits y una cabeza de clasificación restringida. Sobre el decodificador se aplica un adaptador LoRA de rango 32 que actualiza la proyección down del último experto compartido y las filas de salida restringidas, con 147.520 parámetros entrenables. La salida no es texto SVG libre: el modelo predice un identificador de grupo (entre 254 sujetos de icono y 4 tipos de marca) que se expande a arte vectorial editable y validado. Reglas explícitas gestionan insignias, colores, formas y texto entrecomillado, y un nombre de sujeto coincidente recibe un refuerzo de puntuación.

El entrenamiento se realizó sobre un manifiesto de 1.000 pares (`pairs.jsonl`) curado a partir de Lucide (344 pares, ISC y MIT), Tabler (248 pares, MIT), Heroicons (MIT) y otras fuentes con licencia permisiva, con los logos de marca excluidos por lista blanca. Las descripciones en inglés las generó Qwen3.5-2B (Apache-2.0), incluyendo paráfrasis de pistas revisadas. La época 10, con tasa de aprendizaje de 3e-05 para el experto compartido, fue seleccionada por la media de foreground IoU y RGB SSIM a 256 píxeles sobre 20 prompts de desarrollo, con una puntuación de 0,45263. El arte usa un viewBox de 24 unidades, variantes de trazo o relleno y de dos colores.

## Capacidades

- Generación de iconos SVG editables a partir de prompts cortos en inglés, eligiendo entre 254 sujetos predefinidos.
- Generación de marcas/logotipos geométricos con texto entrecomillado (4 tipos de marca y reglas de composición textual).
- Aplicación de reglas explícitas para insignias, colores y formas, con refuerzo de puntuación cuando el sujeto coincide con la petición.
- Recoloreado de imágenes de entrada mediante una ruta CUDA separada que ejecuta código personalizado confiable del modelo base (`--image input.png`).
- Generación de bocetos oscuros centrados a PNG mediante Cairo (`--sketch sketch.png`).
- Composición determinista: con características cacheadas, los formatos Main, MLX, GGUF y ONNX producen 300/300 SVGs idénticos.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión genérica ni thinking mode según la información disponible.

## Casos de uso

- Generación rápida de iconos para interfaces: el modelo mapea nombres tipo Tabler (p. ej. "red and teal lamp") a SVG válido en un solo paso, ideal para prototipos de UI que necesitan iconografía consistente sin salida inválida.
- Creación de logotipos geométricos con texto: peticiones como `teal orbit logo "Nuviro"` producen una marca editable con el texto entrecomillado incrustado.
- Sustitución de iconos en pipelines existentes: los 254 sujetos cubren una taxonomía conocida, por lo que se puede automatizar el relleno de huecos en una biblioteca de iconos sin revisión manual de validez.
- Recoloreado de arte existente: la ruta de imagen (CUDA) permite aplicar paletas nuevas a SVGs base, manteniendo la geometría (replay reportado: 32/32 SVGs base coincidentes con IoU 0,96919).
- Generación de bocetos de presentación: con Cairo se producen PNG en estilo boceto oscuro y centrado para maquetas o documentación.
- Experimentación con modelos vectoriales en Apple Silicon: el paquete MLX permite ejecutar la tubería completa en portátiles Mac sin GPU CUDA, útil para investigación en representaciones vectoriales.
- Benchmarking de composición SVG: como referencia reproducible (manifest de 1.000 pares y cohorte de 300 prompts con nombres completos excluidos del fine-tuning).

## Benchmarks y rendimiento

La model card reporta resultados sobre 300 prompts de prueba (nombres de iconos Tabler con espacios; nombres completos y máscaras de arte excluidos del fine-tuning; solapamiento de pretraining base desconocido).

| Sistema | SVGs válidos y seguros | CLIP cosine | Foreground IoU | RGB SSIM |
|---|---:|---:|---:|---:|
| LvW-SVG (este modelo) | 300/300 | 0,22828 | 0,23845 | 0,61643 |
| Mismas reglas sin LoRA | 300/300 | 0,22764 | 0,23398 | 0,60217 |
| Qwen3.5-2B BF16 | 214/300 | 0,16266 | 0,11410 | 0,40785 |
| Unlimited-Vector texto crudo | 0/300 | 0,00000 | 0,00000 | 0,00000 |

Detalles de la medición: CLIP ViT-B/32 con fondo blanco; los SVG inválidos o en blanco puntúan cero; los baselines usaron un presupuesto de 512 tokens. La media de Qwen solo sobre salidas válidas fue 0,22803, por lo que la mayor parte de la mejora frente a Qwen procede de entregar más SVGs válidos. El umbral requerido de cosine era 0,19266 y el de validez 97 %. El LoRA cambió 190 salidas respecto a la misma gramática sin actualizaciones y la mejora media de CLIP atribuida al LoRA fue +0,00064. El número de paths mediano fue 2 (límite 12). SVGO multipass retuvo SSIM RGB ≥ 0,99 en 300/300 salidas, con SSIM mínimo 0,99881. El replay de la ruta de imagen sobre codificador/selector CPU fresco mantuvo 32/32 coincidencias con IoU 0,96919.

## Requisitos de hardware

- VRAM estimada: el paquete MLX está pensado para Apple Silicon y requiere el checkpoint base Unlimited-Vector (tamaño no disponible en la información proporcionada). No se especifican requisitos de VRAM.
- GPU recomendadas: Apple Silicon con MLX (Python 3.12 vía `uv`). La ruta de recoloreado de imágenes necesita entorno CUDA separado (GPU NVIDIA), aunque la model card indica que no se ha verificado un pase end-to-end CUDA nuevo.
- Consumo: no disponible.
- Despliegue: la librería objetivo es MLX; existen paquetes equivalentes en GGUF, ONNX, ONNX fp16 y ONNX int8, pero GGUF almacena tensores personalizados y necesita `head.py`, por lo que llama.cpp estándar no puede cargarlo como modelo independiente. ONNX consume características float32 de anchura 3072 y devuelve 258 puntuaciones.
- Latencia y throughput: no disponibles. Se menciona que SVGO multipass mantiene SSIM y que el juez CLIP ViT-B/32 se usó para evaluación, pero sin cifras de tiempos.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Validez SVG (300 prompts) | CLIP cosine | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---|---|
| LvW-SVG (este modelo) | Decodificador base + cabeza restringida + LoRA | LoRA 147.520 entrenables | no disponible | 300/300 | 0,22828 | MIT | Hugging Face (MLX, GGUF, ONNX) |
| Qwen3.5-2B BF16 (baseline) | LLM general generando SVG en texto | no disponible | 512 tokens presupuesto en la eval | 214/300 | 0,16266 | Apache-2.0 (citada en la card) | no disponible en esta ficha |
| Unlimited-Vector texto crudo | Decodificador base con salida de texto | no disponible | 512 tokens presupuesto en la eval | 0/300 | 0,00000 | MIT | Hugging Face |
| Mismas reglas sin LoRA | Decodificador base + gramática sin adaptador | 0 entrenables | no disponible | 300/300 | 0,22764 | MIT | no disponible como paquete separado |

La comparación disponible se limita a los cuatro sistemas evaluados en la model card. No se han publicado comparativas con otros modelos de text-to-SVG en la información proporcionada.

## Limitaciones y advertencias

- Sujetos desconocidos pueden producir símbolos no relacionados: la card documenta que un prompt de caballo devolvió un croissant y uno de bolsa de playa devolvió una lámpara, aunque un prompt de bandera con llama sí se compuso correctamente.
- El modelo no genera SVG libremente: elige entre 254 sujetos y 4 marcas predefinidos; descripciones largas, logotipos complejos, coincidencia con bocetos y la herramienta Convert word-vote quedan fuera del gate evaluado.
- El gate de pruebas mide consultas cortas de iconos (nombres Tabler con espacios); el rendimiento en otros estilos o dominios no está verificado.
- El solapamiento entre el pretraining del modelo base y los datos de test es desconocido; los nombres completos y las máscaras de arte sí se excluyeron del fine-tuning, pero palabras individuales pueden repetirse.
- La ruta de imágenes ejecuta código personalizado confiable del checkpoint base fijado y no interpreta ediciones geométricas arbitrarias.
- Aviso de cuantización en formatos ONNX compactos: FP16 e INT8 comprimen los pesos de la matriz con cómputo float32 y pueden alterar decisiones ajustadas; se recomienda `head.onnx` para precisión completa.
- GGUF no es compatible con llama.cpp estándar como modelo independiente.
- No hay resultados de benchmarks publicados fuera de los cinco sistemas reportados en la card; no se dispone de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).
- La licencia MIT del adaptador no cubre necesariamente el código ejecutado desde el checkpoint base en la ruta de imagen; revisar la licencia de la revisión fijada antes de uso en producción.
- El modelo solo admite inglés en prompts.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Paquete Main: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text
- Paquete GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-GGUF
- Paquete ONNX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Guía de reproducción: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/REPRODUCE.md
- Manifest de entrenamiento (1.000 pares): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/pairs.jsonl
- Puntuaciones por prompt: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/candidate-scores.json
- Informe de imágenes: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/image-report.json
- Código fuente y CI: https://github.com/Gitguy268/lvw-svg
