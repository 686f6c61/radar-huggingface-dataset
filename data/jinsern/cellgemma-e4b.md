# Jinsern/cellgemma-e4b

## Resumen

CellGemma es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind sobre la arquitectura Gemma 4 E4B. Su propósito es predecir la respuesta transcripcional de células individuales frente a perturbaciones experimentales (fármacos, CRISPR, citoquinas), un problema central en genómica funcional y descubrimiento de fármacos. El modelo no es conversacional: recibe una expresión génica basal y una descripción de la perturbación, y devuelve una lista rankeada de genes diferencialmente expresados.

La innovación clave es doble. Por un lado, extiende el tokenizador base con 20.000 símbolos de genes humanos codificantes de proteína, de modo que cada gen se codifica como un único token en lugar de fragmentarse en subpalabras. Por otro, en lugar de predecir la respuesta completa, predice el residuo respecto a una línea base de desplazamiento medio (mean-shift), lo que concentra la capacidad del modelo en las respuestas específicas de cada perturbación. Un segundo componente, el ExpressionDecoder, convierte la salida discreta en vectores continuos de expresión y log-fold change.

El modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial e investigación, y cubre diez conjuntos de datos públicos de perturbación con un único checkpoint para la etapa 1 y decodificadores específicos por dataset para la etapa 2. Con 7.730 millones de parámetros totales y 4.500 millones efectivos, está diseñado para ser ligero y desplegable en infraestructura moderada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B) con atención híbrida (sliding window local + global) |
| Parámetros totales | 7.730.531.370 (aproximadamente 8B con embeddings) |
| Parámetros activos | 4.500 millones efectivos (no es MoE; el conteo efectivo se debe a Per-Layer Embeddings) |
| Longitud de contexto | 16.384 tokens (16K) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo no conversacional, orientado a texto científico en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

CellGemma parte de Gemma 4 E4B, un transformer decoder-only denso de 42 capas. La "E" de E4B significa parámetros efectivos: emplea Per-Layer Embeddings (PLE), que asigna a cada capa del decoder una pequeña embedding propia por token. Estas tablas son grandes en número total de parámetros pero solo se usan para búsquedas rápidas, de ahí que el conteo efectivo (4,5B) sea muy inferior al total (8B). La atención es híbrida: intercala ventanas deslizantes locales de 512 tokens con capas de atención global. Para optimizar memoria en contextos largos, las capas globales unifican claves y valores y aplican Proportional RoPE (p-RoPE). El vocabulario se amplía hasta 282.000 tokens, incluyendo 20.000 símbolos de genes humanos.

El entrenamiento es en dos fases. Primero, preentrenamiento sobre datos de scRNA-seq no perturbados de scBaseCount, HCA y CellxGene en tareas como anotación de tipos celulares. Después, fine-tuning sobre diez conjuntos públicos de perturbación que abarcan tratamientos con moléculas pequeñas, perturbaciones CRISPR simples y combinatorias, citoquinas y estudios clínicos. El modelo predice el residuo respecto a una línea base de mean-shift: la salida es una lista rankeada de genes con signo (`+GENE` para sobreexpresados, `-GENE` para reprimidos), que un MLP específico por dataset (ExpressionDecoder) transforma en vectores continuos de expresión y LFC. Un único checkpoint de CellGemma cubre todos los datasets y tipos de perturbación; solo los decodificadores son específicos.

## Capacidades

- Predicción de respuesta transcripcional a perturbaciones: genera listas rankeadas de genes diferencialmente expresados (`+GENE`/`-GENE`) a partir de expresión basal y condiciones experimentales.
- Procesamiento de perturbaciones heterogéneas: moléculas pequeñas (nombre, SMILES, concentración), CRISPR simple y combinatorio, citoquinas y estudios clínicos.
- Codificación gen-nativa: cada símbolo génico humano es un único token, lo que evita la fragmentación subword y mejora la fidelidad biológica.
- Predicción de residuos: modela la respuesta específica de cada perturbación sobre una línea base de mean-shift, en lugar de la respuesta completa.
- Conversión a expresión continua: los ExpressionDecoder transforman la salida discreta en vectores de expresión y log-fold change.
- Generalización a perturbaciones, mecanismos de acción, donantes, líneas celulares y combinaciones no vistas (validado en 32 splits).
- No es un modelo conversacional: no soporta diálogo, tool calling ni razonamiento multi-paso de propósito general.
- Capacidades multilingües: no disponible.

## Casos de uso

