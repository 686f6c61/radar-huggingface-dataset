# inclusionAI/LingSante-3.1-flash

## Resumen

LingSante-3.1-flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con pesos abiertos desarrollado por inclusionAI, orientado específicamente al razonamiento médico complejo, la comunicación sanitaria profesional, la investigación basada en evidencia y la ejecución de tareas médicas de largo horizonte. Se construye sobre el modelo base Ling-3.1-flash y combina 560 mil millones de parámetros totales con 25 mil millones de parámetros activos por token, además de una ventana de contexto de 1 millón de tokens.

El modelo aborda un problema concreto: las tareas médicas reales exigen ir más allá de la inteligencia general, ya que implican información sanitaria incompleta, heterogeneidad sustancial entre pacientes y estrictos requisitos operativos y de cumplimiento normativo. Para ello, LingSante-3.1-flash unifica razonamiento médico y ejecución de flujos de trabajo mediante preentrenamiento mixto nativo de datos médicos y generales, mid-training, ajuste supervisado, aprendizaje por refuerzo específico de tarea y destilación on-policy con múltiples profesores.

Su relevancia actual radica en que ofrece, con licencia MIT y pesos abiertos, un rendimiento destacado entre los modelos de código abierto en tareas de razonamiento médico complejo, comportamiento profesional sanitario y ejecución de flujos de trabajo médicos con uso de herramientas, un nicho hasta ahora dominado por modelos propietarios. El autor advierte explícitamente de que el modelo está pensado para investigación y evaluación, y no constituye un dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención linear (Hybrid-linear MoE) |
| Parámetros totales | 560B (572.120.680.768 según safetensors) |
| Parámetros activos | 25B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | FP8 (formato publicado); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere código propio) |

## Arquitectura y entrenamiento

LingSante-3.1-flash conserva la arquitectura de Ling-3.1-flash: un transformer MoE híbrido con 63 capas KDA (atención linear) y 9 capas Gated MLA en proporción 7:1, más 4 capas densas. El modelo emplea 512 expertos enrutados y 1 experto compartido, activando 8 expertos enrutados por token. La dimensión oculta es de 4096, con tamaño intermedio de experto de 1280 y tamaño intermedio denso de 10240, 64 cabezas de atención y un vocabulario de 157184 tokens. La combinación de atención linear KDA con Gated MLA es lo que permite sostener la ventana de 1 millón de tokens con un coste de atención reducido.

El entrenamiento combina datos generales y médicos a lo largo de todo el pipeline: preentrenamiento, mid-training y ajuste supervisado. Los datos médicos aportan conocimiento de dominio y ejemplos clínicamente fundamentados, mientras que los generales preservan capacidades como razonamiento, código, búsqueda y uso de herramientas. En la fase de post-entrenamiento se aplica aprendizaje por refuerzo para razonamiento médico, uso de herramientas, búsqueda y comportamiento profesional, y finalmente se integran todas las capacidades mediante destilación on-policy con múltiples profesores, que transfiere fortalezas complementarias a un único modelo. El autor menciona marcos específicos de alineación evidencia-razonamiento, de tareas médicas de largo horizonte (entornos interactivos realistas y verificación estructurada) y de alineación de comportamiento profesional.

## Capacidades

- Razonamiento médico complejo: identificación de factores clave en decisiones clínicas, validación de evidencia de soporte y resolución de conflictos entre fuentes.
- Investigación profunda basada en evidencia (deep research) con verificación entre escenarios.
- Ejecución de tareas médicas de largo horizonte: coordinación de subescenarios interconectados y adaptación del plan ante información nueva.
- Uso de herramientas (tool calling / function calling) en entornos interactivos y configuraciones diversas.
- Razonamiento multi-paso y comportamiento de agente autónomo en flujos de trabajo por etapas.
- Comportamiento profesional sanitario alineado: respuestas contextualizadas, profesionales y accionables ante información incompleta.
- Capacidades generales preservadas: razonamiento, código, búsqueda y uso de herramientas.
- Generación de texto conversacional (pipeline text-generation).
- Capacidades multilingües: no disponible.

