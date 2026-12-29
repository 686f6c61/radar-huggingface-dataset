# cyttic/exp44-crnn-mishneh-ft-k9-f1-seed44

## Resumen

`exp44-crnn-mishneh-ft-k9-f1-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) especializado en escritura hebrea sefardí del siglo XV. Lo desarrolla el usuario `cyttic` de Hugging Face como parte de una serie experimental de reconocimiento de lineas manuscritas basada en una arquitectura CRNN con decodificacion CTC. Se trata de un modelo de ajuste fino (finetune) derivado de `cyttic/exp44-crnn-mishneh-pre-k9-f1-seed44`, con semilla 44 y fold 1, entrenado sobre 684 lineas transcritas de 9 paginas del manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037).

El modelo resuelve un problema muy concreto: la transcripcion automatica de texto manuscrito hebreo historico sin etiquetado manual de paginas completas (metodo de "unlabelled-pages", experimento exp44). Con aproximadamente 5,3 millones de parametros, es un modelo pequeno cuyo interes radica en su dominio linguistico y paleografico especifico, no en su escala. Su relevancia actual se enmarca en los proyectos de HTR para humanidades digitales y patrimonio documental, donde los modelos generalistas de OCR fallan sobre escritura hebrea sefardí historica.

Las transripciones proceden del grupo de hebreo de la HTR Winter School 2025 (liderado por Bianca Plattner), publicadas bajo CC BY-SA 4.0, y las imagenes del proyecto Ktiv (British Library / National Library of Israel). El repo tiene 0 descargas y 0 likes en el momento de la consulta, y ocupa 0,0 GB, lo que sugiere un despliegue experimental de bajo impacto o recien subido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de linea, no de secuencia larga) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precision original no indicada) |
| Idiomas soportados | hebreo (manuscrito historico sefardí); no se declaran otros idiomas en metadatos |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN, es decir, una pila de capas convolucionales (que extraen caracteristicas visuales de la imagen de la linea manuscrita) seguida de capas recurrentes (que modelan la secuencia temporal) y una cabeza de salida CTC que permite alinear caracteres sin necesidad de segmentacion explicita. Con 5.329.926 parametros totales, es un modelo compacto disenado para ejecucion eficiente sobre imagenes de lineas de texto.

El entrenamiento es un ajuste fino desde el checkpoint `cyttic/exp44-crnn-mishneh-pre-k9-f1-seed44` sobre 684 lineas transcritas de 9 paginas del *Mishneh Torah* (British Library, Or. 10037, script sefardí del siglo XV), con semilla 44 y fold 1. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion en la model card; el objetivo es un reconocimiento supervisado clasico de caracteres. Tampoco se detallan hiperparametros de entrenamiento (learning rate, epochs, aumentos de datos) ni la composicion exacta del conjunto sintetico mencionado.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en escritura hebrea sefardí historica, a nivel de linea.
- Decodificacion CTC que evita la segmentacion manual de caracteres.
- Especializacion en el formato y la caligrafia del manuscrito *Mishneh Torah* Or. 10037.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision multidisciplinar ni tool calling.
- No hay soporte declarado de agentes, multi-step reasoning ni modo "thinking".
- Multilingue: no disponible; solo se documenta el dominio hebreo sefardí.
- Capacidad especial: entrenamiento mediante metodo de "unlabelled-pages" (exp44), orientado a reducir la dependencia de transcripcion pagina a pagina.

## Casos de uso

- Digitalizacion de manuscritos hebreos medievales: aplicar el modelo sobre lineas recortadas del *Mishneh Torah* Or. 10037 para obtener transcripciones preliminares con CER de 0,0265 en desarrollo, reduciendo el trabajo de correccion humana frente a la transcripcion manual completa.
- Proyectos de humanidades digitales con HTR: integrar el modelo en pipelines de investigacion filologica para procesar colecciones de escritura sefardí y cotejar variantes textuales, aprovechando la licencia MIT y la publicacion del dataset de referencia.
- Archivado patrimonial en bibliotecas: como componente experimental de herramientas de acceso al fondo hebreo del proyecto Ktiv, los bibliotecarios pueden generar indices de lineas buscables antes de la revision por especialistas.
- Corpus de entrenamiento para modelos mayores: usar las transcripciones generadas (y corregidas) para construir conjuntos etiquetados que alimenten modelos HTR mas grandes de dominio hebreo.
- Evaluacion comparativa de metodos HTR: emplear la semilla 44, fold 1 como punto de referencia reproducible para probar variantes del metodo de unlabelled-pages frente a entrenamientos supervisados clasicos.
- Investigacion paleografica asistida: comparar la salida del modelo sobre lineas concretas con transcripciones de referencia para detectar formas caligraficas o abreviaturas que el modelo sistematiza, dado que las metricas de desarrollo (CER 2,65 %, WER 11,26 %) estan documentadas.
- Docencia en HTR: material de practica para estudiantes de la HTR Winter School, que pueden reproducir el experimento con una arquitectura CRNN CTC pequena (5,3 M parametros) y datos publicos bajo CC BY-SA 4.0.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0265 | Desarrollo: 2 paginas, 152 lineas, decodificacion greedy |
| WER | 0,1126 | Desarrollo: 2 paginas, 152 lineas, decodificacion greedy |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks generalistas; el modelo es de dominio especifico y no corresponde evaluarlo con esas pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 5.329.926 parametros en float32 (~21 MB) y pesos safetensors de repo 0,0 GB, cabe practicamente en cualquier GPU consumer, incluidos modelos con 4-6 GB de VRAM o incluso CPU.
- GPU recomendadas: no se requieren aceleradores de datacenter; cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es suficiente. La ejecucion en CPU es viable para lotes de lineas.
- Cabe en GPU consumer: si, con amplio margen; no es un modelo limitado por VRAM.
- Opciones de despliegue: no disponible en la informacion. Al ser un checkpoint CRNN/CTC en safetensors, su despliegue dependera del framework de entrenamientos asociado al experimento exp44 (no documentado en la model card); no se indica conversion a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; en inferencia por linea con un modelo de 5,3 M parametros se espera latencia de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp44-crnn-mishneh-ft-k9-f1-seed44` | 5.329.926 | no disponible | CER 0,0265 / WER 0,1126 (dev, 152 lineas) | MIT | Hugging Face (0 descargas) |
| `cyttic/exp44-crnn-mishneh-pre-k9-f1-seed44` | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Modelos HTR generalistas de libros/codices | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados para modelos HTR hebreos de referencia en la informacion proporcionada; la unica comparacion directa es con su checkpointe base de la misma serie experimental.

