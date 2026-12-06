# Lucasgitguy-co/Unlimited-Vector

## Resumen

Unlimited-Vector es un modelo de reconstruccion de imagen a SVG derivado de baidu/Unlimited-SVG mediante post-entrenamiento. Lo desarrolla Lucasgitguy-co y resuelve un problema concreto: convertir imagenes de graficos sencillos (barras, lineas, puntos) en SVG editable, en lugar de limitarse a generar iconos vectoriales genericos. Anade a la base visual de Baidu una cabeza de lectura de graficos entrenada que propone rectangulos, polilineas y circulos editables para graficos cuadrados simples.

El modelo hereda el backbone visual y el decodificador de Unlimited-SVG, con un checkpoint unico en formato safetensors shardeado (siete fragmentos por debajo de 1 GB) que requiere `custom_code` para cargarse con Transformers. La cabeza de lectura anadida es muy pequena (60.587 parametros entrenados) y opera sobre tokens visuales proyectados a 512x512, mientras que el decodificador base mantiene la resolucion de entrada original de 2048 pixeles y un presupuesto por defecto de 8.192 tokens nuevos.

Es relevante porque aborda un nicho poco cubierto: la vectorizacion estructurada de graficos con preservacion de elementos editables. Su alcance, sin embargo, esta estrictamente acotado a graficos cuadrados con una sola serie de datos, entre tres y seis valores y eje compartido; fotografias, ilustraciones densas y diagramas con texto quedan fuera del benchmark medido. La licencia MIT facilita su reutilizacion, aunque el modelo es un derivado de pesos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visual-decodificador derivado de baidu/Unlimited-SVG, con cabeza de lectura de graficos anadida (custom_code) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de decodificacion por defecto de 8.192 tokens nuevos, configurable con `--max-new-tokens`) |
| Tipos de cuantizacion | no disponible en el repo principal; existe variante GGUF en repo separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (siete shards de menos de 1 GB), con implementacion de modelo personalizada para Transformers |

## Arquitectura y entrenamiento

El modelo parte de la revision base `b639846504cd82058351bd2db65da17c4a848b6c` de baidu/Unlimited-SVG. Sobre el codificador de imagen congelado de Baidu, y usando tokens visuales proyectados a 512x512, se entrena una cabeza de lectura de 60.587 parametros compuesta por un clasificador de disposicion de grafico y dos regresores que aprenden correcciones sobre las estimaciones de bordes de trazo (alturas de barras y posiciones de marcadores de linea). La cabeza propone SVG estructurados con rectangulos, polilineas y circulos editables; el color de relleno se estima a partir de la imagen de entrada.

En inferencia, el modelo renderiza cada propuesta de grafico y la compara con la imagen de entrada y con la reconstruccion del decodificador original, usando solapamiento de primer plano y error RGB medio como criterios de seleccion. Esto permite conservar la salida del decodificador original en iconos y otras entradas; las imagenes no cuadradas pasan directamente por el decodificador de Baidu. El entrenamiento uso 632 imagenes de graficos generadas y 120 iconos normalizados de lucide-static 0.468.0, con ocho imagenes separadas para validacion. Se probo tambien un LoRA de rango 16 que redujo la entropia cruzada de validacion pero empeoro el IoU de primer plano en su evaluacion de 16 imagenes, por lo que se descarto en favor de la cabeza de lectura con los pesos del decodificador original.

## Capacidades

- Conversion de imagen a SVG editable para graficos cuadrados simples de barras, lineas y puntos.
- Propuesta de primitivas vectoriales estructuradas: rectangulos, polilineas y circulos.
- Estimacion del color de relleno a partir de la imagen de entrada.
- Preservacion de la salida del decodificador original en iconos y entradas que no son graficos.
- Reconstruccion de iconos vectoriales (heredada del modelo base).
- Seleccion de candidatos mediante comparacion raster (solapamiento de primer plano y error RGB medio).
- Interfaz `infer(..., eval_mode=True, image_file=...)` de estilo upstream que aplica la seleccion de grafico al texto devuelto; `generate()` de bajo nivel devuelve el candidato original del decodificador.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni multilingues.

## Casos de uso

