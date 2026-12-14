# minseo25/2dsd-ouro-2.6b-thinking-dflash2-drafter

## Resumen

2DSD DFlash-2 drafter para Ouro-2.6B-Thinking es un modelo auxiliar de decodificacion especulativa disenado para acelerar la inferencia del modelo objetivo ByteDance/Ouro-2.6B-Thinking, un transformer con arquitectura de bucles (looped language model) de 2.600 millones de parametros. Lo desarrolla Minseo Kim y colaboradores en el contexto del paper "2DSD: Two-Dimensional Speculative Decoding for Looped Language Models", vinculado a SqueezeAILab. No es un modelo generativo autonomo: es un drafter que propone tokens candidatos que el modelo objetivo verifica.

La innovacion clave es que el drafter sirve para todos los niveles de bucle del modelo objetivo (r = 1 a 4) mediante una unica red, combinando caracteristicas del bucle final de tokens ya confirmados con caracteristicas del bucle en curso de tokens en vuelo. Esto evita entrenar un drafter distinto por profundidad de bucle, algo necesario en modelos con arquitectura recurrente. El resultado declarado es una aceleracion media de 8,43x en throughput de decodificacion sobre el modelo autorregresivo en vLLM, manteniendo la distribucion de salida del objetivo.

El modelo pesa 414,8 millones de parametros (0,8 GB en safetensors) y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque la decodificacion especulativa se ha consolidado como la tecnica estandar para reducir latencia en produccion, y este trabajo aborda el caso especifico de los modelos con bucles, que hasta ahora carecian de drafters eficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash backbone de 5 capas Transformer con convoluciones causales intra-bloque y selector de candidatos (rango 256, top 16 tokens), block size k = 16 |
| Parametros totales | 414.819.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es una red DFlash de 5 capas Transformer con el ancho oculto del modelo objetivo (2048), convoluciones causales dentro de cada bloque y un selector de candidatos de rango 256 que elige los 16 tokens mas probables por bloque de 16 posiciones (k = 16). Reutiliza los embeddings congelados y la LM head del modelo objetivo, y solo aprende el embedding de mascara. Un unico drafter cubre todas las profundidades de bucle r = 1, ..., R (R = 4).

La entrada de contexto de bucle se construye a partir de cinco capas del objetivo por bucle (indices 1, 12, 23, 34 y 45 de 48): al generar en el bucle r, el contexto combina caracteristicas del bucle final de tokens ya comprometidos con caracteristicas del bucle r de tokens en vuelo. Se entreno sobre rollouts de 13.000 prompts durante veinte epocas con block size 16, muestreando profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0,5, 0,125, 0,125, 0,25). La verificacion se realiza con el ultimo bucle del objetivo, de modo que se preservan las salidas greedy y la distribucion de muestreo del modelo base.

## Capacidades

- Decodificacion especulativa: propone bloques de hasta 16 tokens candidatos que el modelo objetivo verifica.
- Soporte multi-bucle: un unico drafter sirve para las cuatro profundidades de bucle del objetivo.
- Preservacion de la distribucion: mantiene las salidas greedy y la distribucion de muestreo del modelo objetivo.
- Compatibilidad con decodificacion greedy y con muestreo (temperatura 0,6, top-p 0,95 documentados).
- No es un modelo generativo autonomo: no responde prompts por si mismo sin el modelo objetivo.
- Capacidades multilingues: heredadas del objetivo, no documentadas de forma especifica para el drafter.
- Tool calling, agentes y vision: no disponibles en el drafter.

## Casos de uso

