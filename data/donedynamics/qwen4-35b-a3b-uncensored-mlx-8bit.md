# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez una edicion con rechazo ablacionado (refusal-ablated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y esta disenado especificamente para Apple Silicon, con arquitectura MoE (qwen4_moe) de 35.000 millones de parametros totales y 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens.

El aporte principal de este repositorio frente a la edicion base es la medicion de la tasa de rechazo a distintas precisiones, algo que los editores originales no habian verificado, junto con una receta de cuantizacion documentada y una comparativa de perplexity y velocidad entre los formatos 4-bit, 6-bit, 8-bit y bf16. Incluye ademas la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, que eleva el decode de 113,1 a 201,4 tok/s en un M3 Ultra.

Es relevante porque combina un modelo MoE de gran contexto con una edicion sin censura y un empaquetado optimizado para hardware Apple, aunque requiere una rama no fusionada de mlx-lm para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con hyper-connection mixers y cabeza MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 8-bit uniforme (8,5 bits por peso); el repo hermano ofrece 4-bit y 6-bit |
| Idiomas soportados | no disponible (la sanity check cubre aritmetica, turco, ruso, codigo, JSON e instrucciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 119,0 GB; 60,0 GB en disco para el build 8-bit) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, derivado de Qwen/Qwen4-35B-A3B. Incorpora hyper-connection mixers que combinan cuatro flujos residuales, y una cabeza de prediccion multi-token (MTP) de una capa MoE con 31 tensores, subida por Qwen el 2026-12-07, que permite decodificacion especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada.

La edicion "Uncensored" aplica una ablacion de rechazo (refusal ablation) sobre el modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La receta de cuantizacion 8-bit es uniforme porque, segun el autor, 6-bit y 8-bit ya igualan a bf16 en perplexity; en cambio, el 4-bit requiere mantener los hyper-connection mixers en bf16 y embeddings y lm_head a 8 bits para no degradar la perplexity (de 11,945 a 8,926).

## Capacidades

- Generacion de texto conversacional y de instrucciones en modo chat.
- Razonamiento con modo "thinking" activado por defecto en la plantilla de chat (se desactiva con `enable_thinking=False`).
- Generacion de codigo y salida estructurada en JSON (verificado en la sanity check).
- Capacidades multilingues parciales (se comprueban turco y ruso en la sanity check; no hay lista oficial de idiomas).
- Prediccion multi-token (MTP) para decodificacion especulativa, que acelera la generacion.
- Modelo solo texto: no soporta vision (el autor remite a un hermano VL para imagenes).
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) ejecutandose en Apple Silicon con MLX, sin depender de la nube.
- Generacion de codigo en local: la sanity check verifica salida de codigo y JSON, por lo que puede integrarse en flujos de desarrollo en maquinas Apple para autocompletado o generacion de scripts.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros, expedientes o repositorios completos en una sola pasada, con un pico de memoria de 61,6 GB a 16K de contexto.
- Prototipado de aplicaciones sin censura: al ser una edicion refusal-ablated, es adecuada para investigacion sobre seguridad, red teaming o generacion de contenido que los modelos alineados rechazan, siempre bajo la licencia Apache 2.0.
- Evaluacion de cuantizacion: el repositorio incluye harness y resultados comparativos entre 4, 6, 8 y bf16 bits, util para estudiar el impacto de la cuantizacion en modelos MoE.
- Servicio de inferencia local con oMLX: el autor documenta el despliegue con `omlx serve` y MTP activado, alcanzando 201,4 tok/s en un M3 Ultra, adecuado para uso personal o equipos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de perplexity y velocidad medidas en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplexity | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

Con MTP activado, el decode del build 8-bit sube a 201,4 tok/s (4K de prompt, thinking desactivado). El autor advierte que son ejecuciones unicas en una sola maquina y deben tomarse como guia, no como suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 61,6 GB de pico a 16K de contexto para el build 8-bit; 59,0 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada abundante; el autor midio en un Mac Studio con M3 Ultra de 512 GB.
- No cabe en GPU consumer convencionales (RTX 4090 con 24 GB, etc.) por el tamano del modelo; el build 4-bit (35,7 GB) tampoco cabe en 24 GB.
- Opciones de despliegue: mlx-lm (rama `qwen4-moe` del PR ml-explore/mlx-lm#2140, aun sin fusionar) y oMLX (`omlx serve`), que soporta MTP. Requiere `trust_remote_code` por el tokenizer.
- Latencia y throughput medidos: decode de 52,1 tok/s (8-bit, sin MTP) y 201,4 tok/s con MTP; prefill de 2595,7 tok/s a 16K en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit (este) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B / 3B | 1M | Apache 2.0 | Hugging Face, MLX (35,7 GB) |
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B / 3B | 1M | Apache 2.0 | Hugging Face, MLX (45,2 GB) |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 35B / 3B | 1M | Apache 2.0 | Hugging Face, MLX (111,1 GB) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Llama, DeepSeek, etc.) en la informacion proporcionada; la comparativa disponible se limita a las distintas precisiones del mismo modelo.

## Limitaciones y advertencias

- Requiere una rama no fusionada de mlx-lm (PR #2140) o oMLX; la version publicada de mlx-lm (0.32.2) no reconoce la arquitectura `qwen4_moe`.
- El tokenizer es codigo remoto y exige `trust_remote_code`.
- Es una edicion refusal-ablated: puede generar contenido que modelos alineados rechazan, con los riesgos legales y de seguridad asociados.
- Modelo solo texto; no procesa imagenes.
- El modo thinking esta activado por defecto en la plantilla de chat; con `max_tokens` pequenos puede devolver solo razonamiento sin respuesta final.
- La cabeza MTP fue entrenada sobre el modelo original y no sobre la edicion sin censura; el autor no reporta tasas de aceptacion detalladas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Las metricas de rendimiento provienen de una sola maquina y ejecuciones unicas, por lo que no constituyen un benchmark reproducible.
- La lista de idiomas soportados no esta publicada; la cobertura multilingue solo se comprueba de forma parcial (turco, ruso).
- El repo ocupa 119,0 GB, lo que exige espacio de almacenamiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama qwen4-moe: https://github.com/jundot/mlx-lm
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- Builds hermanos 4-bit, 6-bit y bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit, https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit, https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
