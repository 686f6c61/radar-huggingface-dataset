# kevinporsv/torogoz-modelos

## Resumen
Torogoz · Modelos es un repositorio de modelos ONNX empaquetados para las aplicaciones de Torogoz Studio (como Documenta), desarrollado por el autor de Hugging Face `kevinporsv`. No es un modelo de lenguaje generativo: es un catálogo de modelos de vision y OCR pensados para ejecutarse en el dispositivo (On-device), descargados bajo demanda por la app y verificados con SHA-256.

El repositorio agrupa diez modelos especializados: segmentación de primer plano (BiRefNet en 768 y 1024 px), inpainting rápido y de alta calidad (MIGAN y LaMa), segmentación interactiva (SAM 2.1 tiny), superresolución (Real-ESRGAN y Swin2SR), detección de esquinas de documentos (DocAligner), aplanamiento de hojas (UVDoc) y OCR de dos etapas con PP-OCRv6 de PaddleOCR. El tamaño total del repositorio es de aproximadamente 1,0 GB y todos los pesos se distribuyen en formato ONNX.

Su relevancia reside en el patrón de despliegue: las apps no incluyen los modelos en el APK, sino que los descargan desde Hugging Face la primera vez que se usan, verifican su huella SHA-256 y los almacenan localmente, lo que reduce el tamaño de instalación sin renunciar a funcionalidades de visión en el móvil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Varias: CNN y transformer de visión según el modelo (BiRefNet, SAM 2.1, Swin2SR, Real-ESRGAN, UVDoc, PP-OCRv6, entre otros) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de visión, sin ventana de texto) |
| Tipos de cuantización | no disponible (exportación directa a ONNX) |
| Idiomas soportados | Solo letras latinas en OCR (PP-OCRv6) |
| Licencia | Mixta por submodelo: MIT, Apache 2.0 y BSD-3 |
| Formato de pesos | ONNX (Oracle ONNX Runtime 1.26+ para BiRefNet) |

Detalle por submodelo:

| Clave | Función | Tamaño | Licencia |
|---|---|---|---|
| `birefnet` | Recorte de fondo a 768 px | 173 MB | MIT |
| `birefnet1024` | Recorte de fondo a 1024 px | 173 MB | MIT |
| `migan` | Inpainting rápido | 28 MB | MIT |
| `lama` | Inpainting de alta calidad | 208 MB | Apache 2.0 |
| `sam2enc` + `sam2dec` | Segmentación táctil (SAM 2.1 tiny) | 53 + 21 MB | Apache 2.0 |
| `esrgan` | Superresolución (Real-ESRGAN) | 5 MB | BSD-3 |
| `swin2sr` | Superresolución (Swin2SR) | 54 MB | Apache 2.0 |
| `docaligner` | Detección de 4 esquinas de documento | 83 MB | Apache 2.0 |
| `uvdoc` | Malla de aplanado de hojas | 31 MB | MIT |
| `textodet` + `textorec` | Detección y reconocimiento de texto (PP-OCRv6) | 5 + 31 MB | Apache 2.0 |

## Arquitectura y entrenamiento
Cada submodelo proviene de un proyecto de investigación independiente y se ha exportado a ONNX para ejecución local en Android. BiRefNet y UVDoc incluyen scripts de exportación propios (`birefnet/export_birefnet.py` y `uvdoc/export_uvdoc.py`), PP-OCRv6 se prepara con `ppocrv6/preparar.py` y SAM 2.1 se divide en codificador y decodificador. No se documentan detalles sobre datasets de entrenamiento, número de tokens ni técnicas de alineación como RLHF o DPO, ya que los pesos originales corresponden a terceros y el repositorio solo los reempaqueta.

La innovación operativa del repositorio está en la capa de distribución: el catálogo `modelos.json` describe archivo, tamaño, SHA-256, versión y licencia, y la librería `android/ModelStore.kt` gestiona la descarga, la verificación de integridad, el almacenamiento y el borrado. Algunos modelos se parten en varios ficheros (`.part0`, `.part1`) que se descargan y se unen; sin embargo, cada cambio en `main` se publica en Hugging Face como un único archivo por modelo con la misma huella SHA-256, y las apps descargan de esa copia.

