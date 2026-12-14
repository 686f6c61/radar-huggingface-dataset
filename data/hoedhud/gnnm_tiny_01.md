# Hoedhud/GNNM_tiny_01

## Resumen

GNNM-Tiny-01 (identificador interno `GNNM-Tiny-01-GK-v1.1`, API alojada `gnnm-bumblecore-20m`) es un transformer decoder-only bilingüe (indonesio e inglés) desarrollado por el autor independiente Hoedhud dentro del proyecto GajahMada AI. Se trata de un modelo extremadamente compacto, con tan solo 984.192 parámetros, construido desde cero y orientado a servir como pieza de infraestructura para un pipeline propio de generación aumentada por recuperación (RAG) y no como un oráculo factual autónomo.

El modelo emplea una arquitectura transformer pre-norm con RMSNorm, codificación posicional rotatoria (RoPE), atención multi-cabeza y activaciones SwiGLU, junto con un tokenizador BPE a nivel de byte nativo de vocabulario 1.024. Su ventana de contexto es de 256 tokens y su tamaño de pesos es de apenas 3,95 MB en FP32, lo que lo sitúa en la categoría de modelos de juguete o experimentales más que en la de modelos de producción generalistas.

Su relevancia es fundamentalmente didáctica y de investigación: permite estudiar el ciclo completo de preentrenamiento, fine-tuning supervisado y evaluación sobre un modelo que cabe en cualquier dispositivo, con métricas publicadas de pérdida y perplejidad. La model card advierte explícitamente de que se trata de un checkpoint experimental y que en producción permanece condicionado a los sistemas de autenticación y RAG del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm: RMSNorm + RoPE + MHA + SwiGLU |
| Parametros totales | 984.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, FP32); tokenizador BPE nativo |
| Dimension del modelo (d_model) | 128 |
| Numero de capas | 4 |
| Cabezas de atencion | 4 |
| Dimension feed-forward (d_ff) | 384 |
| Vocabulario | 1.024 (BPE a nivel de byte) |
| Embeddings | atados (tied embeddings) |
| Tamano de pesos | 3,95 MB |
| Libreria | `gajahmada-gnnm` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo pre-norm, con normalización RMSNorm, codificación posicional rotatoria (RoPE), atención multi-cabeza (4 cabezas, d_model = 128) y capas feed-forward con activación SwiGLU (d_ff = 384). Consta de 4 capas y utiliza embeddings atados entre la entrada y la salida, con un tokenizador BPE a nivel de byte propio de vocabulario 1.024.

El entrenamiento se divide en dos fases. El checkpoint base v1.0 se preentrenó con 20.138.391 tokens (9.677 pasos globales), alcanzando una pérdida de validación de 1,39521 y una perplejidad de 4,036. Sobre esa base, la versión v1.1 aplicó 200 pasos de preentrenamiento continuado (CPT) con tasa de aprendizaje 8e-4 y 2.000 pasos de fine-tuning supervisado (SFT) con tasa 3e-4, sobre 1.610.249 tokens vistos (seq_len = 256, batch_size = 4, grad_accum = 2). La pérdida de validación en el split reservado pasó de 3,28444 a 2,6997 (perplejidad 14,875), y la pérdida de entrenamiento SFT bajó de 2,05618 a 1,19739. En total acumula 21.748.640 tokens. Los datos de preentrenamiento combinan `wikimedia/wikipedia` (65 % indonesio, 20 % inglés, licencia CC-BY-SA-4.0) con un corpus curado propio de GajahMada (15 %, Apache 2.0). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva bilingüe (indonesio e inglés) con contexto máximo de 256 tokens.
- Conocimiento general estático limitado, evaluado en el benchmark propio GK Benchmark v1.1.
- Respuesta a preguntas simples de conocimiento factual (por ejemplo, capitales) dentro de su ventana de contexto.
- Integración con el runtime de inferencia nativo `BumbleCoreInferenceRuntime` y con la API alojada `gnnm-bumblecore-20m` mediante endpoint compatible con `/v1/chat/completions`.
- Soporte de autenticación por clave Bearer (`gm_live_*` / `gm_test_*`) con restricción opcional de modelos por clave, limitación de tasa y medición de uso.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Docencia y experimentación con transformers: el modelo permite reproducir de principio a fin el ciclo de preentrenamiento, CPT y SFT en una sola GPU de consumo, con métricas de pérdida y perplejidad publicadas para comparar.
- Pruebas de infraestructura de inferencia: sirve para validar pipelines de despliegue (runtime nativo, API compatible con OpenAI) sin coste de cómputo significativo, dado su tamaño de 3,95 MB.
- Generación de texto de relleno o plantillas en indonesio e inglés: útil para prototipar interfaces de chat o completar textos cortos donde no se requiere precisión factual.
- Componente de un sistema RAG: la model card lo posiciona explícitamente como pieza condicionada a un pipeline de recuperación (Hybrid RAG / AWI), de modo que su función sería la de reformular o resumir contexto recuperado, no la de responder de memoria.
- Evaluación comparativa de tokenizadores: al incluir un tokenizador BPE a nivel de byte propio, permite estudiar el efecto del vocabulario reducido (1.024) en tareas bilingües indonesio-inglés.
- Pruebas de integración de API con metering y rate limiting: adecuado para validar sistemas de cuotas, claves por modelo y aislamiento de credenciales entre los distintos modelos del proyecto (`gnnm-bumblecore-12m`, `gnnm-bumblecore-20m`, `gnnm-bumblecore-300m`).