- Descubrimiento de fármacos: dado el perfil de expresión basal de una línea celular y la ficha de un compuesto (SMILES, concentración), CellGemma predice qué genes se sobreexpresan o reprimen, permitiendo priorizar candidatos antes de ensayos húmedos.
- Análisis de cribados CRISPR: para perturbaciones genéticas simples o combinatorias, el modelo estima la firma transcripcional esperada y ayuda a distinguir efectos específicos de genes frente a respuestas compartidas.
- Priorización de experimentos: al predecir respuestas para perturbaciones no vistas, permite seleccionar las combinaciones más informativas antes de ejecutar un experimento costoso.
- Validación de hipótesis mecanísticas: comparando la predicción con datos observados se pueden identificar mecanismos de acción inesperados o efectos fuera de diana.
- Integración en pipelines de biología computacional: la salida rankeada y los vectores LFC del decoder pueden alimentar análisis downstream (enriquecimiento funcional, redes de coexpresión) de forma programática vía transformers.
- Estudio de respuesta inmune: con los decodificadores de citoquinas (parse, dong, tisch), el modelo predice cómo responde un tipo celular a estímulos inmunes concretos, útil en inmunología traslacional.
- Evaluación de generalización a nuevas líneas celulares o donantes: los splits de línea celular no vista permiten estimar la robustez de una predicción antes de trasladarla a una cohorte nueva.

## Benchmarks y rendimiento

La métrica empleada es Pearson Δ (correlación de la respuesta diferencial predicha frente a la observada), evaluada en 32 splits de generalización sobre diez datasets. Se compara con la línea base de mean-shift.

| Dataset | Split | CellGemma | Mean Shift Baseline |
|---|---|---|---|
| Tahoe | Unseen Pert./Cell | 0,76 ± 0,01 | 0,56 ± 0,02 |
| Tahoe | Unseen Perturbation | 0,56 ± 0,02 | 0,26 ± 0,02 |
| Tahoe | Unseen Mechanism | 0,56 ± 0,01 | 0,30 ± 0,02 |
| Tahoe | Unseen Cell Line | 0,73 ± 0,01 | 0,59 ± 0,02 |
| EmeraldBay | Unseen Pert./Cell | 0,48 ± 0,02 | 0,30 ± 0,02 |
| EmeraldBay | Unseen Perturbation | 0,25 ± 0,01 | 0,05 ± 0,01 |
| EmeraldBay | Unseen Mechanism | 0,34 ± 0,02 | 0,08 ± 0,01 |
| EmeraldBay | Unseen Cell Line | 0,43 ± 0,02 | 0,25 ± 0,02 |
| SciPlex | Unseen Pert./Cell | 0,23 ± 0,02 | 0,09 ± 0,02 |
| SciPlex | Unseen Perturbation | 0,28 ± 0,02 | 0,10 ± 0,01 |
| SciPlex | Unseen Mechanism | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de aproximadamente 15,6 GB en el repositorio, la inferencia en precisión completa (bf16/fp16) requiere del orden de 16 GB de VRAM solo para pesos, más memoria para el contexto de 16K tokens.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia cómoda en precisión completa y lotes grandes; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado; para contextos largos o lotes mayores conviene cuantización (no se documentan formatos oficiales).
- Opciones de despliegue: transformers (librería declarada); al ser un modelo de arquitectura Gemma 4, es compatible con stacks habituales para esta familia (vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF), aunque no se documentan recetas oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, se compara con su modelo base:

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| CellGemma E4B | 7,73B totales / 4,5B efectivos | 16K | Apache 2.0 | Predicción de perturbaciones en scRNA-seq |
| Gemma 4 E4B | 8B totales / 4,5B efectivos | no disponible | Apache 2.0 | Lenguaje general conversacional |
| Mean-shift baseline | no aplica | no aplica | no aplica | Línea base estadística de respuesta media |

## Limitaciones y advertencias

- Modelo no conversacional: no está pensado para diálogo, instrucciones abiertas ni tareas de lenguaje general; su uso fuera del dominio biológico producirá resultados sin sentido.
- Dependencia de la etapa 2: la salida discreta de genes requiere un ExpressionDecoder específico del dataset para obtener vectores continuos; usar un decoder inadecuado invalida la predicción.
- Sesgos de datos: entrenado sobre diez conjuntos públicos concretos; la composición de tipos celulares, tejidos y poblaciones de donantes de esos datasets condiciona las predicciones y puede limitar la generalización a contextos biológicos poco representados.
- Riesgo de alucinación biológica: puede generar listas de genes plausibles pero incorrectas, especialmente en perturbaciones o líneas celulares alejadas de la distribución de entrenamiento; los resultados deben validarse experimentalmente.
- Contexto limitado a 16K tokens y ventana deslizante de 512: prompts con listas génicas muy extensas pueden truncarse o perder información.
- Idiomas: no se documentan idiomas soportados; el texto científico y los símbolos génicos están en inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos de los datasets de entrenamiento y de los decodificadores para cumplimiento en producción.
- Sin datos publicados de cuantización, latencia ni throughput: la planificación de despliegue en producción requiere pruebas propias.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Jinsern/cellgemma-e4b
- Hugging Face (modelo original de Google): https://huggingface.co/google/cellgemma-e4b
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación y model card: https://gemma.ai/models/cellgemma/model-card/
- Licencia Apache 2.0 (Gemma): https://gemma.ai/resources/apache-2/
- Modelo base Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
