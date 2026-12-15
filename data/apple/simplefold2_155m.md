# apple/simplefold2_155m

## Resumen

SimpleFold2-155M es el modelo más pequeño de la familia SimpleFold2, desarrollada por Apple Machine Learning Research. Se trata de un modelo generativo de flow matching para co-folding biomolecular que predice la estructura atomística completa de proteínas, ADN, ARN, ligandos, residuos modificados y glicanos. Su principal singularidad es que está construido exclusivamente con bloques transformer de propósito general, prescindiendo de las representaciones de pares, actualizaciones triangulares, codificaciones MSA profundas y módulos equivariantes típicos de los modelos estilo AlphaFold.

Con 155 millones de parámetros, es la variante más ligera de una familia que también incluye versiones de 410M, 850M y 3,3B parámetros. El modelo se entrenó con datos del PDB y destilación de monómeros de OpenFold3, y puede ejecutarse con PyTorch en GPU o de forma nativa con MLX en Apple Silicon. Su relevancia radica en demostrar que la predicción de estructuras biomoleculares puede abordarse con arquitecturas transformer estándar, reduciendo la complejidad computacional y facilitando el despliegue en hardware más modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de propósito general con flow matching (sin representaciones de pares ni módulos equivariantes) |
| Parámetros totales | 155.419.459 (155M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | Apple Machine Learning Research Model License (apple-amlr) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SimpleFold2-155M emplea una arquitectura de flow matching construida íntegramente con bloques transformer estándar. A diferencia de AlphaFold y modelos derivados, no utiliza representaciones de pares, actualizaciones triangulares, codificaciones MSA profundas ni módulos equivariantes, lo que simplifica la arquitectura y reduce el coste computacional. El modelo genera la estructura all-atom de múltiples tipos de biomoléculas: proteínas, ADN, ARN, ligandos, residuos modificados y glicanos.

El entrenamiento se realizó sobre datos del Protein Data Bank (PDB) combinados con destilación de monómeros de OpenFold3, los mismos datos empleados para entrenar el resto de la familia SimpleFold2 (410M, 850M y 3,3B). El modelo depende en tiempo de inferencia de modelos de lenguaje de proteínas externos (ESMC-6B y E1-600M), que se descargan en el primer uso y cuentan con sus propias licencias. El código de inferencia se distribuye bajo licencia MIT y soporta backends de PyTorch (GPU) y MLX (Apple Silicon).

## Capacidades

- Predicción de estructura all-atom de proteínas, ADN, ARN, ligandos, residuos modificados y glicanos mediante co-folding biomolecular.
- Generación de múltiples muestras por entrada (parámetro `--num-samples`), lo que permite explorar la distribución conformacional.
- Ejecución en GPU con PyTorch y de forma nativa en Apple Silicon con MLX (`--backend mlx`).
- Integración con modelos de lenguaje de proteínas externos (ESMC-6B y E1-600M) para el procesamiento de secuencias y MSAs.
- Interfaz de línea de comandos (`simplefold2 predict`) con entrada en formato JSON.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades conversacionales.

## Casos de uso

- Predicción de estructuras proteicas en investigación académica: el modelo permite obtener estructuras all-atom a partir de secuencias y MSAs en entornos con recursos computacionales limitados, gracias a sus 155M de parámetros.
- Diseño de fármacos basado en estructura: la capacidad de co-folding de ligandos y proteínas permite modelar complejos proteína-ligando para estudios de unión y cribado virtual.
- Modelado de complejos proteína-ácido nucleico: la generación conjunta de estructuras de proteínas con ADN o ARN facilita el estudio de interacciones reguladoras y complejos de transcripción.
- Análisis de residuos modificados y glicosilación: el modelo predice estructuras que incluyen residuos modificados y glicanos, útil en el estudio de proteínas con modificaciones postraduccionales.
- Prototipado rápido en Apple Silicon: con el backend MLX, investigadores con Macs pueden ejecutar predicciones localmente sin GPU dedicada, ideal para pruebas de concepto y validación de pipelines.
- Generación de conjuntos conformacionales: el parámetro `--num-samples` permite muestrear múltiples estructuras por entrada, útil para estudiar flexibilidad y ensembles conformacionales.
- Integración en pipelines de biología estructural: la CLI y el formato JSON de entrada facilitan la incorporación del modelo en flujos automatizados de análisis estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 155M de parámetros en safetensors (repo de 0,6 GB), la inferencia en precisión completa requeriría aproximadamente 0,6-1 GB de memoria para los pesos, más el overhead de los modelos auxiliares ESMC-6B y E1-600M, que dominan el consumo de memoria.
- GPU recomendadas: no especificadas por el autor; el modelo soporta PyTorch en GPU y MLX en Apple Silicon.
- Compatibilidad con GPU de consumo: el tamaño de los pesos (155M) sugiere que cabe en GPU de consumo, pero los modelos de lenguaje de proteínas auxiliares (ESMC-6B, E1-600M) incrementan sustancialmente los requisitos.
- Opciones de despliegue: PyTorch (GPU) y MLX (Apple Silicon) mediante la CLI `simplefold2 predict`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleFold2-155M | 155M | No disponible | No disponible | apple-amlr | Hugging Face |
| SimpleFold2-410M | 411M | No disponible | No disponible | apple-amlr | Hugging Face |
| SimpleFold2-850M | 856M | No disponible | No disponible | apple-amlr | Hugging Face |
| SimpleFold2-3B | 3,3B | No disponible | No disponible | apple-amlr | Hugging Face |
| SimpleFold2-3B-PDB-only | 3,3B | No disponible | No disponible | apple-amlr | Hugging Face |
| SimpleFold2-Confidence | 3,5B | No disponible | No disponible | apple-amlr | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de otras familias (AlphaFold, OpenFold, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: es necesario revisar los términos de la Apple Machine Learning Research Model License antes de cualquier uso comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Dependencia de modelos externos: la inferencia requiere descargar ESMC-6B y E1-600M, cuyas licencias son independientes y deben verificarse por separado.
- Riesgo de alucinación estructural: como modelo generativo, puede producir estructuras plausibles pero incorrectas; no se han publicado métricas de fiabilidad en la información disponible.
- Contexto y alcance: no se especifica la longitud máxima de secuencia ni el tamaño máximo de complejo soportado.
- Modelo pequeño: con 155M de parámetros, es la variante menos capacitada de la familia; para tareas que requieran mayor precisión podría ser necesario usar las versiones 850M o 3B.
- Sin benchmarks publicados: no hay datos objetivos de precisión (TM-score, RMSD, etc.) en la información disponible para evaluar su rendimiento frente a alternativas.
- Uso exclusivamente biológico: no es un modelo de lenguaje y no debe emplearse para tareas de generación de texto, código o conversación.

## Enlaces

- Hugging Face: https://huggingface.co/apple/simplefold2_155m
- Paper: https://arxiv.org/abs/2612.08478
- GitHub: https://github.com/apple-aiml-research/ml-simplefold
- Licencia del modelo: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE_MODEL
- Licencia del código: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE
- Agradecimientos y licencias de modelos auxiliares: https://github.com/apple-aiml-research/ml-simplefold/blob/main/ACKNOWLEDGEMENTS
- SimpleFold2-3B: https://huggingface.co/apple/simplefold2_3b
- SimpleFold2-3B-PDB-only: https://huggingface.co/apple/simplefold2_3b_pdbonly
- SimpleFold2-850M: https://huggingface.co/apple/simplefold2_850m
- SimpleFold2-410M: https://huggingface.co/apple/simplefold2_410m
- SimpleFold2-Confidence: https://huggingface.co/apple/simplefold2_confidence