## Capacidades
- Eliminación de fondo de alta calidad con detalle en pelo, mallas y bordes finos mediante BiRefNet.
- Inpainting y borrado de objetos con dos niveles de calidad (MIGAN para trazos rápidos y LaMa para zonas grandes).
- Segmentación interactiva por toque con SAM 2.1 tiny.
- Superresolución de fotografías con Real-ESRGAN (rápido y nítido) y Swin2SR (resultado natural en ampliaciones de imágenes pequeñas).
- Detección automática de las cuatro esquinas de un documento en fotografías complejas.
- Aplanado geométrico de hojas onduladas o arrugadas mediante estimación de malla.
- OCR completo en dos etapas: detección de renglones y reconocimiento de texto, únicamente con alfabeto latino.
- Descarga verificada por SHA-256 con control de versiones en el cliente Android.
- Gestión local de modelos en almacenamiento privado de la aplicación (`ModelStore.kt`).

## Casos de uso
- Escaneo de documentos con móvil: DocAligner detecta las esquinas, UVDoc aplana las hojas y `textodet`/`textorec` extraen el texto, formando un pipeline completo de digitalización sin conexión.
- Edición fotográfica de retratos y productos: BiRefNet separa el sujeto del fondo con precisión en bordes finos, útil para fondos de producto o retratos.
- Borrado de objetos no deseados: MIGAN se usa para borrados rápidos pequeños y LaMa para rellenos de zonas grandes en aplicaciones de retoque.
- Selección de objetos por toque en apps de diseño: SAM 2.1 tiny permite segmentar una región con un solo toque, sin menús ni ajustes manuales.
- Mejora de fotos antiguas o de baja resolución: Swin2SR amplía imágenes pequeñas con resultado natural; Real-ESRGAN ofrece ampliación rápida y nítida.
- OCR en aplicaciones documentales: PP-OCRv6 lee texto borroso, gastado o manuscrito en latín, adecuado para recibos, formularios o documentos escaneados.
- Reducción del tamaño de instalación: las apps descargan solo los modelos de las funciones que el usuario activa, verificando SHA-256 y la versión del catálogo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia local en dispositivos Android mediante ONNX Runtime; BiRefNet requiere ONNX Runtime 1.26 o superior.
- Huella de memoria y VRAM específicas no disponibles en la documentación.
- Submodelos individuales ligeros (desde 5 MB en Real-ESRGAN hasta 208 MB en LaMa) compatibles con hardware de gama media; BiRefNet 768 px y 1024 px son los más costosos (173 MB cada uno, con el doble de tiempo y memoria en 1024 px).
- Opciones de despliegue: ONNX Runtime en Android (patrón diseñado por el proyecto); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, al tratarse de modelos de visión y no de generación de texto.
- Latencia y throughput no disponibles; la model card solo indica que `birefnet1024` tarda el doble que `birefnet`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Torogoz · Modelos | Suite ONNX de visión y OCR | Resolución hasta 1024 px en BiRefNet | Mixta (MIT, Apache 2.0, BSD-3) por submodelo | Hugging Face, descarga bajo demanda |
| Segment Anything 2.1 (Meta) | Segmentación interactiva | No disponible | Apache 2.0 | Público (repositorio original) |
| PaddleOCR PP-OCRv6 | OCR detección + reconocimiento | No disponible | Apache 2.0 | Público (repo oficial) |
| Real-ESRGAN | Superresolución | No disponible | BSD-3 | Público (repo oficial) |

Torogoz · Modelos se distingue por agrupar en un solo catálogo y con un solo protocolo de descarga verificada soluciones que normalmente se consumen por separado, empaquetadas en ONNX para móvil y orientadas a un flujo de producto concreto (Documenta y futuras apps de Torogoz Studio).

## Limitaciones y advertencias
- El repositorio no contiene modelos de lenguaje ni de propósito general; es una colección de modelos de visión y OCR.
- El OCR de PP-OCRv6 en esta distribución soporta solo alfabeto latino; no cubre otros sistemas de escritura.
- La licencia global aparece como "no disponible" en los metadatos; cada submodelo tiene su propia licencia (MIT, Apache 2.0, BSD-3) y hay que revisar el archivo `LICENSE.txt` correspondiente antes de su uso comercial.
- `birefnet` requiere ONNX Runtime 1.26+, lo que puede excluir versiones anteriores del runtime en algunos dispositivos.
- El proyecto es reciente (creado el 26 de diciembre de 2026) y sin descargas ni "likes" registrados; el soporte y la madurez de la comunidad son limitados.
- La versión del catálogo controla las redescargas: si sube, la app vuelve a bajar el modelo, con el coste de tráfico y espacio que conlleva.
- No hay información sobre sesgos, tasas de error ni evaluación cuantitativa de calidad de los modelos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kevinporsv/torogoz-modelos
- BiRefNet (GitHub): https://github.com/ZhengPeng7/BiRefNet
- UVDoc (GitHub): https://github.com/tanguymagne/UVDoc
- PaddleOCR (GitHub): https://github.com/PaddlePaddle/PaddleOCR
