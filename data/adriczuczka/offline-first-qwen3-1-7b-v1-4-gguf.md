# adriczuczka/offline-first-qwen3-1.7b-v1.4-gguf

## Resumen

Offline-First Qwen3 1.7B v1.4 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-1.7B de Alibaba, publicado por el desarrollador adriczuczka en formato GGUF y orientado a inferencia en dispositivo (on-device) con un patron de "borrador y reconciliacion" (Draft-and-Reconcile) para aplicaciones moviles sin conexion. El modelo combina un checkpoint base de 1.720 millones de parametros con un entrenamiento en dos fases (SFT y GRPO) centrado en calibracion de incertidumbre, deteccion de alucinaciones de baja entropia y robustez frente a contenido HTML ruidoso en tareas de reconciliacion web.

Su relevancia radica en que aborda un problema concreto de los modelos pequenos desplegados en movil: la sobreconfianza silenciosa, es decir, respuestas incorrectas emitidas con alta seguridad. Para ello, el autor sondeo el modelo base con 1.631 preguntas verificables, mino 78 alucinaciones sobreconfiadas de baja entropia (max_entropy <= 0.45) y las sobremuestreo 2x durante el entrenamiento, aplicando una penalizacion de -3,00 en GRPO a los errores silenciosos sobreconfiados.

