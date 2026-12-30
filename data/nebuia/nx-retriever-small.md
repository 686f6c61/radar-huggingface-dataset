# NebuIA/nx-retriever-small

## Resumen

NX-Retriever Small es un recuperador de páginas de documentos mediante late interaction (estilo ColBERT) desarrollado por NebuIA. Se compone de dos piezas: un codificador de páginas de 40 millones de parámetros basado en DINOv3 ViT-S+/16 y un lector de consultas de 149 millones de parámetros compartido con NX-Retriever. Convierte cada página en un vector L2-normalizado de 128 dimensiones por cada celda de 32×32 píxeles y puntúa la página con MaxSim frente a los vectores de la pregunta.

La novedad es el tamaño: el codificador pasa de 456 a 40 millones de parámetros (160 MB), lo que permite indexar y consultar documentos en servidores sin GPU. Con el mismo lector de preguntas, la precisión en los conjuntos privados del autor es equivalente (90,8 % de primera página correcta frente a 90,3 % en 630 preguntas), por lo que se posiciona como alternativa de despliegue en CPU a NX-Retriever.

El entrenamiento se realizó principalmente sobre documentos empresariales en español de México (escrituras, actas, poderes notariales, contratos, expedientes judiciales), y el modelo no lee texto de la página: devuelve páginas, no respuestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-S+/16 DINOv3 con atención por ventanas y cuatro bloques globales, fusión 2×2 de patches, seis bloques mixer y cabeza lineal (codificador de páginas); lector de consultas independiente |
| Parámetros totales | 40 M (codificador de páginas) + 149 M (lector de consultas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada visual: página redimensionada a un máximo de 1.835.008 píxeles, lados múltiplos de 32) |
| Tipos de cuantización | No disponible; el codificador se distribuye en safetensors y el repositorio ocupa 0,9 GB |
| Idiomas soportados | es, en |
| Licencia | DINOv3 License (license_name: dinov3-license, license: other) |
| Formato de pesos | safetensors (model.safetensors), con código nx_small.py y carpeta reader/ |

## Arquitectura y entrenamiento

El codificador de páginas parte de `timm/vit_small_plus_patch16_dinov3.lvd1689m` y añade atención por ventanas con cuatro bloques globales, una fusión 2×2 de patches, seis bloques mixer y una cabeza lineal. La salida es un tensor `[n, 128]` por página, con un vector L2-normalizado por celda de 32×32 píxeles (del orden de 1.300 vectores por página). La puntuación de una página para una pregunta es la suma, sobre los vectores de la pregunta, del mejor producto escalar contra los vectores de la página (MaxSim), el esquema de late interaction propio de ColBERT. El lector de consultas es el mismo que el del NX-Retriever original (actualización del 22 de diciembre de 2026).

El entrenamiento se hizo por destilación de conocimiento: el codificador aprendió a reproducir, celda a celda, los vectores de página de NX-Retriever sobre unas 248.000 páginas, aproximadamente tres cuartas partes procedentes de PDF públicos seleccionados con `HuggingFaceFW/finepdfs` (licencia ODC-BY) y descargados de Common Crawl, renderizados a imagen. Después se refinó con pares pregunta-página cuya página correcta estaba verificada; los pesos publicados son la media de dos refinamientos de ese tipo. La versión actual (30 de diciembre de 2026) añadió preguntas sobre páginas de firmas, cláusulas numeradas y poderes; los índices construidos con la versión anterior deben reconstruirse.

Crane, un cliente en Rust del mismo autor, lee la carpeta tal cual y ejecuta el codificador con kernels AVX2/FMA propios, con una similitud coseno superior a 0,999999 frente al código Python en 24 páginas.

## Capacidades

- Recuperación de páginas de documentos a partir de preguntas en lenguaje natural (pipeline `visual-document-retrieval`).
- Representación multi-vector por celdas de 32×32 píxeles con puntuación MaxSim (late interaction, ColBERT).
- Funciona en CPU x86-64; el codificador no necesita GPU.
- Inferencia en dos partes separables: el codificador de páginas y el lector de consultas se pueden usar por separado.
- Integración con Python (torch, timm, safetensors, Pillow, numpy, sentence-transformers) y con Crane en Rust.
- Capacidad multilingüe nominal (es, en), aunque el entrenamiento se centró en español.
- No soporta tool calling, razonamiento multi-paso ni generación de texto: no es un modelo generativo.
- No realiza OCR ni extracción de texto de la página.

## Casos de uso

- Búsqueda documental interna en empresas mexicanas: localizar escrituras, actas o contratos a partir de preguntas como "fecha de constitución de la sociedad", usando el vector de la consulta frente al índice de vectores de página.
- Despliegue en servidores sin GPU: el codificador de 40 M de parámetros procesa una página en 0,41 s con Crane (1,0 s con PyTorch puro) en un Ryzen 9 5900X a 12 hilos, lo que permite indexar lotes nocturnos en máquinas de oficina.
- Recuperación de expedientes judiciales y documentos notariales: el entrenamiento incluye este dominio, y la versión del 30 de diciembre refuerza páginas de firmas, cláusulas numeradas y poderes notariales.
- Primer filtro en un pipeline RAG sobre escaneos: el modelo devuelve las tres páginas más probables (97,5 % de acierto entre las tres primeras en el conjunto privado del autor) que luego se envían a un OCR o a un modelo de lectura.
- Agentes de búsqueda automatizada: el autor evaluó 172 preguntas generadas por agentes de búsqueda, con un 89,0 % de primera página correcta, lo que da una referencia para integrarlo como herramienta de recuperación en un agente.
- Digitalización de archivos contables y financieros: estados de cuenta, declaraciones fiscales y estados financieros forman parte del dominio de entrenamiento del autor.
- Experimentación en investigación sobre late interaction visual: el código (`nx_small.py`) y los vectores por celda permiten estudiar la destilación de retrievers multimodales a tamaños de 40 M de parámetros.

