# lighteternal/biodecision-tev1-4b

## Resumen

BioDecision-4B es un modelo de decisión de "Sistema 1" especializado en biomedicina, farmacia y ensayos clínicos, desarrollado por el usuario lighteternal y publicado en Hugging Face. Se construye como un ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.660 millones de parámetros. Su función no es generar texto libre, sino recibir un estado (texto fuente), una pregunta y un conjunto de opciones tipadas (Choice, Yes/No, Score) y devolver una probabilidad calibrada para cada opción en un único pase hacia delante.

La propuesta diferencial es la tipificación de decisiones: las respuestas posibles se definen en la propia petición, de modo que tareas de decisión nuevas no requieren reentrenamiento. Esto lo orienta a usos de clasificación y juicio automático (LLM-as-a-judge), detección de alucinaciones, verificación de evidencia científica, farmacovigilancia y predicción de resultados de ensayos clínicos, donde interesa más una etiqueta con probabilidad calibrada que una explicación en lenguaje natural.

El modelo se publica con licencia de solo investigación (research-only), soporta únicamente inglés y declara resultados en benchmarks biomédicos como MedQA (71,01%), PubMedQA (76,6%), MMLU médico (77,73%) y HaluBench (87,91% de accuracy). El autor indica que existe una versión posterior, BioDecision v2, con 1,75 millones de decisiones de entrenamiento y una mejora de 75,3% frente a 69,4% en el conjunto de test retenido de 63.432 decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Other / research-only (solo investigación) |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modalidad | image-text-to-text (según tags), uso principal texto |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | lighteternal/biodecision-sft-v2.2 y biodecision-sft-v2.2-patch |
| Tamano del repositorio | 18,7 GB |
| Descargas / likes | 56 / 13 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de unos 4,66 mil millones de parámetros, y se ajusta mediante supervisión (SFT) sobre los datasets lighteternal/biodecision-sft-v2.2 y lighteternal/biodecision-sft-v2.2-patch. La arquitectura subyacente es la del modelo base; la model card no detalla innovaciones propias de atención o decodificación, ni el número exacto de tokens de entrenamiento ni la composición completa del dataset.

El rasgo técnico distintivo es el formato de decisión tipada: la petición define un estado (texto fuente tratado como dato, no como instrucción), una pregunta y opciones con etiqueta y clave (por ejemplo, mechanism, effect, advise, no_interaction). El modelo devuelve una probabilidad calibrada por opción en un solo pase, sin cadena de razonamiento explícita. La model card menciona calibración y probabilidades calibradas como parte del diseño, así como el uso de etiquetas think en el formato de conversación, aunque el modo de salida esperado es únicamente la letra de la opción seleccionada. No se documentan fases de RLHF o DPO en la información disponible.

## Capacidades

- Clasificación y decisión biomédica con opciones tipadas (Choice, Yes/No, Score) definidas en la petición.
- Salida de probabilidades calibradas por opción en un único forward pass (enfoque Sistema 1, sin razonamiento multi-paso).
- Juicio automático de respuestas (LLM-as-a-judge) y detección de alucinaciones en contenido biomédico.
- Verificación de evidencia científica y clasificación de relaciones (soporte, contradicción, neutralidad) en literatura y ensayos clínicos.
- Predicción de resultados de ensayos clínicos y emparejamiento de ensayos con pacientes o criterios.
- Clasificación de interacciones farmacológicas (mecanismo, efecto, recomendación, ausencia de interacción) y tareas de farmacovigilancia.
- Capacidad multimodal declarada en los tags (image-text-to-text) por herencia del modelo base; no se detalla su uso en la model card.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Farmacovigilancia automatizada: clasificar notificaciones y textos de interacción entre fármacos en categorías como mecanismo, efecto, recomendación o ausencia de interacción, usando probabilidades calibradas para priorizar revisiones humanas.
- Detección de alucinaciones en asistentes clínicos: actuar como juez que evalúa si una respuesta generada está respaldada por la fuente, aprovechando el resultado declarado del 87,91% de accuracy en el subconjunto PubMedQA de HaluBench.
- Verificación de evidencia en revisión sistemática: clasificar pares de frases de ensayos clínicos como evidencia de soporte o contradicción (NLI4CT, SciFact) para acelerar el triaje de literatura.
- Predicción de resultados de ensayos clínicos: estimar el desenlace de un endpoint a partir de la descripción del ensayo, útil en planificación y priorización de carteras de I+D.
- Emparejamiento de pacientes con ensayos clínicos: puntuar la adecuación de candidatos a criterios de inclusión y exclusión mediante decisiones tipadas, con NDCG@10 declarado de 0,8328 en TREC Clinical Trials 2022.
- Evaluación de calidad de respuestas médicas: usar el modelo como componente de un pipeline de QA biomédico que asigna una etiqueta y una probabilidad a cada respuesta candidata antes de mostrarla.
- Clasificación de interacciones y recomendaciones en bases de datos farmacológicas: extraer y tipificar relaciones a escala sobre resúmenes y fichas técnicas en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| QA médica | MedQA (USMLE, 4 opciones), test | Accuracy | 71,01 |
| QA médica | MedMCQA, dev | Accuracy | 62,76 |
| QA médica | PubMedQA (PQA-L), test | Accuracy | 76,60 |
| QA médica | MMLU medical (6 asignaturas), test | Accuracy | 77,73 |
| QA médica | MedXpertQA Text, test | Accuracy | 18,22 |
| QA médica | HEAD-QA (inglés), test | Accuracy | 77,09 |
| Clasificación de evidencia | NLI4CT 2024, test | Macro-F1 | 73,19 |
| Clasificación de evidencia | SciFact (label, gold evidence), dev | Macro-F1 | 85,38 |
| Clasificación de evidencia | PUBHEALTH (4 clases de veracidad), test | Macro-F1 | 60,38 |
| Clasificación de evidencia | Evidence Inference 2.0, test | Macro-F1 | 70,56 |
| Detección de alucinaciones | HaluBench (subconjunto PubMedQA), test | Accuracy | 87,91 |
| Predicción de ensayos | CT Open Winter 2025 (Endpoint), test | Macro-F1 | 72,57 |
| Predicción de ensayos | CT Open Summer 2025 (Endpoint), test | Macro-F1 | 62,02 |
| Emparejamiento de ensayos | TREC Clinical Trials 2022, test | NDCG@10 | 0,8328 |