## Limitaciones y advertencias

- Alicacion sobre un unico manuscrito y un unico formato de linea: el modelo solo ha visto 684 lineas de 9 paginas del *Mishneh Torah* Or. 10037; la generalizacion a otros manuscritos, scribas o epocas no esta documentada.
- El conjunto de desarrollo es minimo (2 paginas, 152 lineas), por lo que las metricas CER/WER tienen alta incertidumbre estadistica.
- Riesgo de alucinacion en el sentido de transcripcion erronea de caracteres o abreviaturas: el WER del 11,26 % indica que aproximadamente 1 de cada 9 palabras presenta error en desarrollo; se recomienda revision humana en produccion.
- No se documenta el vocabulario de salida, el alfabeto manejado ni el comportamiento ante caracteres fuera del dominio o diacrores/jeroglificos hebreos.
- Restricciones de licencia: el modelo se publica bajo MIT, pero las imagenes del proyecto Ktiv y las transcripciones de la HTR Winter School (CC BY-SA 4.0) tienen sus propias condiciones de atribucion y comparticion; cualquier uso derivado debe respetar atribucion a la British Library / National Library of Israel y al grupo de hebreo de la HTR Winter School 2025.
- Los datos de entrenamiento (imagenes y conjuntos sinteticos) no se publican, lo que impide reproducir el entrenamiento a partir del repositorio.
- El pipeline no esta declarado en los metadatos del Hub (pipeline: no disponible), por lo que no es un modelo listo para `pipeline` generico de Transformers sin adaptacion.
- El repo no incluye un archivo de configuracion de arquitectura documentado en la informacion disponible; el formato de entrada y salida (dimension de imagen, tokens CTC) debe obtenerse del codigo del proyecto no enlazado.
- Riesgo de sesgo de dominio: la escritura sefardí del siglo XV puede presentar formas que el modelo aprendio solo de un escriba; se recomienda validacion que former part de un conjunto independiente antes de cualquier produccion.
- El repositorio tiene 0 descargas y 0 likes, y no cuenta con evaluaciones comunitarias verificadas; la unica evidencia de rendimiento es la indicada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k9-f1-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f1-seed44
- Transripciones de referencia (HTR Winter School 2025, grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew (CC BY-SA 4.0)
- Proyecto Ktiv (imagenes): The British Library / The National Library of Israel (no se proporciona URL directa en la informacion disponible)
