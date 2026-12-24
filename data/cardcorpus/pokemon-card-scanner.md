# cardcorpus/pokemon-card-scanner

## Resumen

CardCorpus Scanner es un sistema completo de reconocimiento de cartas coleccionables Pokémon, desarrollado por el proyecto CardCorpus. Combina varios modelos (detector, emparejador por similitud visual, lector de números de coleccionista, clasificador de idioma y lectores de esquina) para identificar en fotografías reales cada carta presente —en una página de archivador, sobre una mesa o en la mano— hasta el nivel de impresión exacta (set y número) en dieciséis idiomas, con cobertura desde 1996 hasta 2026.

No es un único transformer monolítico, sino un pipeline de visión por computador que utiliza backbones preentrenados de `timm` (DINOv3 ViT-S/16, PE-Core S/16, MobileNetV4-small y LCNet-050) junto con redes CRNN para lectura de texto sobre recortes. El repositorio incluye pesos en safetensors float32, un modelo de clasificación de idioma en ONNX y un índice de recuperación de 293.740 huellas visuales de 222.751 cartas.

Es relevante porque resuelve un problema difícil que los modelos de visión generalistas no abordan bien: distinguir impresiones hermanas de una misma ilustración (Base Set, Base Set 2 y Legendary Collection comparten arte) y verificar la edición correcta mediante evidencia combinada, incluyendo la detección del sello de 1ª Edición y el reverso holo e-Card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo: detector de cuadriláteros (QuadDet, MobileNetV4-small), emparejador (DINOv3 ViT-S/16 + mapa lineal 384→512), cabeza de orientación, lector CRNN con CTC, selector de impresión (PE-Core S/16), clasificador de idioma (LCNet-050, ONNX), lector de esquinas (CRNN) |
| Parametros totales | Aproximadamente 48,2M sumando todos los componentes (1,4M detector + 21,8M matcher + 0,1M heads + 1,1M number-reader + 23,8M picker + 1,1M corner-reader) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; ventana de entrada por imagen: 224×224 para matcher, 448×320 para picker, 48×384 para lectores de texto, 1280 en lado mayor para detector) |
| Tipos de cuantizacion | Pesos en float32 (safetensors) e índice en float16; se distribuye un modelo ONNX para el clasificador de idioma con base cuantizada (`lcnet_050.ra2_in1k`) |
| Idiomas soportados | 16 idiomas de impresión: inglés, japonés, chino simplificado y tradicional, coreano, tailandés, indonesio, francés, alemán, italiano, español, portugués, español latinoamericano, neerlandés, ruso y polaco (el clasificador cubre doce, todos excepto neerlandés, ruso y polaco) |
| Licencia | `cardcorpus-scanner-mixed` (licencia propia, categoría `other`, definida en LICENSE.md) |
| Formato de pesos | safetensors (float32) para la mayoría de modelos, ONNX para el clasificador de idioma, índice de recuperación en float16 |

## Arquitectura y entrenamiento

El sistema se organiza en dos capas. Primero un pipeline de inferencia de nueve pasos: detección de las cuatro esquinas con QuadDet sobre una rejilla de stride 4; enderezado y huella visual en las cuatro rotaciones posibles, con la cabeza de orientación eligiendo la correcta; recuperación de los 20 vecinos más cercanos en el índice; segundo enderezado a 960×1340; lectura del número de coleccionista en 180 tiras de la carta mediante CRNN con CTC sobre 40 caracteres; selección de la impresión entre estampados hermanos mediante el picker; fusión y verificación con un verificador sin entrenamiento (SIFT y homografía); y puntuación del sello de 1ª Edición y del reverso holo e-Card mediante coincidencia de plantillas y periodicidad de las tiras.

El entrenamiento combina datos sintéticos derivados de imágenes de cartas con fotografías reales etiquetadas o revisadas manualmente. El matcher (DINOv3 ViT-S/16) se ajustó para distinguir ilustraciones entre cartas; el picker (PE-Core S/16) se ajustó para distinguir impresiones de una misma ilustración; el detector se entrenó desde pesos de ImageNet sobre escenas compuestas y fotos reales con esquinas anotadas; el clasificador de idioma (LCNet-050) se ajustó sobre barra de nombre, pie y texto de reglas con aumentos tipo foto y reflejos de lámina, promediando tres ejecuciones de entrenamiento. Los aumentos incluyen perspectiva, rotación, iluminación, color, desenfoque, brillo especular y compresión.

## Capacidades

- Detección multi-carta en una misma imagen (páginas de archivador, mesas, manos) devolviendo centro, tamaño y cuatro esquinas.
- Identificación exacta de la impresión (`set/número`) entre 222.751 cartas del periodo 1996-2026.
- Reconocimiento en 16 idiomas de impresión, incluida la diferenciación entre español de España y español latinoamericano.
- Lectura de número de coleccionista y de códigos de set y marca de idioma impresos al pie de la carta.
- Detección del sello de 1ª Edición y del reverso holo e-Card.
- Selección entre impresiones que comparten ilustración (Base Set, Base Set 2, Legendary Collection).
- Verificación sin entrenamiento mediante SIFT y homografía entre impresiones hermanas.
- Llamada a herramientas CLI y página web local incluidas en el paquete `cardcorpus-scanner`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de extracción de características y reconocimiento visual.

