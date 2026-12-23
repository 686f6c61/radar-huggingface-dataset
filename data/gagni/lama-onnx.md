# gagni/lama-onnx

## Resumen

LaMa (Large Mask Inpainting) es un modelo de red neuronal convolucional disenado para rellenar de forma realista las zonas enmascaradas de una imagen a partir del contexto circundante. Lo desarrollaron Roman Suvorov y el equipo de investigacion de Samsung AI Center junto con colaboradores academicos, y se publico originalmente en el articulo arXiv:2109.07161. El modelo combina una arquitectura de tipo Fast Fourier Convolution (FFC) con un generador condicionado por la mascara, lo que le permite manejar huecos grandes y estructuras repetitivas sin perder coherencia global.

La ficha corresponde a `gagni/lama-onnx`, un espejo byte a byte del archivo `lama_fp32.onnx` exportado a ONNX por Carve a partir de los pesos originales de LaMa (`big-lama`). El modelo se distribuye en formato ONNX (opset 17) con pesos en float32 y una unica entrada de imagen y mascara de 512x512, lo que facilita su despliegue en entornos de inferencia sin depender de PyTorch. La licencia es Apache 2.0, igual que la del proyecto original.

Es relevante porque LaMa se ha convertido en una referencia practica para tareas de eliminacion de objetos, restauracion de fotos y edicion de imagenes en produccion, y esta exportacion ONNX permite integrarlo en pipelines ligeros (ONNX Runtime, servidores de inferencia, aplicaciones de escritorio) con una huella de memoria moderada (aproximadamente 208 MB en disco).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional con Fast Fourier Convolution (FFC), generador de inpainting condicionado por mascara |
| Parametros totales | no disponible (el archivo ONNX ocupa 208.044.816 bytes en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 512x512) |
| Tipos de cuantizacion | no disponible (el archivo publicado es float32; el modelo base `Carve/LaMa-ONNX` aparece etiquetado como quantized) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), archivo `lama_fp32.onnx` |

## Arquitectura y entrenamiento

LaMa emplea una arquitectura de generador de inpainting basada en Fast Fourier Convolutions (FFC), que combinan operaciones en el dominio espacial con operaciones en el dominio de la frecuencia para capturar dependencias de largo alcance dentro de la imagen. El generador recibe la imagen con la zona enmascarada y una mascara binaria que indica las regiones a rellenar, y produce la imagen completa con el contenido reconstruido. El entrenamiento original utiliza una combinacion de perdidas perceptuales, de estilo y adversariales, junto con una estrategia de mascaras de gran tamano que fuerza al modelo a razonar sobre el contexto global en lugar de copiar texturas locales.

La exportacion a ONNX fue realizada por Carve a partir de los pesos oficiales de `big-lama`. El grafo resultante tiene dos entradas: `image` (float32, batch x 3 x 512 x 512, RGB en rango 0-1) y `mask` (float32, batch x 1 x 512 x 512, con 1 donde hay que pintar y 0 en el resto), y una salida `output` (float32, batch x 3 x 512 x 512, RGB en rango 0-255). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el dataset completo en la informacion proporcionada.

## Capacidades

