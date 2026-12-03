# DDD1980/cellgemma-e4b

## Resumen

CellGemma es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind sobre la arquitectura Gemma 4 E4B. Su propósito es predecir la respuesta transcripcional de células individuales ante perturbaciones experimentales (fármacos, CRISPR, citoquinas), un problema central en genómica funcional y descubrimiento de fármacos. El modelo no es conversacional: recibe un prompt estructurado con la línea celular basal y las condiciones de la perturbación, y devuelve una lista rankeada de genes diferencialmente expresados.

La innovación clave es la extensión del tokenizador con 20.000 símbolos de genes humanos codificantes de proteína, de modo que cada gen se codifica como un único token en lugar de fragmentarse en subtokens. CellGemma opera como un sistema de dos etapas: el modelo principal predice el residuo respecto a una línea base de desplazamiento de media (mean-shift), y un decodificador MLP específico por dataset (`ExpressionDecoder`) convierte esa salida discreta en vectores continuos de expresión y log-fold change.

El modelo se distribuye con licencia Apache 2.0, cuenta con 7.730.531.370 parámetros totales según safetensors y un tamaño de repositorio de 15,6 GB. Está disponible en Hugging Face con 165 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E4B (dense, decoder-only transformer con Per-Layer Embeddings e hybrid attention) |
| Parametros totales | 7.730.531.370 (8B con embeddings) |
| Parametros activos | No aplica (modelo dense); parámetros efectivos 4.5B |
| Longitud de contexto | 16K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no conversacional, orientado a texto científico en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CellGemma se construye sobre Gemma 4 E4B, un transformer decoder-only dense de 42 capas. La "E" de E4B significa parámetros efectivos: el modelo emplea Per-Layer Embeddings (PLE), que asigna a cada capa del decoder su propia tabla de embeddings pequeña por token. Estas tablas son grandes en número total de parámetros pero solo se usan para lookups rápidos, de ahí que el conteo efectivo (4,5B) sea muy inferior al total (8B). Además, hereda la atención híbrida de E4B, que intercala atención local de ventana deslizante (512 tokens) con atención global; las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. El vocabulario se extiende hasta 282K tokens tras añadir 20K símbolos de genes humanos.

El entrenamiento se realizó en dos fases. Primero, un preentrenamiento sobre datos de scRNA-seq no perturbacionales de scBaseCount, HCA y CellxGene, con tareas como anotación de tipos celulares. Después, un fine-tuning sobre 10 datasets públicos de perturbación que cubren compuestos de molécula pequeña, CRISPR simple y combinatorio, citoquinas y estudios clínicos. En lugar de predecir la respuesta completa, CellGemma predice el residuo respecto a una línea base de mean-shift: la media captura las respuestas compartidas entre perturbaciones y el modelo solo aprende las respuestas específicas de cada perturbación. Un único checkpoint cubre todos los datasets y tipos de perturbación, mientras que los `ExpressionDecoder` son específicos por dataset. No se detalla en la información disponible si hubo RLHF o DPO.

## Capacidades

- Predicción de genes diferencialmente expresados (DEGs) ante perturbaciones, con salida rankeada en formato `+GENE` (sobreexpresado) y `-GENE` (subexpresado).
- Procesamiento de entradas estructuradas que combinan instrucción de tarea, condiciones de perturbación (nombre de fármaco, SMILES, concentración para molécula pequeña), célula basal (top 1.000 genes expresados) y predicción mean-shift global.
- Cobertura de múltiples tipos de perturbación: moléculas pequeñas, CRISPR simple y combinatorio, citoquinas y estudios clínicos.
- Predicción de residuos respecto a línea base mean-shift, lo que permite capturar respuestas específicas no compartidas.
- Etapa de decodificación a expresión continua y log-fold change mediante MLP específicos por dataset (Tahoe, L1000, EmeraldBay, SciPlex, Nadig/Replogle, VCC, Norman, Parse, Dong, Tisch).
- Modelo no conversacional: no soporta tool calling, function calling, agentes ni razonamiento multi-step general.
- Capacidades multilingües: no disponible; orientado a texto científico.
- No dispone de visión ni audio; modalidad únicamente texto.

## Casos de uso

- Descubrimiento de fármacos: dado el perfil basal de una línea celular y las condiciones de un compuesto (SMILES y concentración), CellGemma predice qué genes se sobreexpresan o subexpresan, lo que permite priorizar candidatos antes de validación experimental húmeda.
- Análisis de mecanismo de acción: comparando predicciones para compuestos con mecanismos conocidos y desconocidos, el modelo ayuda a inferir vías biológicas afectadas y a agrupar fármacos por firma transcripcional.
- Cribado virtual de perturbaciones CRISPR: para un gen diana y una línea celular, el modelo genera la firma de expresión esperada, útil para diseñar experimentos de knockout o para priorizar guías en estudios de pérdida de función.
- Estudios de combinaciones de perturbaciones: el modelo cubre perturbaciones combinatorias, lo que permite estimar respuestas sinérgicas o antagónicas entre dos tratamientos sin necesidad de ensayos exhaustivos.
- Modelado de respuesta inmune y citoquinas: con los decodificadores de Parse, Dong y Tisch, se pueden predecir respuestas transcripcionales a citoquinas y en contextos clínicos, útil en inmunología traslacional.
- Anotación y enriquecimiento de datos scRNA-seq: aunque el modelo no es conversacional, su preentrenamiento en anotación de tipos celulares y su vocabulario génico permiten integrarlo en pipelines de análisis para contextualizar poblaciones celulares.
- Evaluación de generalización: con 32 splits de generalización (perturbaciones no vistas, mecanismos no vistos, donantes no vistos, líneas celulares no vistas y combinaciones no vistas), sirve como banco de pruebas para metodologías de predicción de respuesta celular.

