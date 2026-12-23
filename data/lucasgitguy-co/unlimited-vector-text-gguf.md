# Lucasgitguy-co/Unlimited-Vector-Text-GGUF

## Resumen

Unlimited-Vector-Text-GGUF (también denominado LvW-SVG) es un paquete de pesos en formato GGUF que contiene únicamente la "cabeza" decodificadora (`head.gguf`) de un sistema de generación de iconos SVG a partir de prompts cortos en inglés. Lo desarrolla el usuario Lucasgitguy-co y forma parte de la familia Unlimited-Vector, cuyo objetivo es convertir descripciones textuales breves en arte vectorial editable (iconos y marcas geométricas) sin necesidad de un modelo generativo de imágenes completo.

El sistema no es un transformer generativo autónomo: el decodificador selecciona entre 254 sujetos de icono y 4 tipos de marca, predice un identificador de grupo que se expande en arte vectorial preexistente y aplica reglas explícitas para insignias, colores, formas y texto entrecomillado. Requiere el modelo base Unlimited-Vector (checkpoint MLX congelado) y código Python propio para funcionar; no es cargable como modelo independiente en llama.cpp estándar.

Con 479.040 parámetros de pesos completos según metadatos del Hub, un LoRA de rango 32 (147.520 parámetros entrenables) y licencia MIT, el paquete es relevante para quien necesite generar iconografía SVG determinista y editable en local, con un pipeline reproducible y verificado frente a alternativas como Qwen3.5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de cabecera (head) sobre checkpoint MLX congelado; no es un transformer generativo completo. Selecciona grupo de icono entre 254 sujetos y 4 marcas, expandido a arte SVG preexistente |
| Parametros totales | 479.040 (metadatos del Hub); LoRA de rango 32 con 147.520 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (presupuesto de 512 tokens en las lineas base comparadas) |
| Tipos de cuantizacion | GGUF (head.gguf); el paquete base usa pesos MLX de 8 bits; existen variantes ONNX fp16 e int8 |
| Idiomas soportados | Ingles (prompts cortos) |
| Licencia | MIT |
| Formato de pesos | GGUF (head.gguf); tambien disponible en safetensors (adapter), MLX (head-mlx.safetensors) y ONNX (head.onnx, head-fp16.onnx, head-int8.onnx) |

## Arquitectura y entrenamiento

El sistema combina un checkpoint base congelado (Unlimited-Vector, en pesos MLX de 8 bits) con un adaptador LoRA de rango 32 que actualiza la proyección descendente del experto compartido final y las filas de salida restringidas. El decodificador elige entre 254 sujetos de icono y 4 tipos de marca, predice un identificador de grupo que se expande en arte vectorial editable y aplica reglas explícitas para insignias, colores, formas y texto entrecomillado. Un nombre de sujeto coincidente recibe una bonificación de puntuación.

El entrenamiento se realizó sobre un manifiesto de 1.000 pares (`pairs.jsonl`). Las leyendas fueron generadas por Qwen3.5-2B (Apache-2.0), incluyendo paráfrasis de indicaciones revisadas; los nombres, categorías y etiquetas de Tabler aportaron contexto adicional. El arte usa un viewBox de 24 unidades, variantes de trazo o relleno y dos colores. La allowlist excluye logotipos de marca. Las fuentes del dataset son Lucide (incluidas derivadas de Feather, ISC y MIT, 344 pares), Tabler (MIT, 248 pares) y Heroicons (MIT, 55 pares), entre otras. La época 10 con tasa de aprendizaje de 3e-05 para el experto compartido fue la seleccionada, con una puntuación de 0,45263 en la media de IoU de primer plano y SSIM RGB a 256 px sobre 20 prompts de desarrollo.

## Capacidades

- Generación de iconos SVG editables a partir de prompts cortos en inglés.
- Selección entre 254 sujetos de icono y 4 tipos de marca geométrica.
- Aplicación de reglas explícitas para insignias, colores, formas y texto entrecomillado.
- Bonificación de puntuación cuando el nombre del sujeto coincide con el prompt.
- Soporte de variantes de dos colores y estilos de trazo o relleno con viewBox de 24 unidades.
- Generación de bocetos oscuros centrados en PNG mediante la opción `--sketch` (requiere Cairo).
- Recoloreado de imágenes raster de entrada mediante ruta CUDA con código personalizado del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés.

## Casos de uso

- Generación de iconografía para interfaces: el modelo produce SVG editables y deterministas a partir de nombres de icono en inglés, adecuado para pipelines que necesiten arte vectorial ligero sin depender de un modelo de difusión.
- Prototipado rápido de logotipos geométricos: con prompts como `teal orbit logo "Nuviro"`, el sistema compone marcas con texto entrecomillado y colores aplicados por reglas.
- Creación de hojas de contacto para revisión visual: la salida puede rasterizarse a PNG y compararse mediante CLIP, IoU o SSIM frente a referencias.
- Integración en flujos de CI/CD de diseño: el pipeline reproducible (`predict.py` con pesos fijados por revisión) permite regenerar arte y validar que los SVG resultantes son válidos y seguros.
- Recoloreado de arte raster existente: la ruta CUDA con `--image` permite transformar imágenes de entrada en SVG recoloreados, útil para adaptar iconos a paletas de marca.
- Generación de bocetos oscuros centrados: con Cairo instalado, la opción `--sketch` produce PNG de boceto para revisión previa al SVG final.
- Evaluación comparativa de sistemas text-to-SVG: los scripts y métricas publicados permiten reproducir la comparación frente a Qwen3.5-2B y otras líneas base.

