# ItsMaxNorm/Nemotron-Cascade-8B-CodeRL-Ralston-Loop

## Resumen

Nemotron-Cascade-8B-CodeRL-Ralston-Loop es un ajuste fino experimental del checkpoint intermedio Nemotron-Cascade-8B de NVIDIA, publicado por el usuario ItsMaxNorm en Hugging Face. Se trata de una variante "looped transformer" en la que 23 de las 36 capas del decodificador se ejecutan dos veces por token compartiendo pesos, mediante una formulacion de dos pasos con escalas por canal (denominada "Ralston loop"). El modelo parte de la familia Qwen3 y se ha postentrenado con SFT sobre un dataset propio de codigo de 150 millones de tokens.

El modelo se creo para la competicion White Circle Halo y su relevancia es fundamentalmente de investigacion: explora si reutilizar capas en inferencia (aumentando el numero de pasos de capa de 36 a 59 por token) mejora el razonamiento en programacion competitiva sin incrementar el numero de parametros. Los resultados publicados por el autor no permiten confirmar esa hipotesis, ya que no se ejecuto un control con el mismo entrenamiento sin bucle.

Con 8.190.735.360 parametros y un contexto de servicio de 32.768 tokens, requiere codigo de inferencia especifico (plugin de vLLM) porque la arquitectura `Qwen3RalstonForCausalLM` no es reconocida por Transformers ni por vLLM estandar. La licencia es la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bucle selectivo de capas (Qwen3RalstonForCausalLM); 36 capas, 23 de ellas ejecutadas dos veces por token |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio indicada por el autor) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3 con una modificacion estructural: 23 de las 36 capas (indices 1-2, 5, 7-14 y 23-34) se aplican dos veces por token sobre los mismos pesos. Para cada capa en bucle L, la actualizacion sigue un esquema de dos etapas tipo Runge-Kutta: k1 = a0 * (L(x) - x); z = x + 2/3 k1; k2 = a1 * (L(z) - z); x <- x + 1/4 k1 + 3/4 k2. Los coeficientes a0 y a1 son escalas por canal entrenadas junto con un adaptador LoRA (rango 32, alpha 64) que se fusiona en los pesos; las escalas se guardan aparte en `ralston_alphas.safetensors`. El resultado son 59 pasos de capa por token en lugar de 36.

El entrenamiento consistio en SFT estilo Halo: 150 pasos, 262.000 tokens por paso, tasa de aprendizaje 2e-5, sobre 4 GPU RTX A6000, con perdida media final de entrenamiento de 0,7675. El dataset es `ItsMaxNorm/cascade-loop-code-sft-150m` y, segun la model card, los datos de entrenamiento incluyen `nvidia/OpenCodeReasoning-2` (CC-BY-4.0). El modelo base es `nvidia/Nemotron-Cascade-8B-Intermediate-ckpts`. No se documenta uso de RLHF ni DPO en esta variante.

## Capacidades

- Generacion de texto y codigo, orientada a programacion competitiva (Codeforces, LiveCodeBench).
- Razonamiento multi-paso sobre problemas de algoritmia, con contexto de hasta 32.768 tokens en el servicio recomendado.
- Generacion de soluciones de codigo en formato de respuesta directa (no sigue el formato de tool-call de Halo).
- Capacidades conversacionales basicas segun el pipeline declarado (text-generation, conversational).
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.
- Soporte multilingue limitado al ingles.
- No se documenta soporte de function calling ni de agentes.

## Casos de uso

- Investigacion sobre looped transformers: permite reproducir y analizar el efecto de reutilizar capas en inferencia comparando contra el checkpoint base, aunque el autor advierte que no ejecuto el control sin bucle.
- Evaluacion de tecnicas de postentrenamiento ligero: el esquema LoRA fusionado con escalas por canal sirve como referencia para experimentos de adaptacion de subconjuntos de capas.
- Generacion de soluciones a problemas de algoritmia en entornos de investigacion: el modelo produce soluciones completas a problemas tipo Codeforces o AtCoder, util para estudiar tasas de resolucion con una sola muestra.
- Baseline academico en programacion competitiva: sus resultados publicados (13,8% en Codeforces con 203 problemas, 20,5% en LiveCodeBench v6 con 112 problemas de 2025) sirven como punto de comparacion para variantes con bucle.
- Pruebas de integracion de plugins de vLLM: el plugin de la competicion Halo permite validar el soporte de arquitecturas personalizadas en pipelines de servicio.
- Estudio de eficiencia computacional: con 59 pasos de capa por token frente a 36, es util para medir el coste real de los bucles de capa en latencia y throughput.

