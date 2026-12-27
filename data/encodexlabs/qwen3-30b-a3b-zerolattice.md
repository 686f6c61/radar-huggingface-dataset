# EncodexLabs/Qwen3-30B-A3B-ZeroLattice

## Resumen

Qwen3-30B-A3B-ZeroLattice es una cuantización de bajo bit depth del modelo Qwen/Qwen3-30B-A3B-Instruct-2507 (MoE de 30B parámetros totales y 3B activos creado por Alibaba) desarrollada por EncodexLabs mediante su técnica propietaria ZeroLattice, basada en codificación de retículo con doble cuantización (LDLQ + H4) y preservación de activaciones dispersas. El objetivo es demostrar que esta técnica de compresión transfiere correctamente desde modelos híbridos GDP+DSA a arquitecturas estándar de atención densa con MoE, reduciendo el peso de un modelo que originalmente ocupa 61,07 GB en BF16 a tan solo 8,63–10,70 GB (2,06–2,63 bpw) para ejecutarse en una única GPU.

La relevancia práctica del lanzamiento es que la variante Flagship (10,70 GB) conserva 68 de las 82 tareas de la suite interna de regresión del autor, a solo una tarea del Q4_K_M de llama.cpp (69/82) y dos del BF16 original (70/82), mientras reduce el tamaño en un 42% respecto al Q4_K_M (18,56 GB). Además, la variante Sub9 (8,63 GB) obtiene 65/82, superando en 5 tareas al UD-IQ1_S de llama.cpp (60/82) con 0,42 GB menos. El modelo se distribuye en formato safetensors con la librería `zerolattice` y está orientado a despliegue en GPU de consumo como la RTX 5090.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE de atención densa con transformer (48 capas, 128 expertos, top-8) — heredada de Qwen3-30B-A3B-Instruct-2507 |
| Parámetros totales | 30B (no disponible desglose exacto tras cuantización) |
| Parámetros activos | 3B (no disponible desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Lattice coding con doble cuantización LDLQ+H4; Sub9 (`e8_2b`, 2,06 bpw) y Flagship (`TriaPrima`, 2,63 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (MIT No-Claude License); Apache-2.0 / comercial bajo solicitud |
| Formato de pesos | safetensors (librería `zerolattice`) |

## Arquitectura y entrenamiento

El modelo parte del Qwen3-30B-A3B-Instruct-2507, un transformer MoE de 48 capas con 128 expertos y enrutamiento top-8, que emplea atención densa estándar y 30B parámetros totales con 3B activos. Sobre esa base, EncodexLabs aplica ZeroLattice, una técnica de cuantización de retículo que combina codificación de retículo E8 en 2 bits (`e8_2b`) o `TriaPrima` con doble cuantización LDLQ y transformación Hadamard H4, todo con preservación explícita de activaciones dispersas. El autor no publica el detalle completo del dataset de calibración ni el número de tokens usados en la cuantización; la receta por capa está en `recipes/qwen3_30b_recipes.json` del repositorio de código.

No se ha realizado fine-tuning ni alineamiento nuevo sobre el modelo base: se trata de un proceso de post-entrenamiento puramente de compresión. La innovación técnica principal es la Transferencia cross-arquitectura: ZeroLattice había sido validado antes sobre modelos híbridos GDP+DSA y este lanzamiento demuestra que funciona también con atención densa MoE. El autor compara la técnica con llama.cpp (Q4_K_M e UD-IQ1_S) sobre una suite interna de 82 tareas.

## Capacidades

- Generación de texto en inglés (idiomas detallados no disponibles).
- Razonamiento y matemáticas: la suite de evaluación cubre 25 tareas de matemáticas y 20 de lógica.
- Generación de código: 25 tareas evaluadas en la suite de código.
- Recuperación de información en contexto largo: la suite mide needle-in-a-haystack (12 tareas).
- Soporte de tool calling y function calling: heredado de Qwen3-30B-A3B-Instruct-2507 (no documentado explícitamente en la model card de la cuantización).
- Razonamiento multi-paso y uso como agente: heredado del modelo base.
- Capacidad de instrucciones: sí, dado que la base es la variante Instruct-2507, pero no se detalla el protocolo de plantilla de chat.

## Casos de uso

- Inferencia de un MoE de 30B en una GPU de consumo: con 8,63–10,70 GB de pesos, el modelo cabe en una RTX 5090 (32 GB) dejando 20+ GB disponibles para contexto KV y batch, algo inviable con el BF16 original (61,07 GB).
- Prototipado y experimentación local con modelos MoE grandes: investigadores que quieran estudiar el comportamiento de un MoE Qwen3 de 30B sin recurrir a clústeres pueden cargar la variante Flagship en una sola GPU.
- Evaluación comparativa de métodos de cuantización: la suite de 82 tareas y los JSON por tarea permiten reproducir experimentos frente a llama.cpp Q4_K_M / UD-IQ1_S.
- Desarrollo de aplicaciones con razonamiento y código: 21/25 en código y 23/25 en matemáticas en Flagship permiten usar el modelo para asistencia de programación y resolución de problemas matemáticos de dificultad media.
- RAG con contexto largo: 11/12 en needle-in-a-haystack valida el esquema para retrieval augmentado en documentación extensa aunque no se publique la ventana máxima oficial.
- Distilación y generación sintética: el modelo puede usarse como "teacher" comprimido para generar respuestas etiquetadas a coste mucho menor que un BF16 de 61 GB.
- Pipelines agenticos con múltiples herramientas: la base Qwen3-30B-Instruct-2507 soporta function calling, por lo que la variante cuantizada puede usarse en flujos de agente si el coste de la cuantización agresiva es aceptable.
- Investigación sobre preservación de activaciones dispersas en MoE: distribución específica para validar hipótesis sobre compresión por retículo de modelos con atención densa.

## Benchmarks y rendimiento

Resultados internos del autor sobre una suite de 82 tareas (16/82 con solapamiento dev revelado, no es un benchmark externo ciego):

| Sistema | GB | MoE bpw | /82 | Código | Matemáticas | Lógica | Needle | lastKL | tok/s | MiB NVSMI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 Teacher (offload 2 niveles) | 61,07 | 16,00 | 70/82 | 22/25 | 24/25 | 13/20 | 11/12 | 0,0000 | 1,4 | 27.939 |
| llama.cpp Q4_K_M (-fa on) | 18,56 | -- | 69/82 | 21/25 | 24/25 | 13/20 | 11/12 | 0,0306 | 348,8 | 23.346 |
| llama.cpp UD-IQ1_S (-fa on) | 9,05 | -- | 60/82 | 17/25 | 22/25 | 12/20 | 9/12 | 0,7055 | 349,1 | 14.314 |
| ZeroLattice Sub9 (e8_2b, LDLQ+H4) | 8,63 | 2,06 | 65/82 | 19/25 | 23/25 | 12/20 | 11/12 | 0,1751 | 98,8 | 21.791 |
| ZeroLattice Flagship (TriaPrima, LDLQ+H4) | 10,70 | 2,63 | 68/82 | 21/25 | 23/25 | 13/20 | 11/12 | 0,1794 | 86,0 | 23.919 |

Observación clave: Flagship iguala a Q4_K_M en código (21/25), lógica (13/20) y needle (11/12), y pierde una sola tarea en matemáticas (23 vs 24); Sub9 mantiene needle en 11/12 y solo cae a 9/12 en UD-IQ1_S. El throughput es, sin embargo, 3–4 veces menor que llama.cpp (86–99 vs 349 tok/s) por usar kernels Python/Triton.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,63 GB (Sub9) y 10,70 GB (Flagship) en pesos, más el overhead de contexto KV (el MiB pico medido con nvidia-smi fue de 21.791 MiB para Sub9 y 23.919 MiB para Flagship, es decir ~24 GB).
- GPU recomendadas: el autor etiqueta explícitamente `rtx-5090`; la huella medida (~24 GB) encaja en GPUs con 24 GB o más, como RTX 3090, RTX 4090, RTX 5090, A6000, A100 40/80 GB, H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 5090 (32 GB), quedando margen limitado en el 4090 por la ventana de contexto.
- Opciones de despliegue: únicamente la librería `zerolattice` del propio autor (`pip install -e .` desde el repo). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~86 tok/s (Flagship) y ~98,8 tok/s (Sub9) en el hardware de pruebas del autor (nvidia-smi reportado); llama.cpp Q4_K_M obtiene ~348,8 tok/s en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Tipo | GB en disco | Rendimiento en suite 82 | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 BF16 | MoE 30B/3B A (referencia) | 61,07 | 70/82 | Qwen (heredada) | Hugging Face |
| llama.cpp Q4_K_M (sobre el mismo base) | Cuantización uniforme 4-bit | 18,56 | 69/82 | MIT / llama.cpp | Universal (llama.cpp) |
| llama.cpp UD-IQ1_S | Cuantización 1-bit mixta | 9,05 | 60/82 | MIT / llama.cpp | Universal (llama.cpp) |
| ZeroLattice Sub9 (este) | Lattice 2,06 bpw | 8,63 | 65/82 | MITNC-1.0 | Hugging Face + repo |
| ZeroLattice Flagship (este) | Lattice 2,63 bpw | 10,70 | 68/82 | MITNC-1.0 | Hugging Face + repo |

Frente a llama.cpp Q4_K_M, Flagship es 7,86 GB más pequeño (42% menos) perdiendo una tarea; frente a UD-IQ1_S, Sub9 es 0,42 GB más pequeño y gana 5 tareas. En cambio, el throughput es 3–4 veces inferior y ZeroLattice exige instalar la librería propia en lugar de usar un runtime estándar.

## Limitaciones y advertencias

- La evaluación se realiza sobre una suite interna de 82 tareas con 16/82 de solapamiento dev revelado; no es un benchmark externo ciego y no hay datos de MMLU, HumanEval, GSM8K u otros benchmarks públicos.
- Throughput mucho menor que llama.cpp (86–99 vs ~349 tok/s) por los kernels Python/Triton.
- No se documenta la longitud de contexto oficial tras la cuantización, ni la degradación por encima de cierta longitud de secuencia.
- No se documentan idiomas soportados más allá de la herencia del base Qwen3, que es multilingüe pero no verificada aquí.
- Licencia MITNC-1.0 ("MIT No-Claude License"): el uso comercial en condiciones Apache-2.0 requiere solicitud explícita al autor (`chafik.moucharaf@encodex.ai`); conviene revisar el `LICENSE` en GitHub antes de producción.
- La model card referencia un paper aún no publicado: `arxiv:26XX.XXXXX` y DOI Zenodo aparecen como placeholders (`TODO`).
- El modelo depende de la librería `zerolattice` del autor, lo que supone un riesgo de mantenimiento y de compatibilidad si el proyecto cesa.
- La cuantización a 2,06–2,63 bpw reduce sustancialmente la fidelidad con respecto al BF16 (lastKL 0,175–0,179 vs 0,03 del Q4_K_M), lo que puede manifestarse en tareas fuera de la suite evaluada (especialmente razonamiento largo y degradación en contextos extensos).
- Repo de 0,0 GB declarado en Hugging Face en el momento de redactar: no se puede verificar la integridad de los pesos descargados actualmente.
- Riesgo de alucinación no cuantificado en la información disponible; el usuario debe aplicar sus propios controles de verificación.

## Enlaces

- Hugging Face: https://huggingface.co/EncodexLabs/Qwen3-30B-A3B-ZeroLattice
- Repositorio de código: https://github.com/EncodexLabs/ZeroLattice
- Licencia: https://github.com/EncodexLabs/ZeroLattice/blob/main/LICENSE
- Dataset de benchmarks: https://huggingface.co/datasets/EncodexLabs/ZeroLattice-Benchmarks
- Sitio del proyecto: https://encodex.ai/zerolattice
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Paper: placeholder `arxiv:26XX.XXXXX` (no publicado en el momento de redactar)
- DOI Zenodo: no disponible (marcado como TODO por el autor)
