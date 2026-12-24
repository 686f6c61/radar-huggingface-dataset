# cyttic/hmt-htrvt-geom1-s43

## Resumen

`cyttic/hmt-htrvt-geom1-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic`, entrenado especificamente sobre escritura manuscrita en hebreo (`he`). Forma parte de un estudio de aumento de datos y transferencia de metricas HTR (denominado `htr-metrics-transfer`) en el que se compara una arquitectura concreta (`htrvt`) bajo una configuracion de aumento geometrico (`geom1`) y una semilla fija (`43`). El modelo emplea un enfoque de clasificacion secuencial con CTC y se publica en formato `safetensors`.

El modelo contiene 13.821.574 parametros y su repositorio ocupa aproximadamente 0,1 GB. No es un modelo de lenguaje generativo sino un sistema especializado de transcripcion de imagenes de texto manuscrito, por lo que sus aplicaciones se centran en digitalizacion de documentos historicos o administrativos en hebreo.

Su relevancia actual es limitada y muy especifica: se trata de un artefacto de investigacion con fines de comparacion de metricas (CER/WER entre variantes de aumento), publicado con licencia CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | htrvt (reconocimiento de texto manuscrito con decodificacion CTC) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/secuencia, no ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | he (hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la clase `htrvt` (identificador de arquitectura del propio autor) y se orienta a HTR mediante decodificacion CTC, segun las etiquetas `htr` y `ctc` de la model card. No hay detalles adicionales sobre capas, dimensión de embeddings o mecanismo de atencion en la informacion disponible.

El entrenamiento se realizo sobre el split `cyttic/hhd-optionb-split` restringido a train y excluyendo los escritores de dev ("train minus the dev writers"). La configuracion corresponde a una semilla fija (`seed 43`) y un tipo de aumento de datos `geom1`. Se evaluo sobre el test HHD Option-B con decodificacion greedy y sin modelo de lenguaje (no LM), obteniendo CER de 0,0596 y WER de 0,2684. No se indica el numero de tokens ni si se aplico RLHF/DPO (no aplica a un modelo HTR).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imagenes.
- Decodificacion CTC para convertir secuencias de caracteres/predicciones en transcripciones.
- Transcripcion en modo greedy sin post-procesado con modelo de lenguaje.
- Evaluacion cuantitativa mediante CER (0,0596) y WER (0,2684) en el conjunto test indicado.
- No dispone de generacion de texto libre, vision general, codigo, tool calling, agentes, modo thinking ni capacidades multilingues fuera del hebreo.

## Casos de uso

- Digitalizacion de manuscritos historicos en hebreo: uso del reconocimiento CTC para transcribir imagenes de texto escritas a mano, adecuado para archivos con vocabulario acotado y evaluado por CER/WER.
- Clasificacion de calidad de reconocimiento: emplear el modelo como referencia experimental en estudios de aumento de datos geometrico (`geom1`) y comparar su CER/WER frente a otras variantes del mismo autor.
- Investigacion academica en HTR: reproducir el experimento con semilla 43 sobre el split HHD Option-B para comparar resultados con la tabla `results.json`.
- Procesamiento de documentos administrativos hebreos manuscritos: uso como base para pipelines de OCR/HTR en un dominio concreto, dado su idioma unico y su rendimiento medido en el test.
- Evaluacion de robustez a transformaciones geometricas: usar la variante `geom1` como control frente a otras configuraciones de aumento.
- Prototipos de investigacion no comerciales: servir de punto de partida para fine-tuning o validacion en entornos academicos, dado el limite de licencia CC BY-NC-SA.
- Generacion de transcripciones iniciales para revision humana: su WER de 0,2684 implica que, en produccion, requiere correction humana posterior.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor | Configuracion |
|---|---|---|---|
| HHD Option-B test | CER | 0,0596 | greedy, no LM, augmentation geom1, seed 43 |
| HHD Option-B test | WER | 0,2684 | greedy, no LM, augmentation geom1, seed 43 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 13,8 millones de parametros en safetensors, el peso en precision de 32 bits ronda los 55 MB y en 16 bits unos 28 MB, por lo que deberia caber en cualquier GPU consumer.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer (RTX 3060, RTX 4090) deberia ser suficiente para inferencia.
- Cabe en consumer GPU: si, por el reducido tamano del modelo (0,1 GB de repo).
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser HTR no es un LLM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El unico punto de comparacion citado es el propio estudio `htr-metrics-transfer` del autor (`cyttic`), que compara variantes de arquitectura (`htrvt`) y aumento (`geom1`) con otras condiciones, pero no se incluyen sus resultados en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-geom1-s43 | 13.821.574 | no disponible | CER 0,0596 / WER 0,2684 (HHD Option-B test) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligatoria la atribucion y el compartir igual.
- Especifico de hebreo (`he`): no soporta otros idiomas.
- Es un modelo de investigacion (estudio de aumento), no un producto listo para produccion.
- WER de 0,2684 en el test indicado: requiere revision humana o post-procesado con modelo de lenguaje para reducir errores.
- Sin detalles publicados de arquitectura interna, datos de entrenamiento (tokens, composicion) ni evaluacion en otros dominios.
- Riesgo de sobreajuste al split HHD Option-B y a los escritores de train; el rendimiento fuera de ese dominio no esta medido.
- No se documentan sesgos conocidos ni riesgos de alucinacion en la informacion disponible, aunque al ser un modelo de transcripcion los errores se manifiestan como sustituciones/eliminaciones de caracteres.
- No hay variantes cuantizadas ni scripts de inferencia publicados en la ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-geom1-s43
- Dataset citado: `cyttic/hhd-optionb-split` (referencia en la model card, sin URL directa proporcionada)
- Fichero de resultados citado: `results.json` (mencionado en la model card, sin URL directa proporcionada)
