# Lucasgitguy-co/Unlimited-Vector-Text

## Resumen

Unlimited-Vector-Text (LvW-SVG) es un adaptador decodificador de SVG restringido, desarrollado por Lucasgitguy-co, que se monta sobre el checkpoint base Unlimited-Vector. Su funcion es generar borradores editables de iconos y marcas de palabra geometricas a partir de prompts cortos en ingles, produciendo SVG validos en lugar de mapas de bits. Se publica como repositorio de safetensors con un LoRA de rango 32 sobre las filas numericas legales del language head de un decodificador MLX de 8 bits.

El modelo resuelve un problema acotado pero practico: la generacion de vectores editables a partir de texto con una salida controlada y verificable. En lugar de predecir pixeles, el decodificador elige un identificador de grupo SVG y un renderizador lo expande a geometria editable a partir de un vocabulario fijo de 253 sujetos de icono y cuatro marcas geometricas. Esto permite obtener SVG limpios, con un recuento mediano de 2 paths por salida, que sobreviven a un multipasada de SVGO con un SSIM minimo de 0,9954.

Es relevante porque combina un modelo de lenguaje pequeno (Qwen3.5-2B como profesor de subtitulos) con una gramatica de salida restringida y un adaptador ligero, lo que reduce el coste de entrenamiento y hace que la salida sea estructuralmente segura. La licencia es MIT y el adaptador se distribuye en formatos MLX, GGUF y ONNX ademas del safetensors principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre decodificador MLX de 8 bits con language head de filas numericas legales; renderizador de gramatica SVG con vocabulario fijo de 253 sujetos y 4 marcas geometricas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Decodificador MLX de 8 bits; el adaptador se distribuye en safetensors, MLX, GGUF y ONNX |
| Idiomas soportados | Ingles (prompts cortos en ingles); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter.safetensors); variantes MLX, GGUF y ONNX |

## Arquitectura y entrenamiento

El adaptador se compone de un LoRA de rango 32 que actualiza las filas de tokens numericos legales del language head de un decodificador MLX de 8 bits. El decodificador predice un identificador de grupo SVG; un renderizador expande ese grupo a geometria editable usando un vocabulario fijo de 253 sujetos de icono y cuatro marcas geometricas. Las palabras de sujeto exactas reciben un impulso fuerte de puntuacion; las insignias, colores y marcas de palabra entrecomilladas usan reglas de composicion explicitas; y un nombre de forma (orbit, rings, peaks, tiles) selecciona directamente un diseno de logo.

El entrenamiento usa 996 pares con tres o cuatro subtitulos por sujeto, teniendo Qwen3.5-2B como profesor principal de subtitulos junto con reemplazos curados. Los datos son arte normalizado de 24 unidades procedente de Lucide (ISC), Tabler, Heroicons, Phosphor e Iconoir (MIT), mas marcas sinteticas; la lista de permitidos excluye logos de marca. La epoca 10 se selecciono sobre 20 prompts de validacion usando solo la media de IoU de primer plano y SSIM RGB a 256 px. El codigo de entrenamiento, las caches de caracteristicas congeladas, los manifiestos de datos y el procedimiento de puntuacion estan en REPRODUCE.md.

## Capacidades

- Generacion de SVG editable a partir de prompts cortos en ingles (iconos y marcas de palabra geometricas).
- Seleccion directa de diseno de logo mediante nombres de forma (orbit, rings, peaks, tiles).
- Composicion explicita de insignias, colores y marcas de palabra entrecomilladas.
- Impulso de puntuacion para palabras de sujeto exactas del vocabulario.
- Salida estructuralmente segura: todas las 300 salidas evaluadas sobrevivieron a multipasada SVGO con SSIM minimo de 0,9954.
- Generacion de bocetos oscuros centrados mediante `--sketch sketch.png` con Cairo instalado.
- Vectorizacion raster con recoloreado opcional mediante el checkpoint original (ruta CUDA con Python 3.11).
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de borradores de iconos para interfaces: el modelo produce SVG limpios (recuento mediano de 2 paths) a partir de prompts como "red and teal lamp", listos para editar en Figma o Inkscape antes de integrarlos en un sistema de diseno.
- Creacion de marcas de palabra geometricas: prompts como `teal orbit logo "Nuviro"` activan reglas de composicion de marcas de palabra entrecomilladas y seleccion de layout por nombre de forma, utiles para prototipado rapido de identidad visual.
- Prototipado de logotipos en pipelines de diseno automatizado: la salida SVG es estructuralmente segura y sobrevive a optimizacion con SVGO, por lo que puede encadenarse a un paso de minificacion y validacion sin romper la geometria.
- Vectorizacion de imagenes raster con recoloreado: la ruta CUDA del checkpoint original permite convertir una imagen de entrada en SVG con un color especificado (`python predict.py "blue" output.svg --image input.png`), adecuada para digitalizar bocetos.
- Generacion de bocetos oscuros centrados: con `--sketch sketch.png` y Cairo instalado se obtienen bocetos centrados sobre fondo oscuro, utiles para previsualizacion en interfaces de tema oscuro.
- Evaluacion comparativa de decodificadores SVG: el modelo sirve como referencia reproducible (300 prompts retenidos, 256 nombres compuestos y 44 de una palabra) para medir IoU de primer plano y CLIP cosine frente a baselines como Qwen3.5-2B zero-shot.
- Despliegue en Apple Silicon: las instrucciones con Python 3.12, MLX y el CLI de Hugging Face permiten ejecutar el adaptador localmente en equipos Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion sobre 300 prompts retenidos (256 nombres compuestos y 44 nombres de una palabra), con nombres completos de icono y mascaras de primer plano retenidos entre fuentes de entrenamiento. CLIP ViT-B/32 sobre blanco; los vectores incompletos, inseguros o en blanco puntuan cero. Ambos baselines en bruto tuvieron un presupuesto de 512 tokens.

