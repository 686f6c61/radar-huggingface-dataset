# cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s42

## Resumen
`cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s42` es un checkpoint de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el usuario `cyttic` sobre el *split* Option-B del conjunto `cyttic/hhd-optionb-split`, presuntamente derivado del corpus histórico HHD. El modelo sigue un esquema CRNN con 5 bloques convolucionales y una BiLSTM de 3 capas al estilo PyLaia, con cabecera CTC para transcripción de líneas completas de manuscrito.

El checkpoint corresponde a un experimento de *learning curve* (`lc_hhdonly_n100_o44_s42`, semilla 42) entrenado desde cero con solo 100 líneas de entrenamiento pertenecientes a 7 escritores, seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 44). El mejor epoch fue el 42 sobre el 20 % de escritores reservados como *dev*, sin fase 2. Sobre el conjunto de test (955 líneas, decodificación *greedy*, entrada con *contrast stretching*) reporta un CER de 0,2383 y un WER de 0,7660.

Su interés no es competitivo sino metodológico: sirve como punto de referencia reproducible para estudiar cómo escala un CRNN-CTC histórico con muy pocos datos y cómo afecta el particionado por escritor. El repositorio ocupa 0,0 GB, no declara *pipeline* ni idiomas, y acumula 0 descargas y 0 *likes*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo por línea, sin ventana de contexto; longitud de línea no especificada) |
| Tipos de cuantizacion | no disponible (unico peso publicado en precisión nativa del checkpoint) |
| Idiomas soportados | no disponible (no declarado en los metadatos; el corpus HHD es de manuscrito histórico y el modelo decodifica caracteres del vocabulario de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), acompañado de `results.json`, `test_predictions.tsv` y *logs* de entrenamiento |

## Arquitectura y entrenamiento
Red neuronal convolucional recurrente secuencial para texto manuscrito: cinco bloques de convolución que reducen la entrada a una secuencia de vectores por columnas temporales, seguida de una BiLSTM de tres capas bidireccionales y una cabecera CTC que decodifica sin alineación explícita entre caracteres e imagen. Es el patrón clásico de PyLaia, sin mecanismos de atención ni *self-attention*, con 5.329.926 parámetros totales.

El entrenamiento se hizo desde cero (*from scratch*) dentro de un estudio de curva de aprendizaje: 100 líneas de entrenamiento de 7 escritores extraídas de subconjuntos anidados de escritores (SUBSET_SEED 44), 20 % de escritores como validación fija, mejor epoch 42 y sin fase 2. El preprocesado de test aplica *contrast stretching* a la entrada y decodificación *greedy* en CTC. La aumentación de datos estuvo activa en entrenamiento (script `exp42_pinkas/pinkas_augment.py`). No se describe ningún ajuste por RLHF, DPO ni *fine-tuning* posterior.

## Capacidades
- Reconocimiento de texto manuscrito a nivel de línea (transcripción completa de una imagen de línea a secuencia de caracteres).
- Decodificación CTC *greedy* sobre puntuaciones por *frame*.
- Funcionamiento con entradas realzadas por *contrast stretching*, tolerando variaciones de contraste propias de escaneos históricos.
- Capacidad multilingüe: no disponible; el vocabulario de caracteres no se documenta.
- *Tool calling* / *function calling*: no soportado.
- Uso como agente o razonamiento multi-paso: no soportado.
- Otras modalidades (voz, razonamiento simbólico, matemáticas): no disponibles.
- Restricción práctica: no incluye segmentación de línea ni de página; requiere croppear previamente las líneas.

