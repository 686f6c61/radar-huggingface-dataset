# Jpluethe/Femto-Mini-1.0-26B-Snapdragon-X2-GGUF

## Resumen

Femto-Mini-1.0-26B-Snapdragon-X2-GGUF es una variante experimental de cuantizacion del modelo Femto Mini 1.0 26B (publicado en GGUF por femtoAI), preparada por el usuario Jpluethe para ejecutarse en el Snapdragon X2 Elite Extreme de Qualcomm bajo Linux ARM64. No es un modelo entrenado desde cero, sino un repack derivado que re-codifica una unica matriz (la proyeccion de salida, de Q3_K a Q8_0) sobre el GGUF original de 6,19 GB, elevando el fichero resultante a 6.482.128.800 bytes.

El interes de esta ficha radica en que documenta una ruta de inferencia local en un SoC ARM64 de portatil (ASUS Zenbook A16, 48 GB de memoria compartida) usando un fork especifico de llama.cpp de femtoAI que implementa expertos ternarios con cuantizacion PTQ1_0 y rotaciones de Hadamard. El resultado medido en CPU es de 21,91 tokens/s de decodificacion en mediana, frente a 22,32 tokens/s de la version upstream, es decir, un ligero empeoramiento de rendimiento a cambio de mayor precision en una unica capa.

El modelo base pertenece a la familia Femto Mini 1.0, una arquitectura de mezcla de expertos (MoE) de 26.000 millones de parametros, distribuida bajo licencia Apache 2.0. Esta variante concreta no ha recibido descargas ni interacciones en el momento de redactar la ficha, y el autor la marca explicitamente como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun el modelo base Femto Mini 1.0 26B |
| Parametros totales | 26B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; proyeccion de salida en Q8_0 en esta variante (Q3_K en el upstream); 48 tensores de expertos ternarios en PTQ1_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (6.482.128.800 bytes) |

## Arquitectura y entrenamiento

El modelo base Femto Mini 1.0 26B es una arquitectura MoE de 26.000 millones de parametros. El fork de llama.cpp de femtoAI (github.com/femtosense/llama.cpp) anade soporte para expertos ternarios cuantizados con el esquema PTQ1_0 y para rotaciones de Hadamard aplicadas sobre los pesos, tecnicas orientadas a comprimir de forma agresiva los expertos manteniendo la fidelidad numerica. Los lectores GGUF estandar pueden no reconocer estos tensores, por lo que es necesario usar el fork o un build compatible.