## Benchmarks y rendimiento

Los resultados publicados usan la métrica Pearson Δ sobre 10 benchmarks de perturbación y 32 splits de generalización. La tabla siguiente recoge los valores disponibles en la información proporcionada; los splits de SciPlex restantes no están completos en la model card.

| Dataset | Split | CellGemma | Mean Shift Baseline |
|---|---|---|---|
| Tahoe | Unseen Pert./Cell | 0.76 ± 0.01 | 0.56 ± 0.02 |
| Tahoe | Unseen Perturbation | 0.56 ± 0.02 | 0.26 ± 0.02 |
| Tahoe | Unseen Mechanism | 0.56 ± 0.01 | 0.30 ± 0.02 |
| Tahoe | Unseen Cell Line | 0.73 ± 0.01 | 0.59 ± 0.02 |
| EmeraldBay | Unseen Pert./Cell | 0.48 ± 0.02 | 0.30 ± 0.02 |
| EmeraldBay | Unseen Perturbation | 0.25 ± 0.01 | 0.05 ± 0.01 |
| EmeraldBay | Unseen Mechanism | 0.34 ± 0.02 | 0.08 ± 0.01 |
| EmeraldBay | Unseen Cell Line | 0.43 ± 0.02 | 0.25 ± 0.02 |
| SciPlex | Unseen Pert./Cell | 0.23 ± 0.02 | 0.09 ± 0.02 |
| SciPlex | Unseen Perturbation | 0.28 ± 0.02 | 0.10 ± 0.01 |
| SciPlex | Unseen Mechanism | No disponible | No disponible |

No se han publicado en la información disponible resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) para este modelo, ni comparativas con otros modelos de predicción de perturbaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo dense de ~8B parámetros en fp16 requiere aproximadamente 16 GB de pesos, más overhead de activaciones y contexto; en cuantización de 8 bits rondaría 8-9 GB y en 4 bits unos 4-5 GB, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una A100 (40/80 GB), H100 o L40S son adecuadas para fp16 con contexto completo de 16K. Una RTX 4090 (24 GB) podría alojar el modelo en fp16 ajustadamente o en cuantización de 8 bits con margen.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en fp16 o cuantizado; en GPUs de 16 GB solo con cuantización. No confirmado oficialmente.
- Opciones de despliegue: el repo usa `transformers` y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Dado que el modelo es no conversacional y requiere un pipeline de dos etapas con decodificadores específicos por dataset, el despliegue estándar pasa por cargar el modelo con `transformers` y aplicar el `ExpressionDecoder` correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos de predicción de respuesta a perturbaciones (por ejemplo, scGPT, Geneformer o GEARS). La model card solo compara CellGemma con la línea base mean-shift, no con modelos competidores.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CellGemma E4B | 7,73B totales / 4,5B efectivos | 16K | Apache 2.0 | Hugging Face |
| Mean Shift Baseline | No aplica | No aplica | No aplica | Referencia interna |
| Otros modelos de perturbación | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo no conversacional: no debe usarse como chatbot ni para generación de texto libre; su salida esperada es una lista rankeada de genes en formato `+GENE`/`-GENE`.
- Dependencia de la etapa 2: la predicción de expresión continua y LFC requiere el `ExpressionDecoder` específico del dataset; sin él, la salida es solo discreta y rankeada.
- Cobertura limitada a los 10 datasets de perturbación entrenados; el rendimiento en tipos celulares, tejidos o modalidades no representadas puede degradarse.
- Los valores de Pearson Δ son moderados en varios splits (por ejemplo, SciPlex Unseen Pert./Cell 0,23 y EmeraldBay Unseen Perturbation 0,25), lo que indica margen de mejora en generalización a perturbaciones no vistas.
- Riesgo de alucinación biológica: al ser un modelo generativo, puede producir listas de genes plausibles pero incorrectas; se recomienda validación experimental o cruce con datos reales.
- Sesgos: no documentados explícitamente, pero los datasets de scRNA-seq tienen sesgos de composición poblacional, tejido y protocolo experimental que pueden propagarse.
- Idiomas: no se documenta soporte multilingüe; el modelo está orientado a texto científico en inglés.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de los datasets de entrenamiento subyacentes (L1000, Tahoe, etc.) para cumplimiento en producción.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en producción; el usuario debe validar el pipeline de dos etapas.

## Enlaces

- Hugging Face: https://huggingface.co/DDD1980/cellgemma-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model card oficial (referenciada): https://huggingface.co/google/cellgemma-e4b
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación: https://gemma.ai/models/cellgemma/model-card/
- Licencia: https://gemma.ai/resources/apache-2/
- Autores: https://deepmind.google/models/gemma/
