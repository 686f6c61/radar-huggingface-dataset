# alessandromorra/boutique-clipstral

## Resumen

Boutique Clipstral es un modelo derivado de `mistralai/Mistral-Multimodal-Embed-1B` (Clipstral, de Mistral AI, licencia Apache 2.0) publicado por el usuario alessandromorra el 24 de diciembre de 2026. Se trata del modelo opcional de reconocimiento de assets de Boutique, una aplicación de Windows para gestionar librerías de assets 3D, que lo descarga automáticamente. No es un modelo base nuevo, sino un paquete de pesos ONNX y cabezales de clasificación entrenados sobre las representaciones de Clipstral.

El repositorio contiene la parte de imagen de Clipstral en FP16 (`boutique-ai-v3.fp16.onnx` con su fichero `.data`), la parte de texto en INT8 (`boutique-ai-v3-text.onnx`, `text_encoder_int8.onnx.data` y tokenizador `boutique-ai-v3-text.tokenizer.json`), una serie de cabezales ligeros en `boutique-ai-v3.npz` y `boutique-ai-v3.json` que clasifican 27 categorías de materiales, tipo de asset, tipo de mapa, HDRI y tipo de textura, y un pequeño modelo auxiliar para leer nombres de assets (`boutique-ai-names.*` con vocabulario `bpe_simple_vocab_16e6.txt.gz`). El tamaño total del repositorio es de 1,8 GB.

