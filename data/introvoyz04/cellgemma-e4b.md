# introvoyz04/cellgemma-e4b

## Resumen

CellGemma es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind sobre la arquitectura Gemma 4 E4B. Su propósito es predecir la respuesta transcripcional de células individuales frente a perturbaciones experimentales, como tratamientos con moléculas pequeñas, edición génica CRISPR (simple y combinatoria), citoquinas o condiciones clínicas. El modelo no es conversacional: procesa una expresión génica basal junto con la descripción de la perturbación y devuelve una lista ordenada de genes diferencialmente expresados.

La innovación principal reside en su enfoque de predicción de residuos. En lugar de predecir la respuesta completa, CellGemma predice únicamente la desviación respecto a una línea base de desplazamiento medio (*mean shift*), capturando así las respuestas específicas de cada perturbación que no son compartidas entre condiciones. El sistema opera en dos etapas: CellGemma genera una lista rankeada de genes regulados al alza (`+GENE`) o a la baja (`-GENE`), y un decodificador MLP específico por dataset (*ExpressionDecoder*) transforma esa lista en vectores continuos de expresión y *log-fold change* (LFC).

El modelo hereda de Gemma 4 E4B su atención híbrida (ventana deslizante local de 512 tokens intercalada con atención global) y su esquema de *Per-Layer Embeddings* (PLE), que reduce los parámetros efectivos a 4,5B frente a los 8B totales. El vocabulario se amplía con 20.000 símbolos de genes codificadores de proteínas humanas, cada uno codificado como un token único. Está publicado bajo licencia Apache 2.0 y su relevancia radica en ofrecer una alternativa abierta y ligera para la predicción de respuestas celulares en investigación farmacológica y genómica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Gemma 4 E4B) con atención híbrida (sliding window local + global), Per-Layer Embeddings (PLE) y p-RoPE en capas globales |
| Parametros totales | 7.730.531.370 (≈8B con embeddings) |
| Parametros activos | No aplica (modelo denso); parámetros efectivos: 4,5B |
| Longitud de contexto | 16K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no conversacional, orientado a texto científico en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CellGemma se construye sobre Gemma 4 E4B, un transformer decoder-only denso de 42 capas con atención híbrida: capas de atención local con ventana deslizante de 512 tokens intercaladas con capas de atención global. Las capas globales emplean claves y valores unificados y *Proportional RoPE* (p-RoPE) para optimizar el consumo de memoria en contextos largos. El esquema *Per-Layer Embeddings* (PLE) asigna a cada capa del decoder una pequeña embedding propia por token; estas tablas son grandes pero solo se usan para búsquedas rápidas, por lo que el recuento efectivo de parámetros (4,5B) es muy inferior al total (8B). El vocabulario se amplía hasta 282K tokens, incluyendo 20.000 símbolos de genes codificadores de proteínas humanas codificados como token único.

El entrenamiento se realizó en dos fases. Primero, un preentrenamiento sobre datos de scRNA-seq no perturbados provenientes de scBaseCount, HCA y CellxGene, con tareas como anotación de tipos celulares. Después, un ajuste fino sobre 10 datasets públicos de perturbación que abarcan moléculas pequeñas, CRISPR simple y combinatorio, citoquinas y estudios clínicos. El modelo predice el residuo respecto a una línea base de *mean shift*, de modo que un único checkpoint cubre todos los datasets y tipos de perturbación, mientras que los *ExpressionDecoders* (MLP ligeros) son específicos por dataset. No se especifica en la información disponible si se emplearon RLHF o DPO.

## Capacidades

- Predicción de genes diferencialmente expresados (`+GENE` / `-GENE`) ante perturbaciones experimentales, a partir de una expresión génica basal.
- Procesamiento de condiciones experimentales heterogéneas: nombre de fármaco, SMILES y concentración para moléculas pequeñas; identificadores de CRISPR, citoquinas y condiciones clínicas.
- Codificación nativa de genes: 20.000 símbolos de genes humanos como tokens únicos, lo que evita la fragmentación en subpalabras.
- Predicción de residuos respecto a una línea base de *mean shift*, aislando respuestas específicas de perturbación.
- Integración con decodificadores MLP específicos por dataset para producir vectores continuos de expresión y LFC.
- Cobertura de 10 datasets de perturbación con un único checkpoint.
- Modelo no conversacional: no soporta diálogo, tool calling ni razonamiento multi-paso de propósito general.
- Capacidades multilingües: no disponible.

