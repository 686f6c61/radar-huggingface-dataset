# inclusionAI/Ling-3.2-flash

## Resumen

Ling-3.2-flash es un modelo de lenguaje multimodal nativo de tipo mezcla de expertos (MoE) desarrollado por inclusionAI, el laboratorio de IA del grupo Ant. Cuenta con 560.000 millones de parametros totales y 25.000 millones activos por token, y acepta entradas de texto, imagen y video dentro de una ventana de contexto de hasta 1 millon de tokens. Su publicacion se orienta a cargas de trabajo agénticas y de ingenieria de software sobre bases de codigo existentes, asi como al procesamiento de documentos profesionales extensos.

El modelo emplea una arquitectura hibrida que combina capas de atencion lineal KDA con capas de atencion Gated MLA en proporcion 7:1, lo que reduce el coste computacional del contexto largo frente a un transformer denso convencional. Incluye pesos en formato FP8 y un tokenizador con vocabulario de 157.184 entradas. La licencia MIT facilita su adopcion comercial, aunque el tamano del checkpoint (574,7 GB) exige infraestructura de varios nodos para su despliegue.

Su relevancia actual radica en la mejora medida sobre tareas de ingenieria multi-paso: resuelve el 72,1% de las tareas de DeepSWE frente al 59,7% de Ling-3.1-flash-1019, y cuadruplica el exito en flujos cientificos de terminal (19,1% frente a 4,3%). Ademas, su rendimiento en extraccion de documentos (92,1 en OmniDocBench 1.5) lo situa como candidato para pipelines de digitalizacion de documentacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal (KDA + Gated MLA en proporcion 7:1), familia bailing_moe_v3_vl |
| Parametros totales | 560.000 millones (572.572.234.288 segun safetensors) |
| Parametros activos | 25.000 millones por token |
| Longitud de contexto | 1.048.576 tokens (1M, con YaRN; maximo nativo 262.144) |
| Tipos de cuantizacion | Pesos publicados en FP8; no se detallan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code` requerido) |

## Arquitectura y entrenamiento

La arquitectura es una MoE hibrida con 63 capas KDA (atencion lineal) y 9 capas Gated MLA, en una proporcion 7:1, mas 4 capas densas. Cada capa MoE dispone de 512 expertos enrutados y 1 experto compartido, con 8 expertos activados por token. El tamano oculto es de 4096, el intermedio de los expertos de 1280 y el de las capas densas de 10240, con 64 cabezas de atencion. La ventana de contexto de 1M se obtiene mediante extension YaRN con factor 4,0 sobre una longitud nativa de 262.144 tokens, con `rope_theta` de 6.000.000 y `partial_rotary_factor` de 0,5.

El checkpoint incorpora pesos de prediccion multi-token (MTP), aunque la decodificacion especulativa asociada esta desactivada por defecto en inferencia. El modelo incluye una plantilla de chat con modo de razonamiento activado por defecto (etiquetas think) y parsers de razonamiento y de llamadas a herramientas integrados en SGLang bajo el identificador `ling3`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento activable o desactivable por peticion.
- Comprension de imagenes y video de forma nativa, con integracion en el mismo espacio de contexto que el texto.
- Ingenieria de software sobre bases de codigo existentes: resolucion de tareas multi-paso (DeepSWE).
- Ejecucion de flujos de trabajo en terminal, incluidos escenarios cientificos (Terminal-Bench-Science 0.1).
- Extraccion estructurada de documentos: texto, tablas y formulas a partir de paginas escaneadas o digitales.
- Generacion de artefactos ofimaticos: hojas de calculo, presentaciones y memorandos a partir de ficheros fuente.
- Llamadas a herramientas y funciones con parser dedicado (`ling3`) en servidores compatibles con OpenAI.
- Procesamiento de contexto muy largo (hasta 1M tokens) para documentos y conversaciones extensas.
- Capacidades multilingues: no se especifica la lista de idiomas soportados.

## Casos de uso

- Agente de ingenieria de software: el modelo puede recibir un repositorio y una tarea de refactorizacion o correccion, planificar los pasos y aplicar cambios, aprovechando su 72,1% de exito en DeepSWE y el soporte de tool calling para ejecutar comandos y tests.
- Automatizacion de terminal y entornos cientificos: integrado como agente que interpreta instrucciones, ejecuta comandos y valida resultados en flujos de laboratorio o simulacion, con un 19,1% de exito en Terminal-Bench-Science 0.1.
- Digitalizacion de documentacion tecnica: extraccion de texto, tablas y formulas de PDFs y escaneos con 92,1 en OmniDocBench 1.5, adecuado para pipelines de ingesta en bases de conocimiento o sistemas de gestion documental.
- Generacion de informes y presentaciones: a partir de ficheros fuente (CSV, PDF, notas), el modelo produce hojas de calculo, presentaciones y memorandos, con un Elo de 1.534 en AA-Briefcase v1.1.
- Analisis de video para monitorizacion: al aceptar `video_url` en la API, puede describir o resumir secuencias y combinar la informacion visual con texto en una misma ventana de contexto.
- Asistencia sobre contratos y expedientes largos: con 1M tokens de contexto, puede procesar expedientes completos y responder preguntas que requieran cruzar informacion entre secciones distantes, con una tasa de cumplimiento total de requisitos del 24,8% en GDP.pdf.
- Copiloto de codigo en IDE o CI/CD: desplegado con SGLang o vLLM y parser de herramientas, puede integrarse en pipelines para revision automatica de parches y generacion de tests.

## Benchmarks y rendimiento

| Benchmark | Ling-3.2-flash | Referencia comparada |
|---|---|---|
| DeepSWE (tareas multi-paso) | 72,1% | Ling-3.1-flash-1019: 59,7% |
| Terminal-Bench-Science 0.1 | 19,1% | Ling-3.1-flash-1019: 4,3% |
| Artificial Analysis Intelligence Index v5.0.2 | 33 | Ling-3.1-flash-1019: 30 |
| GDP.pdf (tasa de todos los requisitos cumplidos) | 24,8% | Ling-3.1-flash-1019: 12,6% |
| OmniDocBench 1.5 | 92,1 | El mas alto de los siete modelos comparados |
| AA-Briefcase v1.1 (Elo) | 1.534 | GLM-5.3-Flash (max effort): 1.448 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar de lenguaje.

## Requisitos de hardware

- VRAM estimada: el checkpoint en FP8 ocupa aproximadamente 574,7 GB, por lo que la inferencia requiere agregar memoria de varias GPU; no cabe en una sola GPU de 80 GB ni de 141 GB.
- Configuracion recomendada por el autor: 8 GPU de clase 141 GB (H20-3e o H200) con `--tp 8`, o 4 GPU Blackwell (B300 o GB300) para el contexto de 1M con YaRN.
- En tarjetas de 80 GB (H100/H800) se recomienda escalar a `--tp 8`.
- No cabe en GPU de consumo (RTX 4090, 5090, etc.) en ninguna configuracion publicada.
- Despliegue soportado: SGLang mediante la imagen `lmsysorg/sglang:ling-3.2-flash`, con receta verificada en el cookbook oficial; la model card menciona tambien vLLM, aunque el fragmento disponible no detalla la receta.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=20`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia |
|---|---|---|---|---|
| Ling-3.2-flash | 560B totales / 25B activos | 1M tokens | DeepSWE 72,1%; OmniDocBench 92,1; AA Index 33 | MIT |
| Ling-3.1-flash-1019 | No disponible | No disponible | DeepSWE 59,7%; AA Index 30 | No disponible |
| GLM-5.3-Flash (max effort) | No disponible | No disponible | AA-Briefcase Elo 1.448 | No disponible |

Los datos de los modelos alternativos provienen unicamente de las comparaciones incluidas en la model card; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineacion en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; los resultados de benchmarks agénticos (por ejemplo, 24,8% de cumplimiento total en GDP.pdf) indican que una parte sustancial de tareas complejas no se completa correctamente y requiere supervision.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- El contexto de 1M tokens depende de la configuracion YaRN y de parametros de lanzamiento especificos; sin ellos, el maximo nativo es de 262.144 tokens.
- El uso de `trust_remote_code` implica ejecutar codigo del autor del modelo; conviene auditar el repositorio antes de desplegarlo en produccion.
- El modo de pensamiento esta activado por defecto en la plantilla de chat, lo que incrementa el consumo de tokens si no se desactiva por peticion.
- La licencia MIT permite uso comercial, pero no se detallan terminos adicionales sobre datos de entrenamiento ni garantias.
- El despliegue exige multiples GPU de alta gama, lo que limita su uso a entornos con infraestructura dedicada.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Organizacion en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.2-flash
- Computrix: https://computrix.ai/sg/models/modelservice-1793847516851001818
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.2-flash
- Modelo predecesor: https://huggingface.co/inclusionAI/Ling-3.1-flash-1019