## Benchmarks y rendimiento

Evaluación del autor y del lector de consultas compartido entre ambos modelos (primera página correcta):

| Conjunto privado | NX-Retriever | NX-Retriever Small |
|---|---|---|
| Preguntas reales (236) | 89,0 % (210) | 90,3 % (213) |
| Registros corporativos (222) | 91,9 % (204) | 92,8 % (206) |
| Preguntas de agentes de búsqueda (172) | 90,1 % (155) | 89,0 % (153) |
| Total (630) | 90,3 % (569) | 90,8 % (572) |
| Total, página correcta entre las tres primeras | 97,6 % (615) | 97,5 % (614) |

Con las claves de respuesta corregidas del tercer conjunto, la diferencia se amplía a 164 frente a 160 de 172. En otras 405 preguntas sobre 23 documentos reservados ambos modelos aciertan 387, pero ese conjunto guió la selección de preguntas de entrenamiento y no es una prueba independiente. No hay resultados en benchmarks públicos como ViDoRe y los números no son comparables con los de la tarjeta anterior de NX-Retriever porque se corrigieron claves de respuesta.

Rendimiento de inferencia por página (unas 1.300 vectores), Ryzen 9 5900X a 12 hilos y sin GPU:

| Implementación | Segundos por página |
|---|---|
| Crane (Rust, AVX2) | 0,41 |
| PyTorch puro | 1,0 |

## Requisitos de hardware

- Repositorio de 0,9 GB; pesos del codificador en safetensors (160 MB según la tarjeta).
- El modelo está diseñado para CPU: no requiere GPU y funciona con x86-64 que tenga AVX2 y FMA si se usa Crane.
- GPU no necesaria según el autor; con GPU, NX-Retriever obtiene un ranking similar y es lo bastante rápido, por lo que la versión Small está orientada a servidores sin tarjeta gráfica.
- VRAM estimada para inferencia en GPU: no disponible en la información proporcionada.
- Framework probado: torch 2.10, timm 1.0.24, transformers 5.13 y sentence-transformers 6.3.
- Despliegue: código Python propio (`PageEncoder`, `QueryReader`, `maxsim`) y cliente Crane en Rust; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,41 s por página con Crane y 1,0 s con PyTorch puro en CPU de 12 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Lección de arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| NX-Retriever Small (codificador) | 40 M + 149 M de lector | DINOv3 ViT-S+/16 + mixer, late interaction | DINOv3 License | Hugging Face |
| NX-Retriever | 456 M de codificador + mismo lector | Codificador visual grande, late interaction | No disponible en la información proporcionada | Hugging Face |
| Otros retrievers visuales tipo ColBERT | No disponible | No disponible | No disponible | No disponible |

La comparación directa solo es posible con NX-Retriever: mismo lector, resultado equivalente en 630 preguntas (90,8 % frente a 90,3 % de primera página correcta), con un codificador casi once veces menor (40 M frente a 456 M) y orientado a CPU. Los vectores de página de ambos modelos no son intercambiables: un índice construido con otro codificador debe reconstruirse.

## Limitaciones y advertencias

- Entrenado mayoritariamente con documentos en español de México (escrituras, actas, poderes, contratos, expedientes, estados de cuenta y declaraciones fiscales); otros idiomas, diseños y dominios no se han probado.
- Las páginas escaneadas en horizontal o al revés se ordenan claramente peor; hay que girarlas antes.
- Devuelve páginas, no respuestas, y no extrae texto de la página.
- El redimensionado a un área máxima de 1.835.008 píxeles con lados múltiplos de 32 y remuestreo bicúbico de Pillow debe respetarse: pequeñas diferencias de píxel pueden cambiar empates ajustados.
- Los vectores de página no son compatibles con los de NX-Retriever ni con los de otros modelos.
- Licencia derivada de DINOv3: restringe la redistribución y el uso; revisar `LICENSE.md` en el repositorio antes de usar en producción, incluido el uso comercial.
- Riesgo de alucinación no aplica como tal (modelo de recuperación), pero sí riesgo de falsos positivos: devuelve páginas plausibles sin verificar su contenido.
- Las evaluaciones son sobre conjuntos privados del autor, con parte de las preguntas compartiendo redacción con preguntas de entrenamiento y sin prueba independiente en benchmarks públicos como ViDoRe.
- El conjunto de 405 preguntas y 23 documentos reservados no es una prueba independiente.
- Cualquier cambio de versión (como el del 30 de diciembre) obliga a reconstruir los índices.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NebuIA/nx-retriever-small
- NX-Retriever (modelo grande): https://huggingface.co/NebuIA/nx-retriever
- Modelo base del codificador: https://huggingface.co/timm/vit_small_plus_patch16_dinov3.lvd1689m
- Cliente Crane (Rust): https://github.com/xellDart/Crane
- Conjunto de datos público usado: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
