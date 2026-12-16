# Lucasgitguy-co/Unlimited-Vector-Text-GGUF

## Resumen

Unlimited-Vector-Text-GGUF (LvW-SVG) es un adaptador de decodificacion SVG restringida desarrollado por Lucasgitguy-co sobre el checkpoint base Unlimited-Vector. No es un modelo de lenguaje autonomo: se trata de un contenedor de tensores en formato GGUF que alberga una proyeccion personalizada (una cabeza de decodificacion de 8 bits con una LoRA de rango 32) que predice un identificador de grupo SVG a partir de una descripcion textual corta en ingles. El checkpoint base es obligatorio para ejecutarlo.

El modelo resuelve un problema muy acotado: generar borradores editables de iconos y marcas geometricas en SVG a partir de prompts breves, eligiendo entre un vocabulario fijo de 253 sujetos de icono y cuatro marcas geometricas. Su relevancia es limitada pero concreta: demuestra un pipeline de texto a vector restringido y verificable, con evaluacion reproducible sobre 300 prompts retenidos y con un formato de salida que sobrevive a optimizacion con SVGO.

El repositorio tiene 378,144 parametros en los metadatos del Hub, un tamano de 0,0 GB y cero descargas y likes en el momento de la consulta. No es un modelo de proposito general ni compite con LLM: es un adaptador especializado que requiere el checkpoint base y un entorno Python con MLX en Apple Silicon (o CUDA para la ruta del vectorizador original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificacion SVG restringida sobre checkpoint base Unlimited-Vector; cabeza de decodificacion MLX de 8 bits con LoRA de rango 32 sobre las filas de tokens numericos legales de la cabeza de lenguaje |
| Parametros totales | 378.144 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (contenedor sin perdida de tensores); decodificador MLX de 8 bits; LoRA de rango 32 |
| Idiomas soportados | no disponibles (prompts de ejemplo en ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (head.gguf); requiere el checkpoint base Unlimited-Vector en revision 1867ee80a6f5f6554b47a7ce79d5b4ccc84a41e1 |

## Arquitectura y entrenamiento

El sistema es un adaptador de decodificacion restringida, no un transformer generativo de texto libre. El decodificador MLX de 8 bits predice un identificador de grupo SVG; una LoRA de rango 32 actualiza las filas de tokens numericos legales de la cabeza de lenguaje. El renderizador expande el grupo elegido en geometria editable a partir de un vocabulario fijo de 253 sujetos de icono y cuatro marcas geometricas. Las palabras de sujeto exactas reciben un refuerzo fuerte de puntuacion; las insignias, colores y marcas de palabra entrecomilladas usan reglas de composicion explicitas. Los nombres de forma como orbit, rings, peaks o tiles seleccionan directamente un diseno de logo.

El entrenamiento usa 996 pares con tres o cuatro leyendas por sujeto, con Qwen3.5-2B como profesor principal de leyendas y reemplazos curados. Los datos son arte normalizado de 24 unidades procedente de Lucide (ISC), Tabler, Heroicons, Phosphor e Iconoir (MIT), mas marcas sinteticas; la lista de permitidos excluye logos de marca. La epoca 10 se selecciono sobre 20 prompts de validacion usando solo la media de IoU de primer plano y SSIM RGB a 256 px. El codigo de entrenamiento y la guia de reproduccion incluyen caches de caracteristicas congeladas, manifiestos de datos y procedimiento de puntuacion.

## Capacidades

- Generacion de borradores SVG editables de iconos y marcas geometricas a partir de prompts cortos en ingles.
- Seleccion de sujeto entre 253 iconos y cuatro marcas geometricas con reglas de composicion para insignias, colores y marcas de palabra entrecomilladas.
- Seleccion directa de diseno de logo mediante nombres de forma (orbit, rings, peaks, tiles).
- Composicion con reglas explicitas para colores y marcas de palabra.
- Salida compatible con optimizacion multipaso mediante SVGO (SSIM minimo de 0,9954 en los 300 prompts evaluados).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues declaradas.
- No es un modelo de proposito general: no genera texto libre ni codigo fuera del dominio SVG restringido.

## Casos de uso

- Generacion rapida de borradores de iconos para interfaces: el modelo produce un SVG editable a partir de un prompt como "red and teal lamp", util para prototipar conjuntos de iconos coherentes antes de pasar a diseno manual.
- Creacion de marcas geometricas para proyectos internos: prompts como 'teal orbit logo "Nuviro"' generan wordmarks con reglas de composicion de color y texto entrecomillado, adecuados para validacion visual temprana.
- Prototipado de logotipos en pipelines de diseno asistido: al elegir entre cuatro marcas geometricas y 253 sujetos, permite explorar variaciones de forma (orbit, rings, peaks, tiles) de forma reproducible.
- Generacion de activos vectoriales para documentacion tecnica: iconos normalizados a 24 unidades compatibles con SVGO, utiles para diagramas y guias que requieren vectores ligeros.
- Evaluacion de pipelines de texto a vector restringido: el modelo sirve como referencia reproducible con 300 prompts retenidos, puntuaciones por prompt y procedimiento de evaluacion documentado.
- Integracion en herramientas de edicion de iconos: el SVG resultante es editable y sobrevive a optimizacion con SVGO, lo que facilita su incorporacion a flujos de trabajo de diseno que parten de borradores.
- Vectorizacion de imagenes raster (ruta separada): el checkpoint original incluye un vectorizador con recoloreado opcional que requiere un entorno Python 3.11 con CUDA y codigo personalizado del checkpoint.

## Benchmarks y rendimiento

Evaluacion sobre 300 prompts retenidos (256 nombres compuestos y 44 nombres de una palabra), con nombres completos de icono y mascaras de primer plano retenidos entre fuentes de entrenamiento. Las puntuaciones aplican al pipeline restringido, incluido su vocabulario y reglas de prompt.

| Sistema | SVG seguros visibles | CLIP cosine sobre todos los prompts |
|---|---:|---:|
| LvW-SVG | 300 | 0.2850 |
| Misma gramatica sin LoRA | 300 | 0.2820 |
| Qwen3.5-2B BF16 zero-shot | 257 | 0.2314 |
| Unlimited-Vector con vision desactivada, SVG crudo | 0 | 0.0000 |

CLIP ViT-B/32 sobre fondo blanco. Los vectores incompletos, inseguros o en blanco puntuan cero. Ambos baselines crudos tenian un presupuesto de 512 tokens. Solo sobre salidas validas, Qwen puntuo 0.2701. La LoRA cambio 107 de las 300 salidas frente a la misma gramatica sin adaptacion. Las 300 salidas sobrevivieron a SVGO multipaso con SSIM minimo de 0.9954; la mediana de recuento de paths fue 2; la IoU media de primer plano de referencia fue 0.2669 en la tarea de texto.

Para confirmacion de imagen, los 32 candidatos del decodificador original se reprodujeron mediante un codificador y selector de graficos en CPU con prompt de preservacion de colores: los 32 coincidieron con los SVG archivados de Unlimited-Vector, con 0.96919 de IoU de primer plano y 0.98119 de SSIM RGB. La regeneracion completa en CUDA y las ediciones arbitrarias de bocetos siguen sin verificar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador tiene 378.144 parametros y el requisito real depende del checkpoint base Unlimited-Vector.
- GPU recomendadas: Apple Silicon para la ruta MLX; CUDA con Python 3.11 para la ruta del vectorizador original con codigo personalizado del checkpoint.
- Cabe en GPU de consumo: si, en Apple Silicon mediante MLX; la ruta CUDA no especifica requisitos de VRAM concretos.
- Opciones de despliegue: MLX (entorno Python 3.12 con requirements-mlx.txt y paquete gguf); el archivo head.gguf es un contenedor de tensores sin perdida y no puede ejecutarse por si solo en llama.cpp ni en Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CLIP cosine) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-SVG (este) | 378.144 | no disponible | 0.2850 (300/300 SVG seguros) | MIT | Hugging Face, requiere checkpoint base |
| Misma gramatica sin LoRA | no disponible | no disponible | 0.2820 (300/300) | MIT | variante del mismo pipeline |
| Qwen3.5-2B BF16 zero-shot | no disponible | 512 tokens de presupuesto | 0.2314 (257/300) | no disponible | modelo general de texto |
| Unlimited-Vector con vision desactivada | no disponible | 512 tokens de presupuesto | 0.0000 (0/300) | no disponible | baseline crudo |

## Limitaciones y advertencias

- No es un modelo autonomo: head.gguf es un contenedor de tensores que requiere el checkpoint base Unlimited-Vector y no funciona en llama.cpp ni en Ollama.
- Los conceptos desconocidos pueden producir simbolos no relacionados; el ejemplo documentado es que el concepto retenido "feather" se convirtio en un circulo.
- Las puntuaciones aplican al pipeline restringido con su vocabulario y reglas de prompt; no son comparables con generacion SVG libre.
- La IoU media de primer plano de referencia en la tarea de texto es baja (0.2669), por lo que conviene revisar visualmente los borradores antes de usarlos.
- La regeneracion completa en CUDA y las ediciones arbitrarias de bocetos no estan verificadas.
- La ruta del vectorizador original ejecuta codigo personalizado del checkpoint; debe usarse una copia fiable y fijada.
- Los prompts de ejemplo estan en ingles y no se declaran idiomas soportados.
- Los avisos de las fuentes de iconos (ISC y MIT) deben conservarse al compartir arte derivado.
- La lista de permitidos de entrenamiento excluye logos de marca, pero no hay garantia frente a similitudes con marcas existentes.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante principal: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-MLX
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Guia de reproduccion: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/REPRODUCE.md
- Puntuaciones por prompt: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/candidate-scores.json
- Codigo fuente original: https://github.com/Gitguy268/unlimited-vector