## Casos de uso

- Triaje y apoyo a la decisión clínica en investigación: el modelo puede integrar historiales incompletos y heterogéneos dentro de su ventana de 1M tokens y producir juicios profesionales con evidencia citada, útil en entornos de evaluación académica.
- Revisión sistemática de literatura médica: con contexto de 1 millón de tokens puede procesar conjuntos amplios de artículos y guías clínicas, verificar evidencia cruzada y detectar conflictos entre fuentes.
- Asistentes de documentación clínica: generación y estructuración de notas, resúmenes de episodios y comunicación profesional con pacientes, aprovechando su alineación de comportamiento sanitario.
- Agentes de flujos de trabajo médicos: automatización de procesos multi-etapa (recogida de información, verificación, escalado) mediante tool calling y razonamiento multi-paso en entornos simulados.
- Investigación farmacológica y de evidencia: consultas de largo horizonte que requieren búsqueda, verificación y síntesis de información regulatoria o científica.
- Evaluación y benchmarking de IA sanitaria: como modelo de referencia abierto para comparar razonamiento médico y comportamiento profesional frente a sistemas propietarios.
- Formación y simulación clínica: generación de casos, preguntas y escenarios interactivos para investigación educativa, dado su entrenamiento en entornos interactivos realistas.

## Benchmarks y rendimiento

La model card incluye una imagen con una visión general de benchmarks y afirma que el modelo logra un rendimiento líder entre los modelos de código abierto en razonamiento médico complejo, y que ocupa el segundo puesto global en benchmarks de comportamiento profesional médico, solo por detrás de GPT-6 Astra. Sin embargo, en la información proporcionada no se incluyen los valores numéricos de dichos benchmarks.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 560B parámetros totales, los pesos en FP8 requieren aproximadamente 560 GB de memoria, más overhead de activaciones y KV cache; el repositorio ocupa 573,8 GB.
- GPU recomendadas: para FP8 se necesitan múltiples aceleradores de centro de datos, como clústeres de H100 (80 GB) o H200; no es viable en una sola GPU.
- GPU de consumo: no cabe en GPUs consumer (RTX 4090, 24 GB) en su formato publicado; requeriría cuantizaciones agresivas no publicadas por el autor.
- Opciones de despliegue: el modelo usa custom_code, por lo que requiere el código propio del autor; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| LingSante-3.1-flash | 560B | 25B | 1M | MIT | Médico (razonamiento y flujos) |
| Ling-3.1-flash (base) | no disponible | no disponible | no disponible | no disponible | General |
| GPT-6 Astra | no disponible | no disponible | no disponible | Propietaria | General (referencia en comportamiento profesional médico según el autor) |

No se dispone de datos suficientes sobre modelos comparables de tamaño y enfoque médico con pesos abiertos en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor indica explícitamente que está destinado a investigación y evaluación y que no debe usarse como base independiente para diagnóstico, prescripción o tratamiento.
- Riesgo de alucinación: como todo modelo generativo, puede producir información clínica incorrecta o evidencia inexistente; la verificación humana es imprescindible.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; el rendimiento fuera del inglés (o de los idiomas de entrenamiento) no está documentado.
- Licencia MIT: permite uso comercial, pero la responsabilidad regulatoria en contextos sanitarios recae en el integrador.
- Requiere código propio (custom_code) para cargar los pesos, lo que complica el despliegue en stacks estándar.
- Coste de hardware muy elevado: 560B parámetros en FP8 exigen infraestructura multi-GPU de centro de datos.
- Los datos de benchmarks no están publicados numéricamente en la información disponible, lo que dificulta la validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- ModelScope: https://www.modelscope.cn/models/inclusionAI/LingSante-3.1-flash
- API en Computrix: https://computrix.ai/sg/models/modelservice-1795159585527001414
- Informe técnico (arXiv): https://huggingface.co/papers/2612.16318
- Modelo base Ling-3.1-flash: https://huggingface.co/inclusionAI/Ling-3.1-flash
