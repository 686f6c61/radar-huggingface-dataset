# amitportal/india-boothresults

## Resumen

`amitportal/india-boothresults` es un paquete especializado en extraccion de tablas y OCR para documentos Form 20 de la Comision Electoral de la India (hojas de resultados finales con votos por colegio electoral), con soporte para maquetaciones en ingles, guyarati e hindi. El autor, `amitportal`, lo publica como un suite multimodal denominado `Form20Former-v2` (`india-boothresults-v2`) que combina varios artefactos: un transformer axial de tablas (`Form20AxialFormer-Base`, 22,85 M de parametros), una variante destilada en NumPy puro (`Form20AxialFormer-Nano`, 3,99 M), una red de lectura de celdas visuales (`Form20VisualCellNetV2`, 4,39 M) y pesos heredados de la version `india-boothresults-nano-v1`. El modelo base declarado es `PaddlePaddle/PaddleOCR-VL-1.8`, sobre el que se incluye una receta de ajuste fino QLoRA.

El problema que resuelve es concreto: extraer de forma fiable filas y columnas de votos de PDF oficiales escaneados, muchos de ellos con cabeceras giradas, ilegibles o ausentes, sin fabricar ceros donde hay celdas en blanco. Para ello impone invariantes matematicos deterministas (sumas horizontales por colegio electoral) como puerta de validacion. Es relevante porque propone un enfoque de "cero alucinacion" verificable para un corpus de 1.173.436 colegios electorales repartidos en 11 estados indios y 30 elecciones de Gujarat (2002-2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite multimodal: transformer axial 2D para estructura de tablas (`Form20AxialFormer`), CNN+BiGRU-CTC con cabeza de orientacion de 4 vias (`Form20VisualCellNetV2`), y receta QLoRA sobre VLM `PaddlePaddle/PaddleOCR-VL-1.8` |
| Parametros totales | 22,85 M (Base, 43,60 MB en FP16); 3,99 M (Nano, 7,03 MB); 4,39 M (VisualCellNetV2, 8,39 MB); 303.117 (Form20StructNet v1); 747.888 (Form20VisionCellNet v1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos FP16 y FP32 en `.safetensors` y `.npz`; el tag `gguf` figura en el repositorio pero no se detallan ficheros GGUF concretos) |
| Idiomas soportados | Ingles, guyarati e hindi (etiquetas `en`, `gu`, `hi`); el autor afirma que `Form20StructNet` funciona con "todos los scripts indios principales" |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, npz (NumPy puro), receta QLoRA; tag GGUF declarado |

## Arquitectura y entrenamiento

El componente principal, `Form20AxialFormer`, es un transformer axial 2D que modela simultaneamente las dimensiones de fila y columna de una tabla de hasta 15 columnas, 10 filas y 6 tipos de anomalia. Se entrena sobre particiones agrupadas por circunscripcion `(state, election_id, ac_no)` con reparto 82/9/9, sin compartir paginas entre entrenamiento, validacion y test. El corpus declarado cubre 30 elecciones de Gujarat (2002-2026), 489 PDF y 45.000 recortes visuales reales de PDF, y 11 estados indios (AP, BH, GJ, HP, JH, MP, PJ, RJ, UK, UP, WB) con 1.173.436 colegios electorales.

El segundo componente, `Form20VisualCellNetV2`, es un lector de celdas CNN+BiGRU-CTC con una cabeza de clasificacion de orientacion en cuatro angulos (0, 90, 180, 270 grados), entrenado con 4.050 recortes reales de PDF, que distingue celdas en blanco de ceros impresos. La validacion se cierra con una puerta determinista: la suma horizontal de votos por colegio electoral debe cuadrar, de modo que el numero de celdas numericas alteradas sea cero. La variante Nano se distribuye como `.npz` y se ejecuta en NumPy puro sin PyTorch. La receta de ajuste fino (`train_lora.py`) apunta a `PaddlePaddle/PaddleOCR-VL-1.8` (VLM de 0,9 B), y se menciona un enrutador local de triaje con `LiquidAI/LFM3-1.7B-GGUF`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- OCR de documentos electorales Form 20 y extraccion de tablas estructuradas (filas, columnas, roles de columna).
- Reconocimiento de estructura de tabla independiente del idioma, incluso con cabeceras en blanco, giradas o ilegibles.
- Deteccion de orientacion de celda en cuatro angulos (0, 90, 180 y 270 grados) con correccion automatica de cabeceras rotadas.
- Distincion entre celda en blanco y cero impreso, con 100 % de precision y recall en el conjunto de prueba.
- Deteccion de anomalias en tablas (hasta 6 tipos) con F1 de 0,9747 (Base) y 0,9707 (Nano).
- Validacion determinista por invariante de conservacion: suma horizontal de votos por colegio electoral.
- Soporte multilingue para ingles, guyarati e hindi, y afirmacion de generalizacion a otros scripts indios.
- Inferencia 100 % offline mediante CLI y motor de triangulacion publicados en GitHub, con presupuesto L2 (`--max-l2-requests 100`).
- Inspector visual `/admin` para revision humana.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Digitalizacion de resultados electorales oficiales: extraer filas de votos por colegio electoral de PDF Form 20 escaneados y volcarlas a CSV reconciliados, aprovechando la puerta de conservacion que bloquea cualquier alteracion numerica.
- Auditoria de escrutinios: recalcular sumas horizontales por colegio y marcar tablas con anomalias (F1 de 0,9747) para revision humana en el inspector `/admin`.
- Procesamiento de documentos con maquetacion degradada: recuperar columnas cuando la cabecera esta girada o ausente, gracias a la precision del 99,77 % en modo "blind zero-header".
- Despliegue en entornos sin GPU: usar `Form20AxialFormer-Nano` en NumPy puro (118,8 ms por tabla, sin PyTorch) para procesar lotes en servidores CPU o portatiles.
- Normalizacion multilingue de actas indias: manejar actas en guyarati, hindi e ingles con el mismo modelo de estructura, lo que permite un pipeline unico para varios estados.
- Construccion de series historicas: alimentar el corpus de 30 elecciones de Gujarat (2002-2026) y 11 estados con extraccion verificada, evitando el arrastre de errores entre elecciones.
- Control de calidad en pipelines de datos publicos: usar el informe `eval_report_v2.json` y la tasa de falsos positivos silenciosos del 0,00 % (0 de 97 tablas corruptas) como criterio de aceptacion automatizada.
- Triaje local previo a un VLM mayor: enrutar paginas con `LiquidAI/LFM3-1.7B-GGUF` y reservar el VLM `PaddleOCR-VL-1.8` ajustado con QLoRA para los casos dudosos.

## Benchmarks y rendimiento

| Modelo | Parametros / tamano | Precision de columna | Precision de fila | Otros |
|---|---|---|---|---|
| `Form20AxialFormer-Base` | 22,85 M / 43,60 MB FP16 | 99,89 % (99,77 % sin cabecera, 99,92 % Gujarat, 99,87 % 11 estados) | 99,90 % | F1 de anomalias 0,9747 |
| `Form20AxialFormer-Nano` | 3,99 M / 7,03 MB `.npz` | 99,87 % (99,77 % sin cabecera, 99,96 % Gujarat, 99,82 % 11 estados) | 99,93 % | F1 de anomalias 0,9707; 0,00 % de falsos positivos silenciosos (0/97 tablas corruptas); cobertura limpia 94,72 % con `q_hat=0,35`; 118,8 ms/tabla en CPU NumPy |
| `Form20VisualCellNetV2` | 4,39 M / 8,39 MB | no aplica | no aplica | 95,53 % de precision exacta de secuencia de celdas; 98,45 % de orientacion en 4 vias; 100,0 %/100,0 % de precision/recall blanco frente a impreso (4.050 recortes) |
| `Form20StructNet` (v1) | 303.117 / 1,18 MB | 99,62 % con cabeceras (100 % en `candidate_votes` y `valid_votes`); 99,19 % sin cabecera (319 tablas / 5.461 columnas) | no disponible | 10,5 ms/tabla en CPU NumPy |
| `Form20VisionCellNet` (v1) | 747.888 / 2,86 MB | no aplica | no disponible | 96,73 % de secuencia exacta de celdas; 99,07 % de orientacion en 4 vias; 100,0 %/100,0 % blanco frente a impreso (1.823 recortes); 8.726 celdas/s en GPU |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- Huella combinada del suite: 51,99 MB (Base) y 15,42 MB (Nano), lo que permite ejecucion en practicamente cualquier equipo.
- VRAM estimada: inferior a 1 GB para cualquiera de los componentes en FP16; la variante Nano corre en CPU con NumPy puro sin PyTorch.
- GPU recomendadas: no se especifican; el suite es lo bastante pequeno para ejecutarse en GPU consumer (RTX 3090, RTX 4090) o incluso en iGPU, y tambien en A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM; el cuello de botella es el preprocesado de PDF, no el modelo.
- Opciones de despliegue: CLI y motor de triangulacion del repositorio de GitHub (100 % offline, sin claves de API); `.safetensors` y `.npz` con NumPy; receta QLoRA sobre `PaddleOCR-VL-1.8` para vLLM o TGI segun el VLM base; tag GGUF declarado para llama.cpp u Ollama, aunque no se listan ficheros GGUF concretos.
- Latencia y throughput: 118,8 ms/tabla en CPU NumPy (Nano); 10,5 ms/tabla en CPU NumPy (Form20StructNet v1); 8.726 celdas/s en GPU (Form20VisionCellNet v1). No se publican cifras para el VLM ajustado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `amitportal/india-boothresults` (Form20Former-v2) | 3,99 M - 22,85 M | no disponible | 99,87-99,89 % de precision de columna en Form 20 | AGPL-3.0 | Hugging Face, GitHub, Dataverse |
| `PaddlePaddle/PaddleOCR-VL-1.8` (modelo base) | 0,9 B (VLM) | no disponible | OCR y VLM general; sin datos especificos de Form 20 | no disponible en la informacion proporcionada | Hugging Face |
| `LiquidAI/LFM3-1.7B-GGUF` | 1,7 B | no disponible | Triaje general; no especializado en tablas Form 20 | no disponible en la informacion proporcionada | Hugging Face |
| OCR generico (Tesseract, PaddleOCR clasico) | no disponible | no disponible | Sin cabeza de estructura de tabla ni invariante de conservacion | licencias variables | ampliamente disponible |

La comparativa directa con otros modelos especializados en Form 20 no esta disponible; los modelos citados son el base y el enrutador de triaje que el propio autor menciona.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en red obliga a liberar el codigo fuente derivado; es una restriccion relevante para integracion comercial cerrada.
- Dominio muy estrecho: el modelo esta especializado en Form 20 indio; no se ha validado en otros documentos electorales ni en tablas genericas.
- Cobertura geografica declarada de 11 estados indios y 30 elecciones de Gujarat; el rendimiento en estados o idiomas no incluidos no esta documentado.
- El VLM base `PaddleOCR-VL-1.8` y la receta QLoRA se publican como receta, no como pesos ajustados verificados; el rendimiento del VLM ajustado no se reporta.
- La tasa de falsos positivos silenciosos del 0,00 % se mide sobre 97 tablas corruptas, una muestra pequena; la cobertura limpia del 94,72 % implica que aproximadamente un 5 % de tablas limpias puede requerir revision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- Riesgo de alucinacion mitigado por la puerta de conservacion, pero no eliminado en la fase de lectura de celdas visuales; se recomienda revision humana en el inspector `/admin` para resultados oficiales.
- El tag `gguf` figura en el repositorio, pero no se detallan ficheros GGUF ni cuantizaciones concretas; la cuantizacion disponible es FP16 y FP32.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a documentos manipulados o de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amitportal/india-boothresults
- Repositorio GitHub (CLI, motor de triangulacion, inspector `/admin`): https://github.com/amitportal/india-boothresults
- Dataset companero: https://huggingface.co/datasets/amitportal/india-boothresults
- Archivo permanente en Harvard Dataverse: https://doi.org/10.7910/DVN/FBG1EJ
- Coleccion Dataverse: https://dataverse.harvard.edu/dataverse/india_boothresults
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Enrutador de triaje local: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Paper tecnico (PDF): https://huggingface.co/amitportal/india-boothresults/blob/main/form20former_paper.pdf
- Paper tecnico (Markdown): https://huggingface.co/amitportal/india-boothresults/blob/main/form20former_paper.md
