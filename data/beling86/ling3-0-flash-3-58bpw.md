# Beling86/Ling3.0-Flash-3.58BPW

## Resumen

Ling3.0-Flash-3.58BPW es una cuantizacion de precision mixta del modelo inclusionAI/Ling-3.0-flash, realizada por el usuario Beling86 mediante AutoRound 0.16.1 (SignRound) en formato `auto_round:auto_gptq`. El checkpoint resultante ocupa 51,9 GiB y promedia 3,58 bits por peso sobre todos los tensores (pesos empaquetados, escalas, puntos cero y partes en BF16), lo que permite servir un modelo MoE de 15.139.994.336 parametros totales en una unica GPU de 64+ GB con vLLM.

El modelo base es un MoE hibrido con atencion KDA (kernelized linear attention) y MLA, y la cuantizacion elimina la capa MTP (next-token-prediction). La relevancia de esta ficha esta en que documenta una receta de cuantizacion agresiva (expertos en W3A16/W4A16, atencion y MLP denso en W8A16, routers/embeddings/normas en BF16) con metricas de fidelidad frente a BF16 (KL media de 0,082 y acuerdo top-1 del 93,4%), ademas de dos parches necesarios para vLLM 0.32/0.33.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida `bailing_hybrid` (atencion KDA + MLA, expertos enrutados) |
| Parametros totales | 15.139.994.336 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor usado en el ejemplo de `vllm serve`) |
| Tipos de cuantizacion | Precision mixta AutoRound: W3A16, W4A16, W8A16 con grupo 128 simetrico, mas componentes en BF16; 3,58 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato `auto_round:auto_gptq` (compatible con vLLM) |

## Arquitectura y entrenamiento

La arquitectura base es `bailing_hybrid`, un transformer MoE con dos mecanismos de atencion: KDA (atencion lineal con actualizacion de estado en host) y MLA (multi-head latent attention). La distribucion de precision del checkpoint cuantizado es la siguiente: los expertos enrutados de las capas 2, 3, 4, 5, 38, 39, 40 y 41 usan W4A16 (grupo 128, simetrico); los expertos enrutados de las otras 32 capas MoE usan W3A16 (grupo 128, simetrico); las proyecciones de atencion (KDA + MLA) y el MLP denso de las capas 0-1 usan W8A16 (grupo 128, simetrico), con la proyeccion `f_proj` de KDA mantenida en BF16; y routers, expertos compartidos, embeddings, LM head y normas se conservan en BF16.

La cuantizacion se genero con AutoRound 0.16.1 (algoritmo SignRound) en formato `auto_round:auto_gptq`. La capa MTP (next-token-prediction) fue eliminada, por lo que el checkpoint es solo de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Como innovacion tecnica destacable, el checkpoint incluye metricas de fidelidad frente a BF16 obtenidas con KL de vocabulario completo en modo teacher-forced sobre 24 ventanas de 1.024 tokens disjuntas del conjunto de calibracion.

## Capacidades

- Generacion de texto conversacional en modo chat (etiqueta `conversational` en el Hub).
- Razonamiento y matematicas: el checkpoint reporta acuerdo top-1 del 94,2% frente a BF16 en el dominio de matematicas.
- Generacion de codigo: acuerdo top-1 del 97,0% frente a BF16 en el dominio de codigo.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Compatible con vLLM para despliegue de alto rendimiento; los expertos de 2/3 bits se ejecutan en kernels Humming y las capas de 4/8 bits en Marlin.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el checkpoint es solo de texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener el historial completo de una sesion larga sin truncar.
- Generacion de codigo en produccion: con un acuerdo top-1 del 97,0% frente a BF16 en el dominio de codigo, es adecuado para asistentes de codigo y revision de parches donde la fidelidad de la cuantizacion es critica.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite resumir o extraer informacion de contratos, informes o bases de codigo completas en una sola pasada.
- Razonamiento matematico asistido: con un acuerdo top-1 del 94,2% en matematicas, sirve para tutoria y resolucion de problemas paso a paso.
- Despliegue en una unica GPU de 64+ GB: al ocupar 51,9 GiB, el checkpoint permite servir el modelo base en un solo acelerador (por ejemplo A100 80GB o H100 80GB) con vLLM, reduciendo el coste frente a servir el modelo en BF16.
- Evaluacion de tecnicas de cuantizacion: las metricas de fidelidad publicadas (KL media 0,082, mediana 0,0028, P99 1,15, acuerdo top-1 93,4%) lo convierten en un caso de referencia para comparar recetas de precision mixta en modelos MoE.
- Investigacion sobre atencion hibrida: al conservar KDA y MLA en W8A16 y exponer el codigo remoto `bailing_hybrid`, es util para estudiar el comportamiento de atencion lineal en modelos cuantizados.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 (KL de vocabulario completo en modo teacher-forced, 24 x 1.024 tokens, fuentes y splits disjuntos de la calibracion):

