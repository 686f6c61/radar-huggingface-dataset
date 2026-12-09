# Insometic/Bloom-Calcium-12B-v6.3-GGUF

## Resumen

Bloom Calcium v6.3 es un modelo de lenguaje denso de 12B parámetros publicado por el desarrollador independiente Insometic bajo el identificador `/nsometic`. Se trata de un ajuste fino del modelo `google/gemma-4-12b-it` de Google, distribuido exclusivamente en formato GGUF cuantizado Q4_K_M para su uso con llama.cpp. El objetivo declarado del autor es ofrecer un modelo "local-first" capaz de operar con menos de 12 GB de VRAM manteniendo una ventana de contexto completa de 32.768 tokens, lo que lo sitúa en el segmento de modelos de tamaño medio orientados a despliegue en hardware de consumo.

El modelo se distribuye como un único archivo GGUF de aproximadamente 14,8 GB de tamaño de repositorio y cuenta con 11.907.350.576 parámetros reales según los pesos originales en safetensors del modelo base. Está pensado para conversación multilingüe (alemán, inglés, francés y español) y para tareas de razonamiento matemático e instrucciones, con un ecosistema complementario propietario del autor (`/nsometic`) que incluye un embedder ONNX-INT8, memoria a largo plazo con ChromaDB y un enrutador de razonamiento en tres niveles.

Su relevancia actual radica en la combinación de contexto largo (32k) con un consumo de VRAM contenido mediante cuantización agresiva de la caché KV (`q4_0`), lo que permite ejecutarlo en GPUs de consumo de gama alta. No obstante, conviene señalar que el modelo es un ajuste comunitario de escasa tracción (696 descargas y 1 like en el momento de la consulta) y que parte de sus benchmarks declarados dependen de un pipeline externo no incluido en el archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4, `google/gemma-4-12b-it`) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | Alemán (de), inglés (en), francés (fr), español (es) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | GGUF (`bloom-calcium-v6.3-Q4_K_M.gguf`) para llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 12B parámetros heredado de la arquitectura Gemma 4 (`google/gemma-4-12b-it`). No se dispone de información sobre el proceso de ajuste fino: la model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se especifica si el ajuste se realizó sobre los pesos completos o mediante algún método de bajo rango. Todos estos datos deben considerarse no disponibles.

La innovación técnica destacable no reside en la arquitectura del modelo en sí, sino en la configuración de despliegue: el autor recomienda cuantizar la caché KV a `q4_0` tanto en claves como en valores, lo que permite mantener 32.768 tokens de contexto dentro de un presupuesto de VRAM de aproximadamente 10,0 a 11,5 GB. La model card menciona además un "ecosistema complementario" `/nsometic` que incluye un embedder multilingüe ONNX-INT8 sin PyTorch, memoria a largo plazo con ChromaDB, RAG de espacio de trabajo y un enrutador de razonamiento en tres niveles (Standard, Medium, Heavy); ninguno de estos componentes forma parte del archivo GGUF distribuido.

## Capacidades

- Generación de texto conversacional multilingüe en alemán, inglés, francés y español.
- Razonamiento matemático de varios pasos, con resultados declarados en MATH-500 cuando se ejecuta dentro del pipeline de verificación del autor.
- Seguimiento de instrucciones con formato estricto, evaluado mediante IFEval.
- Capacidad de razonamiento multi-paso mediante el enrutador de tres niveles del ecosistema `/nsometic` (no incluido en el GGUF).
- Compatibilidad con llama.cpp y, por extensión, con servidores compatibles con la API de endpoints (el tag `endpoints_compatible` sugiere integración con servicios tipo OpenAI API).
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.
- No se documenta un modo de razonamiento explícito con etiquetas think en el archivo GGUF; el comportamiento "single-pass" se describe como estándar de un solo turno.

## Casos de uso

- Asistente conversacional local multilingüe: el modelo puede gestionar conversaciones multi-turno en cuatro idiomas europeos con 32k tokens de contexto, adecuado para despliegues en estaciones de trabajo sin conexión a la nube.
- Razonamiento matemático asistido: para problemas de competición o cálculo simbólico de varios pasos, siempre que se acepte que el rendimiento declarado del 77,4% en MATH-500 requiere el pipeline externo de verificación y no se reproduce con el GGUF en modo de una sola pasada.
- Generación de texto con instrucciones estrictas: útil en tareas de extracción de datos, reformateo de documentos o generación de respuestas con formato fijo, donde IFEval mide el cumplimiento de restricciones.
- Procesamiento de documentos largos: con 32.768 tokens de contexto y caché KV cuantizada, permite resumir o analizar contratos, informes o hilos de correo extensos en una GPU de consumo.
- Desarrollo y pruebas de pipelines RAG: el ecosistema `/nsometic` (embedder ONNX, ChromaDB) está pensado para construir recuperación aumentada local, aunque requiere componentes adicionales no incluidos en el repo.
- Prototipado de agentes locales: la compatibilidad con llama.cpp y servidores de endpoints permite integrarlo en flujos de agentes de un solo paso o enrutados manualmente, sin depender de APIs externas.
- Evaluación comparativa de ajustes comunitarios: útil para investigadores que quieran medir el efecto de ajustes finos sobre Gemma 4 12B en tareas multilingües.

