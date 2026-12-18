# lonestar108/TinyLlama-1.1B-Chat-Primorial-MX-W4A4

## Resumen

TinyLlama-1.1B-Chat-Primorial-MX-W4A4 es un checkpoint cuantizado en INT4 (W4A4, es decir, pesos y activaciones en 4 bits) del modelo TinyLlama-1.1B-Chat-v1.0, publicado por el usuario lonestar108 en Hugging Face. La cuantizacion se ha realizado con la herramienta de codigo abierto SurfaceOS (primorial-llm) de Primorial Systems, aplicando una tecnica propietaria de microscaling por grupos de 32 elementos y un calibrado offline de las matrices Q/K de RoPE en 22 capas, sin ningun paso de entrenamiento o ajuste fino (zero-shot, 0 gradient steps).

El modelo conserva la arquitectura transformer decoder-only de TinyLlama (1.1B parametros, contexto de 2048 tokens, licencia Apache 2.0) y reduce el tamano fisico del checkpoint de 2098.2 MB en FP16 a 770.7 MB (factor 2.72x), con un coste computacional de 32 BOPs/MAC frente a 256 BOPs/MAC en FP16 (reduccion de 8x). Segun la model card, mantiene una perplejidad de 13.150 en wikitext-2-raw-v1 frente a 12.798 del modelo original en FP16, lo que supone una degradacion moderada pero controlada.

Su relevancia radica en que demuestra que es posible cuantizar a 4 bits pesos y activaciones sin colapso numerico mediante microscaling y transformaciones gauge offline, algo que las tecnicas ingenuas (per-tensor W4A4 o SmoothQuant con alpha=0.5) no consiguen. Es un caso de estudio util para investigadores interesados en cuantizacion extrema de LLMs pequenos y en despliegue en hardware con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), con RoPE y GQA; pesos y activaciones INT4 con microscaling por grupos de 32 |
| Parametros totales | 646.278.144 (metadatos del Hub); el modelo base TinyLlama-1.1B-Chat tiene ~1.1B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base TinyLlama usa 2048 tokens) |
| Tipos de cuantizacion | W4A4 (INT4 x INT4), pesos empaquetados 2 nibbles por byte en uint8, microscales FP16 por grupo de 32, calibrado offline de Q/K en 22 capas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tensores INT4 empaquetados en uint8 + microscales FP16); requiere trust_remote_code |

## Arquitectura y entrenamiento

El checkpoint parte de TinyLlama/TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de tipo Llama con atencion por grupos (GQA) y embeddings rotacionales (RoPE). La cuantizacion se aplica en modo zero-shot: no hay pasos de gradiente ni ajuste fino posterior, sino una transformacion offline de los pesos y de las activaciones para adaptarlos a rejillas INT4. Los pesos se almacenan empaquetados en tensores uint8 (dos valores INT4 por byte) acompanados de microscales FP16 por grupo de 32 elementos, lo que permite representar rangos dinamicos amplios sin perder precision.

La innovacion tecnica principal es la combinacion de microscaling primorial con un calibrado gauge offline de las matrices Q y K en 22 capas, que conmuta con RoPE y se pliega en los pesos sin coste adicional en tiempo de ejecucion. Segun la model card, esto permite absorber outliers de activacion medidos de hasta 4062.4x sin que la rejilla de 4 bits desborde, a diferencia de SmoothQuant con alpha=0.5 (perplejidad 313.34) o la cuantizacion per-tensor ingenua (perplejidad 185.512,2). El coste computacional resultante es de 32 BOPs/MAC (una rebanada INT4 de peso por dos rebanadas INT4 de activacion causal delta-sigma), frente a 256 BOPs/MAC en FP16 y 64 BOPs/MAC en W8A8.

## Capacidades

- Generacion de texto conversacional en ingles (heredada de TinyLlama-1.1B-Chat-v1.0), con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1.1B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas breves.
- Capacidad multilingue muy limitada (el modelo base esta orientado al ingles; no se declaran idiomas soportados).
- No se declara soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se declara soporte de vision ni audio.
- Inferencia en modo zero-shot con pesos INT4 y activaciones INT4, sin kernels C++ personalizados: se carga con `transformers` estandar usando `trust_remote_code=True`.
- La model card menciona recall de KV en INT4 de 96.7% en una prueba multi-needle, lo que indica que el checkpoint conserva capacidad de recuperacion de contexto largo a pesar de la cuantizacion.

## Casos de uso

- Despliegue en dispositivos con memoria muy limitada: con 770.7 MB de checkpoint en disco, el modelo cabe en GPUs de consumo de 4 GB o incluso en CPU con RAM moderada, lo que permite ejecutar un chatbot local en portatiles o sistemas embebidos sin GPU dedicada.
- Prototipado rapido de asistentes conversacionales: al cargarse directamente con `transformers` y `trust_remote_code=True`, sirve para validar pipelines de chat multi-turno con la plantilla de TinyLlama antes de escalar a modelos mayores.
- Investigacion en cuantizacion extrema: el checkpoint es un punto de referencia reproducible (via `primorial-llm export-hf`) para comparar tecnicas W4A4 y medir el impacto de microscaling y del calibrado gauge en perplejidad y recall de KV.
- Generacion de texto de bajo coste en entornos de CI/CD o servidores sin acelerador: al no requerir kernels personalizados, puede integrarse en scripts de procesamiento por lotes de documentos o resumenes breves donde el throughput no es critico.
- Educacion y demostraciones de tecnicas de compresion: la model card incluye tablas comparativas con variantes rotas (per-tensor, SmoothQuant) que resultan utiles para explicar por que la cuantizacion ingenua falla en 4 bits.
- Evaluacion de robustez de activaciones con outliers: el modelo permite reproducir experimentos sobre outliers de activacion (hasta 4062.4x) y su efecto en la rejilla INT4, util para disenar metodos de cuantizacion mas robustos.
- Asistente de texto corto en ingles para tareas acotadas (preguntas frecuentes, generacion de snippets, completado de plantillas) donde el tamano de 1.1B es suficiente y el ahorro de memoria es prioritario.

