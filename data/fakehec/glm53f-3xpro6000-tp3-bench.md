# fakehec/glm53f-3xpro6000-tp3-bench

## Resumen

GLM-5.3-Flash es un modelo de lenguaje de gran tamano de la familia GLM, evaluado en esta ficha en su variante cuantizada EXL3 a 4 bits por peso (4bpw) y en configuracion tensor-parallel sobre tres GPU. El repositorio `fakehec/glm53f-3xpro6000-tp3-bench` no contiene pesos: es una ficha de benchmarks de serving que documenta el rendimiento y la correccion de respuestas de GLM-5.3-Flash ejecutado con el motor TensorFold sobre tres NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB y 300 W.

El checkpoint real referenciado es `Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold`, en su variante *ablit* (con `o_proj` de las capas 15 a 43 y la capa MTP sustituidas). La configuracion emplea una ventana de contexto de 1.048.576 tokens, cache KV en fp8 y borrador especulativo DFlash2.

La relevancia actual reside en que documenta el despliegue de un modelo de contexto de un millon de tokens en hardware de estacion de trabajo (tres GPU Blackwell de 96 GB), con correcciones de kernel necesarias para TP3 y resultados verificados de velocidad y precision. La version inicial de la ficha publicaba cifras de un motor que daba respuestas incorrectas; esas cifras fueron retiradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia GLM; checkpoint EXL3-4bpw con capa MTP y borrador especulativo DFlash2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 a 4 bits por peso (4bpw); cache KV en fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoint TensorFold EXL3-4bpw (variante *ablit*); pesos no incluidos en este repositorio |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones o mecanismo de atencion) ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO). La informacion disponible se limita a la configuracion de despliegue.

En la configuracion evaluada, el modelo se ejecuta en tensor-parallel sobre tres GPU, con un checkpoint cuantizado EXL3 a 4 bits por peso en el que se han sustituido el `o_proj` de las capas 15 a 43 y la capa MTP. Se emplea cache KV en formato fp8 y decodificacion especulativa con borrador DFlash2. El despliegue TP3 requirio dos parches al motor TensorFold: una espera ausente en el kernel que escribe la cache KV en fp8 (que provocaba respuestas incorrectas) y una correccion en el intercambio entre GPU que hacia que cada GPU enviase a dos pares simultaneamente, lo que ralentizaba el prefill unas cinco veces.

## Capacidades

- Generacion de texto en modo greedy (temperatura 0) con respuestas de chat de 512 tokens.
- Procesamiento de contexto muy largo: se documento una peticion de 960.095 tokens que devolvio correctamente sus cinco numeros ocultos en 233 s.
- Recuperacion de informacion en textos largos: 12 de 12 numeros ocultos en textos largos acertados.
- Razonamiento: 9 de 9 preguntas de razonamiento acertadas.
- Preguntas cortas: 78 de 78 acertadas a temperatura 0.
- Decodificacion especulativa mediante borrador DFlash2.
- Ejecucion en tensor-parallel con motor TensorFold.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Analisis de documentos masivos: el modelo procesa peticiones de hasta 960.095 tokens en una sola pasada (233 s con prefill a unos 4.967 tok/s), lo que permite extraer datos concretos de contratos, informes o expedientes completos sin recuperacion fragmentada.
- Asistentes de chat de larga duracion: con una ventana de 1.048.576 tokens y 512 tokens por respuesta, es adecuado para conversaciones multi-turno con historial extenso.
- Generacion de codigo en produccion: el modelo alcanza 287 tok/s en decode para codigo (rango 262-310), lo que permite integrarlo en pipelines de asistencia o revision de codigo con latencia reducida.
- Serving con concurrencia moderada: con 4 streams produce 288 tok/s y con 8 streams 406 tok/s en total, util para desplegar varias sesiones simultaneas en un nodo de tres GPU.
- Razonamiento y QA sobre textos largos: los resultados de 9/9 en razonamiento y 12/12 en recuperacion de numeros en textos largos lo hacen apto para tareas de verificacion de datos en documentos extensos.
- Evaluacion de infraestructura de inferencia: el repositorio sirve como referencia reproducible (scripts, configuracion y datos crudos) para validar despliegues tensor-parallel en GPU Blackwell con motor TensorFold.

