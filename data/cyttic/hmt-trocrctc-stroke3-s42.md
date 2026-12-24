# cyttic/hmt-trocrctc-stroke3-s42

## Resumen
`cyttic/hmt-trocrctc-stroke3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por cyttic, publicado en Hugging Face bajo la licencia CC-BY-NC-SA-4.0. Se enmarca en un estudio de aumento de datos («htr-metrics-transfer», wave 1) que compara variantes de entrenamiento para transcripcion de escritura manuscrita. El modelo concreto combina la arquitectura `trocrctc` (TrOCR con decodificacion CTC) con la estrategia de aumento de datos `stroke3` y la semilla 42.

El modelo esta especializado en hebreo (`he`), con 87.279.756 parametros almacenados en el repositorio (0,3 GB de peso), por lo que se trata de un modelo de tamano medio-bajo apto para inferencia en GPU de consumo. En la evaluacion declarada por el autor sobre el conjunto de test HHD Option-B, con decodificacion greedy y sin modelo de lenguaje, obtiene un CER de 0,1090 y un WER de 0,4504.

Su relevancia es metodologica: sirve como punto de referencia reproducible (semilla fija, configuracion documentada) para investigar como distintas estrategias de aumento de datos afectan a las metricas HTR, y como componente base para pipelines de transcripcion de manuscritos historicos o documentos en hebreo. El bajo numero de descargas y likes indica que es un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | trocrctc (TrOCR con decodificacion CTC) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la familia `trocrctc`, una variante de TrOCR (Transformer OCR) que sustituye la decodificacion autorregresiva por una cabeza CTC, lo que permite transcripcion de secuencias sin dependencia de un decoder atencional y con menor coste de inferencia. El identificador del modelo indica el uso de la estrategia de aumento de datos `stroke3` aplicada sobre imagenes de entrada, y la semilla de entrenamiento 42.

El entrenamiento se realizo sobre el conjunto `cyttic/hhd-optionb-split` (particion train) excluyendo los escritores presentes en el conjunto de desarrollo, un protocolo orientado a evaluar generalizacion entre escritores (writer-independent). La evaluacion reportada por el autor usa decodificacion greedy, sin modelo de lenguaje, sobre HHD Option-B test, con CER 0,1090 y WER 0,4504. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de ajuste fino adicionales. El autor indica que los detalles completos estan en `results.json` del repositorio.

## Capacidades
- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imagenes de documentos.
- Transcripcion de lineas o regiones de texto mediante arquitectura encoder-decoder con decodificacion CTC (no autoregresiva).
- Salida alineada a nivel de caracter (CTC), lo que facilita el calculo de CER y el postprocesado.
- Entrenado en un esquema writer-independent para evaluar transferencia entre escritores.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.
- Multilingue: no; unicamente hebreo.

## Casos de uso
- Digitalizacion de manuscritos historicos en hebreo: el modelo transcribe imagenes de documentos y genera texto plano util para archivos y bases de datos de bibliotecas; su enfoque writer-independent es relevante cuando los documentos provienen de manos no vistas durante el entrenamiento.
- Investigacion en aumento de datos para HTR: sirve como punto de referencia reproducible (semilla 42, configuracion `stroke3`) para comparar el impacto de tecnicas de augmentacion sobre CER y WER.
- Evaluacion de pipelines OCR en hebreo: puede integrarse como extractor de lineas en un pipeline mayor y medir el impacto de un modelo CTC sin LM frente a variantes con decoder o con modelo de lenguaje.
- Prototipado de transcripcion de formularios y cuadernos manuscritos en hebreo: al ser un modelo de 87 M de parametros y 0,3 GB, es ligero para experimentos en una sola GPU y permite iteracion rapida.
- Generacion de datasets etiquetados: combinado con supervision humana en un bucle de revision, puede producir transcripciones base sobre corpus sin anotar para reentrenar modelos propios.
- Analisis de transferencia entre escritores: permite estudiar diferencias entre particiones train/dev/test de `hhd-optionb-split` y detectar casos donde el WER alto (0,4504) indica fallos de generalizacion por estilo de escritura.
- Banco de pruebas para metodos de cuantizacion y despliegue: con pesos safetensors de 0,3 GB, es un caso practico para prototipar exportacion a formatos optimizados y medir latencias de decodificacion CTC.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor sobre HHD Option-B test, decodificacion greedy y sin modelo de lenguaje:

| Conjunto | Decodificacion | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | greedy | no | 0,1090 | 0,4504 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 87,28 M de parametros y pesos de 0,3 GB en safetensors, la huella de pesos ronda los 0,35 GB en FP32 (unos 0,17 GB en FP16), mas el estado de activaciones del encoder visual y secuencial.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano es viable en GPU de consumo con al menos 2-4 GB de VRAM, y tambien en GPU de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060/4060 o superiores, siempre que el pipeline incluya el preprocesado de imagen y, si aplica, el logo/segmentacion de lineas.
- Opciones de despliegue: no consta que existan pesos convertidos a GGUF u otros formatos; los unicos pesos publicados son safetensors, por lo que el despliegue practico se apoyaria en transformers/PyTorch. No hay evidencia de integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la decodificacion CTC reduce el coste frente a decoders autorregresivos, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-stroke3-s42 | trocrctc (CTC) | 87,28 M | no disponible | he | cc-by-nc-sa-4.0 | Hugging Face (0 descargas) |
| cyttic (otras variantes de la wave 1 del estudio) | trocrctc / otras augmentaciones | no disponible | no disponible | he | no disponible | no disponible en la informacion proporcionada |
| TrOCR (Microsoft) | TrOCR (encoder-decoder) | no disponible en la informacion proporcionada | no disponible | multilingue segun variante | licencia segun variante | Hugging Face |
| Otros modelos HTR hebreos | no disponible | no disponible | no disponible | he | no disponible | no disponible |

No se dispone de resultados comparativos de benchmarks frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia cualquier obra derivada. Esto limita el despliegue en productos comerciales.
- WER elevado (0,4504) pese al CER bajo (0,1090): indica errores frecuentes a nivel de palabra, posiblemente por segmentacion de palabras o variaciones dialectales en hebreo; requiere revision humana en produccion.
- Entrenado y evaluado unicamente con hebreo: no se garantiza rendimiento en otros idiomas ni con mezcla de alfabetos.
- Protocolo writer-independent y evaluacion sin LM: los numeros reportados no son directamente comparables con sistemas que integren modelo de lenguaje o diccionarios.
- Modelo de investigacion con 0 descargas y 0 likes: no hay senaletica de validacion comunitaria, soporte activo ni mantenimiento confirmado.
- Riesgo de alucinacion en OCR: como en todo sistema HTR, el modelo puede producir caracteres o palabras plausibles pero incorrectas; debe tratarse como transcripcion propuesta, no como verdad.
- Sin informacion sobre sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- Limitacion practica de contexto/ventana: no disponible; para documentos largos hay que segmentar en lineas o regiones antes de pasar por el modelo.
- El repositorio es pequeno (0,3 GB) y no incluye datos sobre cuantizacion ni despliegue optimizado; se desconoce si existen scripts de exportacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-stroke3-s42
- Dataset mencionado en la model card: `cyttic/hhd-optionb-split` (referencia en la model card; no se proporciona URL en la informacion disponible)
- Archivo de resultados mencionado en la model card: `results.json` del repositorio
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
