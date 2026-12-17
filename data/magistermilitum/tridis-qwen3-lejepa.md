# magistermilitum/TRIDIS-Qwen3-LeJEPA

## Resumen

TRIDIS-Qwen3-LeJEPA es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) a nivel de linea para manuscritos historicos, desarrollado por Sergio Torres Aguilar (usuario `magistermilitum`). Se construye sobre el modelo base Qwen/Qwen3.5-9B y anade adaptadores LoRA visuales de alto rango junto con una inicializacion visual densa mediante LeJEPA (aprendizaje auto-supervisado), seguida de ajuste supervisado sobre el conjunto de entrenamiento TRIDIS.

El modelo produce transcripciones semi-diplomaticas con expansion de abreviaturas sin modernizar el lenguaje, y se distribuye como un adaptador custom (no un checkpoint PEFT estandar ni un pipeline autonomo) que requiere cargar el modelo base original con cuantizacion NF4 y restaurar los factores LoRA en FP32. Su relevancia radica en abordar la transcripcion de documentos historicos medievales con una politica de recuperacion en inferencia denominada HTR-Guard, que reduce drasticamente la tasa de error de caracteres (CER) en generaciones anomalas.

El repositorio ocupa 0,3 GB y contiene 71.272.960 parametros de adaptador (factores FP32, excluyendo modulos auxiliares solo de entrenamiento). El modelo fue entrenado sobre 176.477 lineas elegibles de TRIDIS y evaluado sobre 9.827 lineas de TEST nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B con adaptadores LoRA visuales y de lenguaje; inicializacion visual LeJEPA) |
| Parametros totales | 71.272.960 parametros de adaptador (factores FP32, excluyendo modulos auxiliares de entrenamiento); backbone congelado en NF4 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 con doble cuantizacion para el backbone congelado; computo en BF16 |
| Idiomas soportados | No disponibles (orientado a manuscritos historicos, presumiblemente latin y lenguas vernaculas medievales) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador custom; no es PEFT estandar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) con el backbone congelado en cuantizacion NF4 con doble cuantizacion y computo en BF16. Sobre el se aplican adaptadores LoRA: atencion visual con rango 256 y alpha 512 en las proyecciones QKV y de salida de los 27 bloques; MLP visual con rango 16 y alpha 32 en los ultimos nueve bloques; merger visual con rango 16 y alpha 32; y backbone de lenguaje con rango 8 y alpha 16. La inicializacion visual LeJEPA se realiza mediante SSL denso con rango 8, elevado a rango 256 mediante expansion de factores que preserva la funcion, con mantenimiento SSL durante el ajuste supervisado de HTR.

El entrenamiento supervisado usa 176.477 lineas elegibles de TRIDIS, con 2 epocas y semilla 42, batch fisico 4 y batch efectivo 8, tasas de aprendizaje de 1e-5 para vision y 5e-5 para lenguaje. El mantenimiento SSL se ejecuta cada 64 actualizaciones de HTR y en la actualizacion final, con peso 0,1 y batch conjunto 64. El checkpoint seleccionado es la epoca 2, paso 44.120, con CER minimo en DEV. El pool SSL compartido contiene 100.000 imagenes de TRIDIS y CATMuS, con interseccion de 50.000 imagenes con el conjunto supervisado (los conjuntos SSL y supervisado no son disjuntos). El conjunto de entrenamiento nativo historico se filtro por solapamiento exacto de imagen con DEV/TEST, aunque esta salvaguarda no garantiza disjuncion a nivel de documento.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea en manuscritos historicos medievales.
- Transcripcion semi-diplomatica con expansion de abreviaturas sin modernizacion del lenguaje.
- Procesamiento de imagenes de linea ya segmentadas (no paginas completas de manuscrito).
- Procesamiento por lotes de multiples lineas recortadas mediante `transcribe_batch`.
- Politica de recuperacion en inferencia HTR-Guard (activada por defecto) que detecta topes de generacion, filtracion de plantillas de chat y repeticiones patologicas de caracteres o periodicas.
- Modo de transcripcion cruda (`guard=False`) y modo detallado (`details=True`) que expone texto crudo, politica seleccionada y flags restantes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision general fuera de la tarea HTR.

## Casos de uso

- Digitalizacion de archivos medievales: el modelo transcribe lineas segmentadas de manuscritos historicos produciendo texto semi-diplomatico con abreviaturas expandidas, adecuado para proyectos de edicion critica y corpus historicos.
- Creacion de corpus linguisticos historicos: al no modernizar el lenguaje, las transcripciones sirven para estudios de historia de la lengua, paleografia y linguistica historica sin perdida de formas originales.
- Integracion en pipelines de segmentacion + HTR: combinado con un segmentador de lineas previo, permite procesar paginas completas de manuscritos en lotes mediante `transcribe_batch`.
- Edicion critica asistida: el modo `details=True` expone el texto crudo y la politica de recuperacion aplicada, facilitando la revision humana de las lineas marcadas por HTR-Guard.
- Investigacion en HTR con adaptadores eficientes: el enfoque LoRA + LeJEPA sobre un backbone cuantizado en NF4 sirve como referencia para experimentos de adaptacion de bajo coste en vision-lenguaje historico.
- Archivado y busqueda de documentos historicos: las transcripciones generadas pueden indexarse para busqueda textual sobre fondos manuscritos previamente inaccesibles.
- Evaluacion comparativa de politicas de decodificacion: HTR-Guard y las politicas D0/D1/D2 permiten estudiar el impacto de la recuperacion en inferencia sobre la calidad final de transcripcion.

