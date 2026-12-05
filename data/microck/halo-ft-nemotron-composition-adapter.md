# Microck/halo-ft-nemotron-composition-adapter

## Resumen

Halo-ft-nemotron-composition-adapter es un adaptador LoRA de posentrenamiento publicado por el usuario Microck como entrada para la competición White Circle Halo. Se construye sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer de tipo MoE con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos, fijado a la revision `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`. El adaptador tiene rango 32 y se entreno sobre 2.880 registros sinteticos de tipo "event ledger" con 96 programas de interaccion consultados, usando ocho rangos expert-parallel, una epoca y 151 actualizaciones.

El objetivo del adaptador es la recuperacion y el replay de estados en grafos de eventos compuestos: dado un ledger sintetico, el modelo debe reconstruir estados y conjuntos de identificadores pivote. Sobre 48 grafos de desarrollo con composiciones no vistas, el adaptador recupero 37 estados y tres conjuntos conjuntos de estado e ID pivote, sin aciertos en consultas de dos entidades. Al no alcanzar el umbral conjunto preregistrado, el veredicto primario preregistrado es negativo, tal y como declara el propio autor.

La relevancia de esta ficha es acotada y debe interpretarse con cautela: se trata de un artefacto de investigacion con resultados negativos en su metrica principal, no de un modelo listo para produccion. El repositorio ocupa 7,0 GB e incluye el adaptador experto y denso, un sidecar de router, el estado de reanudacion y la huella del fold. La licencia es OpenMDW 1.1 bajo los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer MoE (modelo base Nemotron-3.5-Lightning-30B-A3B) |
| Parametros totales | 30B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | ~3B en el modelo base (MoE A3B); no disponible para el adaptador |
| Longitud de contexto | no disponible (evaluado hasta 64k en el protocolo del autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (openmdw-1.1), sujeta a los terminos del modelo base |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,0 GB |
| Rango LoRA | 32 |
| Datos de entrenamiento | 2.880 ledgers sinteticos, 96 programas de interaccion |
| Epocas / actualizaciones | 1 epoca, 151 actualizaciones |
| Paralelismo | 8 rangos expert-parallel |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre el modelo base NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer con mezcla de expertos (MoE) de 30B parametros totales y aproximadamente 3B activos por token. El autor menciona un "router sidecar" y un adaptador "experto y denso", lo que sugiere que el LoRA se aplica tanto a las capas densas como a los expertos enrutados del modelo base, con un sidecar separado para el router. El entrenamiento se realizo con ocho rangos expert-parallel, una sola epoca y 151 actualizaciones sobre 2.880 ledgers sinteticos que involucran 96 programas de interaccion.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de su naturaleza sintetica, ni si se aplicaron tecnicas de RLHF o DPO. El autor documenta un protocolo de evaluacion con umbral preregistrado, una desviacion de protocolo fechada el 4 de diciembre de 2026 y un conjunto de 90 controles generales generados con `random.Random(741)` a partir de tres plantillas (aritmetica `(a+b)*c`, retrieval sobre un diccionario de ocho claves y ejecucion de dos iteraciones de `x = (2*x+j)%101`). El generador de controles es reproducible mediante el script `competition/ledger/control-items.py` del fork de la competicion.

## Capacidades

- Replay y recuperacion de estados en ledgers de eventos sinteticos: el adaptador esta disenado para reconstruir estados a partir de grafos de eventos compuestos.
- Recuperacion de conjuntos conjuntos de estado e identificador pivote en consultas de una entidad; el autor reporta cero aciertos en consultas de dos entidades.
- Razonamiento multi-paso sobre grafos de composicion, con evaluacion hasta 32k y 64k de contexto.
- Soporte de tool calling y function calling: no medido segun el autor.
- Capacidades de agentes: no medidas.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: el modelo base emplea etiquetas think; el autor senala que todas las llamadas del base se detuvieron en el limite de 900 tokens de generacion dentro de su razonamiento.

## Casos de uso

- Investigacion sobre replay de estados en ledgers sinteticos: el adaptador sirve como punto de partida reproducible para estudiar como un LoRA de rango 32 modifica el comportamiento de un MoE de 30B en tareas de reconstruccion de estado, con protocolo y controles publicados.
- Reproduccion de experimentos de competicion: el repositorio incluye estado de reanudacion y huella del fold, lo que permite reanudar el entrenamiento y verificar la integridad del fold en un entorno de investigacion.
- Auditoria de protocolos de evaluacion preregistrados: el autor documenta un veredicto negativo y una desviacion de protocolo fechada, lo que lo convierte en un caso de estudio util para metodologia de evaluacion en IA.
- Generacion de controles sinteticos reproducibles: el script `competition/ledger/control-items.py` permite regenerar y verificar los 90 controles generales, util para construir suites de evaluacion deterministas.
- Estudio de limites de generacion en modelos con razonamiento: el hallazgo de que el base agota el limite de 900 tokens dentro de su razonamiento es un caso concreto para analizar politicas de truncado y presupuestos de generacion.
- Base para experimentos de adaptacion sobre Nemotron-3.5-Lightning: el adaptador y su sidecar de router pueden servir como referencia para quien quiera aplicar LoRA sobre las capas de expertos de este MoE, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Precision conjunta (96 grafos, medicion congelada) | 0% | 3,94% |
| Precision conjunta en grafos frescos | 0% | 0% |
| Precision conjunta a 32k de contexto | no disponible | 0% |
| Precision conjunta a 64k de contexto | no disponible | 0% |
| Precision de estado exacto (post-hoc, no preregistrada) | 0% | 23,67% |
| Cumplimiento con presupuesto ajustado | no disponible | por debajo del 90% |
| Aritmetica (conjunto de control pequeno) | no disponible | caida de 2,22 puntos |
| Ejecucion de Python | en el suelo para ambos | en el suelo para ambos |
| Retrieval | en el techo para ambos | en el techo para ambos |
| Instruction following, conocimiento general, tool use | no medidos | no medidos |

Sobre 48 grafos de desarrollo con composiciones no vistas, el adaptador recupero 37 estados y tres conjuntos conjuntos de estado e ID pivote, con cero aciertos en consultas de dos entidades. El autor indica que no se alcanzo el umbral conjunto preregistrado y que el veredicto primario es negativo. El 0% del base en la medicion congelada refleja el limite de 900 tokens de generacion, segun el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es un MoE de 30B en BF16; el repositorio del adaptador ocupa 7,0 GB, pero requiere cargar el base completo.
- El autor indica que el fold local necesita aproximadamente 122 GiB de disco libre incluyendo el modelo base.
- GPU recomendadas: no disponibles. Por el tamano del base (30B BF16), el despliegue en precision completa requiere GPUs de clase A100/H100; no se confirma en la informacion disponible.
- Cabe en GPU de consumo: no disponible. El modelo base de 30B no cabe en BF16 en GPUs de consumo tipicas; no se documentan opciones cuantizadas para este adaptador.
- Opciones de despliegue: libreria transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Microck/halo-ft-nemotron-composition-adapter | 30B base (LoRA r32) | no disponible (evaluado a 64k) | 3,94% precision conjunta; 23,67% estado exacto | OpenMDW 1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 30B totales, ~3B activos | no disponible | 0% precision conjunta con limite de 900 tokens | terminos del modelo base | Hugging Face |
| Adaptador anterior (control negativo) | LoRA sobre el mismo base | no disponible | no disponible | OpenMDW 1.1 | incluido en el repositorio |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al control negativo del propio autor.

## Limitaciones y advertencias

- Veredicto primario negativo: el adaptador no alcanzo el umbral conjunto preregistrado en los 48 grafos de desarrollo.
- Cero aciertos en consultas de dos entidades, lo que limita su uso a consultas de una entidad.
- Precision conjunta del 3,94% en la medicion congelada y 0% en grafos frescos y a 32k y 64k de contexto.
- El 0% del modelo base en la medicion congelada esta contaminado por el limite de 900 tokens de generacion, por lo que la comparacion base-adaptador no es limpia.
- La metrica de estado exacto (23,67%) se especifico despues del veredicto de desarrollo y no estaba preregistrada.
- Cumplimiento con presupuesto ajustado por debajo del 90%.
- Caida de 2,22 puntos en aritmetica sobre un conjunto de control pequeno; no se midieron instruction following, conocimiento general ni tool use.
- Los controles generales no provienen de un dataset publico, sino de un generador propio con `random.Random(741)`; su validez externa es limitada.
- Riesgo de alucinacion: no documentado explicitamente, pero relevante en tareas de reconstruccion de estado donde el modelo debe recuperar identificadores exactos.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: OpenMDW 1.1 bajo los terminos del modelo base; debe verificarse la compatibilidad para uso comercial.
- El adaptador esta pensado como artefacto de investigacion y competicion, no como componente de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Microck/halo-ft-nemotron-composition-adapter
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup: https://huggingface.co/spaces/Microck/nemotron-composition-ledger-adapter
- Dataset de controles: https://huggingface.co/datasets/Microck/halo-ft-nemotron-composition-ledgers
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
