# butterceo/hl-income-assessor-in

## Resumen

Home-Loan Income Assessor (India) — Open Rulebook v1 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por butterceo para evaluar la elegibilidad de solicitantes de préstamos hipotecarios en India. Dado un perfil de prestatario (tipo de empleo, ITR, facturación GST, alquiler, EMIs existentes, valor de la propiedad y préstamo solicitado), el modelo selecciona el método de evaluación de ingresos, calcula la renta mensual, aplica los ratios FOIR y LTV y devuelve el préstamo elegible junto con el desglose del cálculo.

El modelo se entrenó con LoRA (r=32, alpha=64) durante 3 épocas con una tasa de aprendizaje de 5e-5, usando la plataforma Adaption AutoScientist (Tiny) sobre 500 filas de un rulebook sintético más 500 filas de propósito general añadidas para diversidad. El conjunto de datos es completamente sintético (generado con `generate.py` con semillas fijas), sin datos reales de clientes ni entidades financieras.

Es relevante como ejemplo de adaptación de un modelo pequeño (2B parámetros) a una tarea de dominio muy específica con aritmética exacta y formato de salida fijo, lo que permite ejecutarlo en hardware muy modesto. La licencia MIT facilita su reutilización y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA añade una fracción) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (adaptador LoRA sobre el modelo base; no se especifica safetensors, GGUF, etc.) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros. El entrenamiento se realizó durante 3 épocas con una tasa de aprendizaje de 5e-5 mediante Adaption AutoScientist (Tiny). El conjunto de entrenamiento consta de 500 filas del rulebook sintético más 500 filas de propósito general añadidas por Adaption para alcanzar el mínimo de 1.000 filas requerido por la plataforma.

El proceso de curación de datos incluyó una evaluación de calidad inicial (calificación 3/10, con la advertencia de que el evaluador está ajustado para texto conversacional y las filas son telegráficas y numéricas), deduplicación de prompts y verificación con checklist, con una mejora de calidad reportada del 180%. Un hallazgo importante del autor: las completions "mejoradas" por Adaption modificaban márgenes, valores FOIR y el formato de salida, por lo que el entrenamiento final utilizó las completions originales para preservar la aritmética exacta. No se menciona RLHF ni DPO.

La innovación técnica principal no está en la arquitectura sino en el enfoque de adaptación: un rulebook cerrado ("Open Rulebook v1") con nueve reglas deterministas que el modelo debe aplicar en orden fijo y sin alterar cifras.

## Capacidades