- Digitalizacion de graficos de barras en informes: a partir de una captura de un grafico cuadrado con tres a seis valores, el modelo genera un SVG con rectangulos editables que puede retocarse en Illustrator o Inkscape sin redibujar.
- Conversion de graficos de lineas a formato vectorial: las polilineas y marcadores propuestos permiten reutilizar la serie de datos en publicaciones o presentaciones con escalado sin perdida.
- Reconstruccion de iconos vectoriales: para entradas que no son graficos, el modelo conserva la salida del decodificador de Baidu, util en pipelines de conversion de assets de interfaz.
- Automatizacion de documentacion tecnica: integrado en un pipeline que detecte graficos en PDFs o capturas y los sustituya por SVG editables antes de maquetar.
- Preparacion de material didactico: convertir graficos simples de apuntes o articulos en figuras vectoriales reeditables para libros y slides.
- Prototipado de dashboards: generar primeras versiones vectoriales de graficos a partir de bocetos raster para iterar sobre el diseno antes de implementar la visualizacion real.
- Evaluacion comparativa de vectorizadores: usar los fixtures publicados de Observable Plot incluidos en el repo como referencia reproducible para medir otros sistemas de imagen a SVG.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (32 entradas nuevas; ambos modelos con el mismo presupuesto de decodificacion greedy de 1.536 tokens; puntuaciones SSIM sobre tres canales de color e IoU de pixeles de primer plano tras renderizar a 256x256):

| Metrica | Base (Unlimited-SVG) | Unlimited-Vector |
|---|---|---|
| IoU de primer plano medio | 0,9353 | 0,9692 |
| SSIM RGB medio | 0,9721 | 0,9812 |
| IoU en graficos | 0,9322 | 1,0000 |
| IoU en iconos | 0,9384 | 0,9384 (empate) |
| Salidas vectoriales renderizables | 32/32 | 32/32 |

En cuatro fixtures publicados de Observable Plot fuera de las disposiciones de entrenamiento, ambos modelos empataron con IoU de primer plano medio de 0,7633 y SSIM de 0,8748; las cuatro salidas renderizaron y el modelo conservo la salida del decodificador original en los cuatro casos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 6,7 GB en safetensors, por lo que en BF16 se situa en el entorno de los 7 GB de pesos mas overhead de activaciones y del decodificador con resolucion de 2048 pixeles.
- GPU recomendadas: NVIDIA con soporte BF16 para inferencia local (el autor indica "BF16-capable NVIDIA GPU"); no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente en tarjetas con 12-16 GB o mas, aunque no hay confirmacion del autor; la variante MLX esta pensada para Apple Silicon.
- Opciones de despliegue: Python 3.11 con la libreria de sistema Cairo y `predict.py`; Modal (version 1.6.4) para inferencia en la nube; Transformers con `custom_code`; variantes GGUF y MLX en repos separados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-Vector | no disponible | no disponible (8.192 tokens nuevos por defecto) | Imagen a SVG con cabeza de lectura de graficos | MIT | Hugging Face, GGUF, MLX |
| baidu/Unlimited-SVG | no disponible | no disponible | Imagen a SVG general (modelo base) | no disponible en la informacion | Hugging Face |
| Vectorizadores clasicos (potrace, vtracer) | no aplica | no aplica | Trazado de contornos sin semantica | variable | Ampliamente disponibles |

La comparacion cuantitativa directa solo es posible contra el modelo base, con las metricas de la tabla de benchmarks. No se dispone de datos de otros modelos de imagen a SVG en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido a graficos cuadrados con una sola serie de datos, entre tres y seis valores y eje compartido; el resto de entradas pasan por el decodificador base sin la cabeza de lectura.
- Fotografias, ilustraciones densas, diagramas con texto y estilos de grafico generales quedan fuera del benchmark medido y no estan validados.
- Los graficos sinteticos de entrenamiento y evaluacion comparten generador y convenciones de diseno, lo que puede inflar las metricas frente a datos reales.
- El modelo base puede alucinar elementos o valores en la reconstruccion; las salidas deben revisarse antes de usarse en produccion.
- Riesgo de sesgo heredado de los datos de entrenamiento de Baidu y de lucide-static; no se documentan evaluaciones de sesgo.
- Requiere codigo personalizado (`custom_code`) y la libreria Cairo para cargarse e inferirse; no es un checkpoint estandar de Transformers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Aunque la licencia es MIT, el modelo es un derivado de pesos de terceros; conviene revisar los terminos del modelo base antes de un uso comercial.
- No se documentan idiomas soportados ni capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-MLX
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/unlimited-vector