## Benchmarks y rendimiento

Los datos publicados en la model card se centran en perplejidad y fidelidad de la cuantizacion, no en benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen).

| Variante (0 pasos de gradiente) | Tamano en disco / RAM | BOPs/MAC | PPL wikitext-2-raw-v1 | Top-1 en held-out | Recall KV INT4 multi-needle |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0 FP16 (sin tocar) | 2098.2 MB (1.00x) | 256 | 12.798 | 100.0% | 100.0% (KV FP16) |
| W4A4 per-tensor ingenua | 712.2 MB (2.95x) | 16 | 185.512,2 (rota) | 0.0% | 0.0% (KV INT4 per-tensor) |
| SmoothQuant (alpha=0.5) W4A4 | 713.7 MB (2.94x) | 16 | 313.34 (rota) | 16.2% | 0.0% (KV INT4 sin plegar) |
| Primorial MX-W4A4 + Q/K Gauge (este repo) | 770.7 MB (2.72x) | 32 (8.0x menos) | 13.150 | 90.7% | 96.7% (KV 3.78x mas pequena) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.8-1.2 GB para los pesos en INT4 empaquetado, mas la memoria de activaciones y cache KV (que segun la model card se reduce 3.78x respecto a FP16). En la practica, cabe en GPUs consumer de 4 GB o superiores.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660, etc.); tambien funciona en A100, H100 o T4 sin aprovechar su capacidad, ya que el modelo es muy pequeno.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU con 2-4 GB de RAM libre.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo documentado en la model card); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados, aunque no se detalla configuracion. No se menciona soporte explicito de llama.cpp, Ollama ni vLLM para este formato INT4 empaquetado con codigo personalizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste de 32 BOPs/MAC frente a 256 en FP16 sugiere una reduccion teorica de operaciones de 8x, pero sin kernels optimizados el beneficio real dependera del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-Primorial-MX-W4A4 (este repo) | 646M en metadatos Hub (~1.1B base) | No disponible (base: 2048) | W4A4 INT4 + microscaling | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 (base) | ~1.1B | 2048 | FP16/BF16 | Apache 2.0 | Hugging Face, muy popular |
| SmoothQuant W4A4 de TinyLlama (variante citada en la card) | ~1.1B | 2048 | W4A4 INT4 sin microscaling | Apache 2.0 | No es un repo publico identificado; solo datos en la card |
| W4A4 per-tensor de TinyLlama (variante citada en la card) | ~1.1B | 2048 | W4A4 INT4 per-tensor | Apache 2.0 | No es un repo publico identificado; solo datos en la card |

La comparativa con modelos de la misma categoria (LLMs de ~1B en 4 bits) se limita a las variantes reportadas en la propia model card, ya que no se han proporcionado datos de otros repositorios comparables. Frente al modelo base FP16, este checkpoint reduce el tamano 2.72x y las operaciones 8x a cambio de una degradacion de perplejidad de 12.798 a 13.150 y un Top-1 del 90.7% frente al 100%.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de TinyLlama-1.1B-Chat-v1.0, entrenado principalmente con datos en ingles; no se documenta ningun analisis de sesgo especifico para este checkpoint.
- Riesgo de alucinacion: elevado para un modelo de 1.1B parametros; la cuantizacion a 4 bits puede incrementar ligeramente la tasa de errores factuales (Top-1 del 90.7% frente al 100% en held-out).
- Limitaciones de contexto e idioma: no se declaran idiomas soportados; el modelo base esta orientado al ingles y su ventana de contexto es de 2048 tokens. La cuantizacion de la cache KV a INT4 puede degradar el recall en contextos muy largos (96.7% en la prueba multi-needle reportada).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el codigo personalizado cargado con `trust_remote_code=True` debe auditarse antes de usarlo en produccion.
- Caveats para produccion: el checkpoint requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; no se documenta soporte de vLLM, llama.cpp u Ollama para el formato INT4 empaquetado; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria; la fecha de creacion (2026-12-18) y la ausencia de benchmarks estandar limitan la confianza en su rendimiento fuera de las metricas de perplejidad reportadas.
- La cuantizacion W4A4 sin kernels optimizados puede no ofrecer la aceleracion teorica de 8x en BOPs en todos los backends; el rendimiento real dependera de la implementacion de `transformers` y del hardware.

## Enlaces

- Hugging Face: https://huggingface.co/lonestar108/TinyLlama-1.1B-Chat-Primorial-MX-W4A4
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio SurfaceOS (primorial-llm): https://github.com/primorial-systems/surfaceos
