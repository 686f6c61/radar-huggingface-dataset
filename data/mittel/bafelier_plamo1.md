# mittel/bafelier_PLaMo1

## Resumen

bafelier_PLaMo1 es una aplicación de escritorio para Windows, publicada por el usuario mittel, que traduce al vuelo el texto en inglés visible en pantalla y lo sustituye por su equivalente en japonés in situ: elimina el texto original mediante segmentación e inpainting y dibuja la traducción en la misma posición, con un tamano y una tipografía similares. No se trata de un modelo de lenguaje entrenado por el autor, sino de un pipeline que orquesta varios modelos de terceros, entre ellos PLaMo 3 Translate 0.8B de Preferred Networks para la traducción, PP-OCRv6 para la detección y reconocimiento de texto, Hi-SAM y Segment Anything para la máscara de texto y LaMa o MI-GAN para rellenar las zonas borradas.

El repositorio de Hugging Face no contiene pesos: el tamano declarado es de 0.0 GB y la propia model card indica que los componentes se descargan en el primer arranque desde sus publicadores originales (unos 1.4 GB), verificándose por SHA-256. El repositorio actúa, por tanto, como punto de distribución de la aplicación y su documentación, no como artefacto de modelo.

Su relevancia es acotada pero concreta: cubre el caso de la traducción de pantalla completa en Windows con preservación del diseno visual, una tarea que los traductores de texto convencionales no resuelven. El código del repositorio se publica bajo licencia MIT, mientras que los componentes descargados conservan sus licencias respectivas, incluida la PLaMo Community License, que impone condiciones adicionales para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de aplicación: OCR (PP-OCRv6 small), segmentación (Hi-SAM SAM-TS-B + Segment Anything ViT-B), inpainting (LaMa ONNX, MI-GAN) y traducción con PLaMo 3 Translate 0.8B servido por llama.cpp |
| Parametros totales | No disponible para el conjunto; el modelo de traducción es de 0.8B |
| Parametros activos | No disponible (no se indica que el modelo de traducción sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M para PLaMo 3 Translate 0.8B; ONNX para los componentes de OCR, segmentación e inpainting |
| Idiomas soportados | Inglés (origen) y japonés (destino) |
| Licencia | Código del repositorio: MIT; componentes de terceros con sus propias licencias (PLaMo Community License, Apache-2.0, MIT, SIL OFL 1.1) |
| Formato de pesos | No incluidos en el repositorio; se descargan GGUF y ONNX desde los publicadores originales |

## Arquitectura y entrenamiento

El autor no entrena ningún modelo. La aplicación encadena cuatro etapas: detección y reconocimiento de texto con PP-OCRv6 small en formato ONNX; generación de máscaras de texto con Hi-SAM SAM-TS-B y Segment Anything ViT-B; eliminación del texto original e inpintado del fondo con LaMa (ONNX) o MI-GAN; y traducción del texto reconocido con PLaMo 3 Translate 0.8B cuantizado a Q4_K_M y ejecutado mediante llama.cpp, en versión CPU o Vulkan.

El pipeline se ejecuta en Windows 10 (2004 o superior) y Windows 11 con Python 3.12. La inferencia funciona en CPU para OCR y traducción, pero el reemplazo de texto sobre imágenes requiere GPU: se usa CUDA en GPUs NVIDIA con al menos 3 GB de memoria dedicada y DirectML en el resto, eligiendo en el primer arranque la ruta más rápida medida en el equipo. No se publican datos de entrenamiento propios ni detalles sobre el ajuste de los modelos de terceros.

## Capacidades

- Traducción inglés-japonés de texto en pantalla con sustitución en la misma posición y tamano aproximado.
- Reemplazo de texto sobre imágenes (miniaturas, pósteres) mediante inpainting, siempre que haya GPU.
- Activación y desactivación por atajo de teclado (Ctrl+Alt+T) sobre la ventana en primer plano.
- Actualización selectiva: si el contenido cambia por desplazamiento, solo se retiran las traducciones afectadas.
- Caché persistente de traducciones en SQLite, desactivable con `--no-memory`.
- Selección automática o manual del dispositivo de cómputo (`--device cpu`, `gpu`, `auto`).
- Modo sin GPU para preservar el texto sobre imágenes (`--no-picture`).
- Registro de diagnóstico con `--verbose` (tiempos de traducción y motivos de retirada).
- Gestión del consentimiento de la licencia PLaMo en el primer arranque, con registro en `cache/plamo_consent.json`.

## Casos de uso

- Traducción de interfaces de software en inglés: el usuario activa el atajo sobre la ventana de la aplicación y obtiene los menús y etiquetas en japonés sin modificar los archivos del programa, útil para evaluación de herramientas extranjeras.
- Lectura de documentación y páginas web en inglés: la superposición permite comprender el contenido manteniendo el diseno original, con actualización incremental al desplazarse.
- Localización de videojuegos sin parche: al sustituir el texto renderizado en pantalla, se pueden seguir diálogos y menús en japonés sin alterar los archivos del juego.
- Revisión de material gráfico con texto incrustado: las miniaturas y pósteres se procesan con inpainting, lo que permite valorar cómo quedaría el material traducido antes de una localización formal.
- Apoyo a la traducción de subtítulos quemados en vídeo: el OCR extrae el texto y la sustitución se realiza sobre el fotograma, aunque requiere GPU y depende de la legibilidad del texto.
- Formación y demostraciones de pipelines multimodales: el código MIT sirve como referencia de integración de OCR, segmentación, inpainting y un LLM de traducción en una aplicación de escritorio.
- Uso en equipos sin GPU dedicada: con `--no-picture` y ejecución en CPU se obtiene traducción de texto de interfaz, a costa de no reemplazar texto sobre imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de traducción, latencia ni throughput; solo menciona que el primer arranque descarga aproximadamente 1.4 GB y que la ruta de cómputo se selecciona midiendo el rendimiento del equipo.

## Requisitos de hardware

- Sistema operativo: Windows 10 (2004 o superior) o Windows 11; Python 3.12.
- GPU NVIDIA con al menos 3 GB de memoria dedicada para la ruta CUDA; otras GPU mediante DirectML.
- Funcionamiento en CPU posible para OCR y traducción; el reemplazo de texto sobre imágenes requiere GPU.
- VRAM estimada: no disponible con precisión; el requisito declarado es de 3 GB dedicados como mínimo para CUDA.
- GPU recomendadas: no disponibles de forma explícita; cualquier NVIDIA con 3 GB o más de memoria dedicada cumple el mínimo declarado.
- Despliegue: llama.cpp (versiones CPU y Vulkan) como servidor de traducción, ONNX Runtime para OCR, segmentación e inpainting, y PyTorch con CUDA 13.0 opcional para acelerar el procesamiento de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Producto | Enfoque | Idiomas | Licencia | Requisitos | Disponibilidad |
|---|---|---|---|---|---|
| bafelier_PLaMo1 | Traducción de pantalla con sustitución in situ | EN a JA | Código MIT; componentes con licencias propias (PLaMo Community License) | Windows, Python 3.12, GPU opcional | Repositorio de Hugging Face, sin pesos incluidos |
| PLaMo 3 Translate 0.8B | Modelo de traducción usado por la aplicación | No disponible en la información | PLaMo Community License | llama.cpp u otro runtime GGUF | Hugging Face (pfnet) |
| Traductores de texto convencionales | Traducción de texto sin preservación visual | Múltiples | Variable | Navegador o escritorio | Amplia |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El texto en arcos, curvas o parcialmente oculto por objetos no se reconoce y permanece en inglés.
- Las traducciones que no caben en el cuadro del texto original con un tamano legible (8 px o más) no se dibujan y el original se mantiene.
- El modelo de traducción es pequeno (0.8B), por lo que puede confundir el contexto y producir traducciones incorrectas.
- La licencia PLaMo Community License exige registro previo para uso comercial, incluido el uso dentro de organizaciones, e impide el uso comercial a empresas con ingresos superiores a 1000 millones de yenes en el último ejercicio sin licencia adicional de PFN.
- Los textos traducidos que se publiquen deben indicar que fueron generados con PLaMo.
- La licencia MIT del repositorio cubre únicamente el código; los modelos, fuentes y programas descargados se rigen por sus propias licencias.
- La aplicación solo funciona en Windows y solo traduce de inglés a japonés.
- El autor declara no tener relación con Preferred Networks, Google, Meta, Samsung, Picsart ni PaddlePaddle.
- El repositorio no incluye pesos ni artefactos verificables más allá de la comprobación SHA-256 de las descargas en el primer arranque.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mittel/bafelier_PLaMo1
- Modelo de traducción PLaMo 3 Translate 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- GGUF de PLaMo 3 Translate 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF
- Formulario de registro de licencia PLaMo de PFN: https://forms.gle/mTL8tBLrMYXKNZD56
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PP-OCRv6 small (detección): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- PP-OCRv6 small (reconocimiento): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Hi-SAM: https://github.com/ymy-k/Hi-SAM
- Hi-SAM en Hugging Face: https://huggingface.co/GoGiants1/Hi-SAM
- LaMa ONNX: https://huggingface.co/Carve/LaMa-ONNX
- MI-GAN: https://huggingface.co/andraniksargsyan/migan
- Fuentes de Google: https://github.com/google/fonts