## Benchmarks y rendimiento

Resultados publicados en la ficha (greedy, peticiones sin cache, respuestas de chat de 512 tokens, contadores del motor, mediana):

| Medida | 3 GPU |
|---|---|
| Prefill, prompt de 3.500 tokens | 5.239 tok/s |
| Prefill, prompt de 13.900 tokens | 5.212 tok/s |
| Prefill, prompt de 55.400 tokens | 4.967 tok/s |
| Decode, prosa | 160 tok/s (rango 100-224) |
| Decode, codigo | 287 tok/s (rango 262-310) |
| 4 streams, salida total | 288 tok/s |
| 8 streams, salida total | 406 tok/s |
| Prompt unico de 960.095 tokens | 233 s, cinco numeros ocultos devueltos |

Precision de respuestas (temperatura 0):

| Prueba | Resultado |
|---|---|
| Preguntas cortas | 78 / 78 |
| Numeros ocultos en textos largos | 12 / 12 |
| Preguntas de razonamiento | 9 / 9 |

Las cifras de la primera version de la ficha (937 / 744 / 864 tok/s de prefill, 304 / 324 tok/s de decode y 5,7 tokens por ronda) quedan retiradas por proceder de un motor que daba respuestas incorrectas. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: se recomienda el perfil de tres NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB cada una (288 GB en total) con tensor-parallel TP3; la cache KV en fp8 junto con una ventana de 1.048.576 tokens exige este volumen de memoria.
- GPU recomendadas: 3x RTX PRO 6000 Blackwell Max-Q (96 GB, 300 W). No se documentan resultados en A100, H100 ni en GPU de consumo.
- GPU de consumo: no disponible; no hay datos de ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: motor TensorFold con el parche para TP3 (espera en el kernel de cache KV fp8 y correccion del intercambio entre pares). No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 4.967 a 5.239 tok/s segun longitud de prompt; decode de 160 tok/s en prosa y 287 tok/s en codigo; 288 tok/s con 4 streams y 406 tok/s con 8 streams; 233 s para un prompt de 960.095 tokens.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria ni de la misma familia.

## Limitaciones y advertencias

- Este repositorio no contiene pesos del modelo: es una ficha de benchmarks. Los pesos deben obtenerse de `Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold`.
- Los resultados de la version inicial de la ficha fueron retirados por proceder de un motor que daba respuestas incorrectas; cualquier cifra anterior debe descartarse.
- El despliegue en TP3 requiere dos parches al motor TensorFold (kernel de cache KV fp8 e intercambio entre pares); sin ellos se producen respuestas incorrectas o un prefill hasta cinco veces mas lento.
- Los benchmarks se obtuvieron en modo greedy con peticiones sin cache y respuestas de 512 tokens; el rendimiento en otros regimenes (muestreo, cache de prompt, respuestas mas cortas o mas largas) no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de seguridad.
- La licencia MIT figura en la ficha del repositorio de benchmarks; no se especifica la licencia del checkpoint de pesos referenciado en la informacion disponible.
- La variante *ablit* sustituye componentes del modelo (`o_proj` de capas 15-43 y capa MTP), por lo que puede diferir en comportamiento respecto al modelo original.
- No se documenta soporte de tool calling, agentes, vision ni audio, por lo que no deben asumirse en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/fakehec/glm53f-3xpro6000-tp3-bench
- Checkpoint de pesos: https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-EXL3-4bpw-TensorFold
- Repositorio de benchmarks, parches y datos crudos: https://github.com/fakehec/glm53f-3xpro6000-tp3
- Receta en 2 GPU de MiaAI-Lab: https://github.com/MiaAI-Lab/GLM-5.3-Flash-2x-RTX-PRO-6000-TensorFold
- Motor TensorFold: https://github.com/ashhart/TensorFold
