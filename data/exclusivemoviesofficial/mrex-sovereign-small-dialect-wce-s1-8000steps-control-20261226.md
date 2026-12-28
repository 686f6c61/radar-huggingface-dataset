# ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226

## Resumen

`mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226` es un artefacto de investigacion publicado por ExclusiveMoviesOfficial dentro de la linea "sovereign-arabic-llm". No es un modelo generativo, sino un clasificador de dialectos arabes (cuatro clases: msa, egypt, gulf y levant, mas magreb en la ponderacion de la perdida) obtenido al continuar el entrenamiento del checkpoint base `mrex-sovereign-small-dialect-wce-s1` hasta 8.000 pasos.

Su relevancia es metodologica: se trata del brazo de control pre-registrado de un experimento que compara el mismo transformer y los mismos datos con ocho veces mas pasos de entrenamiento. El resultado es negativo y el propio autor lo documenta: la macro-F1 de 4 clases pasa de 0,2890 a 800 pasos a 0,2906 a 8.000 pasos (un delta de 0,0016), mientras que un clasificador lineal sobre 2-4-gramas de caracteres hasheados alcanza 0,3527 en 23 segundos de entrenamiento. El modelo queda 0,0621 por debajo de esa linea base.

El repo ocupa 0,1 GB, lo que sugiere un transformer pequeno con secuencia maxima de 64 tokens; no se publican parametros totales, arquitectura detallada ni datos de preentrenamiento. La licencia es propietaria de Exclusive Movies Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tamano y capas no disponibles); clasificador de dialectos sobre secuencia <= 64 tokens |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (limite de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (clasificacion de dialectos: msa, egypt, gulf, levant, magreb) |
| Licencia | propietaria, Exclusive Movies Ltd (`proprietary-exclusive-movies-ltd`) |
| Formato de pesos | PyTorch (libreria `pytorch`, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer pequeno de clasificacion de dialectos arabes, continuado desde el checkpoint base `mrex-sovereign-small-dialect-wce-s1` hasta 8.000 pasos. La receta exacta documentada es: entropia cruzada con ponderacion de clases (msa 0,2931; egypt 0,9381; gulf 3,8948; levant 4,0196; magreb 1,0), optimizador AdamW con tasa 3e-4, planificador OneCycle a 8.000 pasos, tamano de batch 32, longitud de secuencia <= 64 y semilla 13. El corpus de entrenamiento tiene 11.295 filas y no se describe su composicion ni su procedencia.

La innovacion relevante no es arquitectonica, sino experimental: el artefacto es un control pre-registrado con los pasos igualados respecto a otro run, evaluado sobre el mismo fichero de test. La perdida de entrenamiento cae de 1,285922 en el primer batch a 0,085871 en el ultimo (media de los ultimos 20 batches: 0,039785), un comportamiento que el propio autor etiqueta como memorizacion y advierte explicitamente de que no debe leerse como progreso. No se documenta RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion de texto arabe en 4 clases evaluadas: modern standard arabic (msa), egipto, golfo y levant (magreb aparece solo en la ponderacion de clases).
- Salida de etiqueta de dialecto por secuencia de hasta 64 tokens.
- No es un modelo generativo: no produce texto libre.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento, vision ni audio.
- Multilingue: solo arabe y sus variedades dialectales.

## Casos de uso

- Auditoria de experimentos y comparacion de lineas base: sirve como referencia negativa publicada para evaluar si un transformer pequeno supera realmente a un clasificador de n-gramas en clasificacion de dialectos arabes.
- Enrutamiento de textos arabes por variedad en pipelines internos de procesamiento: el modelo puede predecir dialecto en secuencias cortas (<= 64 tokens) como paso previo a la seleccion de modelos o recursos lexicos, aunque con macro-F1 de 0,2906 no es apto para produccion.
- Filtrado de datos de entrenamiento: aplicado sobre corpus arabes para separar msa de variedades dialectales, con la advertencia de que el recall de gulf es 0,0683 (22 de 322) y el de levant es practicamente nulo.
- Documentacion de colapso de clases: util para estudiar como una funcion de perdida ponderada sobre un corpus con 77 % de msa degrada la recuperacion de las clases minoritarias al aumentar los pasos.
- Reproduccion de experimentos: al incluir semilla, receta y metricas por paso, permite replicar el analisis de sobreajuste (perdida 0,039785 de media en los ultimos batches).
- Estudio de validacion estadistica: el caso de levant (47 positivos en test, 2 correctos, precision 0,0097) sirve como ejemplo de metrica bajo soporte insuficiente que debe declararse como no medible, no como puntuacion.
- Base para fine-tuning interno: al partir del checkpoint `mrex-sovereign-small-dialect-wce-s1` y tener licencia propietaria, solo es utilizable dentro de la organizacion titular.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el mismo fichero de test:

| Pasos | Accuracy | Macro-F1 (4 clases) | Precision / recall gulf (n=322) | Precision msa (n=2323) |
|---|---|---|---|---|
| 0 (base publicado) | 0,3850 | 0,2720 | 0,2324 / 0,3385 | 0,8634 |
| 800 | 0,4543 | 0,2890 | 0,2417 / 0,1584 | 0,8500 |
| 2.240 | 0,4943 | 0,2836 | 0,3146 / 0,0870 | 0,8411 |
| 8.000 (este artefacto) | 0,5900 | 0,2906 | 0,2716 / 0,0683 | 0,8133 |

| Referencia | Metrica | Valor |
|---|---|---|
| Clasificador lineal sobre 2-4-gramas de caracteres hasheados | Macro-F1 (4 clases) | 0,3527 (23 s de entrenamiento) |
| Clase levant en test (47 positivos) | Precision | 0,0097 (2 correctos); declarada no medible por la regla de soporte del experimento |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con un repo de 0,1 GB y secuencia <= 64, la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con 2-4 GB de VRAM es suficiente en la practica.
- GPU consumer: si, cabe en tarjetas de gama de entrada.
- Despliegue: los pesos estan en formato PyTorch; no se documentan conversiones a GGUF ni soporte verificado de llama.cpp u Ollama. vLLM y TGI no son adecuados para un clasificador de este tamano, aunque podrian cargarlo como modelo de clasificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (macro-F1 4 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este artefacto (8.000 pasos) | Clasificador de dialectos arabe | no disponible | 64 tokens | 0,2906 | Propietaria (Exclusive Movies Ltd) | Hugging Face, publico |
| Base `mrex-sovereign-small-dialect-wce-s1` | Clasificador de dialectos arabe | no disponible | 64 tokens | 0,2720 | Propietaria (Exclusive Movies Ltd) | Hugging Face, publico |
| Clasificador lineal sobre 2-4-gramas | Modelo lineal | no disponible | no aplica | 0,3527 | No especificada | Referencia interna del experimento |
| Modelos generativos arabes de proposito general (por ejemplo, familias abiertas tipo Jais, Falcon-Arabic) | LLM generativo | no disponible en esta ficha | no disponible en esta ficha | No comparables: tarea distinta | Varias | Publicos |

## Limitaciones y advertencias

- Rendimiento por debajo de la linea base: macro-F1 de 0,2906 frente a 0,3527 de un clasificador de n-gramas, es decir, 0,0621 por debajo.
- Colapso de clases minoritarias: el recall de gulf cae de 0,1584 a 0,0683 (22 de 322) al pasar de 800 a 8.000 pasos; levant obtiene 2 aciertos de 47 positivos (precision 0,0097) y se declara no medible.
- Desajuste objetivo-corpus: la accuracy sube de 0,4543 a 0,5900 pero la macro-F1 permanece plana; el propio autor atribuye el resultado a la funcion de perdida en un corpus donde msa representa el 77 % del test.
- Sobreajuste: perdida media de 0,039785 en los ultimos 20 batches sobre 11.295 filas, explicitamente documentada como memorizacion.
- Contexto muy limitado: 64 tokens, insuficiente para documentos o conversaciones.
- Sin datos de sesgo, alucinacion o cobertura idiomatica mas alla del arabe y sus variedades.
- Licencia propietaria de Exclusive Movies Ltd: revisar `LICENSE` antes de cualquier uso, incluido el de investigacion redistribuida.
- No apto para produccion: el autor lo publica como control experimental, no como modelo desplegable.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226
- Checkpoint base citado en la model card: `mrex-sovereign-small-dialect-wce-s1` (repositorio de ExclusiveMoviesOfficial en Hugging Face)
- Licencia: fichero `LICENSE` del repositorio (propietaria, Exclusive Movies Ltd)
- No se han proporcionado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