## Casos de uso

- Catalogación masiva de colecciones: escanear páginas de archivador completas y obtener la lista de impresiones exactas, lo que permite inventariar colecciones de miles de cartas sin introducción manual.
- Tasación y comercio de cartas: identificar set, número, idioma y edición (incluida 1ª Edición) de cada pieza fotografiada, dato imprescindible para valorar precios de mercado.
- Control de autenticidad y detectabilidad de reediciones: distinguir Base Set, Base Set 2 y Legendary Collection en cartas que comparten ilustración mediante el picker y el verificador SIFT.
- Gestión de inventario en tiendas y marketplaces: integración por CLI en flujos de subida de lotes donde el sistema devuelve la dirección en CardCorpus para cada carta detectada.
- Análisis de colecciones multilingües: el clasificador de idioma y el lector de esquinas permiten separar impresiones japonesas, koreanas, españolas o alemanas de una misma ilustración y número.
- Investigación sobre el mercado de TCG: construcción de series temporales de precios o inventarios por set y edición a partir de fotos aportadas por usuarios.
- Accesibilidad y gamificación: aplicación local con web incluida en el paquete que permite a un aficionado fotografiar cartas y obtener su identificación al instante sin conexión a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 621 MB para pesos e índice completos (el tamaño del repositorio en Hugging Face figura como 2,6 GB, incluido historial y ficheros auxiliares).
- VRAM estimada: inferior a 1 GB para el pipeline completo en float32, dado que el total de parámetros ronda los 48M y el índice es float16; ejecutable en CPU con latencia mayor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 4090 o superior acelerará la detección en imágenes de 1280 px de lado mayor; GPUs profesionales (A100, H100) solo son relevantes para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en cualquier tarjeta NVIDIA desde GTX 1060 o superior, y también en Apple Silicon vía MPS si el paquete lo soporta.
- Opciones de despliegue: el paquete `cardcorpus-scanner` en Python (PyTorch) con CLI y servidor web local; el clasificador de idioma en ONNX permite despliegue con ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CardCorpus Scanner | ~48,2M (pipeline) | Imagen hasta 1280 px lado mayor | Reconocimiento de cartas Pokémon, set y número | 16 | `cardcorpus-scanner-mixed` | Hugging Face y GitHub |
| DINOv3 ViT-S/16 (base) | 21M (modelo base) | 224×224 | Extracción de características generales | No aplica | Licencia DINOv3 | Hugging Face (timm) |
| PE-Core S/16 (base) | ~24M (modelo base) | 224×224 | Extracción de características imagen-texto | No aplica | Licencia propia de Meta | Hugging Face |
| MobileNetV4-small (base) | 1,4M | 224×224 | Clasificación de imagen | No aplica | Apache-2.0 | Hugging Face (timm) |

No se han identificado modelos abiertos comparables que resuelvan el mismo problema específico de identificación exacta de impresiones de cartas Pokémon en un pipeline integrado.

## Limitaciones y advertencias

- Licencia propia `cardcorpus-scanner-mixed`: es necesario revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones concretas no se detallan en la información disponible.
- El modelo base DINOv3 y PE-Core arrastran sus propias licencias de uso, que pueden imponer restricciones adicionales a la licencia combinada.
- Riesgo de error en impresiones hermanas con ilustración idéntica (Base Set, Base Set 2, Legendary Collection) cuando las diferencias visuales son mínimas y las condiciones de la foto son pobres; el verificador SIFT reduce pero no elimina este riesgo.
- El clasificador de idioma no cubre neerlandés, ruso ni polaco: estas impresiones pueden ser detectadas por la huella visual pero no etiquetadas por el clasificador de idioma.
- Las fotografías con iluminación muy adversa, fuerte brillo especular o cartas parcialmente tapadas pueden reducir la precisión de la detección y de la lectura de números.
- La identificación de 1ª Edición depende de coincidencia de plantillas, sensible a la resolución y a la compresión de la imagen.
- Los idiomas del modelo en el sentido NLP (generación de texto) no están disponibles; el campo de idiomas de la model card se refiere a idiomas de impresión de las cartas, no a capacidades lingüísticas generativas.
- El entrenamiento combina datos sintéticos y fotos reales etiquetadas manualmente; el sesgo de distribución hacia fotografías de calidad media-alta puede degradar el rendimiento en imágenes de baja resolución o de fuentes distintas a las utilizadas en entrenamiento.
- Para producción, es recomendable validar el pipeline sobre un conjunto propio de fotografías del caso de uso previsto antes de confiar en la identificación automática.

## Enlaces

- Hugging Face: https://huggingface.co/cardcorpus/pokemon-card-scanner
- Repositorio del paquete Python y CLI: https://github.com/cardcorpus/pokemon-card-scanner
- Dataset de cartas: https://github.com/cardcorpus/pokemon-card-dataset
- Portal de datos CardCorpus: https://cardcorpus.com
- Ejemplo de ficha de set: https://pokemon.cardcorpus.com/v1/sets/english/base-set.json