## Casos de uso

- Descubrimiento de fármacos: dado el perfil de expresión basal de una línea celular y las propiedades de un compuesto (SMILES, concentración), CellGemma predice qué genes se regulan al alza o a la baja, permitiendo priorizar candidatos antes de ensayos húmedos.
- Análisis de cribados CRISPR: para perturbaciones genéticas simples o combinatorias, el modelo predice la firma transcripcional esperada, útil para validar experimentalmente knockout o activaciones génicas en estudios de función génica.
- Priorización de mecanismos de acción: en la partición *Unseen Mechanism* de los benchmarks, el modelo alcanza un Pearson Δ de 0,56 en Tahoe frente a 0,30 de la línea base, lo que lo hace útil para inferir el mecanismo de compuestos no caracterizados.
- Generalización a líneas celulares no vistas: con un Pearson Δ de 0,73 en la partición *Unseen Cell Line* de Tahoe, puede emplearse para extrapolar respuestas a líneas celulares no incluidas en el entrenamiento.
- Estudios de inmunología y citoquinas: los decodificadores para los datasets `parse`, `dong` y `tisch` permiten modelar respuestas a citoquinas y condiciones clínicas, apoyando la investigación en inflamación y respuesta inmune.
- Farmacogenómica y medicina de precisión: al integrar datos basales de expresión de donantes, el modelo puede predecir respuestas diferenciales entre individuos, útil en la selección de terapias.
- Validación in silico de experimentos: antes de ejecutar un cribado costoso, el equipo puede simular la respuesta esperada y comparar con la línea base de *mean shift* para decidir qué condiciones merecen validación experimental.

## Benchmarks y rendimiento

Los resultados se reportan como Pearson Δ en 32 particiones de generalización (*held-out*) sobre 10 datasets. La tabla de la model card incluye las siguientes entradas completas:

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

El resto de particiones de los 10 datasets no están incluidas en la información proporcionada. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 15,6 GB en safetensors, lo que corresponde a pesos en precisión de 16 bits. En FP16 se requieren aproximadamente 16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones, ya que los tipos de cuantización no están disponibles en la información proporcionada).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para FP16 sin cuantizar. En consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede ejecutar el modelo en FP16; una RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) requeriría cuantización a 8 o 4 bits.
- Cabe en GPU consumer: sí, con cuantización; en FP16 cabe en GPUs de 24 GB o más.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp si se generan pesos GGUF (no disponibles en el repo). El sistema requiere además cargar los *ExpressionDecoders* específicos por dataset.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría (modelos de lenguaje para predicción de respuestas celulares a perturbaciones) es emergente y no se han identificado alternativas con especificaciones verificables en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CellGemma E4B | 8B (4,5B efectivos) | 16K | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo no conversacional: no está diseñado para diálogo, tool calling ni tareas de propósito general; su uso fuera de la predicción de respuestas celulares no está validado.
- Dependencia de los *ExpressionDecoders*: la salida final en expresión continua y LFC requiere el decodificador específico del dataset. Un decodificador inadecuado o inexistente para un nuevo dataset limita la utilidad práctica.
- Cobertura de datasets limitada: entrenado sobre 10 datasets públicos; la generalización a tejidos, especies o plataformas de secuenciación no representadas no está garantizada.
- Riesgo de alucinación génica: al generar listas de genes, el modelo podría producir símbolos plausibles pero biológicamente incorrectos; se recomienda validación experimental.
- Sesgos de los datos de entrenamiento: los datasets públicos pueden sobrerrepresentar ciertas líneas celulares, donantes o compuestos, introduciendo sesgos en las predicciones.
- Idiomas: no disponible; el modelo opera sobre texto científico, presumiblemente en inglés, y no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia Gemma enlazada en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa aún inexistente.

## Enlaces

- Hugging Face (copia del autor): https://huggingface.co/introvoyz04/cellgemma-e4b
- Hugging Face (modelo original de Google): https://huggingface.co/google/cellgemma-e4b
- Modelo base Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/
- Documentación y model card: https://gemma.ai/models/cellgemma/model-card/
- Licencia Apache 2.0 de Gemma: https://gemma.ai/resources/apache-2/
