# minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash-drafter

## Resumen

2DSD DFlash drafter para Ouro-1.4B-Thinking con shared-KV es un modelo borrador (drafter) disenado especificamente para acelerar la decodificacion especulativa del modelo objetivo Ouro-1.4B-Thinking. Lo desarrolla Minseo Kim y colaboradores en el contexto del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models), vinculado a SqueezeAILab. No es un modelo de proposito general: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, manteniendo exactamente la distribucion de salida del objetivo.

El modelo implementa un drafter DFlash condicionado por profundidad de bucle, con 5 capas Transformer y el ancho oculto del objetivo (2048). Un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R (con R = 4), lo que reduce el coste de mantener borradores separados por profundidad. Emplea las embeddings y la cabeza LM congeladas del objetivo, mientras que la embedding de mascara es aprendida.

Su relevancia practica es el incremento de throughput: en las pruebas publicadas con H100 NVL y concurrencia 1 en decodificacion greedy, 2DSD alcanza una media de 677,0 tok/s frente a 115,9 tok/s del modelo autorregresivo, un speedup medio de 5,73x. El repositorio pesa 0,8 GB y el checkpoint contiene 378.561.792 parametros reales segun safetensors, muy por debajo del 1,4B del objetivo porque solo se entrena el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (drafter DFlash condicionado por profundidad de bucle, 5 capas) |
| Parametros totales | 378.561.792 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de 5 capas con el ancho oculto del objetivo (2048) y tamano de bloque k = 16. Se condiciona por profundidad: un unico drafter sirve para cada profundidad de bucle r = 1, ..., R, con R = 4. Las entradas de contexto de bucle provienen de cinco capas del objetivo por bucle (indices 0-based 1, 6, 11, 16 y 21 de 24); al generar borradores en el bucle r, el contexto combina caracteristicas del bucle R de tokens ya comprometidos con caracteristicas del bucle r de tokens en vuelo. Reutiliza las embeddings y la cabeza LM congeladas del objetivo, y solo la embedding de mascara es aprendida.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con tamano de bloque 16, muestreando profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25). El modelo objetivo asociado es Ouro-1.4B-Thinking con comparticion de KV del ultimo bucle (W = 64), publicado como `minseo25/2dsd-ouro-1.4b-thinking-shared-kv`. La verificacion de 2DSD se realiza con el ultimo bucle, de modo que se preservan las salidas greedy y la distribucion de muestreo del objetivo.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre el objetivo Ouro-1.4B-Thinking.
- Condicionamiento por profundidad de bucle: un solo drafter cubre r = 1, 2, 3 y 4.
- Soporte de decodificacion greedy por defecto y muestreo con `--temperature 0.6 --top-p 0.95`.
- Preservacion de la distribucion del objetivo gracias a la verificacion con el ultimo bucle.
- No es un modelo autonomo: no genera respuestas finales por si mismo ni se usa sin el objetivo y el codigo de 2DSD.
- No dispone de tool calling, capacidades de agente, vision ni audio documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia de Ouro-1.4B-Thinking en produccion: desplegar el par objetivo mas drafter con el codigo de 2DSD para reducir la latencia de generacion manteniendo las salidas greedy del objetivo, con speedups medidos de 4x a 8x segun tarea.
- Razonamiento matematico de alto volumen: procesar lotes de problemas GSM8K o MATH-500 con 2DSD, donde se midieron 513,3 y 600,3 tok/s respectivamente frente a unos 120-127 tok/s autorregresivos.
- Generacion de codigo en pipelines: servir HumanEval+ y MBPP+ a traves del drafter, con 760,7 y 1002,2 tok/s medidos, adecuado para entornos de evaluacion o asistencia de codigo con alta concurrencia efectiva.
- Evaluacion de benchmarks de razonamiento cientifico: GPQA-Diamond y OlympiadBench con 554,3 y 700,9 tok/s, util para experimentos que requieren muchas generaciones largas.
- Investigacion en decodificacion especulativa: usar este drafter como referencia reproducible para estudiar el efecto del condicionamiento por profundidad y del shared-KV en modelos con bucles.
- Servicio de inferencia con concurrencia 1 y baja latencia: escenarios interactivos donde el cuello de botella es la generacion token a token y se dispone de una GPU H100 NVL.
- Prototipado de sistemas de verificacion de borradores: integrar el drafter en el repositorio 2DSD para comparar estrategias de verificacion y profundidades de bucle.

