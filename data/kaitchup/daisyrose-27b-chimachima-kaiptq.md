# kaitchup/DaisyRose-27B-chimachima-kaiPTQ

## Resumen

DaisyRose-27B-chimachima-kaiPTQ es una cuantizacion de dos checkpoints del modelo RadixArk/DaisyRose-27B, publicada por el usuario kaitchup. El modelo base es un derivado de Qwen3.8-27B del equipo Qwen, y esta cuantizacion emplea la tecnica kaiPTQ (post-training quantization) con calibracion por imatrix y precision mixta por capa, sobre el GGUF publico de bartowski. El resultado son dos ficheros GGUF de muy baja precision (Q2_K_XS de 8,65 GB y Q2_K_XXS de 6,73 GB) que buscan preservar la fidelidad del BF16 a un coste de memoria mucho menor.

La relevancia de esta ficha esta en la agresividad de la cuantizacion: se comprime un modelo de 27B nominales (el repo declara 9.211.900.324 parametros reales en safetensors, probablemente un recuento parcial del checkpoint) hasta menos de 9 GB, un tamano que cabe en GPUs de consumo. El autor publica evaluaciones held-out con metricas KL@10 y EAR@10 frente al BF16, ademas de resultados en GPQA Diamond, lo que permite juzgar la perdida de calidad de forma cuantitativa.

Los dos checkpoints omiten los pesos de vision y de MTP (multi-token prediction) nativos, presentes solo en el checkpoint BF16 upstream. La inferencia requiere kaiLLM 0.1.0rc5, un runtime especifico del autor, lo que limita la portabilidad a otros motores como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-27B, derivado DaisyRose-27B); 64 bloques de decodificador de texto |
| Parametros totales | 27B nominales (repo declara 9.211.900.324 en safetensors, recuento parcial); pesos cuantizados en 8,65 GB y 6,73 GB |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (usado en evaluacion; contexto nativo del modelo base) |
| Tipos de cuantizacion | Q2_K_XS (8,65 GB, RCO), Q2_K_XXS (6,73 GB); precision mixta por capa con imatrix |
| Idiomas soportados | no disponible (el modelo base Qwen3.8 es multilingue, pero la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros); requiere kaiLLM 0.1.0rc5 |

## Arquitectura y entrenamiento

El modelo subyacente es DaisyRose-27B, construido por RadixArk sobre Qwen3.8-27B del equipo Qwen. Se trata de un transformer decoder-only de 27B parametros con 64 bloques de decodificador de texto, contexto nativo de 262.144 tokens y soporte de modo thinking con niveles de esfuerzo de razonamiento (la evaluacion usa "medium reasoning effort"). El checkpoint BF16 upstream incluye pesos de vision y de MTP, que no se incluyen en estas cuantizaciones.

La cuantizacion kaiPTQ aplica precision mixta por capa (heatmaps publicados para cada checkpoint) con calibracion imatrix, y en el caso de Q2_K_XS emplea una variante RCO. El autor cita como base metodologica los papers YAQA (arXiv:2505.22988) y QTIP (arXiv:2406.11235). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, con modo thinking y esfuerzo de razonamiento configurable.
- Razonamiento cientifico y de dominio (evaluado en GPQA Diamond).
- Codigo y matematicas (el conjunto de evaluacion incluye code y math).
- Soporte multilingue heredado del modelo base (texto web en ingles y multilingue en la evaluacion).
- Compatibilidad con decodificacion especulativa: MTP-5 (cabeza MTP Q8_0 anadida) y DSpine (drafter de Tencent con 7 o 15 tokens propuestos).
- No incluye vision ni MTP nativo en estos dos ficheros GGUF (omitidos respecto al BF16 upstream).
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con 8,65 GB (Q2_K_XS) o 6,73 GB (Q2_K_XXS), el modelo cabe en GPUs de 12-16 GB de VRAM, permitiendo razonamiento de 27B en hardware asequible.
- Razonamiento cientifico de bajo coste: el checkpoint Q2_K_XS mantiene 81,3% en GPQA Diamond frente al 84,3% del BF16, adecuado para tareas de Q&A tecnico donde el presupuesto de VRAM es limitado.
- Servicio conversacional con contexto largo: los 262.144 tokens de contexto permiten gestionar conversaciones multi-turno y documentos extensos en una sola ventana.
- Aceleracion con decodificacion especulativa: usando MTP-5 o DSpine-7 en kaiLLM se alcanzan 231,5 y 149,5 tokens/s en B1 respectivamente (Q2_K_XS), utiles para chat interactivo de baja latencia.
- Procesamiento por lotes en servidor: en un RTX PRO 6000 Blackwell, el Q2_K_XXS alcanza 552,0 tokens/s en batch 16, adecuado para generacion masiva de texto.
- Evaluacion y experimentacion con cuantizacion extrema: los heatmaps de precision por capa y las metricas KL@10/EAR@10 permiten estudiar el impacto de la cuantizacion Q2 en un modelo de 27B.
- Prototipado de agentes y pipelines de codigo: hereda las capacidades de codigo y razonamiento del modelo base, aunque la cuantizacion Q2 puede degradar tareas de codigo de alta precision.

## Benchmarks y rendimiento

