# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO es la version en formato OpenVINO IR del modelo de generacion de texto MiniCPM5-2B-Pi-Arete-f04bd1bc, publicada por el usuario Lucasgitguy-co. El modelo base es un ajuste fino sobre MiniCPM5-2B (2.000 millones de parametros aproximados, segun el nombre del checkpoint) entrenado sobre los datasets NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments, orientados a pares de instrucciones y entornos de evaluacion de tipo terminal. Esta variante no reentrena el modelo: lo exporta a OpenVINO IR con optimum-intel y lo comprime con NNCF mediante la herramienta lvw-calibrate, con el objetivo de ejecutarlo en CPU, GPU y NPU de Intel, asi como en CPU de Apple silicon.

El interes practico de esta publicacion esta en la cuantizacion: ofrece dos carpetas, int8 (2.423 MiB de pesos) e int4 (1.513 MiB, con AWQ y estimacion de escala de NNCF calibrada sobre wikitext2). El autor reporta la divergencia KL frente al modelo BF16 en texto reservado, lo que permite evaluar la perdida de fidelidad de cada variante antes de desplegarla. La licencia es Apache 2.0 y el repositorio ocupa 4,1 GB en total. Su relevancia actual radica en que permite servir un modelo de 2B en hardware Intel sin GPU dedicada, con una fidelidad documentada (KLD de 0,0056 en int8 y 0,1149 en int4).

Conviene senalar que se trata de un artefacto de cuantizacion de un checkpoint de terceros con muy poca traccion (31 descargas, 0 likes en el momento de la consulta), por lo que la informacion disponible sobre arquitectura y evaluacion de capacidades del modelo base es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de MiniCPM5-2B; detalles especificos no disponibles) |
| Parametros totales | No disponible con precision; el nombre del checkpoint indica ~2B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OpenVINO IR int8; OpenVINO IR int4 (NNCF AWQ + estimacion de escala, calibracion wikitext2) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (carpetas `int8/` e `int4/`), exportado con optimum-intel |

## Arquitectura y entrenamiento

El repositorio contiene unicamente los artefactos de inferencia en OpenVINO IR. La arquitectura subyacente corresponde al modelo base MiniCPM5-2B-Pi-Arete-f04bd1bc, un ajuste fino de MiniCPM5-2B (transformer decoder-only, segun la nomenclatura del checkpoint; no se publica en esta ficha el numero de capas, dimensiones, cabezas de atencion ni el mecanismo de atencion concreto). Los datos de entrenamiento declarados en las etiquetas son NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments, lo que sugiere un enfasis en pares de instrucciones y tareas de entorno tipo terminal. No se indica en la informacion disponible si se aplico RLHF, DPO u otra etapa de alineacion posterior.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion: exportacion con optimum-intel y compresion con NNCF mediante lvw-calibrate. La variante int8 cuantiza solo pesos; la int4 usa AWQ junto con estimacion de escala y calibracion sobre wikitext2. El repositorio incluye las carpetas `calibration/` (conjunto de calibracion, conjunto reservado `heldout.txt`, resultados y comandos) y `training/` (explicacion del entrenamiento y de como realizar ajuste fino). El autor mide la fidelidad frente al BF16 con un protocolo equivalente al de llama-perplexity: 32 fragmentos de 512 tokens, puntuando la segunda mitad de cada uno (8.160 tokens).

## Capacidades

- Generacion de texto autoregresiva en ingles, con el pipeline `text-generation`.
- Ajuste orientado a instrucciones y tareas de entorno de terminal, segun los datasets de entrenamiento declarados (arete-data-pairs, termgrade-train-harbor, termgrade-environments).
- Ejecucion en CPU, GPU y NPU de Intel, y en CPU de Apple silicon, gracias al formato OpenVINO IR.
- Dos niveles de compresion seleccionables (int8 e int4) que permiten intercambiar memoria por fidelidad.
- No hay informacion disponible sobre soporte de tool calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento en la documentacion de este repositorio.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Despliegue en portatiles y equipos de escritorio con CPU Intel: el formato OpenVINO IR permite cargar el modelo con `optimum.intel.OVModelForCausalLM` sin GPU dedicada, y la variante int4 reduce el peso en memoria a unos 1.513 MiB, adecuada para equipos con 8-16 GB de RAM.
- Inferencia en dispositivos con NPU Intel (Core Ultra): al ser IR compatible con CPU, GPU y NPU, el modelo puede integrarse en aplicaciones locales de escritorio que requieran generacion de texto sin conexion a la nube.
- Prototipado rapido de asistentes locales en ingles: con el script de tres lineas documentado (`OVModelForCausalLM.from_pretrained` con el subfolder `int8`), un desarrollador puede levantar generacion de texto en minutos para validar prompts antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio publica el script `lm_kld.py` y los datos de KLD, por lo que sirve como caso de estudio reproducible para decidir entre int8 (KLD 0,0056, top-token 94,6%) e int4 (KLD 0,1149, top-token 81,4%) frente a GGUF Q4_K_M (0,0548) o MLX 4bit (0,1538).
- Ajuste fino posterior del modelo base: la carpeta `training/` documenta como entrenar y reajustar el modelo, sirviendo de punto de partida para adaptarlo a dominios especificos y volver a exportarlo a OpenVINO.
- Tareas asistidas de terminal y entornos de evaluacion: dado que dos de los tres datasets de entrenamiento son de tipo termgrade, el modelo puede emplearse en generacion de comandos y respuestas en tareas de entorno siempre que se valide su calidad, ya que no hay benchmarks publicados en este repositorio.

