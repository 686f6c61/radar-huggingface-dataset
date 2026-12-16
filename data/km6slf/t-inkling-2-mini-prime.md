# km6slf/T-Inkling-2-Mini-Prime

## Resumen

T-Inkling 2 Mini Prime es una cuantización ternaria del modelo multimodal Inkling 2 Mini Prime, publicada por el usuario km6slf y construida a partir de dos releases previos bajo licencia Apache 2.0: el modelo base de nokeep (Inkling 2 Mini Prime, un fine-tune LoRA de Inkling 2 Mini) y la versión ternaria de TernaryNet (T-Inkling2-Mini-GGUF), que almacena los pesos de los expertos como valores ternarios densos (T3_1) y de 5 niveles (P5_1). El resultado es un GGUF de 8,0 GB que cabe en una GPU de consumo y que, según el autor, iguala al modelo Prime de 17,8 GB en cuatro de las cinco pruebas de su conjunto de evaluación.

El modelo emplea una arquitectura MoE con capas de bucle ("loop layers") y una opción de decodificación denominada LoopCD, activada por defecto en el archivo de release. Combina razonamiento, generación de código y entrada imagen-texto mediante el adaptador de imagen de Inkling 2 Mini (mmproj Q8_0 de 346 MB). Su relevancia radica en que demuestra que una cuantización ternaria agresiva puede reducir a la mitad el tamaño del modelo manteniendo el rendimiento dentro del ruido estadístico, con velocidades de unos 89 tokens/s en una RTX 5060 Ti de 16 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con capas de bucle (loop layers), basada en Inkling 2 Mini; decodificación LoopCD |
| Parámetros totales | 26.072.434.176 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K recomendado; hasta 64K en pruebas; solo 4 de 24 capas conservan contexto completo, el resto usa ventana de 1.024 tokens |
| Tipos de cuantización | Ternaria densa (T3_1) y de 5 niveles (P5_1) para pesos de expertos; KV cache q8_0; adaptador de imagen Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (8,01 GB) + mmproj GGUF (346 MB) |

## Arquitectura y entrenamiento

El modelo es una cuantización ternaria de Inkling 2 Mini Prime, que a su vez es un fine-tune LoRA de Inkling 2 Mini. La construcción combinó dos releases Apache 2.0: la versión ternaria de TernaryNet, que convierte los pesos de los expertos en valores ternarios densos (T3_1) y de 5 niveles (P5_1), y el LoRA de atención de Prime, cuyos pesos se fusionaron en el modelo ternario. El proceso completo se documenta en el repositorio de GitHub del autor.