Esta variante concreta no implica entrenamiento adicional alguno. El proceso de repack parte del GGUF original de 6,19 GB (Q3_K en la proyeccion de salida) y re-codifica unicamente esa matriz a Q8_0, generando un fichero de 6,48 GB. Los otros 703 tensores, incluidos los 48 tensores de expertos ternarios, permanecen sin cambios. El autor advierte que el proceso aumenta el uso de memoria y no recupera la precision perdida previamente por la compresion Q3_K. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto en local sobre CPU ARM64 (Oryon) bajo Linux.
- Inferencia con llama.cpp mediante un fork especifico que soporta expertos ternarios PTQ1_0 y rotaciones de Hadamard.
- Compatibilidad con ficheros GGUF en memoria compartida (48 GB en el Snapdragon X2 Elite Extreme).
- Razonamiento y generacion de codigo o matematicas: no disponible (no se describe en la informacion proporcionada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en portatiles ARM64: el modelo base cabe en memoria compartida de 48 GB y esta variante se ha medido en un ASUS Zenbook A16 con Snapdragon X2 Elite Extreme, por lo que es adecuado para ejecutar un LLM de 26B sin GPU dedicada.
- Prototipado de cuantizacion ternaria: el fork de llama.cpp con PTQ1_0 y rotaciones de Hadamard permite investigar el impacto de la cuantizacion en expertos MoE sobre texto generado.
- Evaluacion de rendimiento CPU en ARM64: los datos proporcionados comparan la decodificacion mediana entre la version upstream (22,32 tokens/s) y esta variante (21,91 tokens/s), util para decidir que fichero usar.
- Reproducibilidad de builds: los scripts setup.sh, build.sh y repack.sh del repositorio permiten reconstruir localmente el fichero de 6.482.128.800 bytes y verificar el SHA-256.
- Integracion con llama.cpp personalizado: el modelo y su formato requieren el fork; util para equipos que mantengan un build propio compatible con tensores no estandar.
- Comparacion A/B de precision en la proyeccion de salida: los tres tests cortos greedy del autor produjeron texto identico entre versiones, lo que sirve para validar pipelines de repack.

## Benchmarks y rendimiento

| Prueba | Upstream 6,19 GB | X2 output 6,48 GB |
|---|---:|---:|
| Decodificacion mediana (CPU) | 22,32 tokens/s | 21,91 tokens/s |
| Tres tests cortos greedy | Texto identico | Texto identico |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las pruebas se realizaron en una unica maquina, con un enlace DSP en segundo plano en curso; el autor indica que la version upstream es el mejor punto de partida y que no se han evaluado calidad general, comportamiento en contexto largo ni estabilidad termica.

## Requisitos de hardware

- Memoria compartida: 48 GB en el ASUS Zenbook A16 con Snapdragon X2 Elite Extreme; el fichero GGUF ocupa 6,48 GB (6,19 GB en upstream).
- CPU: ARM64 (nucleos Oryon de Qualcomm) bajo Linux.
- GPU dedicada: no disponible; el autor menciona Hexagon v81, pero no se describen requisitos ni resultados en ese acelerador.
- Despliegue: llama.cpp con el fork de femtoAI (github.com/femtosense/llama.cpp); los lectores GGUF estandar pueden no cargar los tensores ternarios.
- Rendimiento: 21,91 tokens/s de decodificacion mediana en CPU en esta variante; 22,32 tokens/s en upstream.
- Integridad: SHA-256 local del fichero X2: 19647d7a05c9c57a8b493a394498cd0351d75b964fb5189966642b48e2b98dbd.
- No se indica soporte para vLLM, TGI ni Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Femto Mini 1.0 26B (upstream, 6,19 GB) | 26B | no disponible | 22,32 tokens/s en CPU X2 | Apache 2.0 | Hugging Face (femtoAI) |
| Femto-Mini-1.0-26B-Snapdragon-X2-GGUF (esta variante, 6,48 GB) | 26B | no disponible | 21,91 tokens/s en CPU X2 | Apache 2.0 | Hugging Face (Jpluethe) |
| Alternativa externa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Variante experimental: el autor la describe como experimento independiente y recomienda la version upstream como punto de partida.
- Incompatibilidad potencial con lectores GGUF estandar: los tensores PTQ1_0 y las rotaciones de Hadamard requieren el fork de femtoAI.
- Mayor uso de memoria (6,48 GB frente a 6,19 GB) sin recuperar precision perdida en la compresion Q3_K.
- Sin evaluacion de calidad: no hay benchmarks de tarea; solo tres tests cortos greedy.
- Sin evaluacion de contexto largo ni estabilidad termica; las pruebas se hicieron en una unica maquina con un enlace DSP en segundo plano.
- Sin afiliacion con femtoAI, ASUS ni Qualcomm; se trata de un trabajo de terceros.
- Idiomas, sesgos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no obstante, la naturaleza experimental del repack aconseja validacion previa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jpluethe/Femto-Mini-1.0-26B-Snapdragon-X2-GGUF
- Modelo base (GGUF): https://huggingface.co/femtoAI/femto-mini-1.0_26B_GGUF
- Fork de llama.cpp de femtoAI: https://github.com/femtosense/llama.cpp
- Repositorio de scripts y mediciones: https://github.com/JLuethe/snapdragon-x2-femto-mini
- Resultados CPU (CSV): https://github.com/JLuethe/snapdragon-x2-femto-mini/blob/main/results/cpu.csv
