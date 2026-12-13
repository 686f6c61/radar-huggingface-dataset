# anik-jha/Qwen3.6-35B-A3B-coding-reap50-GGUF

## Resumen

Qwen3.6-35B-A3B coding specialist es un derivado podado del modelo MoE Qwen/Qwen3.6-35B-A3B, publicado por anik-jha en formato GGUF para llama.cpp. El autor elimina la mitad de los expertos de cada capa (128 de 256) mediante puntuacion REAP sobre una mezcla de calibracion orientada a codigo, y despues cuantiza con matriz de importancia (imatrix). El resultado es un especialista en codigo de aproximadamente 18.500 millones de parametros reales (segun safetensors del repo) que cabe en presupuestos de memoria donde el modelo completo no entra.

El modelo es el artefacto principal del paper *Half the Experts, All the Code* (arXiv:2607.16721), aceptado en el COLM 2026 Workshop on Efficient Reasoning. Su tesis central es que, a igual presupuesto de memoria, podar expertos y cuantizar a 4-5 bits supera a la cuantizacion agresiva a 2 bits del modelo completo en HumanEval+. El autor advierte explicitamente de que el intercambio es real: la perplejidad en dominios generales aproximadamente se duplica, por lo que debe tratarse como especialista en codigo y no como asistente general.

Es relevante ahora porque demuestra una via practica para reducir el coste de inferencia de modelos MoE sin reentrenar, con seleccion de expertos reproducible (el JSON de seleccion esta publicado en el repositorio `moep`) y compatibilidad con cualquier runtime de llama.cpp. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), podado a 128 de 256 expertos por capa |
| Parametros totales | 18.543.997.568 (dato real de safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (imatrix), Q5_K_M (imatrix); repo de 24,6 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (aviso upstream de Qwen3.6-35B-A3B conservado) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 256 expertos por capa. El proceso de derivacion consiste en una poda one-shot: se puntuan los expertos con el criterio REAP sobre una mezcla de calibracion con alta proporcion de codigo y se eliminan 128 de 256 en cada capa, conservando el resto de los pesos. No hay reentrenamiento ni destilacion posteriores segun la informacion disponible; la "cirugia" es reproducible a partir del checkpoint base usando el repositorio `moep` y el JSON de seleccion de expertos incluido en `artifacts/selections/`.

Tras la poda, el autor cuantiza con matriz de importancia (imatrix) en Q4_K_M y Q5_K_M. La innovacion tecnica destacable es metodologica: demuestra que la seleccion de expertos guiada por dominio, combinada con cuantizacion de 4-5 bits, conserva mejor el rendimiento en codigo que comprimir el modelo completo a 2 bits al mismo presupuesto de memoria. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de calibracion ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de codigo: el eje central del modelo; los benchmarks reportados son HumanEval+ y MBPP+.
- Razonamiento sobre codigo y resolucion de problemas de programacion en modo no razonamiento (reasoning off en las evaluaciones).
- Conversacion multi-turno: el tag `conversational` aparece en el repositorio.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de inferencia tipo API.
- Ejecucion en llama.cpp: funciona en cualquier entorno donde corra llama.cpp.
- Capacidades generales de lenguaje: degradadas respecto al modelo base (perplejidad general aproximadamente el doble).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible; los idiomas no se detallan.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Asistente de programacion local: desplegado en una estacion de trabajo con llama.cpp, el modelo ofrece autocompletado y generacion de funciones con un peso de 11,4-13,3 GB, adecuado para equipos sin GPU de datacenter.
- Revision de codigo en CI/CD: integrado como paso de analisis en pipelines, puede generar parches y sugerencias sobre fragmentos de codigo; su tamano permite ejecutarlo en runners con GPU consumer.
- Investigacion sobre poda de MoE: sirve como artefacto de referencia para reproducir y comparar estrategias de seleccion de expertos (REAP frente a otras) usando el JSON de seleccion publicado.
- Generacion de tests unitarios: el modelo puede producir casos de prueba a partir de firmas de funciones y docstrings, aprovechando su especializacion en codigo.
- Migracion y traduccion entre lenguajes: reescritura de fragmentos de un lenguaje a otro con validacion posterior en el pipeline; el rendimiento en HumanEval+ (0,902 en Q4_K_M) respalda la calidad sintactica.
- Prototipado en entornos con memoria limitada: cuando el modelo completo (38 GB en Q8) no cabe, la version Q4_K_M de 11,4 GB permite iterar localmente con calidad de codigo cercana a la del modelo completo cuantizado a 2 bits.
- Educacion y tutoria de programacion en local: explicacion de errores y patrones de codigo en un entorno sin conexion, con la salvedad de que no debe usarse como asistente general.

## Benchmarks y rendimiento

Resultados publicados en la model card (greedy pass@1 via EvalPlus contra llama.cpp, reasoning off):

| Modelo / cuantizacion | Tamano | HumanEval+ | MBPP+ |
|---|---|---|---|
| Poda 50% + Q4_K_M (imatrix) | 11,4 GB | 0,902 | 0,720 |
| Poda 50% + Q5_K_M (imatrix) | 13,3 GB | 0,915 | 0,749 |
| Modelo completo, IQ2_M (referencia, no incluido) | 13,0 GB | 0,896 | 0,730 |
| Modelo completo, Q8 (referencia, no incluido) | 38 GB | 0,890 | 0,772 |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otros benchmarks generales. El autor indica que la perplejidad en dominios no relacionados con codigo aproximadamente se duplica respecto al modelo base.

## Requisitos de hardware

- VRAM estimada: unos 12-14 GB para Q4_K_M (11,4 GB de pesos mas overhead de contexto) y 14-16 GB para Q5_K_M (13,3 GB de pesos).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A10G (24 GB), L4 (24 GB); A100 y H100 sobradas para despliegues concurrentes.
- GPU consumer: si, cabe en tarjetas de 16 GB o mas con Q4_K_M; en 12 GB puede requerir offload parcial a CPU segun la longitud de contexto.
- Despliegue: llama.cpp (libreria oficial del repo), Ollama y otros frontends compatibles con GGUF; el tag `endpoints_compatible` sugiere servidores de inferencia tipo API.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Q4_K_M) | ~18,5 B (podado de 35B-A3B) | no disponible | 0,902 | Apache-2.0 | GGUF |
| Qwen3.6-35B-A3B completo, IQ2_M | 35B (MoE) | no disponible | 0,896 | Apache-2.0 | GGUF |
| Qwen3.6-35B-A3B completo, Q8 | 35B (MoE) | no disponible | 0,890 | Apache-2.0 | GGUF |

