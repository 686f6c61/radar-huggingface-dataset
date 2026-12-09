# ChenYanKai2002/OpenPerov-Pro-Scientific-Relevance-Reranker-8B

## Resumen

OpenPerov Pro Scientific-Relevance Reranker 8B es un adaptador LoRA de reordenación (reranking) especializado en literatura científica sobre perovskitas fotovoltaicas. Lo desarrolla YanKai Chen y colaboradores (Zhi Wan, ZiHao Li, Tao Jing) en el marco del proyecto OpenPerov, una infraestructura de recuperación aumentada y razonamiento guiado por evidencia para el diseño de células solares de perovskita. El modelo no genera respuestas: recibe un conjunto fijo de artículos (Top-40) y los reordena según su relevancia científica para una consulta, preservando la pertenencia al conjunto.

Técnicamente es un adaptador PEFT (LoRA de rango 16, alpha 32, dropout 0,05) montado sobre el reranker base Qwen/Qwen3-Reranker-8B, un transformer denso de 8 000 millones de parámetros. El adaptador se entrena para emitir una puntuación de relevancia calculada como la diferencia de logits del siguiente token entre "yes" y "no", un esquema de clasificación binaria reutilizado como señal de ordenación continua.

Su relevancia actual es acotada pero específica: demuestra cómo un adaptador ligero (0,2 GB de repositorio) puede especializar un reranker genérico en un dominio científico concreto con métricas de recuperación altas (nDCG@10 de 0,8739 y Relevant@10 de 0,9616 en la evaluación de conjunto fijo corregida por expertos). No es un modelo de propósito general y su utilidad está ligada a corpus de física de materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-Reranker-8B) con adaptador LoRA (r=16, alpha=32, dropout=0,05) |
| Parametros totales | 8 000 millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-Reranker-8B; no confirmada en la información proporcionada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (adaptador); se debe preservar la licencia del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-Reranker-8B, un transformer denso de 8B parámetros orientado a ranking de textos. El adaptador se aplica directamente sobre el modelo base sin dependencias adicionales en tiempo de inferencia; una versión anterior de inicialización del entrenamiento no es necesaria. La puntuación de relevancia se obtiene como la diferencia entre los logits del siguiente token para "yes" y "no", lo que convierte el reranker en un clasificador binario cuya salida continua se usa para ordenar.

El entrenamiento se realizó sobre ejemplos de relevancia científica del dominio de perovskitas fotovoltaicas, dentro del pipeline OpenPerov Pro, que combina un backbone de respuesta (OpenPerov Flash), un selector de retención de fuentes, este reranker y un ensamblado de evidencia para la revisión local de respuestas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El corpus de literatura, el índice de recuperación, los paquetes de evidencia privados y los ejemplos de entrenamiento no se publican; la implementación pública acepta colecciones de evidencia aportadas por el usuario.

## Capacidades

- Reordenación de relevancia científica: ordena un conjunto fijo de artículos (Top-40) según su relevancia para una consulta, sin alterar la pertenencia al conjunto.
- Puntuación de relevancia mediante diferencia de logits "yes"/"no" sobre el siguiente token.
- Especialización de dominio en perovskitas fotovoltaicas y física de materiales relacionada.
- Integración en pipelines RAG: encaja como etapa de reranking entre la selección de fuentes y el ensamblado de evidencia.
- Funcionamiento sobre el modelo base Qwen3-Reranker-8B, heredando sus capacidades de procesamiento de texto en inglés.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito; el adaptador está orientado exclusivamente a ranking.

## Casos de uso

