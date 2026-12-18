# dendriteholdings/Ingot-LXII-27B

## Resumen

Ingot-LXII-27B es un modelo de lenguaje de 26.895.998.464 parametros publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que mas se aproxima a el. El modelo base es prism-ml/Ternary-Bonsai-2-27B-gguf, sobre el que se ha realizado un finetune/cuantizacion; los pesos son exactamente los subidos por el minero con hotkey `5EHQoRZ7oWLMLuLPZqYszcDNqy7nsHXTYw9nyFvX2CZLnUwz` (uid 73), a partir de la submission `b55c29cd-15be-44a6-82aa-fcb517ffe9de`.

El interes tecnico reside en que no es un modelo nuevo entrenado desde cero, sino una cuantizacion de baja precision (formato Q2 del ecosistema Ingot) que mantiene una divergencia KL de 0,03034 frente al profesor BF16, ligeramente mejor que la del rey anterior (0,03083) en la misma evaluacion. El repositorio ocupa 10,0 GB y se distribuye en formato GGUF con la libreria llama.cpp, aunque requiere un fork especifico (Dendrite fork de llama.cpp) porque el llama.cpp estandar no ejecuta este layout.

Es relevante ahora como ejemplo de cuantizacion competitiva orientada a preservar fidelidad distribucional, y porque incluye mediciones de rendimiento en GPU (RTX PRO 6000 Blackwell) y en Mac Studio M3 Ultra, ademas de un drafter de decodificacion especulativa (DFlash 2) que acelera la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Ternary-Bonsai-2; la model card menciona rotacion de Hadamard y actualizacion de estado de attention lineal, lo que sugiere un hibrido con attention lineal) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2 (layout de `Ingot-genesis-27B-Q2`); drafter opcional DFlash2 en Q8_0; vision tower mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, solo indica que pertenece a la familia Ternary-Bonsai-2 de Prism ML. La referencia al parche Metal del Dendrite fork que "fusiona la rotacion de Hadamard y la actualizacion de estado de attention lineal" apunta a una arquitectura hibrida con componentes de attention lineal y transformaciones Hadamard, tipicas de modelos cuantizados en ternario o baja precision. El numero de parametros (26.895.998.464) corresponde a los pesos completos registrados por el Hub.

No se especifican datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). El proceso conocido es de cuantizacion/finetune sobre el profesor fijo Ternary-Bonsai-2-27B, evaluado por KL por token de respuesta frente al profesor BF16, ponderando dominios por su cuota de muestras. La innovacion destacable es que la submission ganadora reduce la KL a 0,03034 frente a 0,03083 del rey anterior, y que se acompaña de un drafter de decodificacion especulativa DFlash 2 entrenado para esta familia.

## Capacidades

- Generacion de texto conversacional (`pipeline: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidad multimodal: el archivo principal es solo texto; para entrada de imagenes se puede añadir el vision tower `Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf` o `mmproj-BF16.gguf` del modelo base. La calidad de imagen no esta probada porque el projector se hizo para genesis y Ingot solo puntua el modelo de texto.
- Decodificacion especulativa: soportada mediante el drafter `Ingot-27B-DFlash2-Q8_0.gguf` con `--spec-type draft-dflash --spec-draft-n-max 5`.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Servicio de chat conversacional de baja huella de memoria: con 10,0 GB de repo en GGUF Q2, puede desplegarse en una sola GPU de 96 GB (RTX PRO 6000 Blackwell) o en un Mac Studio M3 Ultra, ofreciendo 137 tok/s de decodificacion en la GPU citada.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar fidelidad distribucional (KL 0,03034) frente a un profesor BF16, util en investigacion sobre cuantizacion ternaria y de baja precision.
- Generacion acelerada en produccion: combinado con el drafter DFlash 2, decodifica aproximadamente 1,8x mas rapido en chat greedy de un solo flujo y 1,3-1,4x con sampling, a cambio de unos 6 GB adicionales de VRAM.
- Despliegue en Apple Silicon: con el Dendrite fork y el parche Metal, alcanza 56,4 tok/s de decodificacion en Mac Studio M3 Ultra (frente a 44,5 tok/s del fork stock), adecuado para entornos sin GPU NVIDIA.
- Experimentacion con vision: añadiendo el projector mmproj del modelo base, puede aceptar imagenes en tareas de descripcion o VQA, aunque la calidad no esta validada.
- Integracion en pipelines de agentes/endpoints: el tag `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI, lo que facilita su inclusion en flujos de texto existentes (tool calling no confirmado).
- Benchmark de inferencia en llama.cpp: util para medir rendimiento de `llama-bench` (pp512 y tg128) en distintas GPU y comparar forks de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica de calidad es la divergencia KL frente al profesor BF16:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model), modelo ganador | 0,03034 |
| KL(teacher ‖ model), rey anterior en la misma eval | 0,03083 |