| Sistema | SVG seguros visibles | CLIP cosine sobre todos los prompts |
|---|---:|---:|
| LvW-SVG | 300 | 0,2850 |
| Misma gramatica sin LoRA | 300 | 0,2820 |
| Qwen3.5-2B BF16 zero-shot | 257 | 0,2314 |
| Unlimited-Vector con vision desactivada, SVG en bruto | 0 | 0,0000 |

Datos adicionales: solo sobre salidas validas, Qwen puntuo 0,2701. El LoRA cambio 107 de las 300 salidas frente a la misma gramatica sin adaptacion. Las 300 salidas sobrevivieron a multipasada SVGO con SSIM minimo de 0,9954. El recuento mediano de paths fue 2. La IoU media de primer plano de referencia fue 0,2669 en la tarea de texto.

Para confirmacion de imagen, los 32 candidatos originales del decodificador se reprodujeron a traves de un codificador y selector de chart en CPU con prompt de preservar colores: los 32 coincidieron con los SVG archivados de Unlimited-Vector, con 0,96919 de IoU de primer plano y 0,98119 de SSIM RGB ambos. La regeneracion completa en CUDA y las ediciones arbitrarias de bocetos siguen sin verificar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador es un LoRA de rango 32 sobre un decodificador MLX de 8 bits, lo que sugiere requisitos moderados, pero no se publican cifras.
- GPU recomendadas: no se especifican modelos concretos; la ruta principal esta pensada para Apple Silicon con MLX y la ruta de vectorizacion raster original requiere CUDA con Python 3.11.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el flujo documentado es Apple Silicon (MLX) y CUDA para el checkpoint original.
- Opciones de despliegue: MLX (Python 3.12, `requirements-mlx.txt`), ruta CUDA original (Python 3.11, `requirements.txt`), y variantes publicadas en GGUF y ONNX; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Dependencias: Cairo para bocetos con `--sketch` (en Apple Silicon con Homebrew, `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/lib`); el checkpoint base Unlimited-Vector es obligatorio y se descarga en una revision fijada (`1867ee80a6f5f6554b47a7ce79d5b4ccc84a41e1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CLIP cosine, 300 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-SVG (este) | no disponible | no disponible | 0,2850 | MIT | safetensors, MLX, GGUF, ONNX |
| Misma gramatica sin LoRA | no disponible | no disponible | 0,2820 | MIT | incluido como baseline |
| Qwen3.5-2B BF16 zero-shot | 2B (clase) | no disponible | 0,2314 (0,2701 sobre validas) | no disponible | no disponible |
| Unlimited-Vector (vision desactivada, SVG en bruto) | no disponible | no disponible | 0,0000 | no disponible | checkpoint base requerido |

## Limitaciones y advertencias

- Conceptos desconocidos pueden producir simbolos no relacionados: el ejemplo documentado es que la palabra retenida "feather" se convirtio en un circulo. Hay que revisar visualmente los borradores antes de usarlos.
- El vocabulario esta acotado a 253 sujetos de icono y cuatro marcas geometricas; fuera de ese espacio la salida no es fiable.
- Los prompts deben ser cortos y en ingles; no se declaran capacidades multilingues.
- La lista de permitidos de entrenamiento excluye logos de marca, pero los datos de preentrenamiento del modelo original son desconocidos.
- El checkpoint base Unlimited-Vector es obligatorio; el adaptador por si solo no funciona.
- La ruta de vectorizacion raster original ejecuta codigo personalizado del checkpoint: debe usarse una copia fijada y de confianza.
- La regeneracion completa en CUDA y las ediciones arbitrarias de bocetos no estan verificadas.
- Al compartir arte derivado deben conservarse los avisos aplicables de los pesos originales y de los conjuntos de iconos (Lucide ISC; Tabler, Heroicons, Phosphor e Iconoir MIT).
- Riesgo de alucinacion en la seleccion de sujeto: el modelo puede elegir un grupo SVG no relacionado con el prompt; la puntuacion CLIP cosine media de 0,2850 sobre 300 prompts indica una alineacion semantica moderada.
- Licencia MIT: permite uso comercial, pero sin garantias; verificar los avisos de terceros al distribuir arte generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-MLX
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-GGUF
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Codigo de entrenamiento y guia de reproduccion: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/REPRODUCE.md
- Puntuaciones por prompt: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/candidate-scores.json
- Fuente original: https://github.com/Gitguy268/unlimited-vector
