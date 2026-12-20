# Lucasgitguy-co/Unlimited-Vector-Text-GGUF

## Resumen

Unlimited-Vector-Text-GGUF (denominado LvW-SVG en la documentación del autor) es un paquete de pesos en formato GGUF que contiene únicamente la cabeza decodificadora de un sistema de generación de iconos SVG a partir de prompts cortos en inglés. Lo desarrolla el usuario Lucasgitguy-co y se apoya en el modelo base Unlimited-Vector, del que hereda la mayor parte de la capacidad de representación. No es un modelo de lenguaje completo: es un componente de un pipeline de texto a SVG que requiere descargar por separado el checkpoint del modelo base.

El sistema resuelve un problema muy acotado: dado un prompt breve en inglés (por ejemplo, "red and teal lamp"), selecciona entre 254 sujetos de icono y 4 tipos de marca, predice un identificador de grupo que se expande en artefactos vectoriales editables ya existentes y aplica reglas explícitas para insignias, colores, formas y texto entrecomillado. La cabeza GGUF ocupa 479.040 parámetros según los metadatos del Hub, y el repositorio tiene un tamaño prácticamente nulo (0,0 GB), lo que confirma que solo almacena la cola del decodificador.

Su relevancia es limitada pero concreta: demuestra una arquitectura híbrida poco habitual (recuperación de artefactos SVG preexistentes guiada por un clasificador neuronal en lugar de generación libre de código vectorial), con licencia MIT y resultados medidos sobre un conjunto de 300 prompts reales de iconos Tabler. Es un caso de estudio útil para quien diseñe sistemas de generación de activos gráficos con control de validez y editabilidad, más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza decodificadora de clasificación (258 puntuaciones de salida) sobre características congeladas del modelo base Unlimited-Vector; no es un transformer generativo completo en este paquete |
| Parametros totales | 479.040 (metadatos del Hub para el paquete GGUF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base usó un presupuesto de 512 tokens en los experimentos reportados) |
| Tipos de cuantizacion | GGUF con tensores personalizados; el paquete ONNX del mismo autor ofrece fp16 e int8 como alternativas |
| Idiomas soportados | Inglés (prompts cortos en inglés; no se declaran idiomas en los metadatos) |
| Licencia | MIT |
| Formato de pesos | GGUF (`head.gguf`), con `head.py` obligatorio para cargar tensores personalizados |

## Arquitectura y entrenamiento

El paquete no entrena un generador de SVG desde cero. La arquitectura consta de tres piezas: un codificador congelado del modelo base Unlimited-Vector que produce características de ancho 3072, una cabeza clasificadora que devuelve 258 puntuaciones (254 sujetos de icono más 4 marcas) y un compositor en Python que expande el identificador de grupo elegido en artefactos SVG editables. Sobre esa base se aplicó un adaptador LoRA de rango 32 que actualiza la proyección descendente del último experto compartido y las filas de salida restringidas, con 147.520 parámetros entrenables. El decodificador congelado utiliza pesos MLX de 8 bits.

El entrenamiento se realizó sobre un manifiesto de 1.000 pares texto-icono. Las leyendas las generó Qwen3.5-2B (Apache-2.0), incluyendo paráfrasis de pistas revisadas, y se añadieron nombres, categorías y etiquetas de Tabler como contexto adicional. Las fuentes de arte incluyen Lucide (344 pares, ISC y MIT), Tabler (248, MIT), Heroicons (55, MIT) y Phosphor (el desglose queda truncado en la información disponible). La lista blanca excluye logotipos de marca. La época 10, con tasa de aprendizaje de 3e-05 para el experto compartido, fue la seleccionada por la media de IoU de primer plano y SSIM RGB a 256 píxeles sobre 20 prompts de desarrollo, con una puntuación de 0,45263.

Una innovación destacable es el mecanismo de refuerzo por coincidencia de nombre de sujeto y las reglas explícitas para insignias, colores, formas y texto entrecomillado, que reducen la carga sobre la parte neuronal. El autor advierte que los sujetos desconocidos pueden producir símbolos no relacionados.

## Capacidades

