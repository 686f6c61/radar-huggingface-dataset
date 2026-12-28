# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3

## Resumen

`dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3` (SR3-crit) es un modelo de lenguaje de investigacion de 3.ª generacion de la serie SemSimula, publicado por el usuario dimitarpg13 bajo licencia CC-BY-4.0. No es un transformer: pertenece a la familia de "conservative language models" basados en mecanica lagrangiana, en los que cada token se integra como una particula amortiguada bajo un potencial escalar, sin bloques de atencion. El modelo es una ablacion de mecanismo de SR2 en la que los modos rigidos del potencial se amortiguan de forma critica.

La relevancia de esta ficha es metodologica: SR3-crit forma parte de un estudio escalera pre-registrado sobre OpenWebText en el que todos los brazos comparten arquitectura, corpus, calendario y semilla, cambiando solo la regla de amortiguamiento. Entrenado sobre exactamente 532.480.000 tokens (32.500 pasos x 32 x 512, semilla 0), alcanza una perplejidad de validacion de 63,28 con bloque 512, un 8,5 % peor que SR2 (58,32). El resultado es que el amortiguamiento critico de los modos rigidos elimina la oscilacion y degrada el modelo, lo que sugiere que la ganancia del modelo de segundo orden procede precisamente de la oscilacion de los modos rigidos y no de la inercia en si.

