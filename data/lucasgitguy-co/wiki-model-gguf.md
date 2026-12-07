# Lucasgitguy-co/wiki-model-GGUF

## Resumen

wiki-model GGUF es la distribucion cuantizada en formato GGUF de wiki-model, un ajuste fino (fine-tune) del modelo SmolLM2-135M de Hugging Face. Lo desarrolla el usuario Lucasgitguy-co y esta disenado para una tarea muy concreta: generar hechos breves sobre temas, responder preguntas factuales y corregir afirmaciones falsas. Con 134.515.008 parametros totales (aproximadamente 135 millones), es un modelo de escala muy reducida, pensado para ejecutarse en cualquier equipo, incluidos portatiles modestos y dispositivos de bajos recursos.

El interes de esta publicacion no reside en su capacidad bruta, sino en el empaquetado: ofrece los pesos en F16, Q8_0 y Q4_K_M, ademas de variantes dinamicas (Q3_K_M, Q4_K_M y Q5_K_M) que usan una importance matrix propia para mejorar la fidelidad de la cuantizacion. El autor documenta con detalle el proceso de conversion, la verificacion de equivalencia con transformers y las metricas de divergencia KL de sus cuantizaciones dinamicas, algo poco habitual en modelos de este tamano.

Es relevante ahora como ejemplo de practicas de publicacion rigurosas para modelos pequenos y como utilidad practica para tareas de generacion de hechos con contexto aportado. La model card advierte explicitamente de que, sin texto fuente, sus hechos suelen ser erroneos (solo el 5-12 % de los hechos generados sin contexto estaban respaldados en la evaluacion original), por lo que su uso recomendado es el modo con contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, y variantes dinamicas Q3_K_M, Q4_K_M y Q5_K_M con imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-135M, un transformer decoder-only de aproximadamente 135 millones de parametros. Sobre esa base se ha realizado un ajuste fino para tres tareas delimitadas por etiquetas: generar un hecho sobre un tema (etiqueta fact), responder a una pregunta (etiqueta q) y corregir una afirmacion falsa (etiqueta fix). Tambien admite texto fuente propio mediante la etiqueta ctx combinada con una pregunta. El modelo no dispone de plantilla de chat; funciona por etiquetas, igual que el paquete Python original.

Los datos de entrenamiento derivan de Wikipedia (el autor indica que los datos derivados de Wikipedia estan bajo CC BY-SA 4.0). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card remite a la carpeta `training/` del repositorio del modelo base para los detalles de entrenamiento y ajuste fino.

En cuanto a la publicacion GGUF, la conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp (checkout `1b6935b`). Como el modelo fuente se guardo con transformers 5, se reescribieron dos campos para el conversor: `rope_parameters.rope_theta` (100000) se copio a `rope_theta`, y la lista `extra_special_tokens` paso a ser `additional_special_tokens`. Los pesos no se modificaron. Las cuantizaciones dinamicas usan una importance matrix generada a partir del propio conjunto de calibracion del modelo, asignando mas bits a embeddings, salida, atencion V, FFN down y bloques de borde; el autor la presenta como un metodo propio inspirado en los cuantizados dinamicos de Unsloth, sin afiliacion.

## Capacidades

- Generacion de hechos breves sobre un tema mediante la etiqueta fact.
- Respuesta a preguntas factuales mediante la etiqueta q.
- Correccion de afirmaciones falsas mediante la etiqueta fix.
- Respuesta fundamentada en texto fuente aportado por el usuario mediante ctx combinado con q.
- Generacion de texto en ingles; no se documenta soporte multilingue.
- No dispone de plantilla de chat ni de soporte documentado de tool calling o function calling.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- El paquete Python original incluye un modo grounded con indice BM25 de Wikipedia y bloqueo de 4-gramas repetidos en la respuesta; estas funciones no forman parte de los ficheros GGUF.

## Casos de uso

