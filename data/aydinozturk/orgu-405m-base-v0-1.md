# aydinozturk/Orgu-405M-Base-v0.1

## Resumen

Örgü-405M Base v0.1 es un modelo de lenguaje causal en turco, desarrollado por el usuario aydinozturk, entrenado desde cero sobre un corpus de texto turco. Se trata de un checkpoint temprano de la fase de preentrenamiento: el modelo ha procesado únicamente el 17,3 % de los 9.140 millones de tokens previstos en el plan de entrenamiento (1.580.466.176 tokens efectivos). No ha recibido ajuste por instrucciones ni entrenamiento de tool calling, por lo que su función es la continuación de texto, no el diálogo estructurado.

Con 405.387.520 parámetros, el modelo emplea la arquitectura `LlamaForCausalLM` con atención por grupos (GQA), RoPE, RMSNorm y SwiGLU, y un tokenizador propio denominado Örgü-88K v2 con un vocabulario de 88.000 entradas. Su longitud de contexto máxima es de 2.048 tokens. Es relevante como ejemplo de entrenamiento lingüístico desde cero para una lengua de recursos medios como el turco, con licencia MIT y pesos en BF16/Safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (transformer causal decoder-only) con GQA, RoPE, RMSNorm y SwiGLU |
| Parametros totales | 405.387.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | BF16 en los pesos publicados; existe version GGUF en repositorio separado |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (810.793.720 bytes en BF16) |

Datos adicionales de configuracion: `num_hidden_layers` 18, `hidden_size` 1280, `intermediate_size` 3168, `num_attention_heads` 20, `num_key_value_heads` 5, `vocab_size` 88000, `tie_word_embeddings` true, `bos_token_id` 87997, `eos_token_id` 87998, `pad_token_id` 87999.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de un transformer decoder-only de la familia Llama: 18 capas con atencion causal por grupos (20 cabezas de consulta y 5 de clave/valor), codificacion posicional rotatoria (RoPE), normalizacion RMSNorm y activacion SwiGLU en el bloque feed-forward. Los embeddings de entrada y de salida estan atados (`tie_word_embeddings`). El tokenizador Örgü-88K v2 es propio y no es compatible con el `AutoTokenizer` estandar, lo que obliga a usar el codigo del repositorio `orgu-llm` para la tokenizacion.

El entrenamiento parte de pesos aleatorios (no se inicializa desde Bilge ni desde Llama). El corpus proviene de cuatro conjuntos de BİLGEM: Wiki-Tr-Plus, Synthetic-Web, Synthetic-Math y Synthetic-Stories; tras filtrado y separacion, 14.314.668 textos entraron en el pool de entrenamiento. Se usaron 12.058 pasos con 131.072 tokens por paso, totalizando 1.580.466.176 tokens, con optimizador AdamW. El entrenamiento se detuvo al alcanzar un limite de tiempo, de ahi que solo se haya consumido el 17,3 % del plan de 9.140 millones de tokens. No hubo RLHF, DPO ni instruccion tuning.

## Capacidades

- Generacion de texto por continuacion de prompt en turco, con el modelo base sin ajuste conversacional.
- Modelado de lenguaje autoregresivo con ventana de 2.048 tokens.
- Capacidad multilingue limitada al turco: el vocabulario y el corpus son exclusivamente turcos.
- No soporta tool calling ni function calling (explicitamente indicado en la model card).
- No soporta modo de razonamiento ni etiquetas think.
- No soporta vision ni audio: esta version es solo texto.
- No dispone de instruccion tuning, por lo que las respuestas a formato pregunta-respuesta pueden desviarse del tema o entrar en repeticiones.
- El servidor vLLM incluido expone endpoints `/v1/completions` y `/v1/chat/completions` con streaming SSE, pero el chat se implementa mediante una conversion simple a formato pregunta-respuesta turco, no mediante un ajuste real de chat.

## Casos de uso