El ID del modelo indica una configuracion de profundidad 2 capas (`d384-l2`) y del orden de 0,3 GB de pesos, coherente con un modelo de investigacion pequeno para estudios de mecanismo, no con un modelo orientado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo de segundo orden con potencial escalar y metricas riemannianas (integracion BAOAB de flujo amortiguado exacto, formulacion en espacio de Fock) |
| Parametros totales | No disponible (la model card indica que no se anaden parametros respecto a SR2; el repo ocupa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las evaluaciones se realizan con bloque de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria `pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

SR3-crit es una variante de SR2 dentro de la serie SemSimula (coleccion Semantic Simulation Gen 3). En lugar de atencion, el modelo integra cada token como una particula amortiguada bajo un potencial escalar, con metrica de Jacobi y decodificacion denoising conservativa (model card: "conservative-language-model", "scalar-potential", "lagrangian-mechanics", "energy-based-model", "physics-informed", "riemannian-geodesics", "anisotropic-gaussian-potential", "baoab", "fock-space", "parflm"). SR2 integra exactamente las 16 direcciones mas rigidas del potencial de cada token como osciladores amortiguados a una tasa base gamma_0 = 0,1, lo que supone una relacion de amortiguamiento gamma_0/(2 omega) de aproximadamente 0,03 para el modo mas rigido de un token tipico: el modo completa mas de un ciclo dentro de un paso de capa y conserva alrededor del 82 % de su amplitud.

La unica diferencia de SR3-crit es la regla de amortiguamiento: fija la tasa de cada modo rigido a gamma_0 + 2 omega_i (amortiguamiento critico sobre la tasa base), de modo que el modo se asienta en su pozo sin sobreoscilacion. La velocidad entre capas se conserva, las direcciones fuera de los modos rigidos mantienen gamma_0 y no se anaden parametros. La tasa se inyecta en el mismo flujo amortiguado exacto que usa SR2 (ambas sub-pasos A), el complemento conserva su friccion en el paso O. La model card indica que el interruptor se verifico antes del entrenamiento: apagado es identico bit a bit a SR2. Los tags mencionan "cfc", "live-gradients", "position-dependent-damping", "second-order" y "matched-token-budget".

El entrenamiento usa el corpus Skylion007/openwebtext con un presupuesto de 532.480.000 tokens en 32.500 pasos (32 x 512), con la misma semilla (0) y el mismo calendario que el resto de la escalera Gen 3. El estudio esta pre-registrado en el repositorio del paper (`SR_Series_Settling_and_Refinement.md`) con predicciones ex ante (SC1'-SC5) y una seccion de salud del entrenamiento: 0 disparos de watchdog, 0 capturas de picos, monitor SCAF limpio en todas las auditorias y norma de gradiente maxima inferior a 2. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante decodificacion conservativa (denoising energy-based), no mediante atencion.
- Modelo de investigacion para ablacion de mecanismo: comparaciones controladas de reglas de amortiguamiento en modelos fisicamente informados.
- Soporte de function calling / tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: integracion de segundo orden con inercia entre capas y flujo amortiguado exacto en un subconjunto de 16 modos rigidos por token; no se reportan modos de pensamiento, vision ni audio.

## Casos de uso

Estos casos asumen el uso realista de un modelo de investigacion pequeno (0,3 GB, perplejidad 63,28 en OpenWebText), no de un modelo de produccion:

- Estudio de ablacion de mecanismos: reproducir la comparacion entre SR2, SR3-crit, el brazo de amortiguamiento aprendido y FO-b con el mismo presupuesto de tokens y semilla para aislar el efecto de la oscilacion de los modos rigidos.
- Investigacion en modelos sin atencion: utilizarlo como punto de partida para estudiar alternativas de mezcla entre tokens basadas en potenciales y metricas riemannianas en lugar de atencion.
- Validacion de propagadores fisicamente informados: comprobar que el flujo BAOAB implementado converge y se asienta dentro de 0,30 nats de deriva, tal como se hizo en la prueba de flujo por capas.
- Analisis de estabilidad de entrenamiento: usar los registros de norma de gradiente y del monitor SCAF como referencia de una ejecucion sin picos ni fugas.
- Docencia y divulgacion: mostrar de forma experimental por que aumenta el amortiguamiento en un modelo de segundo orden afecta a la perplejidad en un corpus de 532 millones de tokens.
- Reproducibilidad de estudios pre-registrados: auditar el cumplimiento de las predicciones SC1'-SC5 declaradas antes de ejecutar los entrenamientos.
- Generacion de texto controlada en dominios ingleses con decodificacion por descenso de energia: no recomendado en produccion por la perplejidad alta, pero util para experimentos con restricciones energeticas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en OpenWebText, split de validacion, bloque 512:

| Modelo (brazo de la escalera) | Amortiguamiento del modo mas rigido | Perplejidad asentada | Diferencia frente a SR2 |
|---|---|---:|---:|
| SR2 | Ligero: gamma_0 = 0,1, relacion total ~0,03 | 58,32 | — |
| SR2 con amortiguamiento aprendido zeta(h) | Moderado: ~0,59 (capa 0) y ~0,39 (capa 1) | 59,29 | +1,7 % |
| FO-b (primer orden, sin inercia) | Sobre-amortiguado: sin velocidad en ninguna direccion | 61,16 | +4,9 % |
| SR3-crit (este modelo) | Critico: relacion total ~1,03 | 63,28 | +8,5 % |

Detalles de SR3-crit: perplejidad asentada 63,28 (media de las tres ultimas evaluaciones cada 500 pasos con bloque 512: 63,15, 63,48 y 63,23); mejor valor 61,27 en el paso 31.000. Predicciones pre-registradas: SC3' (quede 3 % o mas detras de SR2 hacia FO-b, apuesta 25 %) -> HIT (+8,5 % y por detras de FO-b); SC1' (dentro de +1 % de SR2, 50 %) -> MISS; SC2' (supere a SR2 en 2 %, 25 %) -> MISS; SC4/umbral 1 (como mucho el +3,9 % de SR2, apuesta 60 %) -> HIT (+3,6 %); SC5 (flujo por capas converge dentro de 0,15 nats, apuesta 60 %) -> MISS (0,30 nats, con deriva).

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,3 GB, por lo que la inferencia en precision nativa cabe con holgura en GPU consumer de 8-16 GB (p. ej. RTX 3060, RTX 4060, RTX 4090), en funcion del tamano real de parametros y del buffer del integrador.
- GPU recomendadas: no disponibles; al tratarse de un modelo de investigacion, se espera una GPU unica de gama media o alta. El entrenamiento se realizo con 32 x 512 tokens por paso, pero la model card no informa la GPU utilizada.
- Cabe en GPU consumer: si, segun el tamano del repo (0,3 GB) y salvo que se requiera un integrador de segundo orden con alta precision (float64) para la estabilidad del flujo BAOAB.
- Opciones de despliegue: pesos PyTorch con `library_name: pytorch`; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser transformer esos runtimes estandar no aplican. Despliegue mediante scripts personalizados de la serie SemSimula.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SR3-crit (este modelo) | No disponible | No disponible (evaluado a 512) | 63,28 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| SR2 (`semsimula-ladder-live-owt-d384-l2-none-norc-sr2`) | No disponible | No disponible (evaluado a 512) | 58,32 | CC-BY-4.0 (segun coleccion) | Hugging Face (dimitarpg13) |
| SR2 + amortiguamiento aprendido zeta(h) (`...-sr2-gzh`) | No disponible | No disponible (evaluado a 512) | 59,29 | CC-BY-4.0 (segun coleccion) | Hugging Face (dimitarpg13) |
| FO-b (`...-sr2-fob`) | No disponible | No disponible (evaluado a 512) | 61,16 | CC-BY-4.0 (segun coleccion) | Hugging Face (dimitarpg13) |

Los cuatro brazos comparten arquitectura, corpus, calendario y semilla, por lo que la comparativa es directa en perplejidad. No se dispone de datos para comparar con transformers de tamano equivalente.

## Limitaciones y advertencias

- Rendimiento pobre frente a sus propios controles: 63,28 de perplejidad es un 8,5 % peor que SR2 y superior a FO-b (61,16), un modelo sin inercia. No es un modelo de uso general.
- Solo ingles; no se declara soporte multilingue.
- Ventana de contexto no disponible y evaluacion limitada a bloques de 512 tokens.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de verdad factual ni de tareas.
- La metrica de perplejidad del model-index figura como `verified: false`; es un resultado declarado por el autor.
- El resultado negativo (SC1' y SC2' no cumplidas, SC5 con deriva de 0,30 nats) describe una hipotesis refutada, no un modelo afinado para produccion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion y obligaciones de licencia; el contenido del dataset OpenWebText tiene sus propias condiciones.
- Sin soporte declarado en runtimes estandar (vLLM, llama.cpp, Ollama, TGI); requiere el codigo de la serie SemSimula, lo que anade coste de integracion.
- Modelo de investigacion con 692 descargas y 0 likes en el momento de la consulta; sin mantenimiento declarado por un equipo.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3
- Modelo base SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo de amortiguamiento aprendido: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- Brazo de primer orden (sin inercia): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Coleccion de amortiguamiento dependiente de la posicion (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Coleccion Gen 3 (CFC, BAOAB, gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion primer frente a segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro y asentamiento de la serie: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Prueba de flujo por capas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md#n-per-layer-flow
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
