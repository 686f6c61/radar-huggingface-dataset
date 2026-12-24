# cyttic/exp42-ctc-b2-p3ft-k12p

## Resumen
`cyttic/exp42-ctc-b2-p3ft-k12p` es un modelo de visión por computador especializado en reconocimiento de texto manuscrito histórico (lector CTC, es decir, Connectionist Temporal Classification) entrenado por el usuario `cyttic` dentro de la serie experimental `exp42`. Concretamente es un ajuste fino (finetune) del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k`, ejecutado con semilla 42 sobre 326 líneas reales del corpus Pinkas correspondientes a 12 páginas de adaptación.

El modelo resuelve un problema muy concreto: transcribir líneas manuscritas de registros históricos (Pinkas, libros comunitarios judíos) a texto, un caso de uso de humanidades digitales donde los OCR genéricos rinden mal por la caligrafía y el deterioro documental. Con 87,3 millones de parámetros y un repositorio de 0,3 GB, es un modelo pequeño orientado a investigación y evaluación académica más que a despliegue comercial.

Su relevancia es limitada pero clara: el autor publica métricas de validación reproducibles (CER 0,2768 y WER 0,7456 sobre 3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) junto con predicciones y log de entrenamiento, lo que permite auditar el ajuste. La licencia `cc-by-nc-sa-4.0` restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica salida CTC, propia de reconocedores de texto; no se detalla la arquitectura del backbone) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (repo de 0,3 GB; incluye results.json, dev_predictions.tsv y log de entrenamiento) |

## Arquitectura y entrenamiento
La model card indica que se trata de un "vit CTC reader", es decir, un lector de texto con backbone tipo Vision Transformer y cabeza de decodificacion CTC, entrenado para mapear imagenes de lineas manuscritas a secuencias de caracteres sin alineacion forzada. No se especifican en la informacion disponible el numero de capas, dimensiones de atencion, resolucion de entrada ni si el encoder es un ViT estandar o una variante hibrida.

El procedimiento de entrenamiento es un segundo ajuste fino: parte de `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k` y se afina en la ejecucion `b2_k12_s42` con semilla 42 sobre 326 lineas reales de Pinkas procedentes de 12 paginas de adaptacion. Los datos derivan del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No consta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la evaluacion se hizo con decodificacion greedy y preprocesado de estiramiento de contraste.

## Capacidades
- Reconocimiento de texto manuscrito linea a linea mediante decodificacion CTC.
- Transcripcion de documentacion historica del dominio Pinkas (registros manuscritos en hebreo/caligrafia historica, segun el corpus de origen).
- Evaluacion reproducible: el repositorio incluye predicciones de desarrollo (`dev_predictions.tsv`), metricas (`results.json`) y log de entrenamiento.
- Capacidad de ajuste fino adicional sobre nuevas lineas, dado el reducido tamano del conjunto de adaptacion (326 lineas).
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision generalista, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Digitalizacion de archivos historicos comunitarios: el modelo transcribe lineas manuscritas de libros Pinkas, reduciendo el trabajo manual de introduccion de datos en proyectos de humanidades digitales.
- Investigacion en reconocimiento de escritura historica: sirve como linea base reproducible para comparar tecnicas de adaptacion con pocos ejemplos (326 lineas) y metricas CER/WER publicadas.
- Etiquetado asistido para entrenamiento posterior: las transcripciones generadas pueden revisarse manualmente y reincorporarse como datos de ajuste, dado el bajo coste de reentrenar con 87 millones de parametros.
- Extraccion de entidades en registros (nombres, fechas, importes) tras la transcripcion linea a linea, como paso previo a la indexacion documental.
- Auditoria de calidad de digitalizacion: la comparacion entre `dev_predictions.tsv` y el texto de referencia permite detectar paginas mal escaneadas o con contraste deficiente.
- Docencia y formacion en OCR historico: modelo pequeno y con licencia no comercial, adecuado para practicas universitarias de ajuste fino y evaluacion de metricas CTC.

## Benchmarks y rendimiento

| Conjunto | Lineas | Metrica | Valor | Configuracion |
|---|---|---|---|---|
| Dev (3 paginas) | 108 | CER | 0,2768 | Greedy, estiramiento de contraste |
| Dev (3 paginas) | 108 | WER | 0,7456 | Greedy, estiramiento de contraste |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos (87,3 M de parametros); en fp16 alrededor de 0,18 GB, mas el coste de activaciones del backbone ViT.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para procesamiento por lotes de lineas.
- GPU de centro de datos (A100, H100) solo tendrian sentido para entrenamiento o inferencia masiva por lotes, no por requisitos de memoria.
- Opciones de despliegue: no se documentan en la informacion disponible; al usar `safetensors`, el despliegue requerira cargar el modelo con la libreria/framework original del autor (no se especifica cual). No hay constancia de soporte GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b2-p3ft-k12p | 87,3 M | no disponible | CER 0,2768 / WER 0,7456 (dev, 3 paginas) | cc-by-nc-sa-4.0 | Hugging Face |
| cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| OCR historicos genericos (p. ej. Tesseract, Kraken, TrOCR) | no disponible | no disponible | no disponible en esta ficha | variables | publica |

No se dispone de datos comparativos verificado frente a modelos de OCR historico en la informacion proporcionada.

## Limitaciones y advertencias
- Las metricas de desarrollo son altas en error: CER 0,2768 y WER 0,7456 sobre solo 108 lineas, lo que implica que la salida requiere revision humana en cualquier flujo real.
- La evaluacion se realizo con un preprocesado especifico (estiramiento de contraste) y decodificacion greedy; el rendimiento puede degradarse con imagenes sin ese tratamiento.
- El ajuste se hizo con 326 lineas, lo que aumenta el riesgo de sobreajuste al dominio Pinkas y de generalizacion pobre a otras caligrafias, idiomas o layouts.
- La licencia `cc-by-nc-sa-4.0` prohibe el uso comercial y obliga a compartir derivados bajo la misma licencia; cualquier producto o servicio comercial queda excluido.
- No consta informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de entrenamiento.
- Modelo con 0 descargas y 0 likes en el Hub: no hay evidencia de uso en produccion ni de validacion independiente.
- Riesgo de alucinacion a nivel de caracteres: los modelos CTC pueden producir transcripciones plausibles pero incorrectas en lineas de baja calidad o parcialmente cortadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k12p
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)