- Reordenación en pipelines RAG científicos: el adaptador se coloca tras la recuperación inicial para ordenar los 40 artículos candidatos por relevancia antes de pasarlos al generador de respuestas, mejorando la precisión del contexto recuperado.
- Asistencia a la revisión bibliográfica en perovskitas: dado un conjunto de artículos recuperados sobre una consulta concreta (por ejemplo, estabilidad de capas de transporte de huecos), el modelo prioriza los más relevantes para lectura y extracción de evidencia.
- Ensamblado de evidencia para respuestas verificables: al ordenar por relevancia, permite construir paquetes de evidencia más limpios que reducen el ruido en la fase de revisión de respuestas del framework OpenPerov.
- Evaluación de sistemas de recuperación en dominios científicos: sirve como componente de referencia para medir nDCG@10, Relevant@10 y MRR en conjuntos fijos corregidos por expertos.
- Filtrado cualitativo de resultados de búsqueda académica: integrado en herramientas internas de búsqueda sobre corpus de materiales, reordena resultados para que los investigadores vean primero los artículos pertinentes.
- Prototipado de asistentes de diseño de células solares: como parte del stack OpenPerov Pro, apoya flujos que guían la optimización de dispositivos fotovoltaicos con evidencia bibliográfica ordenada.
- Adaptación a otros dominios científicos: al ser un adaptador LoRA sobre un reranker genérico, sirve de plantilla metodológica para especializar rerankers en otras áreas mediante LoRA de bajo rango.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la evaluación de conjunto fijo corregida por expertos:

| Metrica | Valor |
|---|---|
| nDCG@10 | 0,8739 |
| Relevant@10 | 0,9616 |
| Grade-3 MRR | 0,9583 |

No se han publicado en la información disponible resultados comparativos frente a otros rerankers (MMLU, HumanEval, GSM8K u otras métricas estándar no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B parámetros requiere aproximadamente 16 GB en FP16; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, alrededor de 5-6 GB. El adaptador LoRA añade una sobrecarga mínima (0,2 GB de repositorio).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4090 o GPUs con 8-12 GB para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con al menos 8 GB si se cuantiza el base.
- Opciones de despliegue: transformers + peft (carga directa del adaptador sobre el base), vLLM y TGI para el base con el adaptador fusionado, llama.cpp/Ollama si se convierte el base a GGUF y se fusiona el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenPerov Pro Scientific-Relevance Reranker 8B | 8B (base) + LoRA | No disponible | Reranking científico (perovskitas) | Apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-Reranker-8B | 8B | No disponible | Reranking genérico | Según modelo base | Hugging Face |
| BAAI/bge-reranker-v2-m3 | ~568M | No disponible | Reranking multilingüe genérico | Apache-2.0 | Hugging Face |
| Cohere Rerank (API) | No disponible | No disponible | Reranking comercial | Propietaria | API comercial |

La comparación directa de rendimiento no es posible con los datos disponibles: el modelo solo publica métricas sobre su conjunto fijo de dominio, mientras que los alternativos publican evaluaciones en benchmarks generales de recuperación. La ventaja del modelo es la especialización de dominio con un adaptador ligero; su desventaja es el alcance restringido al inglés y a la literatura de perovskitas.

## Limitaciones y advertencias

- Alcance restringido: solo reordena conjuntos fijos de artículos (Top-40) y no genera respuestas ni recupera documentos por sí mismo.
- Idioma: únicamente inglés; no se documenta soporte multilingüe.
- Dominio: especializado en perovskitas fotovoltaicas; su rendimiento fuera de ese dominio no está evaluado y probablemente degrade.
- Datos no publicados: el corpus, el índice de recuperación, los paquetes de evidencia y los ejemplos de entrenamiento no se distribuyen, lo que limita la reproducibilidad completa.
- Riesgo de alucinación: bajo en la tarea de ranking, pero la señal de relevancia puede ser errónea en artículos ambiguos o fuera de distribución.
- Sesgos: no se documentan análisis de sesgo; el corpus de entrenamiento puede introducir sesgos de selección bibliográfica.
- Licencia: el adaptador es Apache-2.0, pero se debe preservar la licencia y avisos del modelo base Qwen3-Reranker-8B; verificar condiciones para uso comercial del base.
- Producción: requiere integrar los prompts de ranking y el código de puntuación del repositorio OpenPerov; el adaptador por sí solo no incluye la lógica de puntuación.

## Enlaces

- Hugging Face: https://huggingface.co/ChenYanKai2002/OpenPerov-Pro-Scientific-Relevance-Reranker-8B
- Paper (arXiv): https://arxiv.org/abs/2611.00633
- DOI: https://doi.org/10.48550/arXiv.2611.00633
- Código, benchmarks y registros de evaluación: https://github.com/Yan-Kai-Chen/OpenPerov
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-8B