## Benchmarks y rendimiento

| Benchmark | Version | Metrica | Resultado |
|---|---|---|---|
| Validacion v1.0 (preentrenamiento) | v1.0 | val_loss | 1,39521 |
| Validacion v1.0 (preentrenamiento) | v1.0 | val_perplexity | 4,036 |
| Validacion v1.1 (held-out) | v1.1 | baseline_val_loss | 3,28444 |
| Validacion v1.1 (held-out) | v1.1 | best_val_loss | 2,6997 |
| Validacion v1.1 (held-out) | v1.1 | best_val_perplexity | 14,875 |
| GK Benchmark v1.1 (1.000 preguntas) | v1.1 | benchmark_ce_loss | 2,72233 (desde 6,38734) |
| GK Benchmark v1.1 (1.000 preguntas) | v1.1 | benchmark_perplexity | 15,216 (desde 594,274) |
| GK Benchmark v1.1 (1.000 preguntas) | v1.1 | overall_accuracy (generativa) | 2,86 % (desde 0,00 %) |
| GK Benchmark v1.1 (1.000 preguntas) | v1.1 | static_knowledge | 20,0 % |

No se han publicado resultados en benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (pesos de 3,95 MB más estados de activación y tokenizador); cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en todas; también en dispositivos de borde y entornos sin acelerador.
- Opciones de despliegue documentadas: runtime nativo `BumbleCoreInferenceRuntime` (librería `gajahmada-gnnm`) y API alojada `gnnm-bumblecore-20m` vía `POST /v1/chat/completions`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNNM-Tiny-01 | 984.192 | 256 | id, en | Apache 2.0 | Hugging Face + API alojada |
| Modelos tipo TinyStories / nanoGPT | ~1-10 M | variable (128-512) | mayoritariamente en | MIT / Apache en su mayoria | Hugging Face / GitHub |
| Modelos bilingües pequenos (p. ej. distilaciones de 100 M+) | >100 M | 512-2.048 | multilingue | variable | Hugging Face |

No se dispone de datos de rendimiento comparables publicados para alternativas del mismo tamano en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo declara un checkpoint activo de caracter experimental, no un oraculo factual autonomo.
- Precision muy baja en conocimiento estatico: 2,86 % de acierto generativo global y 20,0 % en conocimiento estatico segun su propio benchmark.
- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Vocabulario de 1.024 tokens: limita la eficiencia de codificacion y puede degradar la coherencia en textos largos o dominios especializados.
- Idiomas limitados a indonesio e ingles; no se documenta soporte de castellano.
- Riesgo elevado de alucinacion y de incoherencia gramatical derivado de su escala (menos de un millon de parametros).
- Sesgos: no se documenta ninguna evaluacion de sesgos; el corpus de Wikipedia puede introducir sesgos propios de la enciclopedia.
- Restricciones de licencia: los pesos y el codigo son Apache 2.0, pero parte de los datos de entrenamiento (Wikipedia) es CC-BY-SA-4.0, lo que puede condicionar la redistribucion de derivados si se reproducen fragmentos.
- En produccion queda condicionado a los sistemas de autenticacion U-UAAE y RAG/AWI del proyecto; el uso de la API alojada esta sujeto a planes, cuotas y limitacion de tasa.
- No se documenta soporte de tool calling, agentes multi-paso, vision ni audio, por lo que no es adecuado para tareas que los requieran.

## Enlaces

- Hugging Face: https://huggingface.co/Hoedhud/GNNM_tiny_01
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Dataset de preentrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- API alojada: modelo `gnnm-bumblecore-20m` (endpoint `POST /v1/chat/completions`, `GET /v1/models`) del portal de desarrolladores de GajahMada
- Documentacion de la libreria: no disponible
- Paper o blog tecnico: no disponible