La arquitectura presenta dos rasgos distintivos: por un lado, es un MoE con capas de bucle, es decir, capas que se ejecutan de forma iterativa; por otro, incorpora LoopCD, una opción de decodificación de esas capas de bucle que está activada por defecto en el GGUF de release y que mejora las puntuaciones a costa de velocidad. Solo 4 de las 24 capas mantienen el contexto completo, mientras que el resto opera con una ventana de 1.024 tokens, lo que explica el bajo coste de contexto (unos 30 MB por cada 1.000 tokens adicionales). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de razonamiento extendido (el autor recomienda permitir respuestas largas y contexto de 64K para tareas difíciles).
- Generación de código, evaluada con LiveCodeBench v6.
- Matemáticas, evaluada con AIME 2026.
- Seguimiento de instrucciones, evaluado con IFEval.
- Entrada imagen-texto mediante el adaptador de imagen de Inkling 2 Mini (mmproj Q8_0).
- Capacidades de agente y multi-paso; el autor recomienda contexto de 64K para harnesses de agentes por el tamaño de los prompts.
- Compatibilidad con API OpenAI a través de llama-server.
- Soporte multilingüe: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 32K-64K tokens, suficiente para historiales largos e integración de documentación, y expone una API compatible con OpenAI que facilita la integración en backends existentes.
- Generación de código en producción: con 76,0 en LiveCodeBench v6 y soporte de razonamiento multi-paso, puede integrarse en pipelines de revisión o generación de código; el bajo consumo de VRAM (7,9 GB con 8K de contexto) permite desplegarlo en GPUs de consumo.
- Análisis de imágenes con texto: el adaptador mmproj permite tareas de image-text-to-text, como descripción de capturas, extracción de información de documentos escaneados o asistencia visual, con un coste adicional de solo 0,35 GB de VRAM.
- Asistentes de razonamiento para dominios técnicos: con 80,0 en GPQA Diamond y 86,7 en AIME 2026, es adecuado para preguntas de ciencia y matemáticas de nivel avanzado en entornos con recursos limitados.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en una RTX 4070 de 12 GB (8,7 GB de VRAM a 32K de contexto) o en una RTX 5060 Ti de 16 GB, permite prototipar agentes y asistentes localmente sin infraestructura de servidor.
- Ejecución híbrida GPU/CPU para entornos con poca VRAM: el autor documenta configuraciones con capas de bucle en GPU y expertos en RAM del sistema (5,7 GB de VRAM + 3 GB de RAM a 20 tok/s) o todos los expertos en RAM (2,5 GB de VRAM + 6,5 GB de RAM a 8,7 tok/s), útiles para portátiles o máquinas sin GPU dedicada potente.
- Evaluación de modelos ternarios en investigación: como ejemplo reproducible de cuantización ternaria aplicada a un MoE multimodal, sirve para estudiar el impacto de la cuantización en razonamiento y código con el harness y los scripts publicados.

## Benchmarks y rendimiento

Resultados publicados por el autor, con temperatura 0,6, top-p 1,0, límite de salida de 32K y una muestra por pregunta:

| Modelo | Tamaño | GPQA Diamond | MMLU-Pro | IFEval | AIME 2026 | LiveCodeBench v6 |
|---|---|---|---|---|---|---|
| Inkling 2 Mini Prime (Q4_K_M) | 17,8 GB | 84,0 | 80,0 | 90,0 | 86,7 | 76,0 |
| T-Inkling 2 Mini Prime + LoopCD | 8,0 GB | 80,0 | 81,0 | 90,0 | 86,7 | 76,0 |
| T-Inkling 2 Mini Prime, LoopCD off | 8,0 GB | 75,0 | 75,7 | – | – | – |
| T-Inkling 2 Mini Prime + LoopCD, límite 64K | 8,0 GB | 85,0 | 77,1 | – | – | – |

El autor advierte de que los tamaños de muestra son pequeños (GPQA con 100 preguntas, MMLU-Pro con 210, IFEval con 270, AIME con 30 y LCB con 50), con una incertidumbre de ±3-8 puntos, por lo que "igualar" debe leerse como "dentro del ruido". El límite de 64K mejora GPQA (donde el modelo ternario razona más tiempo que Prime) pero no MMLU-Pro. Los benchmarks de agentes y tool calling (BFCL, tau2) no se han ejecutado en esta build, aunque sí en Prime.

Velocidad y memoria medidas con una petición a la vez, KV cache q8_0 y LoopCD activado:

| Configuración | VRAM | Decodificación |
|---|---|---|
| Modelo completo en GPU, 8K de contexto | 7,9 GB | ~89 tok/s |
| Modelo completo en GPU, 32K de contexto | 8,7 GB | 89 tok/s (RTX 5060 Ti 16 GB); 89-92 tok/s (RTX 4070 12 GB) |
| Modelo completo en GPU, 64K de contexto | 9,6 GB | ~89 tok/s |
| Capas de bucle en GPU, expertos en RAM, 32K | 5,7 GB (+3 GB RAM) | 20 tok/s |
| Todos los expertos en RAM, 32K | 2,5 GB (+6,5 GB RAM) | 8,7 tok/s |

