# ItsMaxNorm/Nemotron-Cascade-8B-CodeRL-Ralston-Loop

## Resumen

Nemotron-Cascade-8B-CodeRL-Ralston-Loop es un ajuste fino experimental del checkpoint intermedio Nemotron-Cascade-8B de NVIDIA, publicado por el usuario ItsMaxNorm para la White Circle Halo Competition. Se trata de una variante de arquitectura "looped transformer": 23 de las 36 capas del decodificador se ejecutan dos veces por token reutilizando los mismos pesos, lo que eleva el computo a 59 pasadas de capa por token en lugar de 36. El modelo tiene 8.190.735.360 parametros y esta orientado a generacion de codigo y programacion competitiva en ingles.

La innovacion principal es el esquema de bucle "Ralston", que combina dos evaluaciones de cada capa con escalas por canal (`a0`, `a1`) entrenadas mediante LoRA (rango 32, alpha 64) e integradas en los pesos finales. El modelo requiere codigo de inferencia especifico: la arquitectura `Qwen3RalstonForCausalLM` no es reconocida por Transformers ni vLLM estandar, y debe servirse con el plugin de vLLM incluido en el repositorio de la competicion.

Su relevancia es acotada: es un experimento de investigacion con 55 descargas y sin evaluacion completa, cuyo propio autor advierte que no existe control sin bucle y que los resultados en benchmarks son muy limitados. Resulta util como referencia tecnica para quien investigue transformers con pesos compartidos entre capas, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con capas en bucle (looped transformer), clase `Qwen3RalstonForCausalLM`; 36 capas, de las cuales 23 (1-2, 5, 7-14, 23-34) se ejecutan dos veces por token |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio recomendada con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa; el repo ocupa 16,4 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors, mas el fichero auxiliar `ralston_alphas.safetensors` con las escalas por canal |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/Nemotron-Cascade-8B-Intermediate-ckpts` y modifica su grafo de ejecucion para que 23 de las 36 capas del decodificador se apliquen dos veces por token sobre los mismos pesos. Para una capa en bucle `L`, la actualizacion es: `k1 = a0 * (L(x) - x)`, `z = x + 2/3 k1`, `k2 = a1 * (L(z) - z)`, y finalmente `x <- x + 1/4 k1 + 3/4 k2`. Las escalas por canal `a0` y `a1` se entrenaron con un adaptador LoRA de rango 32 y alpha 64, que posteriormente se fusiono en los pesos del modelo y se exporta aparte en `ralston_alphas.safetensors`. El resultado son 59 pasadas de capa por token frente a las 36 del modelo base.

El entrenamiento consistio en un SFT tipo Halo de 150 pasos, con 262.000 tokens por paso y tasa de aprendizaje 2e-5, ejecutado sobre 4 GPU RTX A6000. La perdida media final de entrenamiento fue 0,7675. El dataset utilizado es `ItsMaxNorm/cascade-loop-code-sft-150m` y los datos de entrenamiento incluyen `nvidia/OpenCodeReasoning-2` (CC-BY-4.0). No se documenta ninguna fase de RLHF o DPO adicional.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en programacion competitiva (Codeforces, LiveCodeBench, ICPC-Eval).
- Razonamiento de un solo paso orientado a resolver problemas de algoritmos y matematicas de competicion.
- Generacion conversacional segun el pipeline declarado (`text-generation`, `conversational`).
- Capacidad de bucle de capas: ejecuta 59 pasadas de capa por token, lo que incrementa el computo efectivo por token sin aumentar el numero de parametros.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre transformers con pesos compartidos entre capas: el modelo sirve como implementacion de referencia del esquema de bucle Ralston, con codigo de plugin vLLM disponible en el repositorio `MAXNORM8650/halo`, para reproducir y comparar el efecto del bucle frente al modelo base sin bucle.
- Experimentos academicos de eficiencia de parametros: permite estudiar si reutilizar pesos en 23 de 36 capas mantiene la calidad de generacion de codigo con el mismo presupuesto de memoria, cargando 8,19 mil millones de parametros en lugar de un modelo mas grande.
- Generacion de soluciones de programacion competitiva en entornos de evaluacion offline: con contexto de 32K tokens y el plugin de vLLM, puede generar soluciones a problemas de Codeforces o AtCoder para analisis comparativo de metodologias de post-entrenamiento.
- Banco de pruebas para pipelines de inferencia con arquitecturas no estandar: util para validar integraciones de plugins vLLM personalizados antes de desplegar arquitecturas propietarias en produccion.
- Estudio de tecnicas de fusion de LoRA en pesos base: el modelo documenta el flujo completo de entrenar escalas por canal con LoRA (r 32, alpha 64) y fusionarlas, replicable en otros ajustes finos.
- Referencia negativa para evaluacion de formatos de tool calling: el autor senala que el modelo no sigue el formato de tool-call de Halo, por lo que sirve para estudiar el impacto de formatos de salida en benchmarks de codigo.

## Benchmarks y rendimiento

Los resultados publicados por el autor son de una unica ejecucion, con 1 muestra por problema, contexto de 32K y problemas de 2025 de AtCoder y Codeforces. La columna "Halo's score" cuenta solo envios en el formato de tool-call de Halo, que este modelo no sigue; la segunda columna califica la primera solucion escrita con los tests de Halo.

| Benchmark | Halo's score | Primera solucion escrita |
|---|---|---|
| Codeforces, 203 problemas | 0,0 % | 13,8 % (28 resueltos) |
| LiveCodeBench v6, 112 problemas de 2025 | 0,0 % | 20,5 % (23 resueltos) |
| ICPC-Eval, 106 problemas | 0,0 % | 2,8 % (3 resueltos) |

NVIDIA reporta 71,5 en LiveCodeBench v6 para el checkpoint base `Nemotron-Cascade-8B-Intermediate-ckpts`, pero con condiciones no comparables: problemas de 08/24 a 05/25, hasta 64K tokens de salida, temperatura 0,6 y media de 8 muestras. El autor indica que la ejecucion del modelo base con su propio protocolo estaba en curso en el momento de publicar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,4 GB en safetensors de precision completa (tamano del repo), mas el fichero `ralston_alphas.safetensors` y la sobrecarga de KV cache para 32K tokens de contexto. No se publican cifras de cuantizacion.
- GPU recomendadas: el entrenamiento se realizo en 4x RTX A6000 (48 GB cada una). Para inferencia en precision completa, se necesita una GPU con al menos 24 GB de VRAM, como RTX 3090, RTX 4090, A6000 o superiores; A100 y H100 son adecuadas para mayor contexto o lotes.
- Cabe en GPU consumer: si, en RTX 3090 o RTX 4090 de 24 GB con contexto reducido; la ventana de 32K puede requerir mas memoria por la KV cache.
- Opciones de despliegue: exclusivamente vLLM con el plugin de la competicion (`PYTHONPATH=competition/cascade-loop/plugin vllm serve <directorio> --max-model-len 32768`). Transformers estandar, llama.cpp, Ollama y TGI no reconocen la arquitectura `Qwen3RalstonForCausalLM`.
- Latencia y throughput: no disponibles. El modelo ejecuta 59 pasadas de capa por token frente a 36 del base, lo que implica un coste computacional aproximadamente 1,64 veces mayor por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade-8B-CodeRL-Ralston-Loop | 8,19 B | 32K | LiveCodeBench v6: 20,5 % (protocolo propio, 1 muestra) | NVIDIA Open Model License | Hugging Face, requiere plugin vLLM |
| nvidia/Nemotron-Cascade-8B-Intermediate-ckpts (base) | 8,19 B | no disponible en la informacion | LiveCodeBench v6: 71,5 (protocolo NVIDIA, 8 muestras) | NVIDIA Open Model License | Hugging Face, Transformers/vLLM estandar |
| Modelos Qwen3 de ~8B | no disponible en la informacion | no disponible en la informacion | no disponible | no disponible | no disponible |

La comparacion directa con el base no es valida segun el propio autor, porque los protocolos de evaluacion difieren en ventana de contexto, numero de muestras, temperatura y conjunto de problemas. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No existe un control entrenado con el mismo SFT pero sin bucle, por lo que cualquier diferencia frente al modelo base no puede atribuirse al esquema Ralston.
- El modelo no sigue el formato de tool-call de Halo, lo que produce un 0,0 % en la metrica principal de la competicion; solo se evaluo la primera solucion escrita.
- Evaluacion muy limitada: solo programacion competitiva, una unica ejecucion, 1 muestra por problema y contexto de 32K.
- Requiere codigo de inferencia especifico (plugin vLLM); no funciona en Transformers estandar ni en motores como llama.cpp, Ollama o TGI.
- Coste computacional elevado: 59 pasadas de capa por token en lugar de 36, con el consiguiente impacto en latencia y throughput.
- Solo soporta ingles.
- Riesgo de alucinacion en generacion de codigo no cuantificado; no hay evaluacion de robustez ni de seguridad.
- Restricciones de licencia: NVIDIA Open Model License, con terminos adicionales respecto a licencias permisivas; revisar condiciones para uso comercial. Los datos de entrenamiento incluyen `nvidia/OpenCodeReasoning-2` bajo CC-BY-4.0.
- Modelo experimental con 55 descargas y 0 likes; sin mantenimiento documentado ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ItsMaxNorm/Nemotron-Cascade-8B-CodeRL-Ralston-Loop
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-8B-Intermediate-ckpts
- Dataset de SFT: https://huggingface.co/datasets/ItsMaxNorm/cascade-loop-code-sft-150m
- Codigo de la competicion y plugin vLLM: https://github.com/MAXNORM8650/halo
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
