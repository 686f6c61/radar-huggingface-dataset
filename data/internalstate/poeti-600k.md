# internalstate/poeti-600k

## Resumen

Poeti (600K) es un modelo de lenguaje de 600.480 parámetros entrenado desde cero por Internal State, diseñado específicamente para generar poesía en inglés. Se trata de un decoder-only Transformer de apenas 1,20 MB en FP16, lo que lo convierte en un caso extremo de "tiny LM" orientado a un dominio único: la poesía. Su relevancia no reside en capacidades generales, sino en su enfoque de eficiencia radical: cabe en cualquier dispositivo, se ejecuta en CPU a más de 1.600 tokens por segundo y puede correr íntegramente en un navegador sin servidor.

El modelo fue entrenado sobre un corpus de 9.051 poemas en inglés (más 774 de validación), combinando 118 poemas de dominio público y versos modernos destilados de Qwen2.5-32B-Instruct. Su vocabulario es de solo 1.024 tokens mediante un tokenizador BPE personalizado, y su ventana de contexto es de 256 tokens. Es un proyecto de nicho, con licencia Apache 2.0, orientado a experimentación con modelos diminutos y generación poética local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (5 capas, d_model=96, n_head=4, d_ff=220, RoPE, RMSNorm, SwiGLU, embeddings atados, sin sesgos) |
| Parametros totales | 600.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entrada truncada a 48 tokens en decodificación) |
| Tipos de cuantizacion | FP32 (safetensors, 2,41 MB), FP16 (binario, 1,20 MB), INT8 por fila (referencia de exportación, 626 KB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), binario FP16 y binario INT8 |

## Arquitectura y entrenamiento

Poeti es un Transformer decoder-only de 5 capas con dimensión de modelo 96, 4 cabezas de atención, dimensión feed-forward de 220 y vocabulario de 1.024 tokens. Emplea RoPE, RMSNorm, activación SwiGLU, embeddings atados y elimina todos los términos de sesgo. El tokenizador es un ByteLevel BPE personalizado con tokens especiales `<|bos|>`, `<|eos|>`, `<|pad|>`, `<|reply|>` y `<|user|>`.

El entrenamiento se realizó en una sola pasada con regularización (`dropout=0.10`, `weight_decay=0.10`, `label_smoothing=0.01`), enmascaramiento de pérdida solo en la respuesta y sin SFT apilado. El corpus consta de 9.051 poemas en inglés (1,43 MB de texto poético) y 774 de validación, incluyendo 118 poemas de dominio público (66 de entrenamiento, 52 de validación) y versos modernos destilados de Qwen2.5-32B-Instruct. La decodificación usa `temperature=0.58`, `min_p=0.12`, `top_k=28` y penalización de repetición de 1,16, con un guardia de sufijos BPE (`co`+`ck`) en los decodificadores JS y CLI.

## Capacidades

