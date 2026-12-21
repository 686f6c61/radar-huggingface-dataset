# lollofam/Inkling-2-Mini-TTH-v2

## Resumen

Inkling-2-Mini-TTH-v2 es un adaptador LoRA (rsLoRA sobre las capas L6-L17) publicado por Lorenzo Famiglini (usuario lollofam) sobre el modelo base congelado thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4B parametros totales y 3,4B activos. El adaptador convierte ese backbone en lo que el autor denomina un "calibrated anytime decision net" y un verificador selectivo con etiquetas think: permite salidas tempranas sin generar tokens (System 1), puntuacion de cinco modalidades en un solo prefill y verificacion calibrada tras razonamiento.

El problema que aborda es el coste de inferencia en tareas de decision estructurada (clasificacion, ranking, puntuacion, eleccion multiple): en lugar de generar siempre una traza completa con etiquetas think, el modelo puede responder en modo loop2 (30 capas, sin tokens generados, con una reduccion de latencia declarada del 40%) o en modo s1 (42 capas, 0 tokens), y solo activar el razonamiento completo en los campos ambiguos mediante un umbral de confianza (tau=0.7873). La relevancia actual reside en que propone un mecanismo de computo selectivo y calibrado (ECE, AUROC, AURC) sin duplicar pesos en VRAM, algo util para despliegues con presupuesto de latencia estricto.

