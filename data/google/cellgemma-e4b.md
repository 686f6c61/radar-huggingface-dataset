# google/cellgemma-e4b

## Resumen

CellGemma es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind, construido sobre la arquitectura Gemma 4 E4B y afinado para predecir respuestas celulares a perturbaciones experimentales. No es un modelo conversacional: su tarea es procesar la expresión génica basal de una célula junto con la información de una perturbación (fármaco, CRISPR, citocina) y generar una lista ordenada de genes diferencialmente expresados como residuo respecto a una línea base de desplazamiento medio.

El modelo resuelve un problema concreto de la transcriptómica: predecir cómo cambia el perfil de expresión génica de una célula tras una intervención, sin necesidad de ejecutar el experimento. Para ello extiende el tokenizador de Gemma 4 con 20.000 símbolos de genes humanos codificantes de proteína, de modo que cada gen se codifica como un único token en lugar de fragmentarse en subpalabras.

Con 8.000 millones de parámetros totales (4.500 millones efectivos), 42 capas, ventana de contexto de 16.000 tokens y licencia Apache 2.0, CellGemma se posiciona como una herramienta ligera y abierta para investigación en biología de sistemas, descubrimiento de fármacos y genómica funcional. Su sistema de dos etapas (modelo de lenguaje más decodificadores de expresión específicos por dataset) permite cubrir diez conjuntos de datos de perturbación con un único checkpoint principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B) con attention híbrida local/global, Per-Layer Embeddings (PLE) y Proportional RoPE (p-RoPE) |
| Parametros totales | 7.730.531.370 (8B con embeddings) |
| Parametros activos | No aplica (modelo denso); 4.5B parámetros efectivos |
| Longitud de contexto | 16K tokens (ventana deslizante de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no conversacional, orientado a texto científico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CellGemma parte de Gemma 4 E4B, un transformer decoder-only denso de 42 capas. La "E" de E4B significa parámetros efectivos: el modelo emplea Per-Layer Embeddings (PLE), que asigna a cada capa una pequeña tabla de embeddings propia por token. Estas tablas son grandes en número de parámetros pero solo se usan para búsquedas rápidas, de modo que el coste computacional efectivo (4.5B) es muy inferior al total (8B). La atención es híbrida: intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global; estas últimas unifican claves y valores y aplican Proportional RoPE para reducir memoria en contextos largos.

El entrenamiento se organiza en dos fases. Primero, un preentrenamiento sobre datos de scRNA-seq no perturbacionales procedentes de scBaseCount, HCA y CellxGene, con tareas como anotación de tipos celulares. Después, un ajuste fino sobre diez conjuntos públicos de perturbación que cubren tratamientos con moléculas pequeñas, perturbaciones CRISPR simples y combinatorias, citocinas y estudios clínicos. Una innovación clave es que el modelo no predice la respuesta completa, sino el residuo respecto a una línea base de desplazamiento medio: dado que el desplazamiento medio captura las respuestas compartidas entre perturbaciones, CellGemma solo necesita aprender las respuestas específicas de cada perturbación. El sistema se completa con ExpressionDecoders, MLPs ligeros específicos por dataset que convierten la lista ordenada de genes en vectores continuos de expresión y log-fold change (LFC).

## Capacidades

- Predicción de genes diferencialmente expresados ante una perturbación, con salida ordenada en formato `+GENE` (sobreexpresado) y `-GENE` (subexpresado) relativa al desplazamiento medio.
- Procesamiento de expresión génica basal: acepta como entrada las 1.000 genes más expresados de una célula, ordenados.
- Manejo de múltiples tipos de perturbación: fármacos (nombre, SMILES y concentración), CRISPR simple y combinatorio, citocinas y estudios clínicos.
- Tokenización gen-nativa: 20.000 símbolos de genes humanos codificantes de proteína codificados como token único, con vocabulario total de 282.000 tokens.
- Predicción de expresión continua y LFC mediante la segunda etapa (ExpressionDecoders) para diez datasets: tahoe, l1000, emeraldbay, sciplex, nadig/replogle, vcc, norman, parse, dong y tisch.
- Generalización a perturbaciones no vistas, mecanismos de acción no vistos, donantes no vistos, líneas celulares no vistas y combinaciones no vistas.
- Modelo no conversacional: no soporta diálogo, tool calling ni razonamiento multi-paso en el sentido de los LLM de propósito general.

## Casos de uso

- Descubrimiento de fármacos in silico: dado un compuesto candidato (nombre, SMILES, concentración) y el perfil basal de una línea celular, CellGemma predice qué genes se alterarían, permitiendo priorizar compuestos antes de ensayos húmedos y reducir costes experimentales.
- Priorización de dianas terapéuticas: simulando perturbaciones CRISPR simples o combinatorias sobre líneas celulares de interés, el modelo genera hipótesis sobre qué genes median la respuesta y qué rutas podrían ser dianas relevantes.
- Detección de mecanismos de acción: al generalizar a mecanismos no vistos en entrenamiento, puede usarse para agrupar compuestos por similitud de respuesta transcripcional y detectar mecanismos inesperados.
- Diseño experimental: estimar de antemano qué combinaciones de perturbaciones producen respuestas diferenciales fuertes permite seleccionar condiciones con mayor probabilidad de éxito y optimizar el diseño de experimentos de alto rendimiento.
- Análisis de estudios clínicos y de citocinas: los decodificadores de parse, dong y tisch permiten modelar respuestas a citocinas y condiciones clínicas, útil para estudiar inflamación o respuesta inmunitaria.
- Investigación en biología de sistemas: generar perfiles de expresión sintéticos para alimentar modelos posteriores de redes génicas o análisis de enriquecimiento funcional, con la ventaja de una ventana de contexto de 16K tokens que acomoda la lista basal y la predicción de desplazamiento medio en un solo prompt.
- Evaluación de generalización: como banco de pruebas abierto (Apache 2.0) para comparar métodos de predicción de perturbaciones en 32 divisiones de generalización sobre diez datasets.

## Benchmarks y rendimiento

La métrica empleada es Pearson Δ sobre 32 divisiones de generalización. Resultados publicados en la model card:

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
| SciPlex | Unseen Mechanism | no disponible en la información proporcionada | no disponible |

No se han publicado en la información disponible resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos de predicción de perturbaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15,6 GB en safetensors, lo que corresponde a pesos en precisión nativa (probablemente bf16). En bf16 se requiere aproximadamente 16 GB de VRAM solo para pesos, más memoria para activaciones y KV cache; en cuantización de 8 bits podría rondar 8-9 GB y en 4 bits unos 5-6 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en bf16 con contexto completo de 16K; RTX 4090 (24 GB) es suficiente para bf16 en la mayoría de configuraciones.
- GPU de consumo: cabe en RTX 4090 y potencialmente en GPUs de 16 GB si se aplica cuantización, aunque no hay pesos cuantizados publicados.
- Opciones de despliegue: transformers (librería declarada), con soporte de endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La arquitectura híbrida con ventana deslizante de 512 tokens y p-RoPE está diseñada para mantener la inferencia rápida y eficiente en memoria en contextos largos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre otros modelos de predicción de perturbaciones celulares (por ejemplo, modelos tipo scGPT, Geneformer o GEARS) que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia. La model card solo compara CellGemma con una línea base de desplazamiento medio, no con modelos competidores.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CellGemma (google/cellgemma-e4b) | 8B totales / 4.5B efectivos | 16K | Apache 2.0 | Hugging Face |
| Alternativas de predicción de perturbaciones | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo no conversacional: no debe usarse como asistente, chatbot ni para generación de texto libre; su salida está restringida a listas ordenadas de genes.
- Dependencia de la segunda etapa: las predicciones continuas de expresión y LFC requieren el ExpressionDecoder correspondiente al dataset; usar un decodificador inadecuado para el contexto experimental producirá resultados poco fiables.
- Cobertura limitada a diez datasets de perturbación y a genes humanos codificantes de proteína; no cubre genes no codificantes ni organismos distintos de Homo sapiens.
- Riesgo de alucinación biológica: como modelo generativo, puede producir listas de genes plausibles pero incorrectas, especialmente en perturbaciones o tipos celulares poco representados en entrenamiento.
- Sesgos de los datos de entrenamiento: scBaseCount, HCA, CellxGene y los diez datasets de perturbación tienen sesgos de composición (tipos celulares, líneas celulares, donantes y compuestos sobrerrepresentados) que pueden trasladarse a las predicciones.
- Rendimiento variable según el split: los valores de Pearson Δ caen notablemente en escenarios de perturbación no vista (por ejemplo, 0.25 en EmeraldBay frente a 0.48 en perturbación/célula no vistas), por lo que la generalización a compuestos completamente nuevos es limitada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del enlace de licencia de Google (ai.google.dev/gemma/apache_2) y las condiciones de los datasets de origen.
- No apto para decisiones clínicas directas: las predicciones son hipótesis computacionales que requieren validación experimental.

## Enlaces

- Hugging Face: https://huggingface.co/google/cellgemma-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación y model card: https://gemma.ai/models/cellgemma/model-card/
- Licencia: https://gemma.ai/resources/apache-2/
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
