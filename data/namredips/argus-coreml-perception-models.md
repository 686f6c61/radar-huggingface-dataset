# namredips/argus-coreml-perception-models

## Resumen

Argus Core ML perception models es un repositorio de conversiones a Apple Core ML de tres modelos de vision con licencia Apache 2.0, empaquetados para la aplicacion de camara domestica Argus. El repositorio lo mantiene el usuario namredips y no contiene pesos entrenados desde cero: los pesos originales se han convertido a formato Core ML (`.mlpackage`), no se han reentrenado ni ajustado.

Incluye dos detectores de objetos de la familia RF-DETR de Roboflow (variantes Small a 512x512 y Nano a 384x384) y el vision tower de SigLIP 2 Base patch16 224 de Google para extraccion de caracteristicas de imagen. Cada archivo comprimido contiene el paquete Core ML, la licencia Apache 2.0 original y un fichero `NOTICE` con la revision upstream, el digest del checkpoint y los detalles de la conversion. El repositorio ocupa 0.3 GB y esta pensado para inferencia en el Neural Engine de dispositivos Apple.

Su relevancia es practica: permite ejecutar deteccion de objetos y extraccion de embeddings visuales en local, sin conexion, dentro del ecosistema Apple, con verificacion de integridad por SHA-256 y builds reproducibles byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector DETR, variantes Small y Nano) y SigLIP 2 Base patch16 224 (vision tower ViT) |
| Parametros totales | no disponible (no se indica el recuento de parametros en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de vision; entrada de imagen 512x512, 384x384 y 224x224) |
| Tipos de cuantizacion | float16 (Core ML mlprogram); no se documentan otras precisiones |
| Idiomas soportados | no disponible (modelos de vision, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (empaquetado en `.zip`), exportado desde checkpoints `.pth` y `.safetensors` |

## Arquitectura y entrenamiento

Los detectores RF-DETR Small y Nano se exportan con `rfdetr` 1.13.1 en float16 para el Neural Engine. La entrada es una imagen RGB normalizada con estadisticas de ImageNet, con forma `[1, 3, H, W]` (512x512 para Small, 384x384 para Nano). Las salidas son `boxes` (centro x, centro y, ancho y alto en rango 0 a 1) y `logits` (una sigmoide por cada etiqueta COCO).

El vision tower de SigLIP 2 Base patch16 224 se traza con PyTorch y se convierte con coremltools 9.0 (mlprogram, float16, macOS 14). La entrada es una imagen RGB de 224x224 escalada a -1..1 dentro del modelo. Las salidas son `embedding` de forma `[1, 768]` (pooled, sin normalizar) y `patches` de forma `[1, 196, 768]`. La similitud coseno entre la salida float16 y el vector float32 de PyTorch en una imagen fija de prueba es 0.999988.

No hay entrenamiento ni ajuste fino en este repositorio: los pesos proceden de los checkpoints upstream de Roboflow y Google, con revisiones y digests SHA-256 documentados. Los archivos son reproducibles byte a byte (entradas ordenadas, timestamps fijos e identificadores derivados de rutas en `Manifest.json`).

## Capacidades

- Deteccion de objetos en imagenes con etiquetas COCO mediante RF-DETR Small (512x512) y Nano (384x384).
- Extraccion de caracteristicas visuales y embeddings de imagen de 768 dimensiones con SigLIP 2 Base.
- Salida de parches visuales (`[1, 196, 768]`) para tareas que requieran representaciones por region.
- Ejecucion en el Neural Engine de Apple mediante Core ML, en local y sin conexion.
- Verificacion de integridad por SHA-256 de cada archivo antes de la instalacion.
- No dispone de generacion de texto, razonamiento, codigo ni tool calling: son modelos exclusivamente de vision.
- No se documentan capacidades multilingues ni de audio.

## Casos de uso

- Deteccion de personas y mascotas en una camara domestica: RF-DETR Nano a 384x384 ofrece baja latencia en el Neural Engine para procesar fotogramas en tiempo real en iPhone o Mac, con salidas de cajas normalizadas y logits por etiqueta COCO.
- Alertas de intrusion en el hogar: RF-DETR Small a 512x512 proporciona mayor resolucion de entrada para detectar objetos pequenos o lejanos en escenas amplias, filtrando por las etiquetas COCO relevantes.
- Busqueda semantica de imagenes en el dispositivo: el embedding de 768 dimensiones de SigLIP 2 permite indexar capturas y recuperar imagenes similares por similitud coseno sin enviar datos a la nube.
- Clasificacion zero-shot de escenas: combinando los embeddings de SigLIP 2 con prototipos de texto precalculados se pueden etiquetar imagenes de la camara sin entrenar un clasificador especifico.
- Recorte y seguimiento de regiones de interes: los parches `[1, 196, 768]` permiten analizar zonas concretas de la imagen (por ejemplo, la entrada de una casa) y alimentar modulos posteriores de reconocimiento.
- Pipeline de privacidad en el borde: al ejecutarse en Core ML, todo el procesamiento de imagen ocurre en el dispositivo, lo que facilita el cumplimiento de requisitos de proteccion de datos en aplicaciones de videovigilancia domestica.
- Control de calidad de la instalacion: los digests SHA-256 y las builds reproducibles permiten a la app Argus verificar que los modelos descargados no han sido manipulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos de archivo: RF-DETR Small 512 ocupa 52.924.816 bytes; RF-DETR Nano 384 ocupa 49.855.451 bytes; SigLIP 2 Base ocupa 170.837.503 bytes (repo total 0.3 GB).
- VRAM o memoria unificada estimada: no disponible de forma explicita; los pesos en float16 de los detectores rondan decenas de MB y el vision tower de SigLIP 2 unos 170 MB comprimidos.
- GPU recomendadas: no se especifican; el destino declarado es el Neural Engine de Apple (Core ML, macOS 14 o superior).
- Compatibilidad con GPU de consumo: no disponible para GPU NVIDIA o AMD; el formato `.mlpackage` esta orientado a hardware Apple.
- Opciones de despliegue: Core ML en macOS, iOS y iPadOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argus Core ML (RF-DETR Small/Nano + SigLIP 2) | Deteccion y extraccion de features en Core ML | 512x512, 384x384, 224x224 | Cajas + logits COCO; embedding 768 y parches 196x768 | Apache 2.0 | Hugging Face (Core ML) |
| Roboflow/rf-detr-small y rf-detr-nano | Deteccion de objetos (upstream) | 512x512, 384x384 | Cajas + logits | Apache 2.0 | Hugging Face (PyTorch) |
| google/siglip2-base-patch16-224 | Vision tower (upstream) | 224x224 | Embedding 768 y parches | Apache 2.0 | Hugging Face (safetensors) |

Los modelos upstream son la referencia directa; las conversiones de Argus anaden el formato Core ML, la verificacion SHA-256 y el empaquetado para la app, sin cambios en los pesos.

## Limitaciones y advertencias

- Son conversiones, no modelos reentrenados: heredan sesgos y limitaciones de los checkpoints originales de Roboflow y Google.
- Riesgo de alucinacion en deteccion: los logits por etiqueta COCO pueden producir falsos positivos en escenas con objetos poco representados.
- El vocabulario de deteccion se limita a las clases COCO; no cubre categorias personalizadas sin un ajuste adicional.
- La salida de SigLIP 2 no esta normalizada; hay que normalizar el embedding antes de calcular similitudes si se requiere comparabilidad directa.
- La precision float16 introduce pequenas diferencias frente a float32 (similitud coseno 0.999988 en la prueba documentada).
- Restriccion de plataforma: los `.mlpackage` solo se ejecutan en el ecosistema Apple; no son directamente utilizables en Linux o Windows.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar `LICENSE` y `NOTICE`; las conversiones no estan afiliadas ni respaldadas por Roboflow ni Google.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namredips/argus-coreml-perception-models
- Modelo upstream RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Modelo upstream RF-DETR Nano: https://huggingface.co/Roboflow/rf-detr-nano
- Modelo upstream SigLIP 2 Base patch16 224: https://huggingface.co/google/siglip2-base-patch16-224
- Repositorio rfdetr (referenciado en la model card): https://github.com/roboflow/rf-detr