- Inpainting de imagenes: rellena regiones enmascaradas de 512x512 con contenido coherente con el entorno.
- Manejo de huecos grandes: la arquitectura FFC esta disenada para reconstruir zonas extensas, no solo pequenos defectos.
- Eliminacion de objetos: borra elementos no deseados (personas, texto, marcas de agua) sustituyendolos por fondo plausible.
- Restauracion de fotografias: reparacion de rasguños, manchas y zonas danadas en imagenes.
- Entrada y salida en un unico paso: no requiere iteraciones ni postprocesado obligatorio.
- Ejecucion via ONNX Runtime: compatible con CPU y GPU sin dependencia de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Eliminacion de objetos en fotografia de producto: se enmascara el objeto no deseado y el modelo reconstruye el fondo, util para catalogos y marketplaces donde se requiere una imagen limpia sin edicion manual.
- Restauracion de fotos antiguas: se aplica la mascara sobre rasguños, manchas o zonas perdidas y LaMa reconstruye la textura de forma coherente, aprovechando su capacidad para huecos grandes.
- Borrado de marcas de agua y texto superpuesto: enmascarando la region del texto, el modelo rellena con el fondo subyacente, adecuado para limpiar capturas o material grafico antes de su reutilizacion.
- Edicion creativa en aplicaciones de escritorio: al estar en ONNX, puede integrarse en apps nativas con ONNX Runtime en CPU sin GPU dedicada, ofreciendo edicion local sin subir imagenes a la nube.
- Preprocesado en pipelines de vision por computador: eliminar regiones corruptas o elementos distractores antes de pasar la imagen a un detector o clasificador, mejorando la robustez del pipeline.
- Generacion de fondos sinteticos: a partir de una imagen con una zona enmascarada, el modelo genera un fondo plausible que puede usarse como base para composicion o aumento de datos.
- Limpieza de imagenes medicas o de satelite (con cautela): relleno de zonas con artefactos o huecos, siempre que la aplicacion tolere contenido generado y no requiera precision diagnostica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en float32 para un batch de una imagen de 512x512, considerando pesos (~208 MB) y activaciones intermedias.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. El modelo no requiere GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), servidores de inferencia compatibles con ONNX, integracion en aplicaciones nativas; no se distribuye en formato GGUF ni como checkpoint de PyTorch en este repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; en CPU moderna se espera del orden de cientos de milisegundos a pocos segundos por imagen de 512x512, y en GPU del orden de decenas de milisegundos, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaMa (este ONNX, big-lama) | no disponible (~208 MB en float32) | 512x512 fijo | no disponible | Apache 2.0 | ONNX en Hugging Face |
| Stable Diffusion Inpainting | ~860 M (UNet) | 512x512 o 768x768 | no disponible | CreativeML OpenRAIL-M | PyTorch / Diffusers |
| MAT (Mask-Aware Transformer) | no disponible | variable | no disponible | no disponible | investigacion |
| ZITS | no disponible | variable | no disponible | no disponible | investigacion |

LaMa se diferencia de los modelos de difusion por ser mas ligero y determinista, sin necesidad de prompts ni pasos de muestreo, lo que reduce latencia y coste computacional a cambio de menor control creativo. Frente a MAT y ZITS, LaMa es mas sencillo de desplegar y cuenta con exportacion ONNX lista para produccion.

## Limitaciones y advertencias

- Resolucion fija: la entrada debe ser exactamente 512x512; imagenes mayores requieren redimensionado o procesado por parches, lo que puede introducir artefactos en las uniones.
- Sin control semantico: no acepta prompts de texto; el relleno depende exclusivamente del contexto visual, por lo que puede generar contenido inesperado en huecos muy grandes.
- Riesgo de alucinacion visual: en zonas enmascaradas extensas o con poca informacion circundante, el modelo inventa texturas plausibles pero no necesariamente correctas.
- Sesgos: al estar entrenado con datos de imagenes generales, puede reproducir sesgos de los datasets originales; no se dispone de analisis de sesgos en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene conservar el aviso de licencia y la atribucion a los autores originales.
- Es un espejo: el archivo es identico al de `Carve/LaMa-ONNX`; no incluye mejoras ni cambios respecto al original.
- Sin soporte de idiomas ni texto: no debe usarse para tareas de NLP ni de vision-lenguaje.
- Caveat de produccion: verificar el rendimiento en el hardware objetivo y validar visualmente los resultados antes de desplegar en aplicaciones donde la fidelidad de la reconstruccion sea critica (por ejemplo, documentacion medica o forense).

## Enlaces

- Hugging Face: https://huggingface.co/gagni/lama-onnx
- Modelo base: https://huggingface.co/Carve/LaMa-ONNX
- Codigo y pesos originales: https://github.com/advimman/lama
- Exportacion ONNX de Carve: https://github.com/Carve-Photos/lama
- Paper: https://arxiv.org/abs/2109.07161
