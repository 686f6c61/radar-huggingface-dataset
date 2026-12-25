# Multiqueue/choir-1.15b

## Resumen

Choir-1.15B es un modelo de lenguaje de 1.145,4M de parámetros desarrollado por Multiqueue que implementa una arquitectura experimental denominada Toroid Transformer v2: un núcleo recurrente compartido de 10 capas únicas combinado con nueve especialistas SwiGLU privados de 69,2M de parámetros cada uno, llamados Musas, que se acoplan mediante mensajes dirigidos de rango 512. El modelo se entrenó sobre aproximadamente 23,5B de tokens acumulados (unos 1,0e20 FLOPs) con un presupuesto inferior a 250 dólares en cómputo independiente (1× A100, una RTX 4090 local y una H200 alquilada puntualmente).

Resuelve el problema de explorar arquitecturas alternativas al transformer denso estándar: en lugar de escalar parámetros, permite escalar la profundidad efectiva en tiempo de inferencia repitiendo el núcleo compartido entre 1 y 8 pasadas (de 10 a 52 capas efectivas sobre los mismos pesos), con un trunk toroidal de 520,2M de parámetros compartidos más 2,14M de acoplamiento. Es relevante ahora porque demuestra que un modelo entrenado con un presupuesto de cómputo muy reducido puede situarse en la frontera tokens/cómputo de tareas científicas y de razonamiento en el rango de 5B a 300B de tokens, y porque publica checkpoints intermedios, código de entrenamiento y un runner nativo en C++/CUDA.

El contexto máximo no está especificado en la información disponible; el tokenizador es el byte-level BPE de SmolLM2 con vocabulario de 49.152 tokens. La licencia es MIT y el modelo está orientado exclusivamente al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Toroid Transformer v2: transformer recurrente con trunk toroidal compartido y 9 especialistas SwiGLU acoplados (Musas) |
| Parámetros totales | 1.145,4M (520,2M de trunk compartido + 9 × 69,2M de Musas + 2,14M de acoplamiento) |
| Parámetros activos | No es MoE disperso; el trunk compartido activa 520,2M y las Musas se ejecutan en paralelo alrededor del toro (589M activos en una sola Musa) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors de 1,04 GB + overlay.safetensors de 1,25 GB por checkpoint; requiere custom_code) |

## Arquitectura y entrenamiento

Choir envuelve dos coordenadas circulares acopladas en un toro (S¹ × S¹). El círculo menor corresponde a la profundidad: 2 capas de preludio generan un ancla inmutable x₀, seguidas de 6 capas de núcleo compartido que se repiten N pasadas (N = 1 a 8, lo que da entre 10 y 52 capas efectivas con los mismos pesos) mediante fase sinusoidal continua φ(t) e integración de Euler contractiva h ← (1 − α_d) h + α_d F(h), con α_d = σ(g_d(φ(t))) / (N − 1); el bloque termina con 2 capas de coda. El círculo mayor corresponde a las nueve Musas acopladas (Calliope, Clio, Urania, Polyhymnia, Erato, Thalia, Melpomene, Euterpe, Terpsichore): especialistas SwiGLU privados de 69,2M de parámetros cada uno (d_ff = 1792, r_attn = 128) que se ejecutan en paralelo, intercambian mensajes dirigidos de rango 512 mediante MuseLink v2 (J_sym + J_asym, sin caché KV cruzada) en cada vuelta y colapsan por token con MuseMerge, invariante a escala y entrenado sin supervisión de enrutamiento.

El entrenamiento comprende unas 23,5B de tokens acumulados y se organiza en etapas publicadas como checkpoints: Stage A0 (warmup con inicialización a cero de las Musas, ~5,5B tokens), Stage A1 (pretraining conjunto de trunk y 9 Musas, ~23,3B), Stage B (Choir acoplado, ~23,4B), final/ (Base con Stage A0 + A1 + canon de 54 libros y Stage B, ~23,4B) y chat_muses/ (Muses-Chat con personalidad zero-slop de Stage C, 9 Musas y SFT de Rung-2, ~23,5B). No se documenta en la información disponible el uso de RLHF o DPO. Las innovaciones técnicas destacadas son la profundidad efectiva escalable en inferencia sobre pesos idénticos y el acoplamiento de especialistas con mezcla por token sin enrutamiento supervisado.

## Capacidades