- Generacion de texto creativo en turco: continuacion de relatos, cuentos o parrafos narrativos aprovechando el corpus de Synthetic-Stories; adecuado para prototipos de escritura asistida en turco con prompts cortos.
- Experimentacion academica en preentrenamiento linguistico: el modelo sirve como referencia reproducible de un transformer de ~405M entrenado desde cero para turco, con codigo de entrenamiento publico en `orgu-llm`.
- Investigacion de tokenizadores: al usar el tokenizador propio Örgü-88K v2, permite evaluar el impacto de un vocabulario de 88.000 entradas en tareas morfologicas del turco (sufijos posesivos y de caso), donde la model card reporta 24/24 aciertos en pruebas manuales.
- Evaluacion de tecnicas de inferencia en CPU: el repositorio incluye instrucciones para vLLM en CPU x86_64 con AVX2, util para medir latencia y throughput en entornos sin GPU.
- Base para ajuste posterior (fine-tuning): al ser un checkpoint base con licencia MIT, puede servir como punto de partida para SFT o DPO en turco en proyectos con recursos limitados.
- Pruebas de pipelines de servicio compatibles con OpenAI: el endpoint `/v1/chat/completions` con streaming permite integrar el modelo en herramientas cliente tipo Unsloth Studio o cualquier cliente OpenAI-compatible para validar infraestructura antes de usar modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation loss (muestra fija de 262.144 tokens) | de 11,6384 a 2,4879 nats/token |
| BPB medio en 4.897 textos de prueba de cinco dominios | 1,5574 |
| Pruebas manuales de sufijos posesivos y de caso (24 ejemplos cada una) | 24/24 con la opcion esperada mas probable |
| Coherencia de persona a larga distancia | 12/24 |
| Seguimiento de color | 13/24 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,81 GB de pesos mas la cache KV; con 2.048 tokens de contexto y GQA (5 cabezas KV), la cache es pequena, por lo que el total ronda 1-1,5 GB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs con 4 GB o menos en BF16; en GGUF cuantizado cabe en menos de 1 GB.
- GPU recomendadas para produccion: no requiere GPUs de centro de datos; A100 o H100 son innecesarias y sobredimensionadas para este tamano.
- Opciones de despliegue: vLLM (con scripts `serve.py` y `requirements-vllm.txt` para CUDA y CPU), llama.cpp mediante el repositorio GGUF separado, y ejecucion directa con transformers y el codigo `orgu-llm`; tambien se menciona MLX para Apple Silicon.
- En CPU: el repositorio documenta ejecucion con vLLM en Linux x86_64 con AVX2, `ORGU_DTYPE=float32`, `VLLM_CPU_KVCACHE_SPACE=1` y 8 hilos OpenMP.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Örgü-405M Base v0.1 | 405M | 2.048 | turco | MIT | Checkpoint temprano (17,3 % del plan), tokenizador propio de 88K |
| Llama 3.2 1B | ~1.240M | 128K | multilingue | Llama 3.2 Community License | Base multilingue con contexto mucho mayor y ajuste posterior |
| Qwen2.5 0.5B | ~494M | 32K | multilingue | Apache 2.0 | Tamano comparable, contexto 16 veces mayor y soporte de chat |
| SmolLM2 360M | ~360M | 8K | ingles principalmente | Apache 2.0 | Tamano similar, orientado a ingles |

La comparativa es aproximada: no se dispone de resultados de benchmarks comunes entre estos modelos y Örgü-405M en la informacion proporcionada. Örgü destaca por ser especifico de turco y por su licencia MIT permisiva, pero su contexto (2.048) y su estado de entrenamiento (checkpoint temprano sin SFT) lo sitúan por debajo de alternativas como Qwen2.5 0.5B o Llama 3.2 1B en capacidades generales.

## Limitaciones y advertencias

- Checkpoint temprano: solo ha visto el 17,3 % del plan de tokens, por lo que la calidad del lenguaje es limitada y el entrenamiento se detuvo por limite de tiempo, no por convergencia.
- Sin instruccion tuning: las respuestas a preguntas directas pueden desviarse del tema o entrar en bucles de repeticion; no debe usarse como asistente conversacional sin ajuste previo.
- Riesgo de alucinacion alto: al ser un modelo base de 405M con entrenamiento parcial, la generacion de hechos es poco fiable.
- Contexto muy corto (2.048 tokens) y restriccion adicional del servidor: `BOS + prompt + max_tokens` no debe superar 2.048 tokens.
- Solo turco: no hay soporte multilingue; el vocabulario de 88.000 entradas esta orientado al turco.
- Tokenizador no estandar: no funciona con `AutoTokenizer`; requiere el codigo de `orgu-llm` o el repositorio GGUF especifico, lo que complica la integracion en pipelines genericos.
- Sin tool calling, sin vision, sin audio y sin modo de razonamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias; el modelo se distribuye como experimental.
- El ejemplo de chat en Unsloth Studio muestra respuestas que pueden contener informacion erronea, segun advierte la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1
- Version GGUF: https://huggingface.co/aydinozturk/Orgu-405M-Base-v0.1-GGUF
- Codigo de entrenamiento: https://github.com/aydinozturk/orgu-llm/tree/main/lm/pretrain
- Repositorio principal: https://github.com/aydinozturk/orgu-llm
- Pruebas en turco: https://github.com/aydinozturk/orgu-llm/blob/main/results/Turkce-Test.md
- Investigacion del tokenizador: https://github.com/aydinozturk/turkce-tokenizer/tree/main/v2
- Conjuntos de datos: BILGEM-AI/BILGE-Wiki-Tr-Plus, BILGEM-AI/BILGE-Synthetic-Math, BILGEM-AI/BILGE-Synthetic-Stories, BILGEM-AI/BILGE-Synthetic-Web (en Hugging Face)