## Benchmarks y rendimiento

| Benchmark | Modo / configuración | Resultado | Notas |
|---|---|---|---|
| HuggingFaceH4/MATH-500 | Medium (Deep-Path + Cryo-Verify) | 77,4% (387/500) | Sin herramientas externas (ni Python ni web) |
| google/IFEval | Standard (Fast-Path) | 67,3% prompt-strict / 75,8% instruction-strict | TTFT inferior a un segundo |

El propio autor advierte que la puntuación de 77,4% en MATH-500 se midió dentro del pipeline de verificación multi-paso `/nsometic` (Deep-Path + Cryo-Verify). Ejecutar el archivo `.gguf` de forma independiente en modo de una sola pasada produce el comportamiento estándar de un solo turno, por lo que la cifra no es directamente reproducible con el artefacto distribuido. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,0–11,5 GB en pico con contexto completo de 32k y caché KV en `q4_0`, según el autor.
- GPU recomendadas: tarjetas con 12 GB o más de VRAM. Encajan GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4070 Ti, RTX 4080 y RTX 4090; en el segmento profesional, A100, H100 y L40S ofrecen margen sobrado.
- Cabe en GPU de consumo: sí, en modelos con al menos 12 GB de VRAM, siempre que se use la cuantización Q4_K_M y la caché KV cuantizada.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y por compatibilidad de formato, frontends como Ollama, LM Studio o text-generation-webui que acepten GGUF. No se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput: el autor menciona TTFT inferior a un segundo en modo Standard (Fast-Path) para IFEval, pero no se publican cifras de tokens por segundo ni de latencia en otros modos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bloom Calcium v6.3 | 11,9B denso | 32.768 | Gemma Terms of Use | GGUF Q4_K_M | Ajuste comunitario de Gemma 4 12B, 696 descargas |
| google/gemma-4-12b-it | 12B denso | No disponible en la información | Gemma Terms of Use | Safetensors y GGUF oficiales | Modelo base; referencia directa |
| Gemma 2 9B IT | 9B denso | 8.192 | Gemma Terms of Use | Safetensors, GGUF | Generación anterior de Google, contexto menor |
| Mistral 7B Instruct | 7B denso | 32.768 | Apache 2.0 | Safetensors, GGUF | Alternativa de licencia permisiva y menor tamaño |

La comparación con Gemma 2 9B y Mistral 7B es orientativa por categoría de tamaño y despliegue local; no se dispone de resultados de benchmarks comparables entre estos modelos y Bloom Calcium v6.3 en la información proporcionada. La principal ventaja diferencial de Bloom Calcium es la combinación de contexto de 32k con cuantización Q4_K_M y caché KV `q4_0`, mientras que su principal desventaja frente a Mistral es la licencia Gemma, más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Tracción muy baja: 696 descargas y 1 like en el momento de la consulta, lo que reduce la validación comunitaria y la reproducibilidad de los resultados.
- Benchmarks no reproducibles de forma directa: el 77,4% en MATH-500 depende del pipeline `/nsometic` (Deep-Path + Cryo-Verify), no incluido en el archivo GGUF; en modo single-pass el rendimiento será inferior y no cuantificado.
- Ausencia de datos de entrenamiento: no se documenta el dataset, el número de tokens ni las técnicas de alineación, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinación: inherente a los modelos de 12B sin verificación externa; el autor lo mitiga con su pipeline, pero el GGUF desnudo no lo incorpora.
- Cobertura lingüística limitada a cuatro idiomas (de, en, fr, es); no se garantiza un rendimiento adecuado en otros idiomas, incluido el catalán, el gallego o el euskera.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y una política de usos prohibidos; no es una licencia de código abierto permisiva como Apache 2.0 o MIT.
- Única cuantización publicada (Q4_K_M): no hay variantes Q5, Q6, Q8 ni de menor precisión, lo que limita el ajuste fino del equilibrio calidad/VRAM.
- Ecosistema complementario propietario: el embedder ONNX, ChromaDB y el enrutador de razonamiento no forman parte del repo; su disponibilidad y mantenimiento no están garantizados.
- Model card en estado "update in progress" hacia Bloom Calcium 1.1, lo que sugiere posibles cambios próximos en el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Insometic/Bloom-Calcium-12B-v6.3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- llama.cpp (repositorio de referencia para GGUF): https://github.com/ggerganov/llama.cpp
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
