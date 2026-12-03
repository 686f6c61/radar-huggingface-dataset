# learner-subodh/IndicFinDoc-DeepSeek-OCR-3B-LoRA

## Resumen

IndicFinDoc-DeepSeek-OCR-3B-LoRA es un adaptador LoRA experimental construido sobre el modelo vision-lenguaje DeepSeek-OCR de 3B parametros, desarrollado por Subodh Lonkar. Su proposito es la transcripcion OCR y la extraccion estructurada de campos en documentos financieros y comerciales multilingues, con enfasis inicial en hindi y documentos bilingues hindi-ingles. El adaptador no es un modelo autonomo: requiere el modelo base DeepSeek-OCR y su entorno de inferencia especifico.

El proyecto se orienta a la investigacion aplicada en procesamiento documental empresarial: facturas, recibos, notas de credito, avisos de pago y documentos comerciales similares. Se entreno mediante adaptacion parametro-eficiente (LoRA) con el framework Unsloth sobre un dataset sintetico de documentos de negocio en hindi. El repositorio ocupa 0,3 GB y contiene unicamente los pesos del adaptador en formato safetensors gestionados via PEFT.

La relevancia actual radica en que aborda un nicho poco cubierto por los modelos OCR comerciales: documentos financieros en escrituras indicas, un area donde la mayoria de soluciones estan optimizadas para latin o ingles. No obstante, el autor advierte explicitamente de que se trata de un proyecto experimental sin validacion de rendimiento en produccion, con datos de entrenamiento sinteticos y cobertura linguistica limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (DeepSeek-OCR) con adaptador LoRA |
| Parametros totales | 3B (modelo base); adaptador LoRA de parametros no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base segun su model card) |
| Idiomas soportados | hi, en (marathi y otras lenguas indicas: ambicion, sin rendimiento establecido) |
| Licencia | other (no se declara licencia propia del adaptador; consultar licencias del modelo base y del dataset) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-OCR, un modelo vision-lenguaje de 3B parametros orientado a reconocimiento optico de caracteres y comprension documental. La adaptacion se realiza mediante LoRA (Low-Rank Adaptation), una tecnica de ajuste parametro-eficiente que congela los pesos del modelo base e inyecta matrices de bajo rango en determinadas capas. El entrenamiento se llevo a cabo con el framework Unsloth, que optimiza el entrenamiento de modelos grandes mediante kernels personalizados y gestion eficiente de memoria.

El dataset de entrenamiento es `hyperbots-inc/synthetic-hindi-business-documents`, compuesto por documentos de negocio sinteticos en hindi. Las tareas objetivo son dos: transcripcion OCR preservando escritura, numeros, puntuacion, orden de lectura y estructura del documento; y extraccion de campos financieros y comerciales visibles a representaciones JSON estructuradas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion OCR de documentos en hindi y bilingues hindi-ingles, preservando la escritura original, numeros y puntuacion.
- Extraccion estructurada de campos financieros y comerciales a JSON (facturas, recibos, notas de credito, avisos de pago).
- Comprension de estructura documental: orden de lectura y disposicion del contenido visible.
- Procesamiento de documentos comerciales como facturas, facturas comerciales y documentos de negocio similares.
- Capacidad multilingue limitada a hindi e ingles en el dataset inicial.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): vision integrada por herencia del modelo base; modo thinking y audio no disponibles.

## Casos de uso

- Digitalizacion de facturas y recibos en hindi: el adaptador transcribe el texto visible y extrae campos estructurados (importes, fechas, numeros de factura) para alimentar sistemas de contabilidad, aprovechando su entrenamiento especifico en documentos de negocio en hindi.
- Procesamiento de facturas comerciales bilingues hindi-ingles: util en empresas con operaciones en India que manejan documentacion mixta, donde el adaptador puede transcribir ambas escrituras en un mismo documento.
- Extraccion de campos para pipelines de automatizacion documental: integrado en flujos con revision humana, el modelo genera JSON estructurado que se valida deterministicamente (fechas, divisas, totales) antes de su ingestion.
- Investigacion en comprension documental multilingue: sirve como base para evaluar como se adaptan modelos vision-lenguaje preentrenados a dominios empresariales y lenguas indicas.
- Clasificacion y enrutamiento de documentos financieros: la transcripcion y extraccion permiten identificar el tipo de documento (factura, nota de credito, aviso de pago) y dirigirlo al proceso correspondiente.
- Procesamiento de notas de credito y avisos de pago: el adaptador se entreno sobre estos tipos documentales, por lo que puede transcribir y extraer sus campos en flujos de conciliacion financiera con supervision humana.
- Evaluacion comparativa de modelos OCR en escrituras indicas: util para investigadores que necesiten medir el rendimiento de DeepSeek-OCR adaptado frente a alternativas en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base DeepSeek-OCR (3B) y de su cuantizacion. Como referencia orientativa, un modelo de 3B en precision completa requiere del orden de 6-8 GB solo para pesos, mas overhead de activaciones y procesamiento de vision.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, una GPU consumer de gama alta (RTX 4090, 24 GB) o profesional (A100, H100) seria suficiente para el modelo base; el adaptador anade una sobrecarga minima.
- Cabe en GPU consumer: probablemente si, segun el modelo base y la cuantizacion elegida; no confirmado en la informacion disponible.
- Opciones de despliegue: el adaptador requiere la implementacion de inferencia compatible con DeepSeek-OCR; se carga via PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| IndicFinDoc-DeepSeek-OCR-3B-LoRA | 3B (base) + LoRA | no disponible | hi, en | other | Adaptador experimental sobre DeepSeek-OCR; sin benchmarks publicados |
| DeepSeek-OCR (base) | 3B | no disponible | no disponible | segun model card del base | Modelo vision-lenguaje generalista de OCR |
| Alternativas OCR multilingues indicas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada: solo hindi e ingles en el dataset inicial; marathi y otras lenguas indicas no tienen rendimiento establecido.
- Datos sinteticos: los documentos de entrenamiento son sinteticos y pueden no representar escritura manual, sellos, degradacion de imagen ni variabilidad real de documentos.
- Errores OCR: caracteres visualmente similares, texto de baja resolucion, fuentes inusuales y escrituras mixtas pueden provocar errores de transcripcion.
- Interpretacion de tablas: tablas complejas, celdas combinadas y disposiciones irregulares pueden interpretarse incorrectamente.
- Alucinacion en extraccion: el modelo puede generar campos o valores no respaldados por el documento fuente.
- Generalizacion de plantillas: el rendimiento en plantillas no vistas requiere evaluacion independiente.
- Calibracion de confianza: las puntuaciones de confianza no deben tratarse como probabilidades de acierto sin calibracion.
- Dependencia del modelo base: el repositorio contiene solo el adaptador y requiere el modelo base DeepSeek-OCR y su entorno de inferencia.
- Restricciones de licencia: no se declara licencia propia del adaptador; es necesario consultar las licencias del modelo base y del dataset antes de uso comercial o redistribucion.
- Uso fuera de alcance: no debe emplearse para aprobaciones o pagos financieros autonomas, decisiones regulatorias o legales, determinaciones de fraude, conciliacion financiera sin revision ni decisiones que exijan precision de transcripcion garantizada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/learner-subodh/IndicFinDoc-DeepSeek-OCR-3B-LoRA
- Modelo base DeepSeek-OCR: https://huggingface.co/deepseek-ai/DeepSeek-OCR
- Framework de entrenamiento Unsloth: https://github.com/unslothai/unsloth
- Dataset de entrenamiento: https://huggingface.co/datasets/hyperbots-inc/synthetic-hindi-business-documents