El autor declara además una comparación interna entre versiones: BioDecision v2 obtiene 75,3% frente a 69,4% de BioDecision v1 sobre 63.432 decisiones biomédicas de test retenidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamaño (4,66 mil millones de parámetros), en FP16 requiere aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en una RTX 4090 (24 GB) en FP16 y en GPUs de 16 GB con cuantización; para despliegue en servidor, A100 o H100 son adecuadas pero sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 y en tarjetas de 16 GB con cuantización; no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El diseño de un solo forward pass por decisión sugiere menor latencia que modelos con razonamiento extendido, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| BioDecision-4B (tev1) | 4,66 B | no disponible | Decisión tipada calibrada, biomedicina | Research-only | MedQA 71,01; PubMedQA 76,6 |
| BioDecision v2-4B | no disponible (base 4B) | no disponible | Igual, con más datos (1,75 M decisiones) | no disponible | 75,3% vs 69,4% en test interno |
| Qwen3.5-4B (base) | ~4 B | no disponible | LLM generativo generalista | según Qwen | no disponible para comparación directa |
| Modelos médicos generativos de tamaño similar | variable | variable | QA generativo | variable | no disponible en la información proporcionada |

La comparación con alternativas de la misma categoría (clasificadores biomédicos o LLM médicos de 4B) no está disponible en la información proporcionada; el autor solo ofrece la comparación interna con BioDecision v2.

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial sin autorización expresa del autor.
- Solo inglés: no soporta castellano ni otros idiomas.
- No es un modelo generativo conversacional: espera una tarea de decisión con opciones definidas y devuelve una etiqueta; no produce explicaciones ni razonamiento.
- Riesgo de alucinación y de calibración deficiente fuera de la distribución biomédica de entrenamiento; las probabilidades no deben interpretarse como garantía clínica.
- Rendimiento muy bajo declarado en MedXpertQA Text (18,22%), lo que indica escasa robustez en preguntas médicas de razonamiento experto.
- El prompt debe tratar el texto del estado como dato, no como instrucción; sin esta separación, el modelo puede ser susceptible a inyección de instrucciones.
- Resultados de benchmarks declarados por el autor y marcados como no verificados.
- Existe una versión posterior (BioDecision v2) con mejor rendimiento declarado; esta página corresponde a la v1.
- No se documentan sesgos específicos, longitud de contexto ni composición detallada del dataset de entrenamiento.
- No apto para decisiones clínicas directas sobre pacientes sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lighteternal/biodecision-tev1-4b
- Versión posterior BioDecision v2: https://huggingface.co/lighteternal/biodecision-v2-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/lighteternal/biodecision-sft-v2.2
- Dataset de parche: https://huggingface.co/datasets/lighteternal/biodecision-sft-v2.2-patch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Vídeo de presentación (referenciado en la model card): https://huggingface.co/lighteternal/biodecision-tev1-4b/resolve/main/assets/biodecision-4b-fil