## Benchmarks y rendimiento

Throughput de decodificacion en tok/s de salida (speedup frente a autorregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 4 y GPU H100 NVL. El autorregresivo es el modelo base Ouro-1.4B-Thinking con KV por bucle en vLLM; 2DSD usa el objetivo shared-KV con r1 = 1 y r2 = 2.

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 126,9 | 513,3 | 4,05x |
| MATH-500 | 120,0 | 600,3 | 5,00x |
| HumanEval+ | 125,1 | 760,7 | 6,08x |
| MBPP+ | 121,8 | 1002,2 | 8,23x |
| AIME24/25 | 99,2 | 607,5 | 6,13x |
| GPQA-Diamond | 110,3 | 554,3 | 5,03x |
| OlympiadBench | 108,0 | 700,9 | 6,49x |
| Media | 115,9 | 677,0 | 5,73x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K en precision) para el drafter en la informacion disponible; las cifras anteriores son exclusivamente de throughput.

## Requisitos de hardware

- El checkpoint ocupa 0,8 GB en safetensors, por lo que el drafter en si cabe holgadamente en cualquier GPU consumer, pero requiere el modelo objetivo Ouro-1.4B-Thinking para funcionar.
- VRAM estimada para el conjunto objetivo mas drafter: no disponible de forma explicita; el objetivo es de 1,4B parametros y el drafter anade unos 379M, de modo que el conjunto es manejable en GPUs consumer de gama media-alta, aunque el autor no publica cifras de VRAM.
- GPU de referencia en las mediciones: H100 NVL.
- Despliegue: el autor indica ejecutar con el codigo del repositorio 2DSD (`scripts/generate.py --model ouro-1.4b-thinking`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI para este drafter; el autorregresivo de referencia se ejecuto en vLLM.
- Latencia y throughput: 677,0 tok/s de media con 2DSD frente a 115,9 tok/s autorregresivos en H100 NVL, concurrencia 1 y greedy.
- No se dispone de datos de latencia ni throughput para otras GPU.

## Comparativa con modelos similares

No se dispone de informacion sobre otros drafters comparables en la documentacion proporcionada. La comparacion disponible es contra el propio modelo objetivo sin drafter (Ouro-1.4B-Thinking autorregresivo):

| Modelo | Parametros | Contexto | Throughput medio (H100 NVL) | Licencia |
|---|---:|---|---:|---|
| 2DSD DFlash drafter (este) + objetivo shared-KV | 378,6M (drafter) + 1,4B (objetivo) | no disponible | 677,0 tok/s | apache-2.0 |
| Ouro-1.4B-Thinking autorregresivo (KV por bucle, vLLM) | 1,4B | no disponible | 115,9 tok/s | apache-2.0 |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona junto al objetivo `minseo25/2dsd-ouro-1.4b-thinking-shared-kv` y al codigo del repositorio 2DSD.
- Las mediciones de throughput se limitan a concurrencia 1, decodificacion greedy, R = 4 y una H100 NVL; no hay datos para otros regimenes de concurrencia ni para otras GPU.
- El speedup varia notablemente por tarea (de 4,05x en GSM8K a 8,23x en MBPP+), por lo que no debe extrapolarse una cifra unica.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma especificas del drafter; al heredar la cabeza LM y el comportamiento del objetivo, los sesgos del objetivo se trasladan al resultado verificado.
- La licencia es Apache 2.0, igual que Ouro-1.4B-Thinking, del que deriva; el modelo se entrena con salidas del objetivo y distribuye una copia de su cabeza LM, por lo que conviene revisar el texto de `LICENSE` antes de uso comercial.
- No se documentan tipos de cuantizacion soportados ni longitud de contexto.
- El uso de muestreo requiere pasar `--temperature 0.6 --top-p 0.95`; la verificacion con el ultimo bucle preserva la distribucion del objetivo, pero no se detallan garantias formales mas alla de esa afirmacion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash-drafter
- Modelo base (objetivo shared-KV): https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv
- Modelo original Ouro-1.4B-Thinking: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo 2DSD: https://github.com/SqueezeAILab/2DSD
