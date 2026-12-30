# javipercor/minigolfo-cauce-idiomas-s101

## Resumen

`minigolfo-cauce-idiomas-s101` es un checkpoint de lenguaje de pequeno tamano publicado por el usuario javipercor bajo el proyecto "parametro-golfo", un linaje de modelos en espanol desarrollado originalmente por CervantesLabs. El modelo se presenta como una variante de "Cauce Lexico" en la que se aplica una ponderacion progresiva por idioma (un coeficiente alfa que crece de 0 a 0,5 durante el tramo 50-75 % del entrenamiento y se mantiene fijo en el tramo 75-100 %) para favorecer el espanol, el catalan, el gallego y el euskera sin alterar el orden de los datos ni el presupuesto de computo.

El autor reporta un resultado de 1,0382 BPB (bits por byte), lo que supone una mejora de 0,54 mBPB frente a un control local. El repositorio ocupa 2,0 GB e incluye cinco checkpoints (ck_010, ck_025, ck_050, ck_075 y ck_100) en safetensors FP32, lo que permite trazabilidad del entrenamiento. El tokenizador empleado es el oficial `spanislm-16k-baseline`, con un vocabulario de 16.384 tokens.

La relevancia de esta publicacion es acotada: se trata de un experimento de investigacion de un autor individual, con 0 descargas y 0 likes en el momento de la consulta, orientado a validar una tecnica de ponderacion de datos multilingue en modelos pequenos de espanol, no a un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en FP32) |
| Idiomas soportados | espanol, catalan, gallego, euskera (segun tags y descripcion) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna (tipo de transformer, atencion, capas o dimensiones). Lo que si documenta es el proceso de entrenamiento: se parte del trabajo `parametro-golfo` de CervantesLabs y de la propuesta "Cauce Lexico" de EduardGilM (Apache-2.0), y se introduce una ponderacion progresiva por idioma durante el entrenamiento. El coeficiente alfa pasa de 0 a 0,5 en el intervalo que cubre del 50 % al 75 % del presupuesto de entrenamiento y se congela en ese valor del 75 % al 100 %, manteniendo constante el orden de los datos y el presupuesto total.

El entrenamiento utiliza el dataset `rubenfb23/parametro-golfo-train` en la revision `afaac338583a34e7437504a26f2bfb12f7424285` y el tokenizador `spanislm-16k-baseline` de 16.384 tokens. No se indica el numero total de tokens vistos, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. El codigo exacto del experimento esta fijado en el commit `95e383658947f645d05a50f6af44bdb8451322e5` del repositorio `parametro-golfo`.

Como innovacion tecnica destacable, el autor reporta unicamente el efecto de la ponderacion por idioma sobre la perdida de validacion (1,0382 BPB, -0,54 mBPB frente al control local). No se mencionan tecnicas de decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto autoregresiva en espanol, catalan, gallego y euskera (segun los tags del repositorio).
- Modelado de lenguaje y calculo de perplejidad/BPB con el tokenizador oficial `spanislm-16k-baseline` de 16.384 tokens.
- Evaluacion comparativa de variantes de entrenamiento: el repositorio incluye cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) utiles para analizar la curva de aprendizaje.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades de codigo ni matematicas mas alla de lo implicito en el entrenamiento general.

## Casos de uso

- Investigacion sobre ponderacion de datos multilingues: el modelo sirve como punto de partida para reproducir el experimento de alfa progresivo (0 a 0,5 en el 50-75 % y fijo hasta el 100 %) sobre parametro-golfo y comparar contra el control local con la misma semilla y el mismo dataset.
- Estudio de curricula de datos en modelos pequenos de espanol: los cinco checkpoints permiten medir la evolucion de BPB intermedia y detectar en que fase del entrenamiento el sesgo por idioma aporta mayor ganancia.
- Validacion de pipelines de evaluacion en espanol y lenguas cooficiales: sirve como modelo de referencia para montar evaluaciones de perplejidad en catalan, gallego y euskera con el tokenizador de 16k.
- Replicacion de experimentos academicos: el commit fijado y la revision de dataset permiten reproducir el entrenamiento de forma determinista en entornos de investigacion.
- Pruebas de integracion de formato safetensors FP32: util para validar herramientas de carga de pesos (transformers, llama.cpp cuando exista conversion) con un modelo pequeno de 2 GB de peso en disco.
- Generacion de texto lineal en cuatro lenguas peninsulares como banco de pruebas cualitativo, sin expectativas de calidad de produccion.

## Benchmarks y rendimiento

La model card solo reporta una metrica de perdida propia:

| Metrica | Valor | Referencia |
|---|---|---|
| BPB de validacion | 1,0382 BPB | Control local (diferencia de -0,54 mBPB) |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- No se indica el numero de parametros, por lo que no se puede estimar la VRAM de forma fiable. El repositorio completo ocupa 2,0 GB, lo que corresponde a cinco checkpoints en FP32.
- Por el tamano del repo y la naturaleza "minigolfo" del proyecto, es probable que el modelo quepa en GPU de consumo (por ejemplo, RTX 3060 o superiores), pero no esta confirmado.
- No se especifican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI). El formato publicado es safetensors FP32, sin versiones GGUF ni cuantizadas documentadas.
- No se reportan latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| minigolfo-cauce-idiomas-s101 | no disponible | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Variante experimental con ponderacion por idioma |
| parametro-golfo | no disponible | no disponible | Apache-2.0 (segun el proyecto base) | GitHub CervantesLabs | Modelo base sobre el que se adapta esta variante |
| Cauce Lexico (PR 48) | no disponible | no disponible | Apache-2.0 | Pull request del proyecto parametro-golfo | Tecnica de datos base que se modifica aqui |

No hay informacion para comparar con modelos de categorias similares como TinyLlama, EuroLLM o Salamandra, por lo que la comparativa queda limitada al propio linaje del proyecto.

## Limitaciones y advertencias

- Se trata de un experimento de investigacion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline definido.
- La model card no documenta la arquitectura, el numero de parametros, la longitud de contexto ni los datos de entrenamiento en detalle.
- No se han publicado benchmarks estandar, por lo que no hay evidencia de calidad en tareas de codigo, matematicas, razonamiento o instrucciones.
- El sesgo hacia las cuatro lenguas peninsulares se ha introducido deliberadamente via ponderacion por idioma; el modelo no esta orientado a otros idiomas.
- El riesgo de alucinacion no se puede evaluar con la informacion disponible, pero es previsible en un modelo pequeno sin alineacion documentada.
- Licencia Apache-2.0 compatible con uso comercial, pero se exige atribucion a parametro-golfo (CervantesLabs) y a Cauce Lexico (EduardGilM).
- El uso en produccion no esta recomendado hasta que existan evaluaciones independientes y una version cuantizada.
- El repositorio no declara idiomas en el bloque de metadatos de Hugging Face pese a los tags; los idiomas se infieren de los tags y del texto.

## Enlaces

- Hugging Face: https://huggingface.co/javipercor/minigolfo-cauce-idiomas-s101
- Commit exacto del experimento: https://github.com/Javipercor/parametro-golfo/commit/95e383658947f645d05a50f6af44bdb8451322e5
- Proyecto parametro-golfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- Propuesta Cauce Lexico (PR 48): https://github.com/cervanteslabs/parametro-golfo/pull/48
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revision `afaac338583a34e7437504a26f2bfb12f7424285`)