| Dominio | Posiciones | KL media | KL mediana | KL P99 | Acuerdo top-1 | PPL BF16 -> cuantizado |
|---|---:|---:|---:|---:|---:|---:|
| all | 24.552 | 0,082 | 0,0028 | 1,15 | 93,4% | 2,54 -> 2,51 |
| chat | 10.230 | 0,069 | 0,011 | 0,78 | 92,0% | 3,67 -> 3,56 |
| code | 5.115 | 0,082 | 0,00003 | 1,62 | 97,0% | 1,68 -> 1,64 |
| math | 5.115 | 0,094 | 0,0014 | 1,73 | 94,2% | 2,22 -> 2,21 |
| prose | 4.092 | 0,097 | 0,0068 | 1,07 | 91,4% | 2,02 -> 2,10 |

P99.9 KL de 7,42 y maximo de 21,7. Comparacion entre vLLM y el decodificador de referencia en las mismas ventanas: acuerdo top-1 del 84,8% y solapamiento top-20 del 78,2%.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~51,9 GiB de pesos en el checkpoint de 3,58 bits por peso, mas la cache KV correspondiente a la longitud de contexto configurada; el autor indica una unica GPU de 64+ GB.
- GPU recomendadas: A100 80GB, H100 80GB o cualquier acelerador con 64+ GB de memoria.
- Compatibilidad con GPU de consumo: no disponible; el checkpoint no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB.
- Opciones de despliegue: vLLM 0.32.0 / 0.33.0 (probado por el autor), con `--trust-remote-code --dtype bfloat16 --max-model-len 262144`. Los expertos de 2/3 bits usan kernels Humming y las capas de 4/8 bits usan Marlin.
- Parches necesarios en vLLM: el repositorio incluye `vllm-patch.py` (idempotente, con `--check` y `--revert`) que corrige dos errores de vLLM 0.32/0.33: (1) `quantization/inc/config_parser.py` solo lee el ancho de bits por capa de una capa MoE fusionada si el nombre de clase contiene `fusedmoe`, pero la clase ahora se llama `RoutedExperts`, por lo que todas las capas MoE caen al `bits: 4` global y se produce OOM en CUDA al construir el modelo (~63 GiB asignados para un checkpoint de 49,8 GiB); (2) `models/bailing_moe_v3.py` no registra `bailing_v3_kda_attention` mediante `eager_break_during_capture`, lo que provoca `cudaErrorStreamCaptureUnsupported` en `state_indices[~has_initial_state]`. Alternativa sin el parche 2: `--compilation-config '{"cudagraph_mode":"FULL_DECODE_ONLY"}'` o `--enforce-eager`.
- Requisito de configuracion: `config.json` debe contener `"model_type": "bailing_hybrid"` para que vLLM detecte MLA; las copias antiguas del checkpoint perdian la clave y fallaban en la primera capa MLA con el error "page size is not divisible by the maximum page size and cannot be padded".
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling3.0-Flash-3.58BPW (este) | 15.139.994.336 | 262.144 | Precision mixta AutoRound, 3,58 BPW, 51,9 GiB | no disponible | Hugging Face, 55 descargas |
| inclusionAI/Ling-3.0-flash (base) | no disponible | no disponible | BF16 (sin cuantizar) | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; las metricas de fidelidad miden la divergencia frente a BF16, no la veracidad del contenido.
- La cuantizacion introduce divergencia frente a BF16: acuerdo top-1 del 93,4% en general, 92,0% en chat, 91,4% en prosa y 94,2% en matematicas; el P99.9 de KL es 7,42 y el maximo 21,7, por lo que existen posiciones con divergencia notable.
- La comparacion vLLM frente al decodificador de referencia reduce el acuerdo top-1 al 84,8% y el solapamiento top-20 al 78,2%, lo que indica diferencias adicionales por la implementacion de inferencia.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada; debe verificarse antes de cualquier uso en produccion.
- La capa MTP fue eliminada, por lo que no se dispone de decodificacion especulativa nativa en este checkpoint.
- Requiere vLLM 0.32.0 o 0.33.0 con dos parches aplicados o las alternativas de compilacion indicadas; sin ellos el modelo falla al construirse o durante la captura de CUDA graphs.
- El `config.json` debe contener `"model_type": "bailing_hybrid"`; copias antiguas del checkpoint no lo incluyen y fallan en la primera capa MLA.
- El checkpoint es solo de texto; no soporta vision ni audio.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento multilingue.
- El numero de descargas (55) y de likes (0) es bajo, por lo que el checkpoint tiene poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Ling3.0-Flash-3.58BPW
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