## Benchmarks y rendimiento

| Benchmark | Puntuacion del modelo (formato Halo) | Primera solucion escrita | Notas |
|---|---|---|---|
| Codeforces, 203 problemas | 0,0% | 13,8% (28 resueltos) | La puntuacion Halo solo cuenta envios en su formato de tool-call, que este modelo no sigue |
| LiveCodeBench v6, 112 problemas de 2025 | 0,0% | 20,5% (23 resueltos) | Problemas de AtCoder y Codeforces de 2025, contexto de 32K, 1 muestra |

El autor indica que NVIDIA reporta 71,5 en LiveCodeBench v6 para el checkpoint base, pero advierte que las condiciones no son comparables (ventana de 64K de salida, temperatura 0,6, media de 8 muestras, problemas de 08/24 a 05/25). La ejecucion del modelo base en las mismas condiciones que este experimento estaba en curso en el momento de publicar la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (bf16/fp16): aproximadamente 16,4 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se necesitan del orden de 20-24 GB para contexto moderado.
- GPU recomendadas: el autor entreno en 4x RTX A6000 (48 GB); para servicio con contexto de 32K son adecuadas A100 40/80 GB, H100 o L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 16 GB solo si se dispone de una ruta de cuantizacion (no publicada en el repo).
- Despliegue: requiere el plugin de vLLM de la competicion (`competition/cascade-loop/plugin`) con `PYTHONPATH` configurado; Transformers y vLLM estandar no reconocen la arquitectura. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el incremento a 59 pasos de capa por token frente a 36 implica un coste de computo sustancialmente mayor que un transformer de 36 capas equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-Cascade-8B-CodeRL-Ralston-Loop | 8,19B | 32K | NVIDIA Open Model License | Hugging Face, requiere plugin vLLM | 59 pasos de capa por token; 13,8% en Codeforces (primera solucion) |
| nvidia/Nemotron-Cascade-8B-Intermediate-ckpts (base) | 8,19B (no confirmado) | no disponible | NVIDIA Open Model License | Hugging Face | NVIDIA reporta 71,5 en LiveCodeBench v6 con 64K de salida y 8 muestras |
| Qwen3-8B (familia de origen) | 8,2B (aproximado) | no disponible en la informacion | no disponible en la informacion | Hugging Face | Arquitectura base sobre la que se construye el modelo |

## Limitaciones y advertencias

- No se ejecuto un control con el mismo entrenamiento y sin bucle, por lo que cualquier diferencia respecto al base no puede atribuirse al mecanismo de loop.
- El modelo no sigue el formato de tool-call de Halo, lo que produce 0,0% en la metrica principal de la competicion; los resultados utiles son solo los de la columna de primera solucion escrita.
- Solo se evaluo programacion competitiva; no hay datos sobre otras tareas de codigo, razonamiento general o matematicas.
- El contexto de servicio recomendado es de 32K, inferior a los 64K de salida usados en la evaluacion de referencia de NVIDIA, lo que impide comparaciones directas.
- Idiomas: solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion y de soluciones incorrectas no caracterizado: no se publican tasas de error fuera de los benchmarks citados.
- La licencia NVIDIA Open Model License impone condiciones de uso comercial que deben revisarse antes de produccion; los datos de entrenamiento incluyen material CC-BY-4.0 (OpenCodeReasoning-2).
- La arquitectura personalizada exige codigo de inferencia especifico; desplegarlo con herramientas estandar fallara.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ItsMaxNorm/Nemotron-Cascade-8B-CodeRL-Ralston-Loop
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-8B-Intermediate-ckpts
- Codigo de la competicion y plugin de vLLM: https://github.com/MAXNORM8650/halo
- Dataset de SFT: https://huggingface.co/datasets/ItsMaxNorm/cascade-loop-code-sft-150m
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset OpenCodeReasoning-2: https://huggingface.co/datasets/nvidia/OpenCodeReasoning-2