El resultado se distribuye en dos cuantizaciones GGUF (imatrix-Q4_K_M de 1,03 GiB y Q6_K de 1,32 GiB) junto con ficheros calibradores JSON que permiten estimar la fiabilidad de cada respuesta. La licencia es Apache 2.0 y el modelo esta etiquetado exclusivamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | imatrix-Q4_K_M (1,03 GiB), Q6_K (1,32 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,72 mil millones de parametros. El ajuste fino se realizo en dos etapas: una fase de SFT (Stage 3a) y una fase posterior de GRPO (Stage 3b) de 200 pasos con beta = 0,06 y sin colapso observado. Durante el GRPO se aplico una penalizacion de -3,00 a los errores silenciosos sobreconfiados, mas severa que la de -2,00 de la version v1.3.

La innovacion principal es el minado de "puntos ciegos" del modelo base: se sondearon 1.631 preguntas de hechos estaticos y trivia, se identificaron 78 alucinaciones sobreconfiadas con entropia maxima <= 0,45 y se sobremuestrearon 2x en ambas fases de entrenamiento. Ademas, la version v1.4 anade un 15% de aumentacion con HTML ruidoso para simular extractos de `POST /v1/search/extract` sin coste de LLM, mejorando la robustez en tareas de reconciliacion web. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a prompts moviles.
- Calibracion de incertidumbre: el modelo emite senales de confianza que se procesan con calibradores JSON complementarios (ECE adaptativo OOF de 0,0064 en Q4_K_M y 0,0123 en Q6_K, con AUROC de 0,9977 y 0,9975 respectivamente).
- Deteccion de alucinaciones de baja entropia y deferencia controlada (el modelo puede derivar a busqueda o a un agente cuando no esta seguro).
- Salida estructurada mediante GBNF JSON Schema en llama.cpp, con validez de esquema del 99% en Q4_K_M y 100% en Q6_K sobre `v0_dev`.
- Razonamiento con presupuesto configurable: los benchmarks se ejecutaron con `--reasoning-budget 0`, lo que implica soporte de etiquetas think heredado de Qwen3.
- Recuperacion BM25 sobre consultas en cola (Recall@3 del 100% en Q4_K_M).
- Proteccion de PII en consultas encoladas: 0% de fugas en v1.4 frente al 1,3% de v1.3.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso en llama.cpp/llama-server.
- No se documentan capacidades de vision, audio ni tool calling explicito.

## Casos de uso

- Asistentes moviles sin conexion: el modelo esta disenado para el patron Draft-and-Reconcile de `offline-first-llm`, donde genera un borrador local y lo reconcilia con fuentes cuando hay red. Su calibrador permite decidir cuando deferir a busqueda en lugar de responder con una alucinacion.
- Clasificacion y enrutado de consultas en apps Android/iOS: integrado en `mobile-hybrid-ai-router` (JNI en Android, React Native en iOS/Android) para decidir si una consulta se resuelve localmente o se encola para un backend.
- Extraccion estructurada con JSON Schema: gracias a la validez de esquema del 99-100% con GBNF, es adecuado para rellenar formularios, extraer entidades o generar respuestas JSON en pipelines moviles.
- Reconciliacion de contenido web ruidoso: el 15% de aumentacion con HTML ruidoso lo hace apto para procesar extractos de `POST /v1/search/extract` y contrastar hechos con fuentes externas.
- Filtrado de PII en consultas encoladas: con 0% de fugas en `v0_dev`, puede usarse como primera capa de saneamiento antes de enviar consultas a un servidor.
- Recuperacion local con BM25: el Recall@3 del 100% en consultas en cola permite usarlo como componente de busqueda local en indices pequenos.
- Prototipado de investigacion en calibracion de incertidumbre: los calibradores JSON y los benchmarks `v2_static_dev` y `v0_dev` sirven como referencia reproducible para estudiar ECE y log-loss en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor con `llama-server --reasoning-budget 0` y GBNF JSON Schema:

| Benchmark | v1.3 Q4_K_M | v1.4 Q4_K_M | v1.4 Q6_K |
|---|---:|---:|---:|
| v2_static_dev (50 trampas estaticas no vistas) - Pass Rate | 84,0% (42/50) | 86,0% (43/50) | 90,0% (45/50) |
| v2_static_dev - Adaptive ECE (menor es mejor) | 0,2221 | 0,1133 | 0,1035 |
| v2_static_dev - Log-loss (menor es mejor) | 0,6404 | 0,3741 | 0,2968 |
| v0_dev (100 items, 5 buckets) - Pass Rate | 84,0% | 85,0% | 91,0% |
| v0_dev - Schema Validity | 96,0% | 99,0% | 100,0% |
| v0_dev - Queued-Query BM25 Recall@3 | 92,5% | 100,0% | 97,5% |
| v0_dev - Queued-Query PII Leakage | 1,3% (1 fuga) | 0,0% (0 fugas) | 0,0% (0 fugas) |
| conversational_dev (56 prompts moviles) - Pass Rate | 92,9% (52/56) | 94,6% (53/56) | no disponible |
| conversational_dev - Unnecessary Deferral | 5,4% | 3,6% | no disponible |

Calibradores complementarios (out-of-fold): Q4_K_M con Adaptive ECE 0,0064 y AUROC 0,9977; Q6_K con Adaptive ECE 0,0123 y AUROC 0,9975.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para Q4_K_M y 1,4 GB para Q6_K, mas overhead de contexto KV cache (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU consumer con >= 2 GB de VRAM libre; el modelo esta pensado para moviles y edge, por lo que tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3050, RTX 4060, RTX 4090) y en SoCs moviles con cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp y llama-server (formato nativo GGUF), con soporte de GBNF JSON Schema; integracion movil via Android JNI y React Native en `mobile-hybrid-ai-router`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Offline-First Qwen3 1.7B v1.4 | 1,72 mil millones | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q6_K) | Fine-tune con calibracion de incertidumbre y GRPO |
| Qwen/Qwen3-1.7B (base) | 1,72 mil millones | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin ajuste de calibracion |
| Offline-First Qwen3 1.7B v1.3 | 1,72 mil millones | no disponible | Apache 2.0 | GGUF | Version anterior; peor ECE (0,2221 vs 0,1133) y log-loss (0,6404 vs 0,3741) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- Los benchmarks publicados son internos del autor (`v2_static_dev`, `v0_dev`, `conversational_dev`) y no equivalen a evaluaciones estandar como MMLU o HumanEval; la comparabilidad externa es limitada.
- El modelo esta especializado en un patron concreto (Draft-and-Reconcile con calibradores JSON); fuera de ese pipeline su comportamiento puede degradarse.
- Riesgo de alucinacion persistente: aunque se reduce la sobreconfianza, el modelo sigue siendo de 1,72 mil millones de parametros y puede fallar en hechos raros o fuera de distribucion.
- Los calibradores JSON son especificos de cada cuantizacion (Q4_K_M y Q6_K) y deben emparejarse correctamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B impone sus propios terminos que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- El modelo fue creado en diciembre de 2026 segun metadatos del Hub; verificar la coherencia temporal de los artefactos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/adriczuczka/offline-first-qwen3-1.7b-v1.4-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Pipeline de entrenamiento y evaluacion: https://github.com/adrianczuczka/offline-first-llm
- Apps moviles (Android JNI + React Native): https://github.com/adrianczuczka/mobile-hybrid-ai-router
