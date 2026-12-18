# MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-2B-v3-GGUF es un ajuste fino experimental orientado a tool calling y busqueda multi-salto, derivado de Qwen/Qwen3.5-2B y publicado por MoAusaf en formato GGUF. El modelo se entreno con una etapa de SFT con LoRA enmascarado seguida de RL on-policy con GRPO, y se fusiono con el modelo base mediante interpolacion WiSE-FT 50/50 (0,5 * W_base + 0,5 * W_ft) para conservar las capacidades de seguimiento de instrucciones del base junto con las mejoras en llamadas a funciones.

El modelo esta pensado para entornos de edge AI: el checkpoint en Q4_K_M ocupa aproximadamente 1,26 GB, lo que permite desplegarlo en GPUs de consumo y dispositivos con recursos limitados. Su interes actual radica en que demuestra un flujo completo de destilacion y RL verificable (con verifiers RLVR y trayectorias de entrenamiento publicadas) sobre un modelo de 2B, un tamano en el que el soporte fiable de function calling y razonamiento multi-paso sigue siendo poco comun.

La model card indica que existe una version posterior (v4) con puntuacion macro superior (49,71% en modo think y 50,49% en No-Think en el 2B), por lo que v3 debe considerarse un checkpoint intermedio de una serie en evolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 2B (segun el nombre del modelo y el modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el checkpoint de referencia se evalua en Q4_K_M; no se enumeran otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF y safetensors (el repo incluye ambos formatos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se entrena en dos etapas: SFT con LoRA enmascarado por segmentos (segment-delta masked SFT) y RL on-policy con GRPO usando 7 verificadores deterministas RLVR. Posteriormente se fusiona con el base mediante WiSE-FT con alpha 0,5, de modo que los pesos finales son la media ponderada entre el modelo base y el ajustado. El repositorio incluye tanto el artefacto WiSE-FT 0,5 como el LoRA completo (alpha 1,0).

Los datos de entrenamiento de la version v4 (descritos en la model card, que tambien documenta el linaje de la serie) incluyen 850 trayectorias SFT y 266 escenarios GRPO con llamadas nativas a herramientas, trayectorias multi-salto de web_search y calc adaptadas de MuSiQue (CC-BY-4.0), datos contrastivos de function calling y abstencion por irrelevancia de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado de Tulu-3 (ODC-BY), aritmetica de GSM8K (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias y logs de evaluacion esta publicado como Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 0 solapamientos 13-gram y 8-gram en evaluacion held-out. Para la version v3 concreta no se detallan hiperparametros ni composicion exacta del dataset en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling con formato nativo de herramientas (etiquetas tools) y bucle de ejecucion multi-turno.
- Razonamiento multi-paso y busqueda multi-salto (evaluado en Bamboogle y Google FRAMES).
- Abstencion ante herramientas irrelevantes (evaluado en BFCL v3 Irrelevance).
- Aritmetica asistida mediante herramienta calc (evaluado en GSM8K con tool).
- Modo de razonamiento con etiquetas think, con variante No-Think documentada en la serie.
- Seguimiento de instrucciones con formato estricto (evaluado en IFEval).
- Capacidades multilingues: solo ingles declarado.
- Vision, audio y otras modalidades: no disponible.

## Casos de uso

- Agentes de busqueda multi-salto en edge: el modelo puede orquestar llamadas encadenadas a web_search y calc para responder preguntas que requieren combinar varias fuentes, con un rendimiento de 23,2% Sub-Span EM en Bamboogle que lo hace viable en tareas acotadas de recuperacion.
- Asistentes con function calling en produccion ligera: su 68,99% de AST Accuracy en BFCL v3 Live Simple permite integrarlo como enrutador de herramientas en flujos de atencion al cliente o automatizacion de tareas internas donde el coste por inferencia debe ser minimo.
- Guardarrailes de abstencion en agentes: el 74,17% de precision de abstencion en BFCL v3 Irrelevance lo hace util como capa que decide cuando NO invocar una herramienta, reduciendo llamadas erroneas en pipelines con APIs costosas.
- Despliegue en dispositivos con GPU integrada: con 1,26 GB en Q4_K_M cabe en GPUs de consumo y en equipos edge, sirviendo como motor local de un asistente con acceso a herramientas del sistema (calendario, calculadora, busqueda local).
- Prototipado de pipelines de agentes con verificacion: al publicarse las trayectorias de entrenamiento y los logs de evaluacion, es adecuado para investigar tecnicas de RLVR y destilacion sobre modelos pequenos antes de escalar a tamanos mayores.
- Automatizacion de calculo asistido: con la herramienta calc y un 53,5% de Exact Match en GSM8K en v3, puede integrarse en flujos donde la aritmetica se delega a una herramienta externa y el modelo solo planifica y formatea el resultado.
- Evaluacion comparativa de tecnicas de fusion (WiSE-FT): el repositorio incluye tanto el checkpoint fusionado como el LoRA completo, lo que permite reproducir el efecto de la interpolacion sobre el rendimiento en tareas de herramientas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados). La model card tambien incluye una tabla comparativa con controles base y la version v4; se reproducen aqui los valores de v3 y de los controles relevantes.

| Benchmark | Metrica | 2B Base (No-Think) | 2B-v3 | 2B-v4 (think) | 2B-v4 (No-Think) |
|---|---|---|---|---|---|
| Bamboogle (N=125) | Sub-Span EM | 24,00% | 23,20% | 19,20% | 20,00% |
| Bamboogle (N=125) | Token F1 | 8,22% | 16,44% | 12,61% | 9,77% |
| Google FRAMES (N=150) | SubEM | 13,33% | 8,00% | 14,00% | 10,00% |
| BFCL v3 Live Simple (N=258) | AST Accuracy | 59,69% | 68,99% | 69,38% | 55,43% |
| BFCL v3 Irrelevance (N=240) | Abstention Accuracy | 90,83% | 74,17% | 74,58% | 91,25% |
| IFEval (N=541) | Prompt Strict | 64,88% | 39,93% | 55,08% | 58,78% |
| GSM8K (N=200) | Exact Match | 66,00% | 53,50% | 66,00% | 67,50% |

La media no ponderada de 6 benchmarks (N=1.514) pasa de 53,12% en el base 2B a 44,63% en v3 y 49,71% en v4 en modo think. Los datos se obtuvieron en GGUF Q4_K_M con temperatura 0,0 y un arnes de evaluacion propio.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,26 GB de pesos en Q4_K_M, mas overhead de contexto y runtime; el repo pesa 1,5 GB en total. No se proporcionan cifras oficiales de VRAM pico.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo cabe en GPUs de consumo y en aceleradores edge.
- Cabe en GPU de consumo: si, en tarjetas con al menos 2-3 GB de VRAM libre en Q4_K_M (no se detallan modelos concretos).
- Opciones de despliegue: llama.cpp / llama-server (usado en la evaluacion del autor), formatos GGUF compatibles con Ollama y otros runtimes GGUF; el repo incluye tambien safetensors para cargas con frameworks estandar.
- Latencia y throughput: no disponible (la model card omite los tiempos de ejecucion por inconsistencias en las ejecuciones del arnes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-2B-v3-GGUF | 2B | no disponible | Si (BFCL v3 Live Simple 68,99%) | Apache-2.0 | GGUF y safetensors en HF |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | No especializado | Apache-2.0 | HF |
| Inkling-2-Distill-Qwen3.5-2B-v4-GGUF | 2B | no disponible | Si (media macro 49,71% think) | Apache-2.0 | GGUF en HF |

La comparativa se limita a los modelos de la misma familia y base presentes en la informacion proporcionada; no se dispone de datos de otros modelos de 2B comparables.

## Limitaciones y advertencias

- El checkpoint v3 tiene un rendimiento inferior al modelo base en varios benchmarks (media macro 44,63% frente a 53,12% del base 2B en No-Think), incluyendo caidas notables en IFEval (39,93% frente a 64,88%) y en abstencion BFCL Irrelevance (74,17% frente a 90,83%).
- Existe una version v4 posterior con mejoras documentadas; v3 se presenta como checkpoint intermedio y la propia model card recomienda v4.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion en tareas de busqueda multi-salto: el Sub-Span EM en Bamboogle (23,2%) y la precision en FRAMES (8%) son bajos en terminos absolutos.
- Todos los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- El modelo es experimental y no se documentan evaluaciones de seguridad, sesgos ni robustez en produccion.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantias ni soporte del autor.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3-GGUF
- Pesos companion (safetensors): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v3
- Version v4: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-2B-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de trayectorias y logs: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
