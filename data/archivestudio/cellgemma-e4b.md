# ArchiveStudio/cellgemma-e4b

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind sobre la arquitectura Gemma 4 E4B. Está diseñado para predecir respuestas celulares a perturbaciones experimentales (tratamientos con fármacos, CRISPR, citoquinas) a partir de datos de expresión génica de célula única (scRNA-seq). No es un modelo conversacional: su función es generar listas ordenadas de genes expresados diferencialmente (`+GENE` para sobreexpresados, `-GENE` para reprimidos) relativas a una línea base de desplazamiento medio.

El modelo parte de Gemma 4 E4B (4.500 millones de parámetros efectivos, 7.730 millones totales con embeddings) y amplía el tokenizador base con 20.000 símbolos de genes codificantes de proteínas humanas, de modo que cada gen se codifica como un único token. Se preentrenó con datos de scRNA-seq no perturbados de scBaseCount, HCA y CellxGene, y se ajustó finamente con 10 conjuntos públicos de perturbaciones.

Su relevancia radica en que un único checkpoint cubre todos los conjuntos de datos y tipos de perturbación, y predice el residuo respecto a una línea base de desplazamiento medio, lo que concentra la capacidad del modelo en las respuestas específicas de cada perturbación. La salida se completa con decodificadores MLP específicos por conjunto de datos (ExpressionDecoder) que convierten la lista ordenada de genes en vectores continuos de expresión y log-fold change.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B) con atención híbrida (sliding window local + global) y Per-Layer Embeddings (PLE) |
| Parámetros totales | 7.730.531.370 (8B con embeddings) |
| Parámetros activos | No aplica (modelo denso); 4.500 millones de parámetros efectivos |
| Longitud de contexto | 16K tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo no conversacional, orientado a texto científico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CellGemma se construye sobre Gemma 4 E4B, un transformer decoder-only denso de 42 capas. La "E" de E4B significa parámetros efectivos: emplea Per-Layer Embeddings (PLE), que asigna a cada capa del decoder una pequeña embedding propia por token; estas tablas son grandes pero solo se usan para búsquedas rápidas, por lo que el recuento efectivo (4.500 millones) es muy inferior al total (7.730 millones). Hereda además la atención híbrida de E4B, que intercala atención local de ventana deslizante (512 tokens) con atención global; en las capas globales se usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. El vocabulario es de 282.000 tokens, ampliado con 20.000 símbolos de genes codificantes de proteínas humanas.

El entrenamiento tiene dos fases: un preentrenamiento con datos de scRNA-seq no perturbados de scBaseCount, HCA y CellxGene en tareas como anotación de tipos celulares, seguido de un ajuste fino sobre 10 conjuntos públicos de perturbaciones que abarcan tratamientos con moléculas pequeñas, perturbaciones CRISPR simples y combinatorias, citoquinas y estudios clínicos. La innovación clave es que el modelo predice el residuo respecto a una línea base de desplazamiento medio en lugar de la respuesta completa: el desplazamiento medio captura las respuestas compartidas entre perturbaciones, de modo que CellGemma solo modela las respuestas específicas. El sistema es de dos etapas: CellGemma genera la lista ordenada de genes diferenciales y un ExpressionDecoder (MLP ligero específico por conjunto de datos) la convierte en expresión continua y log-fold change.

## Capacidades

- Predicción de genes expresados diferencialmente ante perturbaciones: genera listas ordenadas de genes con signo (`+GENE` / `-GENE`) relativas a una línea base de desplazamiento medio.
- Cobertura de múltiples tipos de perturbación con un único checkpoint: moléculas pequeñas, CRISPR simple y combinatorio, citoquinas y estudios clínicos.
- Codificación génica nativa: cada símbolo génico humano codificante de proteínas se representa como un token único, evitando la fragmentación en subpalabras.
- Procesamiento de entrada estructurada: preámbulo de instrucción, condiciones experimentales (nombre de fármaco, SMILES, concentración), célula basal (top 1.000 genes expresados) y predicción de desplazamiento medio global.
- Generalización a escenarios no vistos: perturbaciones nuevas, mecanismos de acción desconocidos, donantes y líneas celulares no vistos, y combinaciones no vistas.
- Salida en dos etapas: lista ordenada de genes (etapa 1) y vectores continuos de expresión y log-fold change mediante decodificadores específicos (etapa 2).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso conversacional: es un modelo no conversacional de predicción biológica.

## Casos de uso