Su relevancia es aplicada y acotada: sirve para indexar y clasificar automáticamente archivos de texturas y assets PBR en bibliotecas 3D, un caso de uso de nicho donde los modelos de clasificación de imagen genéricos no cubren las categorías propias del dominio (canal de mapa, tipo de material, HDRI). Los pesos base de Clipstral no fueron modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal base Mistral-Multimodal-Embed-1B con cabezales de clasificación superpuestos) |
| Parametros totales | no disponible (repo de 1,8 GB en ONNX FP16/INT8; tamaño nominal del base no disponible) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (rama de imagen), INT8 (rama de texto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.data`), cabezales en `.npz`/`.json`, vocabulario BPE en `.gz` |

## Arquitectura y entrenamiento

El modelo se apoya en `mistralai/Mistral-Multimodal-Embed-1B` (Clipstral), un modelo multimodal de embeddings de Mistral AI, del que se conserva la parte visual en FP16 y la parte textual cuantizada a INT8. Sobre esas representaciones se entrenan cabezales pequeños (`boutique-ai-v3.npz` y `boutique-ai-v3.json`) que resuelven cinco tareas de clasificación: 27 categorías de material, tipo de asset, tipo de mapa, HDRI y tipo de textura. Adicionalmente se incluye un modelo ligero de lectura de nombres de assets (`boutique-ai-names`), derivado de OpenCLIP (MIT), con tokenizador BPE.

El entrenamiento de los cabezales utilizó imágenes de Poly Haven y ambientCG (ambas CC0) y nombres de assets, incluidos los de packs comerciales. La model card precisa explícitamente que no se empleó ninguna imagen de packs comerciales. Los ficheros ONNX provienen de `notnotsamuel/mistral-multimodal-embed-1B-ONNX` (Apache 2.0), con la rama de imagen convertida de INT8 a FP16. No se documentan detalles sobre número de tokens, composición exacta del dataset, técnicas de RLHF/DPO ni innovaciones de atención; todos esos datos están no disponibles.

## Capacidades

- Clasificación de imágenes de assets 3D en 27 categorías de materiales PBR.
- Identificación del tipo de asset (modelo, textura, HDRI u otras categorías contempladas por los cabezales).
- Clasificación del tipo de mapa PBR (por ejemplo, canales de color, rugosidad, normales, de acuerdo con las categorías del dominio; el listado exacto no está disponible).
- Detección de tipo de HDRI y de tipo de textura.
- Lectura y codificación de nombres de assets mediante el submodelo `boutique-ai-names` (BPE sobre nombres de packs, incluidos comerciales).
- Soporte de pipeline `image-classification` en el ecosistema Hugging Face.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni generación de texto libre; Clipstral como embedder no genera texto, y los cabezales publicados son clasificadores.

## Casos de uso

- Catalogación automática de bibliotecas de texturas PBR: al indexar miles de ficheros descargados de Poly Haven, ambientCG o packs propios, el modelo asignaría a cada imagen su categoría de material y tipo de mapa, evitando etiquetado manual en el gestor de assets de Boutique.
- Detección de mapas PBR en pipelines de DCC (Blender, Unreal, Unity): al importar un pack desordenado, el modelo permitiría emparejar automáticamente `albedo`, `roughness`, `normal` y similares en función de la clasificación del cabezal de tipo de mapa.
- Gestión de bibliotecas de HDRIs: clasificación automática de imágenes de entorno para separar HDRIs de texturas y modelos, útil en visores y lanzadores de assets.
- Enriquecimiento de metadatos en repositorios de assets comerciales: el submodelo `boutique-ai-names` lee los nombres de fichero de packs comerciales para proponer etiquetas y categorías coherentes con la estructura de nombres habitual.
- Búsqueda y filtrado dentro de una aplicación de escritorio: con la categoría de material y el tipo de asset precalculados, Boutique puede ofrecer filtros instantáneos por tipo de material sin recorrer el contenido en tiempo de consulta.
- Control de calidad de packs descargados: identificar automáticamente texturas que no corresponden a la categoría declarada (por ejemplo, un mapa mal etiquetado en un pack comercial) antes de incorporarlas a la biblioteca.
- Clasificación batch en servidor local o CI: al estar en ONNX, los ficheros pueden ejecutarse en CPU o GPU con ONNX Runtime en procesos de indexación por lotes de repositorios de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; el repositorio ocupa 1,8 GB y la rama visual está en FP16, la textual en INT8, por lo que una inferencia completa cabe previsiblemente en GPUs consumer de gama media, aunque no se especifica.
- GPU recomendadas: no disponibles en la documentación; al ejecutarse en ONNX Runtime, es compatible con cualquier GPU con soporte CUDA/ROCm/DirectML que use el runtime.
- GPU consumer: la cuantización INT8 del codificador de texto y FP16 del codificador visual reduce el requisito frente al modelo base en FP16; no obstante, no hay cifras confirmadas.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML); la aplicación anfitriona es Boutique para Windows, que descarga el modelo automáticamente. No se distribuyen ficheros GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alessandromorra/boutique-clipstral | Embedder multimodal + cabezales de clasificación PBR (ONNX) | no disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| mistralai/Mistral-Multimodal-Embed-1B (Clipstral) | Embedder multimodal base | no disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| notnotsamuel/mistral-multimodal-embed-1B-ONNX | Conversión ONNX del base | no disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| OpenCLIP | Codificador imagen-texto | no disponible | No disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a modelos directamente relacionados con el paquete; no hay disponibles benchmarks ni especificaciones detalladas del base que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Los cabezales se entrenaron con imágenes de Poly Haven y ambientCG (CC0) y nombres de packs (incluidos comerciales); el rendimiento fuera de ese dominio (assets estilizados, texturas procedimentales, materiales no PBR) no está documentado.
- Al apoyarse en Clipstral, los sesgos propios del modelo base no están auditados en esta ficha; no se dispone de información sobre sesgos demográficos o de categorías.
- Riesgo de alucinación: los cabezales son clasificadores, por lo que el error se manifiesta como falsas categorías, no como texto inventado; no hay tasas de error publicadas.
- Limitaciones de idioma: el campo de idiomas figura como no disponible; el submodelo de nombres usa BPE Simple sobre nombres de fichero, con posible comportamiento irregular ante caracteres no ASCII o convenciones de nombres no vistas en el entrenamiento.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las atribuciones exigidas a Clipstral (Mistral AI), a la conversión ONNX (notnotsamuel) y a OpenCLIP (MIT) del submodelo de nombres.
- Caveat de producción: el modelo está pensado como componente opcional interno de Boutique y se distribuye sin garantías de estabilidad de API ni versionado semántico; las descargas e interacciones registradas son cero en el momento de redactar la ficha.
- No incluye generación de texto, agentes ni razonamiento; cualquier uso fuera de clasificación de assets requiere otro modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alessandromorra/boutique-clipstral
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Conversión ONNX de referencia: https://huggingface.co/notnotsamuel/mistral-multimodal-embed-1B-ONNX
- Poly Haven (fuente de imágenes CC0): https://polyhaven.com
- ambientCG (fuente de imágenes CC0): https://ambientcg.com
- OpenCLIP (origen del submodelo de nombres, MIT): https://github.com/mlfoundations/open_clip
