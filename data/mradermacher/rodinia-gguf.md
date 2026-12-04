# mradermacher/Rodinia-GGUF

## Resumen

Rodinia es un modelo de lenguaje especializado en el dominio financiero, desarrollado originalmente por NeoSapian (bajo la etiqueta sociodynamics-ai) y distribuido en formato GGUF por mradermacher. El modelo está disenado para tareas de "decision intelligence" financiera: clasificación de instrumentos, evaluación de riesgo, análisis de sentimiento y análisis de carteras, con un enfoque particular en la generación de decisiones tipadas y probabilidades calibradas. Con aproximadamente 1.000 millones de parámetros (1.006.672.704 según los pesos safetensors del modelo base), se posiciona en la gama de modelos pequenos optimizados para despliegue eficiente.

La relevancia de esta ficha radica en que Rodinia-GGUF es una cuantización estática del modelo base NeoSapian/Rodinia, publicada por mradermacher, un conocido distribuidor de cuantizaciones GGUF. Esto permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo imposible con los pesos originales en precisión completa. El repositorio ocupa 9,7 GB e incluye 12 variantes de cuantización, desde Q2_K hasta f16.

La información pública disponible es limitada: no se detallan la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni los resultados de benchmarks. La model card del cuantizador es fundamentalmente operativa (lista de quants, instrucciones de uso de GGUF) y no incluye especificaciones técnicas del modelo subyacente. Esta ficha refleja esa escasez de datos de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el pipeline transformers) |
| Parametros totales | 1.006.672.704 (~1,0 B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base NeoSapian/Rodinia. Por el pipeline declarado (transformers) y el tamano (~1 B de parámetros), se trata presumiblemente de un transformer decoder-only de escala pequena, pero no se confirman el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto. Tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, proporción de datos financieros), ni si hubo fases de RLHF, DPO o ajuste supervisado.

Las etiquetas del modelo sugieren un entrenamiento orientado a tareas financieras estructuradas: clasificación financiera, calibración de probabilidades, evaluación de riesgo, análisis de sentimiento y análisis de carteras. El término "typed-decisions" indica que el modelo está disenado para emitir decisiones con estructura tipada (posiblemente JSON o esquemas predefinidos) en lugar de texto libre, lo que facilitaría su integración en pipelines automatizados. No obstante, estos extremos no se detallan en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta "conversational").
- Clasificación financiera: categorización de instrumentos, eventos o entidades del dominio financiero.
- Calibración de probabilidades: emisión de probabilidades calibradas para decisiones, según las etiquetas del modelo.
- Evaluación de riesgo: análisis y puntuación de riesgo financiero.
- Análisis de sentimiento aplicado a textos financieros.
- Análisis de carteras: evaluación de composición y características de portfolios.
- Decisiones tipadas: generación de salidas estructuradas para automatización.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación automatizada de noticias financieras: el modelo puede etiquetar titulares y artículos por sector, tipo de evento (resultados, fusiones, regulación) y relevancia, integrándose en un pipeline de ingesta que enrute cada noticia al analista o sistema correspondiente.
- Análisis de sentimiento de mercado: procesar comunicados de resultados, tuits de empresas o informes de analistas para generar puntuaciones de sentimiento calibradas que alimenten un indicador agregado de mercado.
- Scoring de riesgo de contrapartes: dado un conjunto de atributos de una entidad (sector, historial, indicadores), el modelo emite una evaluación de riesgo estructurada que puede usarse como primera capa de filtrado en un proceso de compliance.
- Análisis de carteras asistido: resumir la composición de una cartera y generar observaciones sobre concentración, exposición sectorial o desviaciones respecto a un benchmark, como borrador para revisión humana.
- Extracción de decisiones tipadas en flujos RPA: al producir salidas estructuradas, el modelo puede actuar como componente de decisión en automatizaciones (aprobar/rechazar, clasificar prioridad) dentro de procesos financieros internos.
- Prototipado y experimentación en investigación financiera: su tamano (~1 B) y sus cuantizaciones GGUF permiten ejecutarlo en portátiles y estaciones de trabajo modestas, facilitando pruebas de concepto de sistemas de decisión financiera sin infraestructura GPU dedicada.
- Asistente conversacional de dominio financiero: responder consultas en inglés sobre conceptos, instrumentos o datos financieros en un chatbot interno, con la ventaja de un despliegue ligero en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,6 GB (Q2_K) y ~2,1 GB (f16) solo para los pesos; anadir margen para el contexto y el runtime (tipicamente 0,5-1,5 GB adicionales según longitud de contexto).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 (12 GB) o superior permite ejecutar incluso f16 con contexto amplio. Para Q4_K_M basta con 4-6 GB de VRAM.
- Cabe en GPU consumer: sí, en todas las cuantizaciones; incluso en GPUs de gama baja (GTX 1650, 4 GB) con Q4_K_M o inferiores.
- Tambien viable en CPU: las cuantizaciones Q4_K_S y Q4_K_M (0,7-0,8 GB) están marcadas como "fast, recommended" por el autor y son adecuadas para inferencia en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con GGUF. El modelo base (safetensors) puede servirse con transformers, vLLM o TGI, aunque esta ficha cubre la distribución GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en un modelo de ~1 B en Q4_K_M sobre CPU moderna se espera un throughput del orden de decenas de tokens por segundo, pero es una estimación no confirmada por el autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Rodinia se posiciona como un modelo financiero de ~1 B de parámetros, una categoría poco poblada; los modelos financieros habituales (p. ej., FinBERT para clasificación, o LLMs generalistas de mayor tamano) no se detallan aquí para evitar comparaciones sin datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rodinia (GGUF) | ~1,0 B | no disponible | other | GGUF | Especializado en finanzas, inglés |
| Alternativas | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos financieros, puede heredar sesgos de mercado, geográficos y temporales del corpus.
- Riesgo de alucinación: presente como en cualquier LLM; en dominio financiero es especialmente crítico, ya que una cifra o recomendación inventada puede tener consecuencias económicas. No debe usarse como única fuente para decisiones de inversión.
- Limitaciones de contexto o idioma: solo se declara inglés; no se especifica la longitud de contexto, lo que impide garantizar el manejo de documentos largos (informes anuales, prospectos).
- Restricciones de licencia: la licencia es "other" y no se detalla en la información disponible; es imprescindible consultar los términos del modelo base NeoSapian/Rodinia antes de cualquier uso comercial.
- Caveat para producción: la model card del cuantizador no documenta la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S); para uso en producción se recomienda Q4_K_M o superior, y validar el comportamiento del modelo en el dominio concreto antes de desplegarlo.
- Trazabilidad: al ser una cuantización de terceros, conviene verificar que los pesos GGUF reproducen fielmente el comportamiento del modelo base original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Rodinia-GGUF
- Modelo base: https://huggingface.co/NeoSapian/Rodinia
- Página de descargas del cuantizador: https://hf.tst.eu/model#Rodinia-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