- Descubrimiento de fármacos: dado un compuesto (nombre, SMILES, concentración) y el perfil basal de una línea celular, CellGemma predice la firma transcripcional de respuesta, útil para priorizar candidatos antes de validación experimental.
- Análisis de cribados CRISPR: simulación de efectos de knockout simple o combinatorio sobre la expresión génica para interpretar resultados de cribados genómicos a gran escala.
- Priorización de combinaciones de perturbaciones: al cubrir perturbaciones combinatorias, permite estimar respuestas de combinaciones no ensayadas y reducir el espacio experimental.
- Estudios de mecanismo de acción: la capacidad de generalizar a mecanismos no vistos permite agrupar compuestos por firma de respuesta y detectar mecanismos novedosos.
- Modelado de respuesta inmune y citoquinas: los decodificadores para conjuntos de citoquinas y estudios clínicos permiten predecir respuestas transcripcionales a estímulos inmunes.
- Traducción de firma génica a expresión continua: la etapa 2 (ExpressionDecoder) convierte las predicciones en vectores de log-fold change utilizables en pipelines de análisis diferencial estándar.
- Evaluación de generalización por línea celular o donante: los splits de línea celular y donante no vistos permiten usar el modelo para estimar respuestas en contextos biológicos nuevos.

## Benchmarks y rendimiento

La model card reporta resultados en 10 benchmarks de perturbación con 32 splits de generalización; la métrica es Pearson Δ. Resultados disponibles:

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
| SciPlex | Unseen Mechanism | Datos truncados en la información disponible | No disponible |

El resto de conjuntos (L1000, Nadig/Replogle, VCC, Norman, Parse, Dong, Tisch) no incluyen resultados numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 15,6 GB en safetensors (precisión completa). En bf16 se requiere aproximadamente 16 GB de VRAM para los pesos; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en precisión completa y lotes grandes; RTX 4090 (24 GB) suficiente para bf16 en una sola GPU; RTX 3090 (24 GB) y GPUs de 16 GB para bf16 ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB en bf16 y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servicio; llama.cpp/Ollama solo si se generan pesos GGUF (no disponibles en el repo). Requiere además los ExpressionDecoder específicos por conjunto de datos para obtener expresión continua.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma E4B | 7,73B totales / 4,5B efectivos | 16K | Predicción de respuesta a perturbaciones | Apache 2.0 | Hugging Face (ArchiveStudio/cellgemma-e4b) |
| Gemma 4 E4B-it (base) | 7,73B totales / 4,5B efectivos | No disponible | Modelo conversacional general | Apache 2.0 (Gemma) | Hugging Face (google/gemma-4-E4B-it) |
| Alternativas específicas de predicción de perturbaciones | No disponible | No disponible | Predicción de expresión génica | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos competidores en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo no conversacional: no está pensado para diálogo general ni para tareas fuera de la predicción de respuestas a perturbaciones.
- Dependencia de decodificadores: la salida en expresión continua y log-fold change requiere el ExpressionDecoder específico del conjunto de datos; el checkpoint de CellGemma por sí solo produce listas ordenadas de genes.
- Cobertura limitada a los 10 conjuntos de perturbación del ajuste fino; el rendimiento en tipos de perturbación o tejidos no representados puede degradarse.
- Los resultados en SciPlex son notablemente inferiores (Pearson Δ de 0,23-0,28) frente a Tahoe (0,56-0,76), lo que indica variabilidad de rendimiento entre dominios.
- Riesgo de alucinación de genes o direcciones de regulación incorrectas; las predicciones deben validarse experimentalmente antes de cualquier uso clínico o de descubrimiento.
- Idiomas soportados no declarados; el modelo opera sobre texto científico en inglés y símbolos génicos.
- Sesgos potenciales derivados de los datos de entrenamiento (líneas celulares, donantes y compuestos sobrerrepresentados en los conjuntos públicos).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 E4B-it tiene sus propios términos de licencia que deben respetarse.
- El repositorio tiene muy pocas descargas (57) y ninguna validación comunitaria; conviene tratar los resultados con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArchiveStudio/cellgemma-e4b
- Modelo original en Hugging Face: https://huggingface.co/google/cellgemma-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación y model card: https://gemma.ai/models/cellgemma/model-card/
- Licencia Apache 2.0 (Gemma): https://gemma.ai/resources/apache-2/
- Página de Gemma en DeepMind: https://deepmind.google/models/gemma/