- Generación de poesía en inglés: versos de cuatro líneas con cadencia y rima ligera, en temas como duelo, familia, naturaleza, amor y memoria.
- Respuestas poéticas a entradas conversacionales: el modelo responde con versos a preguntas simples sobre sí mismo o sobre temas cotidianos.
- Respuestas poéticas a entradas factuales o matemáticas: el corpus incluye "respuestas poéticas humildes" a hechos, matemáticas y código.
- Finalización limpia de estrofas: 100% de finalizaciones con token `<|eos|>` en una suite adversarial de 100 estrofas de cuatro líneas.
- Ejecución local sin servidor: inferencia en C (más de 1.600 tok/s en CPU) y en JavaScript en navegador (aproximadamente 100 ms por poema).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación de poesía local en el navegador: el modelo se ejecuta íntegramente en JavaScript del lado del cliente, sin servidor ni API, lo que permite una demo interactiva offline con aproximadamente 100 ms por poema.
- Aplicaciones educativas de poesía: por su tamaño (1,20 MB en FP16) y su tokenizador de 1.024 tokens, es adecuado para enseñar cómo funciona un LM desde cero, inspeccionando pesos y logits en un portátil.
- Prototipado de interfaces conversacionales poéticas: puede integrarse en terminales o scripts CLI mediante el motor C (`poeti_infer.c`) para generar estrofas a partir de una entrada de hasta 48 tokens.
- Experimentación con destilación de modelos grandes: el corpus destilado de Qwen2.5-32B-Instruct sirve como caso de estudio reproducible para investigar cómo transferir estilo poético a un modelo de 600K parámetros.
- Generación de texto creativo en dispositivos con recursos mínimos: al ocupar 1,20 MB en FP16 y correr en CPU a más de 1.600 tok/s, es viable en microcontroladores, Raspberry Pi o entornos sin GPU.
- Evaluación de originalidad en modelos diminutos: el modelo publica métricas de originalidad (91,4%-95,2% de 5-gramas novedosos, 0/60 copias literales de 8-gramas) que pueden reproducirse con `eval_report.json` y `uncurated_samples.txt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas propias de evaluación:

| Metrica | Valor |
|---|---|
| Originalidad (5-gramas novedosos, sin prompt) | 91,4%-95,2% |
| Originalidad (6-gramas novedosos, sin prompt) | 97,8%-98,9% |
| Copias literales de 8-gramas contra entrenamiento | 0 / 60 |
| Finalizaciones limpias con `<|eos|>` | 100,0% (100/100 estrofas de 4 líneas) |
| Velocidad en CPU (motor C) | ~1.700 tok/s |
| Latencia en navegador (JS) | ~100 ms por poema |
| Diferencia máxima de logits C↔JS | ~2e-5 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 5 MB en FP16 (1,20 MB de pesos más buffers de activación para contexto de 256 tokens); menos de 3 MB en INT8.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU, incluso integrada, es sobrada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer y en la mayoría de sistemas embebidos.
- Opciones de despliegue: motor C sin dependencias (`poeti_infer.c`), motor JavaScript en navegador (`poeti.js`), y PyTorch con safetensors para inspección o reentrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1.700 tok/s en CPU con el motor C; ~100 ms por poema en navegador con JS.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia estructural, se compara con alternativas de la misma categoría (modelos diminutos entrenados desde cero):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poeti (600K) | 600.480 | 256 tokens | Apache 2.0 | Hugging Face (repo `internalstate/poeti-600k`) |
| Modelos tiny-LM genericos (p. ej. nanoGPT) | Variable (tipicamente 10M-125M) | Variable | Variable | Repositorios de investigacion |
| Modelos de poesia especializados | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con poesía en inglés; no es un modelo de propósito general y fallará en tareas de código, matemáticas, razonamiento o conversación fuera del registro poético.
- Contexto muy corto: 256 tokens de ventana máxima y truncado de entrada a 48 tokens, lo que limita conversaciones multi-turno y entradas largas.
- Solo inglés: el tokenizador y el corpus son exclusivamente en inglés; no hay soporte multilingüe.
- Riesgo de alucinación: como cualquier LM, puede generar contenido factualmente incorrecto, aunque en su caso el riesgo se manifiesta como versos sin sentido o incoherentes más que como afirmaciones falsas.
- Sesgos: el corpus destilado de Qwen2.5-32B-Instruct puede heredar sesgos de ese modelo; no se documentan análisis de sesgo.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveat de producción: el modelo es un proyecto de nicho con 0 descargas y 0 likes en el momento de la consulta; el corpus crudo `.jsonl` no se publica, solo los pesos y scripts. Las métricas de rendimiento son autoinformadas por el autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/internalstate/poeti-600k
- Demo en navegador (Space): https://huggingface.co/spaces/internalstate/poeti
- Repositorio del modelo (archivos): `poeti.safetensors`, `poeti_f16.bin`, `poeti_q8.bin`, `poeti_tokenizer.json`, `config.json`, `model.py`, `poeti_infer.c`, `train.py`, `eval_report.json`, `uncurated_samples.txt` en la misma URL de Hugging Face.