El repositorio ocupa 0,2 GB, se distribuye en formato safetensors bajo licencia Apache 2.0 y esta etiquetado como compatible con endpoints. No se declaran idiomas soportados ni pipeline en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini) con adaptador rsLoRA en capas L6-L17 y conmutacion de mascara causal/bidireccional en tiempo de ejecucion |
| Parametros totales | 26,4B (modelo base); tamano del adaptador no disponible |
| Parametros activos | 3,4B (MoE del modelo base) |
| Longitud de contexto | No disponible (se mencionan ventanas de prefijo de 128, 256 y 512 tokens y trazas de hasta 1024 tokens en evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de un backbone MoE congelado de 26,4B parametros totales y 3,4B activos. Sobre el se aplica un adaptador rsLoRA conmutable en las capas L6-L17, junto con un mecanismo de conmutacion de mascara causal/bidireccional en tiempo de ejecucion, de modo que un unico backbone cubre tres regimenes: salida temprana Loop 2 (30 capas), System 1 completo Loop 2+3 (42 capas) y verificacion Think-Then-Head tras razonamiento. El adaptador se entrena con una perdida combinada 0,50·L_gold + 0,50·L_KL (destilacion soft-teacher de S2 a S1) y una perdida adicional de calibracion para Loop 2 (+0,25·L_loop2).

El entrenamiento parte de un checkpoint "Phase 5" sin profesor externo con 48,4k registros de identificacion, al que se anaden 10.000 trazas on-policy generadas con Inkling-2-Mini a temperatura T=1.0 (2.000 por modalidad: noul, choice, score, rank y multi_choice), con un coste declarado de 1,19 dolares en OpenRouter y sin solapamiento con los conjuntos OOD, Blind-5 ni JevBench/Decision Index. Se incorpora calibracion aumentada por prefijo (128/256/512/full) para eliminar el exceso de confianza en trazas parciales y permitir parada temprana adaptativa. El autor afirma que el modelo resultante supera a la cabeza lm_head en todas las metricas evaluadas.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think en modo Think-Then-Head (hasta 1024 tokens de razonamiento configurables).
- Decision estructurada en cinco modalidades: respuesta abierta (noul), eleccion simple (choice), puntuacion (score), ranking (rank) y eleccion multiple (multi_choice).
- Salida temprana sin generacion de tokens (System 1) en dos niveles: Loop 2 (30 capas, reduccion de latencia declarada del 40%) y Loop 2+3 (42 capas).
- Puntuacion de 1 a 64 preguntas en paralelo dentro de un unico prefill, con 0% de violaciones sintacticas segun el autor.
- Verificacion calibrada posterior al razonamiento con umbral de confianza configurable (tau=0.7873) y parada temprana adaptativa.
- Salidas con metricas de calibracion explicitas (ECE, AUROC, AURC, NLL) para decidir si responder en System 1 o escalar a razonamiento.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni multilingueismo en la informacion disponible.

## Casos de uso

- Enrutamiento y clasificacion de tickets de soporte: el modelo puede emitir una decision de categoria en modo loop2 (0 tokens generados, 30 capas) con una latencia declarada un 40% inferior, y escalar a razonamiento completo solo cuando la confianza calibrada cae por debajo de tau=0.7873.
- Evaluacion automatica de respuestas en pipelines de RLHF o control de calidad: la modalidad score permite puntuar respuestas candidatas en un unico prefill, con 1 a 64 preguntas en paralelo y sin violaciones sintacticas declaradas.
- Ranking de resultados en motores de busqueda o recomendacion: la modalidad rank ordena candidatos en modo System 1 y reserva el razonamiento para los empates o casos ambiguos, reduciendo el coste por consulta.
- Clasificacion multiple en moderacion de contenido: la modalidad multi_choice permite asignar varias etiquetas por item con salida calibrada, util para umbrales de revision humana basados en ECE y AUROC.
- Sistemas de decision con presupuesto de latencia estricto: el modo loop2 (30 capas, 0 tokens) sirve para servir peticiones de alta concurrencia donde no cabe una generacion completa con etiquetas think.
- Verificacion de respuestas de otro modelo en produccion: el modo Think-Then-Head bloquea los campos confiables en 0 tokens y activa razonamiento de hasta 1024 tokens solo en los campos ambiguos, funcionando como verificador selectivo sin duplicar pesos en VRAM.
- Investigacion en calibracion y computo adaptativo: el adaptador expone metricas ECE, AUROC y AURC por modo de operacion, lo que permite estudiar politicas de parada temprana sobre un backbone MoE congelado.

## Benchmarks y rendimiento

Los resultados publicados comparan el checkpoint previo (v1 Base) con TTH-v2 sobre los conjuntos OOD-Dev (600 registros) y Blind-5 (800 registros):

| Benchmark y modo | Pre (v1 Base) | Post (TTH-v2) | Ganancia clave |
|---|---|---|---|
| OOD-Dev (600) · S1 Loop 2 (30L, 0 tok, -40% lat) | 63,67% (AUROC 0,681) | 77,83% (ECE 0,0400, AUROC 0,8219) | +14,2 pt Acc, +14,1 pt AUROC |
| OOD-Dev (600) · S1 Loop 2+3 (42L, 0 tok) | 72,67% (ECE 0,0559, AURC 0,1103) | 79,50% (ECE 0,0423, AURC 0,0682) | +6,8 pt Acc, -38% AURC |
| OOD-Dev (600) · TTH (1024 tok) | 87,17% (ECE 0,0154, NLL 0,3922) | 89,00% (ECE 0,0168, NLL 0,3476, AUROC 0,8568) | +1,8 pt Acc |
| OOD-Dev (T=1.0) · Prefix 128 tok | Sobreconfiado | 83,67% (ECE 0,0328, AUROC 0,8689) | Calibracion para parada temprana |
| Blind-5 (800) · S1 Loop 2+3 (0 tok) | 64,38% (ECE 0,1490, AUROC 0,6726) | 72,50% (ECE 0,0767, AUROC 0,7455) | +8,1 pt Acc, ECE -49% |
| Blind-5 (800) · Selective 25% (~128 tok) | 71,50% (ECE 0,1524, AURC 0,1799) | 79,75% (ECE 0,0803, AURC 0,1190) | +8,3 pt Acc, -34% AURC |
| Blind-5 (800) · TTH (1024 tok) | 87,62% (ECE 0,0362, AUROC 0,7211) | 86,62% (ECE 0,0193, ECI_g 0,9773, AUROC 0,7504) | ECE -47%, +2,9 pt AUROC |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores corresponden a conjuntos propios de evaluacion de decision.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. El modelo base tiene 26,4B parametros totales y 3,4B activos, por lo que el peso en bf16 rondaria los 52-53 GB y en cuantizacion de 4 bits unos 13-14 GB, pero el autor no publica cifras de VRAM ni configuraciones de cuantizacion.
- El adaptador LoRA ocupa 0,2 GB en el repositorio, pero requiere cargar el backbone Inkling-2-Mini completo.
- GPU recomendadas: no disponibles. Por tamano del backbone, un despliegue en bf16 exigiria GPU de 80 GB (A100, H100) o reparto multi-GPU; no se confirma compatibilidad con GPU de consumo.
- No se documenta si cabe en GPU de consumo ni en cuales.
- Opciones de despliegue: la model card indica transformers y endpoints compatibles; la dependencia de instalacion apunta a Unsloth (unsloth y unsloth_zoo) y a un paquete propio inkling_tth con la clase InklingTTH. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el unico dato es la reduccion declarada del 40% de latencia en modo Loop 2 (30 capas) frente al modo completo; no hay cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

No se dispone de comparativas frente a otros modelos de la misma categoria en la informacion proporcionada. La unica comparacion publicada es frente a la version previa del propio adaptador (v1 Base), recogida en la tabla de benchmarks. Como referencia estructural, el backbone es un MoE de 26,4B totales y 3,4B activos, pero no se aportan datos de modelos alternativos con los que contrastar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Inkling-2-Mini-TTH-v2 | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | Disponible en HF |
| Inkling-2-Mini-TTH-v1 | 26,4B totales / 3,4B activos | No disponible | Apache 2.0 | Disponible en HF |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo es un adaptador LoRA sobre un backbone concreto (thinkingmachines/Inkling-2-Mini); no funciona de forma autonoma y hereda las limitaciones del modelo base.
- Los benchmarks publicados son conjuntos propios del autor (OOD-Dev, Blind-5) centrados en tareas de decision; no hay evaluacion en benchmarks estandar ni en tareas generativas abiertas.
- El umbral de confianza tau=0.7873 y las politicas de parada temprana estan calibrados sobre los conjuntos del autor; su transferencia a dominios nuevos no esta verificada.
- En Blind-5, el modo TTH (1024 tokens) obtiene una precision ligeramente inferior a la version previa (86,62% frente a 87,62%), aunque con mejor calibracion (ECE 0,0193 frente a 0,0362).
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentacion de despliegue depende de dependencias instaladas desde repositorios Git (Unsloth), lo que anade riesgo de reproducibilidad.
- No se publican requisitos de hardware, cuantizaciones soportadas ni cifras absolutas de latencia, por lo que el coste real de despliegue debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/lollofam/Inkling-2-Mini-TTH-v2
- Version previa (v1): https://huggingface.co/lollofam/Inkling-2-Mini-TTH-v1
- GitHub: https://github.com/lorenzofamiglini/inkling-2-mini-tth
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en la model card; no se proporciona URL directa)