## Benchmarks y rendimiento

El autor publica una tabla de fidelidad frente al modelo BF16 (commit `5f1df22`, PyTorch) medida sobre el texto reservado `calibration/heldout.txt`, con 32 fragmentos de 512 tokens y puntuacion de la segunda mitad (8.160 tokens). Menor KLD es mejor. La velocidad se mide generando 128 tokens nuevos con decodificacion voraz en un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 4bit | 0,1538 | 0,878 | 77,8% | 72,9 |
| OpenVINO int8 (CPU) (este repo) | 0,0056 | 0,028 | 94,6% | 13,4 |
| OpenVINO int4 (CPU) (este repo) | 0,1149 | 0,726 | 81,4% | 13,7 |

Como referencia, el autor cita los resultados de su tabla GGUF medida con llama.cpp sobre el mismo texto: Q4_K_M con 0,0548 en modo plano y 0,0373 en modo dinamico. Mediciones realizadas el 2026-12-08. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2.423 MiB de pesos en int8 y 1.513 MiB en int4, mas el overhead de runtime y de la cache KV (no cuantificada en la documentacion).
- GPU recomendadas: no hay datos especificos del autor; el formato esta pensado para GPU integradas y dedicadas de Intel mediante OpenVINO, y tambien funciona en CPU de Apple silicon.
- Cabe en hardware consumer: si; la variante int4 esta pensada para CPUs Intel y Apple silicon con 16 GB de RAM (medicion realizada en un M4 de 16 GB).
- Opciones de despliegue: OpenVINO Runtime a traves de `optimum.intel` (`OVModelForCausalLM`). Para el modelo base en otros formatos, el autor referencia una publicacion GGUF compatible con llama.cpp.
- Latencia y throughput: 13,4 tok/s en int8 (CPU de Apple M4) y 13,7 tok/s en int4 (misma plataforma), con 128 tokens nuevos y decodificacion voraz. Como comparacion, MLX 4bit en GPU del M4 alcanza 72,9 tok/s. No hay cifras publicadas para GPU o NPU de Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO (int8/int4) | ~2B (segun nombre) | No disponible | KLD 0,0056 (int8) / 0,1149 (int4) frente a BF16 | Apache 2.0 | Hugging Face, formato OpenVINO IR |
| MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF | ~2B (segun nombre) | No disponible | KLD Q4_K_M 0,0548 en plano y 0,0373 en dinamico | Apache 2.0 | Hugging Face, formato GGUF (llama.cpp) |
| MiniCPM5-2B-Pi-Arete-f04bd1bc (BF16, base) | ~2B (segun nombre) | No disponible | Modelo de referencia para las mediciones de KLD | Apache 2.0 | Hugging Face, PyTorch |
| MLX 4bit (mencionado en la tabla del autor) | ~2B (no confirmado) | No disponible | KLD 0,1538; 72,9 tok/s en M4 | No disponible | No disponible |

La comparativa se limita a variantes de cuantizacion del mismo checkpoint. No se dispone de datos sobre modelos comparables de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se publican evaluaciones de tarea ni de veracidad; el unico dato de calidad es la fidelidad de la cuantizacion frente al BF16, que no mide correccion del contenido.
- Sesgos conocidos: no disponibles; el modelo solo declara ingles como idioma, por lo que el rendimiento en castellano u otros idiomas no esta respaldado por el autor.
- Contexto: no se documenta la longitud maxima de contexto; conviene verificarla antes de usarlo en conversaciones largas.
- Licencia: Apache 2.0, permisiva para uso comercial, siempre que se conserve el aviso de licencia y atribucion correspondiente.
- Procedencia y mantenimiento: el repositorio pertenece a un usuario individual con 31 descargas y 0 likes; el modelo base es un ajuste fino de terceros sobre MiniCPM5-2B, por lo que conviene revisar la licencia y la ficha del modelo base antes de un uso en produccion.
- Rendimiento: 13,4 tok/s en CPU de un M4 es una cifra modesta para aplicaciones interactivas; en GPU/NPU Intel no hay mediciones publicadas.
- Cuantizacion: la variante int4 pierde notablemente mas fidelidad que la int8 (KLD 0,1149 frente a 0,0056; mismo token top 81,4% frente a 94,6%).
- La carpeta `calibration/` y el script de benchmark remiten a repositorios externos del mismo autor; no se ha verificado su contenido en esta revision.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-OpenVINO
- Modelo base BF16: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark KLD (lm_kld.py): https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