Evaluacion held-out (KL@10 y EAR@10 frente a BF16; GPQA Diamond con EvalScope 1.15.0, seed 42, thinking medium, temperatura 0,6, top-p 0,95, top-k 20, 260.000 tokens de salida, contexto 262.144, sin decodificacion especulativa):

| Checkpoint | GB | KL@10 (menor mejor) | EAR@10 (%) (mayor mejor) | GPQA Diamond (%) |
|---|---:|---:|---:|---:|
| chimachima Q2_K_XS | 8,65 | 0,1058 | 90,28 | 81,3 |
| chimachima Q2_K_XXS | 6,73 | 0,1966 | 86,02 | 72,0 |
| dondon IQ2_M | 10,36 | 0,1454 | 88,82 | 78,3 |
| bartowski IQ2_XS | 9,00 | 0,2731 | 85,02 | 67,7 |
| bartowski IQ2_XXS | 8,76 | 0,3024 | 84,02 | 60,1 |
| DaisyRose BF16 | 55,56 | 0 | 100,00 | 84,3 |

Velocidad (tokens generados/s en RTX PRO 6000 Blackwell Workstation, 8.192 tokens de prompt + 32.768 generados, greedy, sin cache de prompt):

| Checkpoint | Plain B1 | Plain B2 | Plain B8 | Plain B16 | MTP-5 B1 | DSpine-7 B1 | DSpine-15 B1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K_XS | 97,7 | 162,9 | 403,6 | 528,3 | 231,5 | 149,5 | 133,4 |
| Q2_K_XXS | 113,7 | 185,6 | 435,4 | 552,0 | 392,2 | 283,2 | 161,2 |

## Requisitos de hardware

- VRAM estimada: 8,65 GB (Q2_K_XS) y 6,73 GB (Q2_K_XXS) solo para pesos; anadir overhead de contexto KV cache, que con 262.144 tokens puede ser considerable.
- GPU recomendadas: RTX PRO 6000 Blackwell (medida en la model card); GPUs de consumo con 12-16 GB de VRAM pueden alojar los pesos; para contexto completo se requiere mas memoria.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o mas para Q2_K_XXS y de 16 GB para Q2_K_XS, con contexto reducido.
- Opciones de despliegue: exclusivamente kaiLLM 0.1.0rc5 (`kaillm serve kaitchup/DaisyRose-27B-chimachima-kaiPTQ:DaisyRose-27B-chimachima-kaiPTQ-Q2_K_XS.gguf`); compatible con endpoints. No se indica soporte en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 97,7 tokens/s (Q2_K_XS, B1 plain) y 113,7 tokens/s (Q2_K_XXS, B1 plain); hasta 528,3 y 552,0 tokens/s en B16. Con MTP-5 B1: 231,5 y 392,2 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL@10 | GPQA Diamond (%) | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| DaisyRose-27B-chimachima Q2_K_XS | 27B | 262.144 | 0,1058 | 81,3 | Apache 2.0 | GGUF (kaiLLM) |
| DaisyRose-27B-dondon IQ2_M | 27B | 262.144 | 0,1454 | 78,3 | Apache 2.0 | GGUF |
| bartowski IQ2_XS | 27B | 262.144 | 0,2731 | 67,7 | Apache 2.0 | GGUF |
| DaisyRose BF16 | 27B | 262.144 | 0 | 84,3 | Apache 2.0 | safetensors/GGUF |

La comparativa se limita a las cuantizaciones del mismo modelo base publicadas por el autor; no se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion Q2 extrema: aunque el Q2_K_XS mantiene buena fidelidad (KL@10 0,1058), el Q2_K_XXS pierde 12,3 puntos en GPQA Diamond respecto al BF16 (72,0 frente a 84,3).
- Requiere kaiLLM 0.1.0rc5, un runtime especifico; no es compatible directamente con llama.cpp, Ollama, vLLM ni TGI, lo que limita su integracion en produccion.
- Omite los pesos de vision y de MTP nativos: no hay capacidades multimodales en estos ficheros.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion proporcionada.
- Idiomas soportados no detallados en la model card.
- El recuento de parametros del repo (9.211.900.324) no coincide con los 27B nominales, lo que sugiere un recuento parcial; conviene verificar antes de dimensionar infraestructura.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y los pesos cuantizados deben revisarse por separado.
- El DSpine drafter esta entrenado para Qwen3.8 27B, no optimizado para este modelo, por lo que la aceleracion puede no ser optima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaitchup/DaisyRose-27B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de bartowski: https://huggingface.co/bartowski/RadixArk_DaisyRose-27B-GGUF
- kaiLLM rc5: https://github.com/the-kaitchup/kaiLLM/releases/tag/v0.1.0rc5
- DSpine drafter: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- GGUF dondon relacionado: https://huggingface.co/kaitchup/DaisyRose-27B-dondon-GGUF
- Qwen3.8 chimachima: https://huggingface.co/kaitchup/Qwen3.8-27B-chimachima-kaiPTQ
- Paper YAQA: https://arxiv.org/abs/2505.22988
- Codigo YAQA: https://github.com/Cornell-RelaxML/yaqa-quantization
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Codigo QTIP: https://github.com/Cornell-RelaxML/qtip
- Paper DSpine: https://arxiv.org/abs/2609.36173
- Codigo DSpine: https://github.com/Tencent/DSpine
- Newsletter del autor: https://kaitchup.substack.com/subscribe