## Benchmarks y rendimiento

| Sistema | SVG seguros visibles | CLIP cosine | IoU primer plano | SSIM RGB |
|---|---:|---:|---:|---:|
| LvW-SVG | 300/300 | 0,22828 | 0,23845 | 0,61643 |
| Mismas reglas sin LoRA | 300/300 | 0,22764 | 0,23398 | 0,60217 |
| Qwen3.5-2B BF16 | 214/300 | 0,16266 | 0,11410 | 0,40785 |
| Unlimited-Vector texto crudo | 0/300 | 0,00000 | 0,00000 | 0,00000 |

Los 300 prompts de prueba son nombres reales de iconos de Tabler con espacios; los nombres completos y las máscaras de arte quedaron excluidos del ajuste fino. CLIP ViT-B/32 usa fondo blanco; los SVG inválidos o en blanco puntúan cero. Ambas líneas base usaron un presupuesto de 512 tokens. La media de Qwen solo sobre salidas válidas fue 0,22803, por lo que la mayor parte de la mejora sobre Qwen proviene de devolver más SVG válidos. El umbral de validez exigido era del 97 % y el coseno requerido sobre todos los prompts, 0,19266. El LoRA cambió 190 salidas respecto a la misma gramática sin actualización, con un cambio medio de CLIP de +0,00064. El número mediano de trazados fue 2 frente a un límite de 12; SVGO multipasada retuvo al menos 0,99 de SSIM RGB en 300/300 salidas (mínimo 0,99881). En la reproducción del prompt de preservación de colores, 32/32 SVG base coincidieron con IoU de primer plano de 0,96919.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el paquete GGUF es de tamaño reducido (repo de 0,0 GB) y el checkpoint base se ejecuta en MLX de 8 bits.
- GPU recomendadas: no se especifican; la ruta principal documentada es Apple Silicon con MLX, y existe una ruta CUDA separada para la opción `--image`.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño reducido de los pesos sugiere que cabe en GPU de consumo, pero no hay datos publicados.
- Opciones de despliegue: Python 3.12 con `uv`, Hugging Face CLI, MLX (Apple Silicon) y entorno CUDA separado con `requirements.txt`. No es cargable en llama.cpp estándar porque GGUF almacena tensores personalizados y requiere `head.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-SVG (Unlimited-Vector-Text-GGUF) | 479.040 (head) + LoRA 147.520 | No disponible (512 tokens en líneas base) | Text-to-SVG por selección de grupo y reglas | MIT | GGUF, safetensors, MLX, ONNX |
| Unlimited-Vector (base) | No disponible | No disponible | Checkpoint MLX congelado que alimenta al decodificador | MIT | Hugging Face (revisión fijada) |
| Qwen3.5-2B BF16 | ~2B | No disponible | LLM general usado como línea base text-to-SVG | Apache-2.0 | Hugging Face |

La comparación directa con Qwen3.5-2B muestra que LvW-SVG devuelve 300/300 SVG válidos frente a 214/300, con CLIP cosine de 0,22828 frente a 0,16266 e IoU de primer plano de 0,23845 frente a 0,11410. La línea base de Unlimited-Vector en texto crudo no produjo SVG válidos (0/300).

## Limitaciones y advertencias

- Los sujetos desconocidos pueden producir símbolos no relacionados: el modelo compuso una bandera con una llama, pero el prompt de caballo devolvió un cruasán y el de bolsa de playa devolvió una lámpara.
- El alcance de la puerta de calidad se limita a consultas cortas de icono; descripciones largas, logotipos, coincidencia de bocetos y la herramienta separada Convert word-vote quedan fuera.
- El solapamiento con el preentrenamiento del modelo base es desconocido.
- GGUF almacena tensores personalizados y requiere `head.py`; llama.cpp estándar no puede cargarlo como modelo independiente.
- La ruta CUDA ejecuta código personalizado de confianza del modelo base y puede recolorear su salida, pero no interpreta ediciones geométricas arbitrarias.
- Los archivos ONNX compactos (fp16, int8) pueden alterar decisiones cercanas; se recomienda `head.onnx` para precisión completa.
- La preservación de imágenes se validó por reproducción; una pasada CUDA de extremo a extremo está sin verificar.
- El modelo solo admite inglés y prompts cortos; no hay soporte multilingüe documentado.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de las fuentes del dataset (ISC, MIT) y la exclusión de logotipos de marca.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante principal: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-MLX
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Repositorio y CI: https://github.com/Gitguy268/lvw-svg
- Guía de reproducción: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/REPRODUCE.md
- Manifiesto de entrenamiento: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/pairs.jsonl
- Puntuaciones por prompt: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/candidate-scores.json
- Informe de imágenes: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/image-report.json
