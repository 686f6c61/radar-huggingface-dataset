# NebuIA/nx-retriever

## Resumen

NX-Retriever es un sistema de recuperación visual de documentos (visual document retrieval) desarrollado por NebuIA, diseñado específicamente para buscar páginas dentro de expedientes escaneados en español (legales, notariales, corporativos y financieros). No es un único modelo, sino un par de componentes que se comparan mediante late interaction con MaxSim: un codificador de páginas basado en visión (ViT derivado de C-RADIOv4-SO400M, 456 M de parámetros) y un lector de preguntas textual (encoder estilo ModernBERT fine-tuneado desde ColNanoVDR, 149 M de parámetros).

La relevancia actual reside en su enfoque: no requiere un modelo visión-lenguaje en el momento de la búsqueda. Cada página se convierte en unos 1.330 vectores de 128 dimensiones (uno por celda de 32×32 píxeles), y cada pregunta en unas 50 vectores; la puntuación es el MaxSim entre ambos conjuntos. Esto permite indexar una página con ~340 KB en bf16 y consultar en CPU (27–35 ms por pregunta), mientras que la codificación de páginas se hace en GPU (unas 22 páginas/s en una RTX 4090).

El modelo está orientado a un dominio concreto: documentos empresariales en español. El propio autor advierte que no ha sido evaluado en benchmarks públicos como ViDoRe, por lo que debe tratarse como un modelo de dominio y no como un recuperador de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Late interaction multi-vector (ColBERT/MaxSim): ViT de 27 bloques y 1152 dimensiones para páginas + encoder textual ModernBERT con cabeza ColBERT para preguntas |
| Parámetros totales | 456.142.838 (metadatos Hub; el codificador de páginas informa 456 M y el lector 149 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en f32 en `model.safetensors`, convertidos a bf16 al cargar; vectores almacenables en bf16) |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | `other` – NVIDIA Open Model License (junio 2024) |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`; carpeta `reader/` con layout sentence-transformers) |
| Pipeline | `visual-document-retrieval` |
| Modelo base | nvidia/C-RADIOv4-SO400M y nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML |
| Tamaño del repositorio | 3,6 GB |
| Dimensión del embedding | 128 (por vector); ~1.330 vectores por página tamaño carta; ~50 vectores por pregunta |
| Puntuación | MaxSim (suma, sobre los vectores de la pregunta, del mejor producto escalar contra los de la página) |

## Arquitectura y entrenamiento

El codificador de páginas parte del ViT de C-RADIOv4-SO400M (27 bloques, 1152 dimensiones) y le añade un merge de tokens 2×2, tres bloques de mezcla y una cabeza lineal. Se entrenó por destilación de conocimiento: aprende a reproducir, celda a celda, los vectores de página de tencent/EVIE-4.5B, y después se refinó con pares pregunta–página. Cada página se representa como un vector L2-normalizado de 128 dimensiones por cada celda de 32×32 píxeles.

El lector de preguntas arranca de nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML (encoder textual estilo ModernBERT con cabeza ColBERT) y se fine-tuneó contra los vectores de página de este codificador, de modo que ambas piezas solo funcionan juntas. Se aplicaron dos actualizaciones posteriores únicamente al lector: el 2026-12-21 con 609 preguntas reales de búsqueda cuyas páginas correctas se decidieron leyendo los documentos, y el 2026-12-22 con páginas correctas decididas mirando las imágenes, con el objetivo de distinguir el acto en sí de páginas que solo se le parecen (un artículo de ley citado, una escritura anterior transcrita, un resguardo de registro). El codificador de páginas no cambió en esas actualizaciones, por lo que los vectores y los índices existentes siguen siendo válidos.

El preprocesado es parte contractual del pipeline: las páginas se redimensionan para que su área no supere 1.835.008 píxeles, con lados múltiplos de 32, usando decodificación JPEG compatible con Pillow y remuestreo bicúbico. Pequeñas diferencias de píxel pueden alterar desempates en el ranking, así que otros pipelines deben replicar exactamente ese preprocesado. La implementación de referencia es el motor en Rust Crane (`model_type: page_student`), que usa las primeras 128 dimensiones de la salida del lector; la carga del lector desde Python no está probada contra Crane.

## Capacidades

- Recuperación visual de páginas de documentos escaneados (sin OCR previo) representadas como conjuntos de vectores de 128 dimensiones.
- Búsqueda de preguntas en lenguaje natural con late interaction (MaxSim) sobre las representaciones de página.
- Encoder textual pequeño (149 M) que puede ejecutarse en CPU, permitiendo búsqueda sin GPU una vez indexado el corpus.
- Indexación compacta: ~340 KB por página en bf16 y ~1.330 vectores por página tamaño carta.
- Soporte bilingüe español–inglés, con entrenamiento mayoritario en documentos empresariales españoles.
- No es un modelo generativo: no redacta respuestas, solo puntúa la relevancia de páginas.
- No incluye tool calling, capacidades de agente, modo de razonamiento ni visión generativa; las etiquetas think no están presentes en su documentación.
- Integrable en el servicio nebuia-embs mediante la variable de entorno `MODEL_PATH`.

## Casos de uso

- Localización de escrituras y actas notariales: indexar un protocolo notarial completo y recuperar la página de apertura o de constitución preguntando por "fecha de constitución de la sociedad", sin depender de OCR ni de metadatos manuales.
- Búsqueda dentro de expedientes legales escaneados: recuperar la página exacta de una cláusula o de un acto concreto en miles de folios, utilizando la búsqueda por pregunta con ~2,3 ms por consulta sobre 100 páginas en CPU.
- Gestión documental corporativa: búsqueda por descripciones de campo ("cifra de capital social", "apoderado vigente") sobre registros mercantiles, función para la que el lector fue ajustado específicamente.
- Due diligence financiera: localizar en informes escaneados las páginas con balance, avales o garantías, aprovechando que el modelo distingue el documento principal de páginas que solo lo mencionan.
- Desambiguación de documentos aparentemente similares: separar el acto original de copias transcritas, artículos de ley citados o resguardos de registro, gracias al último ajuste del lector.
- Pipeline de búsqueda sobre corpus sin GPU: generar los vectores de página una vez en GPU (22 páginas/s en RTX 4090) y atender las consultas en CPU en 27–35 ms con 8 hilos, válido para servicios con presupuesto de cómputo limitado.
- Integración en aplicaciones Rust de gestión documental mediante Crane, cargando el modelo con `ColEmbedder::from_local` y llamando a `encode_images` y `encode_queries`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos (como ViDoRe) en la información disponible. Las únicas evaluaciones son conjuntos privados del autor (búsquedas sobre registros notariales y corporativos españoles), con el porcentaje de acierto en la primera página correcta:

| Conjunto privado | Primera versión | 2026-12-21 | 2026-12-22 |
|---|---|---|---|
| Preguntas reales, páginas verificadas a mano (236 preguntas, 10 documentos) | 75,4 % | 83,5 % | 87,7 % |
| Páginas abiertas por agentes de búsqueda (463 búsquedas) | 71,3 % | 71,9 % | 72,6 % |
| Descripciones de campo en registros corporativos (234 preguntas) | 71,8 % | 76,1 % | 80,3 % |

Advertencias del propio autor sobre estas cifras: el primer conjunto no compartió documentos con el entrenamiento, pero cerca de dos tercios de sus preguntas repiten formulaciones vistas en entrenamiento; el tercer conjunto también comparte formulaciones; las variaciones del segundo están dentro del ruido; y los conjuntos se usaron para elegir entre candidatos. El tercer conjunto contiene además algunas claves de respuesta erróneas (se rereadieron las 21 preguntas en las que los dos últimos lectores discreparon).

Rendimiento medido con Crane en una RTX 4090 (limitada a 500 W) y un Ryzen 9 5900X:

| Paso | Tiempo |
|---|---|
| Página, decodificación + redimensionado (1 núcleo) | ~7 ms |
| Página, encoding en GPU | 44–46 ms (~22 páginas/s) |
| Pregunta, GPU | ~6 ms |
| Pregunta, CPU (8 hilos) | 27–35 ms |
| MaxSim sobre 100 páginas, CPU | ~2,3 ms |

## Requisitos de hardware

- VRAM estimada: unos 3 GB con ambos componentes cargados (dato medido para el par completo en GPU).
- GPU recomendada: RTX 4090 como referencia medida (22 páginas/s); cualquier GPU CUDA es válida para el codificador de páginas, cuyo coste es de decenas de milisegundos por página. No se informan datos para A100 ni H100.
- Cabe en GPU de consumo: sí, con ~3 GB de VRAM, por lo que cabe en cualquier GPU consumer moderna (RTX 3060 o superior en cuanto a memoria).
- El codificador de páginas requiere una GPU CUDA; el lector de preguntas y la búsqueda MaxSim no la necesitan y funcionan en CPU.
- Opciones de despliegue: Crane (implementación de referencia, en Rust) y el servicio nebuia-embs (`MODEL_PATH=page-student`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: ~22 páginas/s en RTX 4090, ~6 ms por pregunta en GPU y 27–35 ms en CPU con 8 hilos, ~2,3 ms de MaxSim sobre 100 páginas en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación pública | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NX-Retriever (NebuIA) | 456 M (páginas) + 149 M (lector) | No disponible | No (solo conjuntos privados) | NVIDIA Open Model License | Hugging Face: NebuIA/nx-retriever |
| tencent/EVIE-4.5B (profesor de destilación) | ~4,5 B (según nombre del modelo) | No disponible | No disponible en la información | No disponible en la información | Hugging Face: tencent/EVIE-4.5B |
| nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML (base del lector) | 150 M (según nombre del modelo) | 2048 (según nombre del modelo) | No disponible en la información | No disponible en la información | Hugging Face: nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML |

Los vectores de NX-Retriever no son intercambiables con los de EVIE ni con los de ningún modelo ColQwen/ColPali: un índice construido con otro modelo debe reconstruirse.

## Limitaciones y advertencias

- No ha sido evaluado en benchmarks públicos (ViDoRe y similares): tratarlo como modelo de dominio, no como recuperador generalista.
- Entrenado mayoritariamente con documentos empresariales españoles; el rendimiento fuera de ese dominio (otras tipologías documentales, otros idiomas) es desconocido.
- Sesgos documentales: el ajuste se hizo sobre expedientes notariales y corporativos españoles, por lo que la representación puede estar sesgada hacia esas plantillas, formularios y terminología.
- Riesgo de falsos positivos por similitud documental: el autor admite que el lector hubo de ajustarse para distinguir el acto original de páginas que solo lo mencionan (leyes citadas, transcripciones, resguardos), señal de que sigue siendo un punto delicado.
- Las métricas publicadas provienen de conjuntos privados con solapamiento de formulaciones entre entrenamiento y evaluación, y con claves de respuesta parcialmente erróneas; deben interpretarse con cautela.
- El preprocesado de imagen debe replicarse exactamente (área máxima de 1.835.008 píxeles, lados múltiplos de 32, decodificación JPEG compatible con Pillow, remuestreo bicúbico); diferencias mínimas de píxel pueden alterar el orden del ranking.
- Acoplamiento de pares: el lector solo funciona con este codificador de páginas; mezclar versiones o modelos invalida los índices.
- La carga del lector desde Python no está probada contra Crane, que es la implementación de referencia y solo consume las 128 primeras dimensiones de la salida del lector.
- Licencia NVIDIA Open Model License: es necesario revisar sus condiciones antes de un uso comercial, ya que el Hub no la marca como licencia permisiva estándar.
- El tamaño del repositorio (3,6 GB) es considerable para su número de parámetros; conviene verificar el espacio de almacenamiento antes de descargarlo.
- El modelo no genera texto ni respuestas: cualquier flujo de pregunta-respuesta debe combinar la recuperación con un generador posterior.

## Enlaces

- Hugging Face: https://huggingface.co/NebuIA/nx-retriever
- Motor Crane (Rust): https://github.com/xellDart/Crane
- Servicio nebuia-embs: https://github.com/xellDart/nebuia-embs
- Modelo profesor EVIE-4.5B: https://huggingface.co/tencent/EVIE-4.5B
- Modelo base del lector ColNanoVDR: https://huggingface.co/nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML
- Licencia NVIDIA Open Model License (junio 2024): https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