## Benchmarks y rendimiento

Resultados del checkpoint seleccionado sobre TEST nativo de TRIDIS y panel historico (~10%). CER es distancia de Levenshtein por puntos de codigo Unicode dividida por caracteres de referencia; WER usa tokens separados por espacios. Texto normalizado NFC y recortado en los bordes.

| Conjunto de evaluacion | Lineas | RAW CER | RAW WER | Guard v2 CER | Guard v2 WER |
|---|---:|---:|---:|---:|---:|
| TEST nativo | 9.827 | 25,4677% | 38,1179% | 6,5222% | 19,3425% |
| Panel historico | 983 | 27,6320% | 39,8961% | 6,5685% | 19,5615% |

El TEST nativo contiene 503.988 caracteres de referencia y 86.235 palabras de referencia. HTR-Guard reduce las ediciones de caracteres de 128.354 a 32.871, modifica 245 de 9.827 predicciones (2,49%), marca inicialmente 247 lineas como problematicas y deja dos marcadas tras la recuperacion. El CER bajo con guard es un resultado de modelo mas politica de decodificacion, no un CER crudo del checkpoint. El TEST nativo se ha reutilizado en experimentos de desarrollo, por lo que son resultados exploratorios y no una evaluacion prospectiva independiente; el panel historico es un subconjunto del TEST nativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone Qwen3.5-9B en NF4 con doble cuantizacion requiere aproximadamente 5-6 GB solo para pesos, mas activaciones y adaptadores LoRA en FP32 (71,3 M parametros, ~285 MB), por lo que se recomienda GPU con al menos 12-16 GB para inferencia comoda.
- GPU recomendadas: NVIDIA con soporte BF16 (el runtime evaluado usa BF16 y Transformers 5.3.0); no se especifican modelos concretos.
- Compatibilidad con GPU consumer: probable en RTX 3090/4090 (24 GB) y posible en GPUs de 12-16 GB segun el tamano de lote; no validado oficialmente.
- Opciones de despliegue: cargador Python custom incluido en el repositorio (`tridis_b256.TRIDIS`), con dependencias `transformers==5.3.0`, `torch`, `torchvision`, `bitsandbytes`, `accelerate`, `safetensors`, `huggingface_hub`, `pillow`, `packaging`. No es compatible con `pipeline()` estandar ni requiere PEFT, proyector SSL ni lector CTC en inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo se posiciona en la categoria de HTR historico sobre backbones vision-lenguaje, pero no se han facilitado resultados de alternativas como TrOCR, Kraken o modelos HTR basados en Qwen-VL para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | CER (TEST nativo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIDIS-Qwen3-LeJEPA | 71,3 M adaptador + Qwen3.5-9B NF4 | No disponible | 6,52% (Guard v2) / 25,47% (RAW) | No disponible | Hugging Face |
| Alternativas HTR | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La entrada debe ser una imagen de linea ya segmentada; no procesa paginas completas de manuscrito.
- El checkpoint no es un PEFT estandar ni un pipeline autonomo: requiere el cargador custom del repositorio y versiones concretas de runtime (Transformers 5.3.0, BF16, GPU NVIDIA).
- El CER bajo con HTR-Guard (6,52%) es un resultado de modelo mas politica de decodificacion; el CER crudo del checkpoint es 25,47%.
- El TEST nativo se ha reutilizado en experimentos de desarrollo, por lo que los resultados son exploratorios y no una evaluacion prospectiva independiente.
- El panel historico es un subconjunto del TEST nativo, no evidencia independiente adicional.
- Los conjuntos SSL y supervisado no son disjuntos (interseccion de 50.000 imagenes); la salvaguarda de solapamiento es solo a nivel de imagen exacta, no de documento.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido.
- Los idiomas soportados no estan documentados.
- Riesgo de alucinacion y sesgos: no documentados de forma explicita, aunque el modelo puede generar texto plausible incorrecto en lineas danadas o mal segmentadas; HTR-Guard mitiga repeticiones patologicas y filtraciones de plantilla, pero no errores semanticos.
- El codigo del cargador custom se descarga desde el repositorio; se recomienda revisarlo y fijar una revision concreta antes de usarlo en produccion.
- Solo se valido el runtime con Transformers 5.3.0 y computo BF16; otras combinaciones no estan validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magistermilitum/TRIDIS-Qwen3-LeJEPA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset TRIDIS: https://huggingface.co/datasets/magistermilitum/Tridis
- Dataset CATMuS medieval: https://huggingface.co/datasets/CATMuS/medieval
- Paper LeJEPA (arXiv:2503.22714): https://arxiv.org/abs/2503.22714