- Generación de iconos SVG editables a partir de prompts cortos en inglés, mediante selección de grupo y expansión a arte de Tabler y otras bibliotecas.
- Clasificación entre 254 sujetos de icono y 4 tipos de marca, con refuerzo de puntuación cuando el nombre del sujeto aparece en el prompt.
- Aplicación de reglas deterministas para insignias, colores, formas y texto entrecomillado (por ejemplo, marcas con texto como `teal orbit logo "Nuviro"`).
- Recoloreado de imágenes raster de entrada mediante una ruta CUDA separada que ejecuta código personalizado confiable del modelo base; no interpreta ediciones geométricas arbitrarias.
- Generación de bocetos oscuros centrados en PNG si se instala Cairo y se pasa `--sketch`.
- No dispone de tool calling, ni de modo de razonamiento con etiquetas think, ni de capacidades de agente multi-paso, ni de visión general más allá del recoloreado descrito.
- Multilingüismo: no disponible; los prompts de prueba son nombres de iconos Tabler en inglés.

## Casos de uso

- Generación de iconos para interfaces en fase de diseño: el sistema devuelve SVG editables en un `viewBox` de 24 unidades con variantes de trazo o relleno y de dos colores, adecuados para prototipado rápido de barras de navegación o menús.
- Creación de marcas gráficas simples con texto: las reglas explícitas de texto entrecomillado permiten producir logotipos geométricos con una palabra, como el ejemplo `teal orbit logo "Nuviro"`, sin generación libre de trazados.
- Recoloreado de activos existentes: la ruta con imagen de entrada permite adaptar iconos raster a una paleta concreta; el informe del autor registra 32/32 coincidencias con los SVG base en el prompt de preservación de colores, con IoU de primer plano de 0,96919.
- Automatización de catálogos de iconos: al predecir un identificador de grupo que expande a arte existente, el pipeline garantiza validez sintáctica del SVG (300/300 SVG válidos en la puerta de evaluación) y permite integrar la generación en un pipeline de CI que valide y optimice con SVGO multipasada (SSIM RGB mínimo de 0,99881).
- Prototipado de insignias y distintivos: las reglas de insignia y forma cubren casos de badges de interfaz sin necesidad de entrenamiento adicional.
- Investigación sobre recuperación aumentada de activos vectoriales: el paquete sirve como referencia reproducible (manifiesto de entrenamiento, puntuaciones por prompt e informe de imágenes publicados) para comparar enfoques de clasificación frente a generación libre de SVG.
- Evaluación comparativa de cabezas decodificadoras: al existir versiones equivalentes en safetensors, MLX, GGUF y ONNX (fp16 e int8) con 300/300 SVG idénticos usando características en caché, es útil para medir el impacto de la cuantización en decisiones cercanas.

## Benchmarks y rendimiento

Datos de la puerta de evaluación del autor sobre 300 prompts (nombres reales de iconos Tabler con espacios; nombres completos y máscaras de arte excluidos del ajuste fino). CLIP ViT-B/32 sobre fondo blanco; los SVG inválidos o en blanco puntúan cero.

| Sistema | SVG seguros visibles | CLIP cosine | IoU de primer plano | SSIM RGB |
|---|---:|---:|---:|---:|
| LvW-SVG | 300/300 | 0,22828 | 0,23845 | 0,61643 |
| Mismas reglas sin LoRA | 300/300 | 0,22764 | 0,23398 | 0,60217 |
| Qwen3.5-2B BF16 | 214/300 | 0,16266 | 0,11410 | 0,40785 |
| Unlimited-Vector raw text | 0/300 | 0,00000 | 0,00000 | 0,00000 |

Notas del autor: la media de Qwen solo sobre salidas válidas fue 0,22803; la mayor parte de la mejora sobre Qwen proviene de devolver más SVG válidos. El umbral de validez exigido era del 97 % y el cosine requerido sobre todos los prompts, 0,19266. El LoRA cambió 190 salidas respecto a la misma gramática sin actualización, con un cambio medio de CLIP de +0,00064. El número mediano de trazados fue 2 frente a un límite de 12. En la prueba de preservación de colores con codificador de gráficos en CPU, la coincidencia fue de 32/32 SVG base con IoU de 0,96919.

## Requisitos de hardware

