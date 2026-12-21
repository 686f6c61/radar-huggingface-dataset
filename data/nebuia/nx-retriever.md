# NebuIA/nx-retriever

## Resumen

NX-Retriever es un sistema de recuperación visual de páginas de documentos desarrollado por NebuIA, diseñado específicamente para buscar páginas dentro de expedientes escaneados en español (legales, notariales, corporativos y financieros). No es un modelo generativo, sino un retriever de interacción tardía (late-interaction) compuesto por dos piezas: un codificador de páginas basado en visión (ViT derivado de C-RADIOv4-SO400M, 456 M de parámetros) y un lector de consultas textual (encoder estilo ModernBERT con cabeza ColBERT, 149 M de parámetros). Ambos se comparan mediante MaxSim, el mecanismo clásico de ColBERT/ColPali.

La relevancia de este modelo radica en su enfoque: en lugar de emplear un VLM pesado en tiempo de búsqueda, la pregunta se codifica con un pequeño encoder de texto que puede correr en CPU, y la página se representa como un conjunto de vectores de 128 dimensiones por celda de 32×32 píxeles (unos 1.330 vectores por página tamaño carta, ~340 KB en bf16). El codificador de páginas se entrenó por destilación del modelo EVIE-4.5B de Tencent, y el lector parte de ColNanoVDR, afinado contra los vectores del codificador de páginas.