- Aceleracion de inferencia en produccion para Ouro-2.6B-Thinking: se despliega junto al modelo objetivo mediante el repositorio 2DSD para reducir latencia de decodificacion hasta 8,43x de media, lo que permite servir mas peticiones por GPU.
- Razonamiento matematico de alto throughput: en tareas como MATH-500 el drafter alcanza 480,3 tok/s frente a 60,6 autorregresivos (7,92x), adecuado para pipelines de evaluacion masiva de problemas matematicos.
- Generacion de codigo en pipelines de CI/CD: con 690,8 tok/s en HumanEval+ (10,86x) y 651,0 tok/s en MBPP+ (10,38x), es apropiado para generar y verificar codigo en lote dentro de herramientas de desarrollo.
- Evaluacion de benchmarks cientificos: en GPQA-Diamond logra 413,7 tok/s (7,86x), util para ejecutar suites de evaluacion sobre grandes conjuntos de preguntas de nivel experto.
- Servicio interactivo de baja latencia: al mantener la distribucion del objetivo, se puede usar en asistentes conversacionales donde importa el tiempo hasta el primer token y el throughput sostenido.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar drafters en modelos con bucles, con scripts de benchmark incluidos en el repositorio.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (tok/s) y speedup frente a autorregresivo, con concurrencia 1, decodificacion greedy, R = 4 y GPU H100 NVL. Se filtran respuestas repetitivas.

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 64,3 | 444,0 | 6,90x |
| MATH-500 | 60,6 | 480,3 | 7,92x |
| HumanEval+ | 63,6 | 690,8 | 10,86x |
| MBPP+ | 62,7 | 651,0 | 10,38x |
| AIME24/25 | 49,7 | 368,9 | 7,42x |
| GPQA-Diamond | 52,6 | 413,7 | 7,86x |
| OlympiadBench | 53,5 | 449,0 | 8,39x |
| Media (geometrica) | 57,9 | 487,8 | 8,43x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval en precision, etc.) para el drafter en la informacion disponible; el modelo hereda la calidad del objetivo al verificar con el ultimo bucle.

## Requisitos de hardware

- VRAM estimada para inferencia: el drafter ocupa 0,8 GB en safetensors; debe sumarse la del modelo objetivo Ouro-2.6B-Thinking (unos 5,2 GB en FP16) y el overhead de KV cache.
- GPU de referencia en los benchmarks: NVIDIA H100 NVL.
- Cabe en GPU de consumo: si, el drafter por si solo cabe en cualquier GPU con mas de 1 GB libre; el conjunto drafter + objetivo en FP16 requiere aproximadamente 6-7 GB, por lo que encaja en RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: repositorio 2DSD (scripts generate.py y benchmark.py); el modelo autorregresivo de referencia se ejecuta en vLLM. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: media de 487,8 tok/s con speedup de 8,43x sobre autorregresivo en H100 NVL con concurrencia 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash-2 drafter (este) | 414,8 M | no disponible | Decodificacion especulativa multi-bucle | Apache 2.0 | Hugging Face |
| Drafters EAGLE / Medusa | no disponible | no disponible | Decodificacion especulativa clasica | no disponible | no disponible |
| ByteDance/Ouro-2.6B-Thinking | 2.600 M | no disponible | Modelo objetivo con bucles | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros drafters en la informacion proporcionada; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Ouro-2.6B-Thinking y el repositorio 2DSD para funcionar.
- Entrenado especificamente para Ouro-2.6B-Thinking con R = 4; no es portable a otros modelos sin reentrenamiento.
- Los benchmarks se midieron con concurrencia 1 y decodificacion greedy en H100 NVL; el throughput en otros entornos puede diferir.
- Sesgos conocidos: hereda los sesgos del modelo objetivo, no documentados de forma independiente para el drafter.
- Riesgo de alucinacion: el drafter no genera contenido final; la verificacion con el ultimo bucle del objetivo preserva la distribucion, pero la calidad final depende del objetivo.
- Idiomas y longitud de contexto: no documentados para el drafter.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero incluye una copia de la LM head del objetivo, sujeta a la misma licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-dflash2-drafter
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo: https://github.com/SqueezeAILab/2DSD
- Modelo objetivo: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