## Requisitos de hardware

- VRAM estimada: 7,9 GB con 8K de contexto; 8,7 GB con 32K; 9,6 GB con 64K; añadir unos 0,35 GB si se usa el adaptador de imagen. Cada 1.000 tokens adicionales de contexto suman unos 30 MB.
- GPU recomendadas: RTX 5060 Ti 16 GB (89 tok/s a 32K) y RTX 4070 12 GB (89-92 tok/s a 32K), ambas con el modelo completo en GPU. Cabe en GPUs de consumo de 8 GB o más solo con contexto reducido o repartiendo capas.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y RTX 4070 12 GB con el modelo completo; en configuraciones híbridas con 5,7 GB o 2,5 GB de VRAM.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de TernaryNet (tag `inkling-v1.1-93375f4`), con kernels para CUDA, Metal y CPU. llama-server ofrece API compatible con OpenAI y página de chat en `http://127.0.0.1:8080`. Stock llama.cpp, Ollama y LM Studio no pueden cargar los tipos de pesos ternarios; el fork no tiene kernels para Vulkan ni GPUs Intel.
- Latencia y throughput: ~89 tok/s en decodificación con el modelo completo en GPU; 20 tok/s en modo híbrido (bucle en GPU, expertos en RAM); 8,7 tok/s con todos los expertos en RAM. Medido con una sola petición concurrente.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | GPQA Diamond | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T-Inkling 2 Mini Prime + LoopCD | 8,0 GB | 32K-64K | 80,0 | 81,0 | Apache 2.0 | GGUF en Hugging Face |
| Inkling 2 Mini Prime (Q4_K_M) | 17,8 GB | no disponible | 84,0 | 80,0 | Apache 2.0 | Hugging Face |
| T-Inkling2-Mini (TernaryNet) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |

La comparación directa con Prime muestra que el modelo ternario reduce el tamaño a menos de la mitad (8,0 GB frente a 17,8 GB) con puntuaciones equivalentes dentro del margen de error en cuatro de las cinco pruebas, a costa de 4 puntos en GPQA Diamond con el límite de 32K (recuperados con el límite de 64K, donde alcanza 85,0). No hay datos publicados de otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta análisis de sesgo.
- Riesgo de alucinación: no evaluado específicamente; los benchmarks publicados no incluyen métricas de fidelidad factual.
- Limitaciones de contexto: solo 4 de las 24 capas conservan el contexto completo; el resto usa una ventana de 1.024 tokens, lo que puede afectar a tareas que requieran atención global sobre documentos muy largos. El autor recomienda 64K de contexto para razonamiento difícil y harnesses de agentes.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: los benchmarks tienen muestras pequeñas (±3-8 puntos de incertidumbre); los benchmarks de agentes y tool calling (BFCL, tau2) no se han ejecutado en esta build; requiere el fork de llama.cpp de TernaryNet (sin soporte para Vulkan ni GPUs Intel); las instrucciones para Windows no han sido probadas; el estado de pruebas es Linux con GPUs NVIDIA; el modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un release muy reciente y poco validado por la comunidad.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/km6slf/T-Inkling-2-Mini-Prime
- Repositorio GitHub: https://github.com/km6slf/T-Inkling-2-Mini-Prime
- Modelo base (nokeep): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo base ternario (TernaryNet): https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Fork de llama.cpp: https://github.com/TernaryNet/llama.cpp
- Documentación de construcción: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/HOW-IT-WAS-BUILT.md
- Roadmap: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/ROADMAP.md
- Benchmarks: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/BENCHMARKS.md
- Memoria: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/MEMORY.md
- Instalación en Linux: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/INSTALL-linux.md
- Instalación en Windows: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/INSTALL-windows.md
- Docker: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/DOCKER.md
- Harnesses: https://github.com/km6slf/T-Inkling-2-Mini-Prime/blob/main/docs/HARNESSES.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