## Casos de uso
- Línea base de *learning curve* en investigación de HTR: reproduce el experimento `n100_o44_s42` con la misma partición de escritores para medir el impacto de ampliar el número de líneas o de escritores; útil como referencia comparativa en papers de reconocimiento de manuscrito histórico.
- Pipelines de digitalización de archivos con recursos limitados: con 5,3 M de parámetros y decodificación *greedy*, se integra como etapa de transcripción en un flujo que ya haga segmentación previa, ejecutándose en CPU en volúmenes moderados.
- Estudio del efecto de la aumentación de datos: al estar habilitada con `pinkas_augment.py`, permite replicar comparativas con y sin aumentación sobre la misma partición.
- Análisis de generalización entre escritores: el particionado por escritor (SUBSET_SEED 44) hace que el modelo sirva para cuantificar la caída de rendimiento ante escritores no vistos.
- Prototipado de vocabulario de caracteres: sirve para inspeccionar la salida CTC y decidir qué símbolos del corpus histórico necesita una etapa de normalización posterior.
- Sanity check de preprocesado: las 955 predicciones de test ya guardadas en `test_predictions.tsv` permiten verificar cambios de *contrast stretching* o de decodificación frente a un CER de referencia de 0,2383.

## Benchmarks y rendimiento

| Conjunto | Metricas | Protocolo |
|---|---|---|
| Test (955 lineas) | CER 0,2383; WER 0,7660 | Decodificacion greedy, contrast-stretched input |
| Dev (20 % de escritores, 955 lineas no incluidas) | Mejor epoch 42 | Seleccion de checkpoint sobre escritores fijos |

No se han publicado resultados comparativos de benchmarks con modelos similares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la documentacion; por el numero de parametros (5.329.926, es decir, unos 21 MB en FP32) es previsible un consumo muy reducido, aunque la huella real depende de las dimensiones de las caracteristicas convolucionales y de la longitud de la linea, datos no publicados.
- GPU recomendadas: no proporcionadas; la escala de parametros sugiere que cualquier GPU de consumo (incluso inferencia en CPU) es suficiente, sin que el autor lo documente.
- Cabe en GPU de consumo: si, previsiblemente, por debajo de 1 GB de VRAM incluso en FP32, aunque no es un dato verificado.
- Opciones de despliegue: no disponible; al ser un CRNN PyLaia, el entorno de ejecucion natural seria el propio framework PyLaia, no vLLM, llama.cpp, Ollama o TGI (estos formatos no aplican a un modelo secuencia-imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s42` | CRNN (5 conv + 3x BiLSTM) + CTC | 5.329.926 | No aplica | CER 0,2383 / WER 0,7660 | MIT | Hugging Face |
| Alternativas PyLaia sobre HHD | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos concretos de la misma categoria; se puede usar como referencia conceptual la familia de checkpoints PyLaia-TEAM/HTR de la Universitat Politecnica de Valencia, pero sus cifras no se incluyen aqui al no estar verificadas en esta ficha.

## Limitaciones y advertencias
- Modelo experimental de *learning curve* con solo 100 lineas y 7 escritores; su rendimiento (CER 0,2383, WER 0,7660) es propio de un caso de investigacion, no de un sistema de produccion.
- El WER de 0,7660 indica que la mayoria de las palabras transcitas salen incorrectas; no es adecuado para digitalizacion final sin revision humana.
- Riesgo de alucinacion: propio de decodificacion CTC con vocabulario restringido; puede emitir caracteres plausibles ante trazos ambiguos o ruido.
- Sesgo de escritor: al entrenar con 7 escritores, es esperable un peor comportamiento en escritores con estilo o epoca diferentes, aunque no se documenta la caida exacta.
- No hay informacion sobre idiomas, alfabetos ni rango cronologico cubiertos.
- Licencia MIT: permite uso comercial y redistribucion, con atribucion y sin garantias implicitas.
- El repo ocupa 0,0 GB segun el Hub pese a contener `model.safetensors`, lo que sugiere que los pesos pueden no estar realmente alojados; conviene verificar su disponibilidad antes de integrarlo.
- No se declara *pipeline* en los metadatos ni hay documentacion de preprocesado de inferencia, por lo que la reproducibilidad depende de los scripts de training/datos citados (`exp42_pinkas/pinkas_augment.py`, `cyttic/hhd-optionb-split`).

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-o44-s42
- *Split* de datos: https://huggingface.co/cyttic/hhd-optionb-split
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