- VRAM para la cabeza GGUF: despreciable por tamaño (479.040 parámetros); el consumo real lo determina el modelo base Unlimited-Vector, con decodificador congelado en pesos MLX de 8 bits.
- El procedimiento de instalación documentado está orientado a Apple Silicon con Python 3.12, `uv` y la CLI de Hugging Face, ejecutando `predict.py` con el entorno `.mlx`.
- La ruta de imagen (recoloreado) requiere un entorno CUDA separado con `requirements.txt` y ejecuta código personalizado confiable del modelo base fijado por revisión.
- No se proporcionan cifras de latencia ni throughput.
- Opciones de despliegue: no es compatible con llama.cpp estándar como modelo autónomo, porque el GGUF almacena tensores personalizados y necesita `head.py`. Existen paquetes ONNX (float32, fp16 e int8) para entornos sin MLX, con características de entrada float32 de ancho 3072 y 258 puntuaciones de salida.
- Para bocetos oscuros se requiere Cairo; en Homebrew hay que definir `DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib:/usr/lib`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la puerta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LvW-SVG (este paquete) | Cabeza clasificadora + compositor de reglas | 479.040 (cabeza GGUF) | No disponible (base con presupuesto de 512 tokens) | CLIP 0,22828; IoU 0,23845; SSIM 0,61643; 300/300 válidos | MIT | GGUF, safetensors, MLX, ONNX |
| Mismas reglas sin LoRA | Variante ablacionada del mismo sistema | No disponible | No disponible | CLIP 0,22764; IoU 0,23398; SSIM 0,60217 | MIT | Incluida en el mismo repositorio |
| Qwen3.5-2B BF16 | LLM generativo de propósito general usado como línea base | 2B (aproximado por el nombre) | No disponible | CLIP 0,16266; IoU 0,11410; SSIM 0,40785; 214/300 válidos | Apache-2.0 | Público |
| Unlimited-Vector raw text | Modelo base sin cabeza ni gramática | No disponible | No disponible | 0/300 SVG válidos | MIT | Hugging Face |

La comparación con generadores de SVG libres de propósito general no está disponible en la información proporcionada; la única línea base generativa evaluada es Qwen3.5-2B.

## Limitaciones y advertencias

- Cobertura cerrada: solo 254 sujetos de icono y 4 tipos de marca; los sujetos desconocidos pueden devolver símbolos no relacionados. El propio autor documenta que el prompt de caballo devolvió un cruasán y el de bolsa de playa, una lámpara.
- La evaluación cubre únicamente consultas cortas de iconos; descripciones largas, logotipos, coincidencia de bocetos y la herramienta separada Convert word-vote quedan fuera de la puerta.
- El solapamiento con el preentrenamiento del modelo base es desconocido, por lo que no puede descartarse contaminación en los resultados.
- La ruta CUDA de extremo a extremo no está verificada de forma fresca; la preservación de imagen se comprobó mediante repetición (replay).
- El paquete GGUF no funciona en llama.cpp estándar: requiere `head.py` y ejecuta código personalizado del modelo base, lo que implica revisar la confianza en ese código antes de producción.
- Los archivos ONNX compactos (fp16, int8) pueden alterar decisiones cercanas; para precisión completa debe usarse `head.onnx`.
- La ruta de imagen no interpreta ediciones geométricas arbitrarias, solo recoloreado.
- No se declaran sesgos específicos ni idiomas soportados más allá del inglés de los prompts; el uso comercial está permitido por la licencia MIT, pero las licencias de las fuentes de arte (ISC, MIT) deben respetarse al redistribuir los SVG generados.
- El modelo no ofrece tool calling, agentes ni razonamiento multi-paso, por lo que no debe plantearse como sustituto de un LLM en tareas generales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Paquete principal (safetensors): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text
- Paquete MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-MLX
- Paquete ONNX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text-ONNX
- Código fuente y CI: https://github.com/Gitguy268/lvw-svg
- Guía de reproducción: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/REPRODUCE.md
- Puntuaciones por prompt: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/candidate-scores.json
- Informe de imágenes: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/image-report.json
- Manifiesto de entrenamiento (1.000 pares): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-Text/blob/main/pairs.jsonl
