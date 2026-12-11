# Hoedhud/GNNM_tiny_01

## Resumen
GNNM-Tiny-01 (identificador interno `GNNM-Tiny-01-GK-v1.0-20M`) es un checkpoint experimental de un transformer decoder-only bilingue (indonesio e ingles) desarrollado por el autor Hoedhud dentro del proyecto GajahMada AI. Se trata de un modelo de escala minima, con 984.192 parametros exactos, construido desde cero con una arquitectura propia (`GNNMTransformer`: Pre-Norm RMSNorm, RoPE, atencion multi-cabeza y SwiGLU) y un tokenizador BPE a nivel de byte nativo.

El modelo no pretende ser un oraculo factual autonomo: segun su model card, esta disenado para operar en produccion detras de los sistemas GajahMada U-UAAE y Hybrid RAG / AWI. Su relevancia es fundamentalmente didactica y de investigacion: demuestra el ciclo completo de entrenamiento, evaluacion y despliegue de un modelo desde cero con un presupuesto computacional minimo (pesos de 4,3 MB en FP32).

El checkpoint acumula 20.138.391 tokens de entrenamiento y reporta una mejora de perplejidad de 39x en su benchmark interno (de 594,274 a 15,216), aunque la precision global generativa apenas alcanza el 2,86%. Es, por tanto, un artefacto de investigacion mas que una herramienta de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`GNNMTransformer`): Pre-Norm RMSNorm, RoPE, MHA, SwiGLU, embeddings atados |
| Parametros totales | 984.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq_len = 256`) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, FP32, 4,3 MB) |

Dimensiones internas: `d_model = 128`, `n_layers = 4`, `n_heads = 4`, `d_ff = 384`, `vocab_size = 1.024`.

## Arquitectura y entrenamiento
El modelo emplea una pila de 4 capas transformer decoder-only con normalizacion previa mediante RMSNorm, codificacion posicional rotatoria (RoPE), atencion multi-cabeza con 4 cabezas sobre una dimension de 128 y capa feed-forward SwiGLU de dimension 384. Los embeddings de entrada y salida estan atados (tied embeddings), lo que reduce el recuento de parametros. El tokenizador es un BPE a nivel de byte nativo (`GNNMBPETokenizer`) con un vocabulario de solo 1.024 tokens.

El entrenamiento acumula 20.138.391 tokens (global_step = 9.677) sobre una mezcla compuesta por Wikipedia en indonesio (`20231101.id`, 65%), Wikipedia en ingles (`20231101.en`, 20%) y un corpus curado propio de GajahMada (15%). La model card no menciona fases de RLHF, DPO ni ajuste por instrucciones; el objetivo declarado es modelado de lenguaje autorregresivo con evaluacion en un benchmark de conocimiento general de 1.000 preguntas (`GK Benchmark v1.1`). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto autorregresiva bilingue (indonesio e ingles) en contextos de hasta 256 tokens.
- Modelado de lenguaje basico y continuacion de texto sobre temas de conocimiento general presentes en Wikipedia.
- Tokenizacion BPE a nivel de byte, lo que evita tokens fuera de vocabulario (OOV) a costa de secuencias mas largas.
- Integracion con el runtime nativo de GajahMada (`BumbleCoreInferenceRuntime`) y con la API alojada `gnnm-bumblecore-20m` (`/v1/chat/completions`, `/v1/models`).
- Soporte de autenticacion mediante claves Bearer (`gm_live_*` / `gm_test_*`) con restriccion opcional por clave (`allowed_models`), limitacion de tasa y medicion de uso.
- No dispone de tool calling, function calling, modo de razonamiento extendido (etiquetas think), vision, audio ni capacidades de agente multi-paso documentadas.

## Casos de uso
- Docencia y divulgacion de arquitecturas transformer: el modelo permite recorrer el pipeline completo (tokenizador, entrenamiento, evaluacion, inferencia) en CPU en segundos, con un codigo base publico en GitHub.
- Pruebas de integracion del runtime GajahMada: util para validar el flujo `download_hf_checkpoint` + `BumbleCoreInferenceRuntime` antes de desplegar los checkpoints mayores (`gnnm-bumblecore-12m`, `gnnm-bumblecore-300m`).
- Verificacion de aislamiento de credenciales: sirve para comprobar la separacion de variables de entorno (`GAJAHMADA_INFERENCE_URL_20M`, `GAJAHMADA_INFERENCE_KEY_20M`) en entornos de desarrollo.
- Generacion de texto de relleno o sintetico en indonesio e ingles para pruebas de carga de APIs y pipelines de datos, dado su bajo coste de inferencia.
- Investigacion sobre tokenizadores BPE de vocabulario reducido (1.024 tokens) y su efecto en la perplejidad sobre corpus bilingues.
- Reproducibilidad de experimentos a pequena escala: el hash SHA-256 publicado de pesos y tokenizador permite verificar artefactos en pipelines de integridad.
- Base para experimentos de destilacion o inicializacion de modelos mayores dentro de la misma familia GajahMada.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre `GK Benchmark v1.1` (1.000 preguntas, inferencia sobre el checkpoint real):

| Metrica | Antes | Despues |
|---|---|---|
| Perdida de validacion | 6,08944 | 1,39521 |
| Perplejidad de validacion | no disponible | 4,036 (mejor) |
| `benchmark_ce_loss` | 6,38734 | 2,72233 |
| `benchmark_perplexity` | 594,274 | 15,216 |
| Precision global (generativa) | 0,00 % | 2,86 % |
| Precision en conocimiento estatico | no disponible | 20,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 100 MB en FP32 (pesos de 4,3 MB mas estados de activacion y cache KV para 256 tokens); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; el modelo esta pensado para CPU (`device="cpu"` en el ejemplo oficial). Cualquier GPU moderna (RTX 3060 o superior, A100, H100) lo ejecuta sin cuello de botella.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: runtime nativo `BumbleCoreInferenceRuntime` de GajahMada AI; API alojada `gnnm-bumblecore-20m`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de rendimiento comparables de modelos de la misma categoria (transformers decoder-only de menos de 1 millon de parametros con tokenizador propio) en la informacion proporcionada. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| GNNM-Tiny-01 | 984.192 | 256 | id, en | Apache 2.0 |
| GNNM-BumbleCore-12M (misma familia) | no disponible | no disponible | no disponible | no disponible |
| GNNM-BumbleCore-300M (misma familia) | no disponible | no disponible | no disponible | no disponible |

Los modelos de la familia GajahMada se citan en la model card como checkpoints superiores del mismo ecosistema, pero no se publican sus especificaciones completas ni resultados comparativos.

## Limitaciones y advertencias
- Precision generativa muy baja (2,86 % global, 20,0 % en conocimiento estatico): no es apto como fuente factual ni como asistente autonomo.
- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Vocabulario de 1.024 tokens: las secuencias se alargan de forma notable y el coste por token efectivo aumenta frente a tokenizadores estandar.
- Entrenamiento limitado a 20,1 millones de tokens, ordenes de magnitud por debajo de los modelos de produccion; alta propension a alucinacion y a generar texto incoherente fuera de los dominios vistos.
- Sesgos potenciales heredados de Wikipedia en indonesio e ingles y del corpus curado del autor; no se documenta ninguna evaluacion de sesgo.
- Cobertura linguistica restringida a indonesio e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- La model card indica explicitamente que el modelo debe operar detras de GajahMada U-UAAE + Hybrid RAG / AWI en produccion; su uso aislado no esta recomendado.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias sobre el comportamiento del modelo.
- Estado experimental y activo: el checkpoint puede cambiar; conviene fijar la version por hash SHA-256 (`7e5bc2ea...`) en entornos reproducibles.
- El repositorio de Hugging Face figura con un tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar alojados directamente o requieren el flujo de descarga del runtime nativo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_tiny_01
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