- Generacion de fichas factuales breves: dado un tema, el modelo produce un hecho corto y conciso mediante la etiqueta fact, util para resumenes de una linea o glosarios.
- Preguntas y respuestas con contexto: integrado en un sistema RAG, se le pasa el texto recuperado en la etiqueta ctx junto con la pregunta, lo que mitiga su tendencia a inventar hechos sin fuente.
- Deteccion y correccion de errores factuales: con la etiqueta fix se puede usar como filtro de calidad sobre textos generados o redactados, senalando afirmaciones falsas y proponiendo correccion.
- Prototipado rapido en local: al pesar entre 0,1 y 0,27 GB segun cuantizacion, permite experimentar con pipelines de generacion en portatiles sin GPU dedicada.
- Educacion y demostraciones: sirve para ensenar el funcionamiento de llama.cpp, la conversion a GGUF y las tecnicas de cuantizacion con imatrix en cursos y talleres.
- Pruebas de infraestructura de inferencia: su tamano minimo lo hace idoneo como modelo de humo (smoke test) para validar despliegues de llama.cpp, Ollama u otros runtimes antes de pasar a modelos mayores.
- Filtrado de afirmaciones en pipelines editoriales: combinado con un indice de fuentes, puede marcar frases sospechosas en borradores y remitir al texto de contexto para su verificacion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta la divergencia KL de las cuantizaciones dinamicas frente a BF16 sobre texto retenido que la imatrix nunca vio (menor es mejor), comparada con cuantizaciones planas del mismo tipo:

| Fichero | MiB | KLD | Plano MiB | Plano KLD |
|---|---:|---:|---:|---:|
| `wiki-model-dyn-Q3_K_M.gguf` | 83,1 | 0,073195 | 89,2 | 0,194243 |
| `wiki-model-dyn-Q4_K_M.gguf` | 106,2 | 0,015368 | 100,6 | 0,05093 |
| `wiki-model-dyn-Q5_K_M.gguf` | 113,1 | 0,009106 | 106,9 | 0,036116 |

En la evaluacion del modelo fuente, solo entre el 5 y el 12 % de los hechos generados sin contexto estaban respaldados por una fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el fichero F16 ocupa 0,271 GB y Q4_K_M 0,105 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con 1 GB o mas de memoria (por ejemplo, GTX 1050, RTX 3050, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: llama.cpp (probado con la version 1.0.0, build 12359), herramientas basadas en llama.cpp como Ollama, y descarga mediante `hf download`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la generacion en CPU es viable en tiempo interactivo, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wiki-model GGUF | 134.515.008 | no disponible | Apache-2.0 | GGUF en Hugging Face |
| SmolLM2-135M (base) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sin texto de contexto, los hechos generados son a menudo erroneos: en la evaluacion del modelo fuente solo el 5-12 % de los hechos sin contexto estaban respaldados. Es imprescindible usar la etiqueta ctx con fuente para respuestas fiables.
- El modelo solo soporta ingles; no se documenta capacidad multilingue.
- No tiene plantilla de chat; un uso incorrecto de las etiquetas produce salidas degeneradas.
- El bloqueo de 4-gramas repetidos del paquete Python no esta implementado por defecto en llama.cpp, por lo que pueden aparecer repeticiones en las respuestas.
- Las cuantizaciones Q8_0 y Q4_K_M solo se verificaron con una comprobacion puntual en un unico prompt; solo el fichero F16 se valido como identico a transformers en 4 prompts de 40 tokens.
- Riesgo de alucinacion alto en tareas factuales sin contexto, dado el tamano del modelo y su naturaleza de ajuste fino sobre un corpus enciclopedico.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento derivados de Wikipedia estan bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y comparticion sobre las salidas derivadas; conviene revisar la model card del modelo fuente.
- No se documentan sesgos especificos, pero al entrenarse sobre Wikipedia en ingles hereda los sesgos de cobertura y perspectiva de esa fuente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model
- Conjunto de calibracion y comandos: https://huggingface.co/Lucasgitguy-co/wiki-model/tree/main/calibration
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