- Generación de texto autorregresiva en inglés mediante pipeline text-generation.
- Razonamiento y conocimiento científico evaluado en tareas de sentido común, ciencias y razonamiento (ARC, PIQA, WinoGrande, SciQ, OpenBookQA, HellaSwag, LAMBADA).
- Escalado monótono de profundidad en tiempo de inferencia: con N = 1 a 6 sobre los mismos pesos, SciQ pasa de 50,0% a 54,4%, LAMBADA de 31,6% a 38,2% y WikiText-103 BPB de 1,1527 a 1,0946.
- Modo de personalidad y conversación en el checkpoint Choir-1.15B-Muses-Chat, con SFT de la etapa Rung-2.
- Salida per-token agregada de las nueve Musas mediante MuseMerge, con contribución positiva frente al trunk congelado en 8 de 9 métricas evaluadas.
- Requiere código personalizado (etiqueta custom_code); no se documenta soporte de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas recurrentes: el modelo permite experimentar con profundidad variable en inferencia (N = 1 a 8) sobre los mismos pesos para estudiar el equilibrio entre cómputo y calidad, algo que un transformer denso estándar no ofrece sin cambiar de checkpoint.
- Evaluación comparativa de presupuestos de entrenamiento: sus checkpoints por etapa (A0, A1, Stage B, final) y los 520M foundation checkpoints permiten reproducir curvas de escalado con pocos recursos y compararlas con Pythia u OLMo-2 en el mismo rango de tokens.
- Reproducción con presupuesto reducido: el autor documenta un coste inferior a 250 dólares con 1× A100, una RTX 4090 y una H200 spot, lo que lo convierte en referencia para laboratorios independientes que quieren entrenar modelos de más de 1B de parámetros desde cero.
- Tareas de ciencias y razonamiento de sentido común en inglés: con un SR-6 del 50,90% en el modelo Base, puede utilizarse en evaluación de respuesta múltiple y puntuación por log-likelihood en tareas ARC, PIQA, SciQ y OpenBookQA dentro de un harness reproducible (pareto_benchmark.py).
- Análisis de especialización por experto: las nueve Musas pueden activarse o inspeccionarse por separado (por ejemplo, Urania sola alcanza 57,0% en SciQ, el mejor valor de las nueve), lo que resulta útil para estudiar especialización funcional y diseño de mezclas.
- Despliegue embebido con runner nativo: al disponer de un runner en C++/CUDA (Autobrane) y una licencia MIT, puede integrarse en entornos de inferencia controlados o en investigación sobre cachés y estado recurrente, sin depender de frameworks estándar.

## Benchmarks y rendimiento

Evaluación zero-shot con puntuación de log-likelihood idéntica en bytes (n = 500 por tarea, n = 570 en MMLU, más BPB normalizado en bytes en WikiText-103). SR-6 es la media de ARC-Easy, ARC-Challenge, PIQA, WinoGrande, SciQ y OpenBookQA. Los valores son porcentajes salvo WT103, que es BPB (menor es mejor).

| Modelo | Params | Tokens | ARC-E | ARC-C | PIQA | Wino | SciQ | OBQA | SR-6 | Hella | BoolQ | MMLU | LAMB | WT103 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Choir-520M-surgical | 520M | 5,2B | 51,0 | 26,8 | 65,6 | 54,2 | 53,2 | 33,8 | 47,43% | 37,0 | 59,0 | 24,91 | 33,6 | 1,1797 |
| OLMo-2-0425-1B @ 21B | 1,48B | 21,0B | 51,8 | 25,2 | 68,0 | 51,6 | 51,4 | 33,0 | 46,83% | 40,2 | 61,8 | 25,44 | 45,4 | 1,0808 |
| Pythia-1.4B @ 25B | 1,41B | 25,1B | 45,4 | 26,0 | 65,2 | 51,0 | 49,4 | 29,6 | 44,43% | 32,4 | 59,8 | 24,04 | 47,2 | 1,0503 |
| kotodama-strands-500m | 679M | 25,0B | 45,8 | 25,6 | 63,6 | 55,6 | 48,6 | 28,2 | 44,57% | 32,4 | 59,4 | 24,56 | 38,8 | 1,0660 |
| Choir-1.15B-Base Trunk | 520M act. | 23,4B | 56,0 | 29,8 | 69,4 | 54,4 | 54,0 | 34,8 | 49,73% | 43,2 | 52,8 | 23,51 | 38,4 | 1,0848 |
| Choir-1.15B-Base Choir | 1,15B | 23,4B | 57,4 | 30,6 | 69,6 | 55,6 | 56,8 | 35,4 | 50,90% | 42,6 | 54,2 | 23,33 | 40,8 | 1,0671 |
| Choir-1.15B-Chat Choir | 1,15B | 23,5B | 58,2 | 30,0 | 68,0 | 56,8 | 56,2 | 35,6 | 50,80% | 42,8 | 54,8 | 24,56 | 39,2 | 1,0796 |
| Pythia-1.4B @ 300B | 1,41B | 300B | 55,4 | 27,6 | 68,0 | 58,2 | 57,0 | 33,2 | 49,90% | 50,2 | 64,0 | 23,33 | 61,8 | 0,9136 |
| SmolLM2-360M @ 4T | 362M | 4.000B | 68,4 | 37,8 | 69,4 | 59,6 | 77,0 | 38,0 | 58,37% | 54,6 | 63,2 | 25,96 | 56,6 | 0,9645 |