- Evaluación de elegibilidad de préstamos hipotecarios en India según el rulebook Open Rulebook v1.
- Selección automática del método de evaluación de ingresos: salarial, GROSS_RECEIPTS (médicos, contables, arquitectos con ITR), NET_PROFIT (autónomos con 2 ITR), GST_SURROGATE (12 meses de GST) o NOT_ASSESSABLE.
- Cálculo de renta mensual con reglas específicas (50% de variable, 50% de gross receipts, cash profit = PAT + depreciación, márgenes por tipo de negocio: trader 8%, manufacturer 10%, services 15%).
- Aplicación de FOIR escalonado (50% por debajo de Rs 50.000; 55% hasta Rs 1,00,000; 60% por encima).
- Cálculo de capacidad EMI, tenure máximo (30 años, hasta edad 60 para salariados o 70 para autónomos), LTV por tramos (90% hasta Rs 30 lakh, 80% hasta Rs 75 lakh, 75% por encima) y préstamo elegible con la restricción limitante identificada.
- Salida con formato fijo y desglose del cálculo ("working").
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Pre-evaluación de solicitudes hipotecarias en banca digital india**: el modelo puede procesar perfiles estructurados de solicitantes y devolver una estimación preliminar de elegibilidad con el método de ingresos aplicable, útil como primera capa de triaje antes de la revisión humana.
- **Generación de explicaciones auditables para compliance**: al devolver el desglose del cálculo con el orden fijo de campos, facilita la trazabilidad de por qué un solicitante resulta elegible o no, algo valioso en entornos regulados.
- **Prototipado de motores de decisión crediticia**: sirve como referencia funcional para equipos que diseñan sistemas de scoring y quieren validar reglas de negocio antes de implementarlas en código determinista.
- **Formación y simulación para analistas de crédito**: permite generar casos de ejemplo con cálculos completos para entrenar a personal junior en la aplicación de reglas FOIR, LTV y métodos de ingresos.
- **Evaluación comparativa de metodologías de ingresos**: investigadores pueden usar el modelo para estudiar cómo distintos perfiles (salariados, autónomos, comerciantes) caen en métodos distintos y cómo cambia la elegibilidad según los parámetros.
- **Integración en chatbots de atención al cliente**: dado su tamaño (base de 2B), puede desplegarse en infraestructura modesta para responder consultas de elegibilidad con contexto estructurado, siempre con recálculo en código antes de cualquier uso real.
- **Generación de datos sintéticos etiquetados**: el modelo puede servir para anotar nuevos perfiles sintéticos con decisiones y cálculos consistentes con el rulebook, ampliando conjuntos de entrenamiento o test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Results: TBD" para el conjunto de evaluación de 60 casos retenidos (`eval.csv`), puntuados campo a campo con `score.py`.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la documentación. Como referencia, un modelo base de 2B parámetros en precisión FP16 ocupa aproximadamente 4-5 GB de VRAM; en cuantización de 4 bits, alrededor de 1,5-2 GB. El adaptador LoRA añade una cantidad marginal.
- **GPU recomendadas**: no especificadas. Por tamaño, el modelo base Qwen3.5-2B puede ejecutarse en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores, así como en A100/H100 para despliegues de mayor throughput.
- **Cabe en GPU consumer**: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en FP16, y en GPUs de 4 GB o menos con cuantización.
- **Opciones de despliegue**: no se documentan opciones específicas. Al ser un adaptador LoRA sobre Qwen3.5-2B, sería compatible con frameworks que soporten LoRA y el modelo base (vLLM, llama.cpp, Ollama, TGI, transformers con PEFT), aunque no se confirma en la información disponible.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo es un adaptador LoRA de dominio muy específico (evaluación hipotecaria en India) sobre Qwen3.5-2B, sin alternativas directas documentadas en la búsqueda.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| butterceo/hl-income-assessor-in | Base 2B + LoRA | No disponible | Sin benchmarks publicados | MIT | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas específicas de dominio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Carácter advisory**: el propio autor advierte que el modelo es solo orientativo y nunca constituye una aprobación de préstamo. Los prestamistas reales aplican sus propias políticas, verificaciones de bureau y comprobaciones de propiedad.
- **Aritmética de LLM**: la model card recomienda explícitamente recalcular en código cualquier aritmética de préstamos antes de usarla, dado que los modelos de lenguaje pueden cometer errores en cálculos numéricos.
- **Datos completamente sintéticos**: el entrenamiento usa 500 casos generados con `generate.py` con semillas fijas; no hay datos reales de clientes ni entidades, lo que limita la representatividad frente a casos reales.
- **Rulebook ilustrativo**: Open Rulebook v1 es una política genérica escrita para el proyecto y no corresponde a la política de crédito de ningún prestamista real.
- **Idioma**: solo inglés; no soporta otros idiomas.
- **Sesgos conocidos**: no documentados, pero al derivar de datos sintéticos y de un rulebook genérico, puede no reflejar prácticas reales del mercado indio.
- **Riesgo de alucinación**: no evaluado formalmente (resultados TBD en el conjunto de evaluación).
- **Restricciones de licencia**: MIT, permite uso comercial con atribución, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse.
- **Madurez**: 0 descargas y 0 likes en Hugging Face; sin benchmarks publicados; creado y actualizado el mismo día (17 de diciembre de 2026), lo que indica un proyecto en fase muy temprana.
- **Formato de salida**: el entrenamiento preservó las completions originales porque las "mejoradas" alteraban cifras y formato; esto sugiere sensibilidad del modelo a variaciones en el prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/butterceo/hl-income-assessor-in
- Repositorio de código, datos y script de scoring: https://github.com/butter-ceo/hl-income-assessor-in
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