Rendimiento de inferencia (`llama-bench`, `tg128` y `pp512`):

| Hardware | Build | Decode tok/s | Prompt tok/s |
|---|---|---|---|
| NVIDIA RTX PRO 6000 Blackwell (96 GB) | llama-bench, `-ngl 99 -fa 1` | 137 | 3.865 |
| Mac Studio M3 Ultra (80-core GPU, 512 GB) | PrismML llama.cpp fork stock | 44,5 | 432 |
| Mac Studio M3 Ultra (80-core GPU, 512 GB) | Dendrite fork, parche Metal | 56,4 | 432 |
| RTX 5090 (dato de PrismML para Bonsai 2 PQ2_0) | no disponible | 142 | no disponible |

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 10,0 GB; se necesita al menos ese espacio mas overhead de contexto y KV cache. Con el drafter DFlash 2 Q8_0 se añaden aproximadamente 6 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) medida a 137 tok/s; RTX 5090 reportada por PrismML a 142 tok/s para el modelo base PQ2_0. Otras tarjetas no medidas.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~12-16 GB de VRAM para el modelo solo, aunque no hay mediciones publicadas en RTX 4090 u otras consumer.
- Opciones de despliegue: llama.cpp mediante el Dendrite fork de llama.cpp en el commit `40e2018879d328e41cb0695ecaa862755172612c` (el llama.cpp estandar no lo ejecuta); `llama-server` con `-ngl 99 -fa on --jinja`. vLLM, Ollama y TGI no se mencionan como soportados.
- Latencia y throughput: 137 tok/s decode y 3.865 tok/s prompt en RTX PRO 6000 Blackwell; 56,4 tok/s decode en Mac Studio M3 Ultra con el parche Metal. Con DFlash 2 se estima ~1,8x en greedy y 1,3-1,4x con sampling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LXII-27B | 26.895.998.464 | no disponible | KL 0,03034 vs profesor BF16 | no disponible | GGUF en Hugging Face (requiere Dendrite fork) |
| prism-ml/Ternary-Bonsai-2-27B-gguf (profesor/base) | no disponible | no disponible | referencia BF16 del profesor | no disponible | GGUF en Hugging Face; 142 tok/s en RTX 5090 (PQ2_0) |
| dendriteholdings/Ingot-genesis-27B-Q2 | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face; mismo layout y tokenizer |
| Ingot-LXII-27B con DFlash 2 | igual + drafter | no disponible | ~1,8x decode en greedy | no disponible | GGUF Q8_0 del drafter en Hugging Face |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de usarlo en produccion.
- Idiomas no declarados: el soporte multilingue no esta verificado.
- No es un modelo entrenado desde cero: es una cuantizacion/finetune de un profesor fijo, por lo que hereda sus sesgos y limitaciones, y su calidad se mide solo por KL frente al profesor, no por benchmarks de tareas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 27B cuantizado en Q2, la perdida de precision puede afectar a tareas sensibles.
- Compatibilidad restringida: el llama.cpp estandar no ejecuta el GGUF; se requiere el Dendrite fork en el commit exacto `40e2018`, lo que complica el despliegue y el mantenimiento.
- Vision no validada: el projector mmproj se diseño para genesis, no para estos pesos; la calidad de imagen no esta probada y Ingot solo puntua el modelo de texto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni de soporte a largo plazo.
- El drafter DFlash 2 añade ~6 GB de VRAM y solo acelera la decodificacion en el fork especifico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LXII-27B
- Modelo base (profesor): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Layout y tokenizer de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Vision projector Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Vision projector BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
- Fork de llama.cpp (Dendrite): https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