Datos adicionales aportados por el autor: Urania sola (589M parámetros activos) alcanza 57,0% en SciQ, el mejor de las nueve Musas y equivalente a Pythia-1.4B entrenado con 300B de tokens. Activar las nueve Musas acopladas supera al trunk congelado en 8 de 9 métricas evaluadas. El escalado de profundidad en inferencia (N = 1 a 6) mejora SciQ de 50,0% a 54,4%, LAMBADA de 31,6% a 38,2% y WikiText-103 BPB de 1,1527 a 1,0946.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos publicados suman 1,04 GB (model.safetensors) más 1,25 GB (overlay.safetensors) por checkpoint, unos 2,29 GB en precisión de almacenamiento, a los que hay que añadir caché de activaciones y estado recurrente. El entrenamiento se realizó con 1× A100, una RTX 4090 y una 1× H200 spot.
- GPU recomendadas: H200 o A100 para entrenamiento y experimentación con pasadas múltiples (N hasta 8); RTX 4090 para inferencia local, coherente con el uso que el autor hizo de ella durante el desarrollo.
- ¿Cabe en GPU de consumo? Los pesos de un checkpoint ocupan unos 2,29 GB, por lo que el modelo debería caber en GPUs de consumo con 8 GB o más de VRAM; no se documenta una medición de pico de VRAM en la información disponible.
- Opciones de despliegue: runner nativo en C++/CUDA Autobrane (github.com/MLTQ/Autobrane) y harness de evaluación Python del repositorio MLTQ/choir; al ser custom_code no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento (tokens) | SR-6 | MMLU | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| Choir-1.15B (Base/Chat) | 1,15B (520M trunk + 9 Musas) | No disponible | ~23,4-23,5B | 50,90% / 50,80% | 23,33 / 24,56 | MIT | Hugging Face + runner propio |
| OLMo-2-0425-1B @ 21B | 1,48B | No disponible en esta ficha | 21,0B | 46,83% | 25,44 | No disponible en esta ficha | Checkpoint intermedio del proyecto OLMo 2 |
| Pythia-1.4B @ 25B | 1,41B | No disponible en esta ficha | 25,1B | 44,43% | 24,04 | No disponible en esta ficha | Suite pública de checkpoints Pythia |
| kotodama-strands-500m | 679M | No disponible | 25,0B | 44,57% | 24,56 | No disponible en esta ficha | No disponible |
| SmolLM2-360M @ 4T | 362M | No disponible | 4.000B | 58,37% | 25,96 | No disponible en esta ficha | Modelo abierto de referencia de bajo tamaño |

Frente a modelos de tamaño comparable y presupuesto de tokens similar (OLMo-2-1B a 21B, Pythia-1.4B a 25B, kotodama-strands-500m a 25B), Choir-1.15B queda por delante en SR-6, pero por detrás de modelos entrenados con órdenes de magnitud más de tokens (SmolLM2-360M a 4T) y de Pythia-1.4B en su versión de 300B de tokens en LAMBADA y BoolQ.

## Limitaciones y advertencias

- Presupuesto de tokens limitado: con ~23,5B de tokens, el propio autor señala que Choir está en la frontera tokens/cómputo (5B–300B), no en la frontera solo de parámetros frente a modelos entrenados con billones de tokens como SmolLM2-360M a 4T o LFM3-1.7B a 22T.
- Idiomas: solo inglés documentado; no hay soporte multilingüe declarado.
- Longitud de contexto: no disponible en la información; no debe asumirse una ventana larga para conversaciones multi-turno o documentos extensos sin verificarla.
- Rendimiento inferior en tareas específicas: el autor reconoce un intercambio de su currículo de dificultad conceptual que penaliza LAMBADA (ficción moderna), con 40,8 en Base frente a 61,8 de Pythia-1.4B @ 300B, y BoolQ, con 54,2 frente a 64,0 del mismo.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de veracidad; el MMLU de 23,33-24,56 indica un conocimiento factual limitado.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero el modelo depende de custom_code y de la coherencia del repositorio (dos archivos safetensors por checkpoint), lo que añade riesgo operativo en producción.
- Adopción nula: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y ocupa 99,1 GB; no hay evidencia pública de despliegues en producción ni de ecosistema de terceros.
- Arquitectura no estándar: no se documenta compatibilidad con ecosistemas de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), por lo que la integración requiere el runner propio o trabajo de portado.
- Sensibilidad al modo de inferencia: el rendimiento depende de N (pasadas del núcleo) y del modo de agregación de las Musas; resultados como SR-6 de 50,90% corresponden a una configuración concreta que conviene replicar exactamente.

## Enlaces

- Hugging Face: https://huggingface.co/Multique/choir-1.15b
- Artículo técnico del autor: https://azoa.online/writing/choir-and-the-toroid-transformer.html
- Repositorio de código, scripts de entrenamiento y harness de evaluación: https://github.com/MLTQ/choir
- Runner nativo C++/CUDA y observatorio Xenobrane: https://github.com/MLTQ/Autobrane
- Checkpoint fundacional 520M (83 pasos de trayectoria): https://huggingface.co/Multique/choir-toroid-520m
- Checkpoint fundacional 520M quirúrgico: https://huggingface.co/Multique/choir-toroid-520m-surgical