La comparativa con alternativas de otros linajes (por ejemplo, especialistas de codigo densos de tamano similar) no esta disponible en la informacion proporcionada. Frente a su propio modelo base, la ventaja medida es clara en el eje memoria-calidad: Q4_K_M supera al IQ2_M del completo con 1,6 GB menos de peso y queda por debajo del Q8 del completo solo en MBPP+ (0,720 frente a 0,772).

## Limitaciones y advertencias

- Especialista en codigo: la perplejidad general aproximadamente se duplica; no debe desplegarse como asistente general.
- La poda puede alterar el comportamiento del modelo, incluida la forma en que rechaza peticiones; la seguridad solo se midio donde la model card lo reporta.
- Riesgo de alucinacion en codigo: los benchmarks miden pass@1, no correccion semantica en dominios especificos; conviene validar la salida en pipelines.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen3.6-35B-A3B.
- Idiomas y longitud de contexto: no disponibles; verificar antes de usarlo en produccion multilingue o con contextos largos.
- Licencia Apache-2.0 permite uso comercial, pero el autor exige que cualquier aplicacion construida sobre el modelo incluya sus propias salvaguardas y cumpla la legislacion aplicable.
- Sin garantia ni responsabilidad: se distribuye "as is"; el autor no responde del uso ni de las salidas.
- Proyecto personal: no afiliado ni respaldado por el empleador del autor.
- Uso prohibido segun el autor: actividades ilegales, malware, acceso no autorizado, fraude, acoso o armas.

## Enlaces

- Hugging Face: https://huggingface.co/anik-jha/Qwen3.6-35B-A3B-coding-reap50-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper (arXiv): https://arxiv.org/abs/2607.16721
- Version de workshop (OpenReview): https://openreview.net/forum?id=dICmf64NCY
- Workshop COLM 2026 on Efficient Reasoning: https://wdlctc.github.io/efficient-reasoning-2026/
- Repositorio de herramientas de poda (moep): https://github.com/anik-jha/moep