El modelo está pensado para el motor en Rust Crane y el servicio nebuia-embs, y se distribuye bajo licencia NVIDIA Open Model License (con la parte del lector sujeta a las condiciones de su modelo base). Es un modelo de dominio, no un retriever de propósito general: no ha sido evaluado en benchmarks públicos como ViDoRe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Late-interaction multi-vector (ColBERT-style): ViT codificador de páginas + encoder de texto ModernBERT con cabeza ColBERT |
| Parametros totales | 456.142.838 (codificador de páginas) + ~149 M (lector de consultas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el lector es ModernBERT (contexto típico 8192 tokens) |
| Tipos de cuantizacion | No disponible (pesos en f32/bf16; el codificador se carga en bf16) |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | NVIDIA Open Model License (otra, con condiciones derivadas del modelo base) |
| Formato de pesos | safetensors (model.safetensors + reader/ en layout sentence-transformers) |

## Arquitectura y entrenamiento

El sistema tiene dos componentes acoplados. El **codificador de páginas** (`config.json`, `model.safetensors`) es un ViT de 27 bloques y dimensión 1152 derivado de `nvidia/C-RADIOv4-SO400M`, al que se añaden un merge de tokens 2×2, tres bloques mixer y una cabeza lineal. Produce un vector L2-normalizado de 128 dimensiones por cada celda de 32×32 píxeles. El **lector de consultas** (`reader/`) es un encoder de texto estilo ModernBERT con cabeza ColBERT, afinado a partir de `nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML`, que genera unos 50 vectores de 128 dimensiones por pregunta.

El entrenamiento del codificador de páginas se realizó por **destilación de conocimiento**: aprende a reproducir, celda a celda, los vectores de página de `tencent/EVIE-4.5B`, y después se refinó con pares pregunta–página. El lector se afinó contra los vectores del codificador de páginas, de modo que ambas piezas solo funcionan juntas y sus vectores no son intercambiables con los de EVIE ni con modelos ColQwen/ColPali: un índice construido con otro modelo debe reconstruirse.

Los datos de entrenamiento incluyen documentos empresariales privados (escrituras, actas corporativas, poderes notariales, estados de cuenta, declaraciones fiscales y financieras, contratos, documentos judiciales) más páginas de PDF públicas de `finepdfs`, `vdr-multilingual-train`, `NanoVDR-Train` y varios datasets legales en español. El scoring se realiza con MaxSim: suma, sobre los vectores de la pregunta, del mejor producto escalar contra los vectores de la página.

## Capacidades

- Recuperación visual de páginas de documentos escaneados: devuelve páginas relevantes, no respuestas ni texto extraído.
- Representación multi-vector por celda de 32×32 píxeles (late interaction con MaxSim).
- Codificación de consultas textuales cortas (descripciones de campo y queries de búsqueda) mediante un encoder de 149 M que puede ejecutarse en CPU.
- Búsqueda sobre documentos en español (principalmente de México) y en menor medida inglés.
- Integración con el motor en Rust Crane (`model_type: page_student`) y con el servicio nebuia-embs.
- No soporta tool calling, agentes, generación de texto ni lectura de texto (OCR) de la página.
- No es un VLM: no hay decodificación generativa en tiempo de búsqueda.

## Casos de uso

- **Búsqueda en expedientes notariales escaneados**: localizar la página que contiene la "fecha de constitución de la sociedad" o un poder notarial concreto. El codificador de páginas indexa cada página como ~1.330 vectores de 128 dimensiones y el lector procesa la consulta en ~6 ms en GPU o 27–35 ms en CPU, lo que permite búsquedas interactivas sobre miles de páginas.
- **Gestión documental corporativa**: recuperar actas, contratos o estados financieros dentro de repositorios de PDFs escaneados sin necesidad de OCR previo, ya que el modelo opera directamente sobre la imagen de la página.
- **Due diligence legal y financiera**: filtrar páginas relevantes de un lote de documentos judiciales o bancarios antes de revisión humana, usando descripciones de campo cortas que coinciden con el estilo de entrenamiento del lector.
- **Indexación y búsqueda en producción con Crane**: desplegar el pipeline completo en Rust con el codificador en GPU (~22 páginas/s en RTX 4090) y el lector en CPU, manteniendo el índice en disco a ~340 KB por página en bf16.
- **Búsqueda multi-turno sobre archivos históricos**: al ser un retriever puro, se puede encadenar con un generador posterior que redacte la respuesta a partir de las páginas recuperadas, separando la fase de recuperación (rápida y barata) de la de generación.
- **Prototipado de asistentes documentales en español**: usar nebuia-embs con `MODEL_PATH=page-student` para exponer un endpoint de búsqueda por página en un servicio existente sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos en la información disponible. El autor indica que solo se ha evaluado en conjuntos internos de dominio (búsquedas sobre registros notariales y corporativos en español), donde el par rinde a la par que su modelo profesor (EVIE-4.5B). Esos conjuntos son privados y parte de ellos usa descripciones de campo que el lector también vio durante el entrenamiento. No hay evaluación en ViDoRe ni en otros benchmarks públicos.

Métricas de velocidad medidas con Crane en una RTX 4090 (limitada a 500 W) y un Ryzen 9 5900X:

| Paso | Tiempo |
|---|---|
| Página, decodificación + resize (1 núcleo) | ~7 ms |
| Página, codificación en GPU | 44–46 ms (~22 páginas/s) |
| Pregunta, GPU | ~6 ms |
| Pregunta, CPU (8 hilos) | 27–35 ms |
| MaxSim sobre 100 páginas, CPU | ~2,3 ms |

## Requisitos de hardware

- VRAM estimada: ~3 GB con ambas partes cargadas (codificador de páginas + lector).
- El codificador de páginas requiere GPU CUDA; el lector y la búsqueda MaxSim pueden ejecutarse en CPU.
- Cabe en GPUs de consumo: RTX 4090 (medido por el autor), y por el uso de memoria (~3 GB) es viable en tarjetas con 6–8 GB o más.
- Opciones de despliegue: motor Crane (Rust, referencia) y servicio nebuia-embs. No hay código de carga en Python para el codificador de páginas en el repositorio; el lector conserva el layout de sentence-transformers pero su carga desde Python no está probada contra Crane.
- Throughput estimado: ~22 páginas/s en RTX 4090; consulta en ~6 ms en GPU o 27–35 ms en CPU (8 hilos); MaxSim sobre 100 páginas en ~2,3 ms en CPU.
- Preprocesado obligatorio: redimensionar la página para que su área no supere 1.835.008 píxeles con lados múltiplos de 32, usando decodificación JPEG compatible con Pillow y remuestreo bicúbico. Pequeñas diferencias de píxel pueden alterar rankings con empates cercanos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Evaluación pública | Licencia |
|---|---|---|---|---|---|
| NX-Retriever (NebuIA) | Retriever visual late-interaction (ViT + encoder texto) | 456 M + 149 M | No disponible | No (solo sets privados) | NVIDIA Open Model License |
| tencent/EVIE-4.5B | VLM/retriever visual (modelo profesor) | ~4,5 B | No disponible | No disponible en la info | No disponible en la info |
| ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML | Retriever visual late-interaction (base del lector) | ~150 M (lector) | No disponible | No disponible en la info | No disponible en la info |
| ColQwen / ColPali | Retriever visual late-interaction | No disponible en la info | No disponible | ViDoRe (referencia estándar) | No disponible en la info |

El punto diferencial de NX-Retriever frente a ColQwen/ColPali es el enfoque en español y en documentos empresariales mexicanos, y el uso de un codificador de páginas destilado de EVIE-4.5B que reduce el coste de inferencia (sin VLM en búsqueda). Frente a su profesor EVIE-4.5B, el autor reporta rendimiento equivalente en sus conjuntos internos con una huella mucho menor.

## Limitaciones y advertencias

- Entrenado mayoritariamente con documentos en español de México (escrituras, actas, poderes, estados de cuenta, contratos, documentos judiciales) más páginas de PDF públicas. Otros idiomas, layouts y dominios no están probados.
- La mejora aportada por el afinado del lector está ligada al estilo de preguntas de entrenamiento (descripciones de campo cortas y queries de búsqueda); formulaciones muy distintas pueden rankear peor.
- Devuelve páginas, no respuestas, y no extrae texto de la página (sin OCR).
- Los vectores no son intercambiables con EVIE ni con ColQwen/ColPali: cualquier índice construido con otro modelo debe reconstruirse.
- Sin evaluación en benchmarks públicos (ViDoRe u otros); tratar como modelo de dominio, no como retriever generalista.
- Parte de los sets de evaluación internos usa descripciones de campo vistas durante el entrenamiento (aunque sobre documentos no vistos), lo que puede inflar las métricas reportadas.
- La licencia es NVIDIA Open Model License (derivada de C-RADIOv4-SO400M) con condiciones adicionales para el lector; revisar los términos antes de uso comercial.
- El preprocesado de imagen debe coincidir exactamente con el pipeline de Crane (resize a área ≤ 1.835.008 px, lados múltiplos de 32, JPEG compatible con Pillow, bicúbico); desviaciones mínimas pueden cambiar rankings.
- No hay código de carga en Python para el codificador de páginas; Crane es la implementación de referencia y la carga del lector desde Python no está probada contra él.
- El codificador de páginas requiere GPU CUDA; no hay ruta CPU para la indexación de páginas.

## Enlaces

- Hugging Face: https://huggingface.co/NebuIA/nx-retriever
- Motor Crane (Rust): https://github.com/xellDart/Crane
- Servicio nebuia-embs: https://github.com/xellDart/nebuia-embs
- Modelo base del codificador: https://huggingface.co/nvidia/C-RADIOv4-SO400M
- Modelo base del lector: https://huggingface.co/nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML
- Modelo profesor (destilación): https://huggingface.co/tencent/EVIE-4.5B
- Licencia NVIDIA Open Model: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Dataset finepdfs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
- Dataset vdr-multilingual-train: https://huggingface.co/datasets/llamaindex/vdr-multilingual-train
- Dataset NanoVDR-Train: https://huggingface.co/datasets/nanovdr/NanoVDR-Train
