# mradermacher/Nemotron-3.5-Lightning-30B-A3B-DeepResearch-i1-GGUF

## Resumen

Nemotron-3.5-Lightning-30B-A3B-DeepResearch es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Scale AI, especializado en tareas de investigación profunda (deep research), uso de herramientas y razonamiento agéntico multi-paso. La versión aquí descrita es una cuantización GGUF publicada por mradermacher bajo la licencia openmdw-1.1, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo cuenta con 31.577.940.288 parámetros totales (aproximadamente 31,6 mil millones), de los cuales solo una fracción se activa por token gracias a su arquitectura MoE, lo que reduce el coste computacional en inferencia.

La relevancia de este modelo radica en su orientación específica hacia flujos de trabajo agénticos: está entrenado con refuerzo (reinforcement learning) para mejorar la planificación, la invocación de herramientas y el razonamiento profundo en múltiples pasos, capacidades cada vez más demandadas en pipelines de automatización y asistentes autónomos. Al estar disponible en formato GGUF con cuantizaciones desde IQ1 hasta Q5, se posibilita su despliegue local en GPUs de consumo y en entornos sin acceso a infraestructura de centro de datos.

La ficha se centra en la versión cuantizada GGUF, si bien la mayoría de especificaciones técnicas provienen del modelo base. Se indica explícitamente cuando un dato no está disponible en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (detalles internos no disponibles) |
| Parámetros totales | 31.577.940.288 (≈31,6 B) |
| Parámetros activos | no disponible (el nombre "A3B" sugiere ≈3 B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, tal como indica la nomenclatura "30B-A3B" (30 mil millones de parámetros totales, aproximadamente 3 mil millones activos por token). Esta configuración permite un equilibrio entre capacidad y eficiencia computacional: aunque el modelo completo ocupa un espacio considerable en memoria, el coste de cómputo por token se aproxima al de un modelo denso de menor tamaño. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la distribución de expertos.

El entrenamiento del modelo base incluye una fase de reinforcement learning (etiqueta "reinforcement-learning" en el pipeline), orientada a mejorar capacidades de razonamiento profundo, planificación multi-paso y uso de herramientas. Esta orientación lo diferencia de modelos generalistas y lo posiciona para tareas agénticas. La versión cuantizada emplea la técnica i1 de mradermacher, que utiliza una matriz de importancia (imatrix) para guiar la cuantización y preservar la calidad en rangos bajos de bits. Se ofrecen tanto cuantizaciones estáticas como dinámicas (i1), siendo estas últimas generalmente preferibles para un mismo tamaño.

## Capacidades

- Generación de texto y razonamiento profundo orientado a investigación (deep research).
- Uso de herramientas y function calling, con soporte para flujos agénticos.
- Razonamiento multi-paso y planificación autónoma, reforzado mediante RL.
- Capacidades conversacionales multi-turno.
- Entrenamiento específico para tareas de búsqueda y síntesis de información (según etiquetas "deep-research" y "agent").
- Soporte de etiquetas think para modos de razonamiento explícito (según la model card del modelo base, no confirmado en detalle).
- Idioma principal: inglés; no se documenta soporte multilingüe amplio.

## Casos de uso

- Investigación automatizada: el modelo puede descomponer una pregunta compleja en subconsultas, invocar herramientas de búsqueda y sintetizar resultados en un informe estructurado, aprovechando su entrenamiento en deep research y razonamiento multi-paso.
- Asistentes agénticos con tool calling: integrado en un orquestador de agentes, puede decidir cuándo llamar a APIs externas (clima, bases de datos, calculadoras) y encadenar llamadas en función de los resultados, gracias a su entrenamiento con RL para uso de herramientas.
- Automatización de atención al cliente técnica: con su capacidad conversacional y de razonamiento, puede gestionar consultas multi-turno que requieran consultar documentación interna mediante herramientas, aunque su soporte limitado a inglés restringe su uso en castellano.
- Generación de código asistida por agentes: puede integrarse en pipelines de CI/CD como agente que consulta repositorios, ejecuta pruebas y propone parches, apoyándose en su capacidad de planificación y tool calling.
- Análisis de documentos y extracción de información: en despliegues locales con llama.cpp, puede procesar documentación y responder preguntas de investigación sobre ella, adecuado para entornos con requisitos de privacidad.
- Prototipado de investigación en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en GPUs de consumo, facilitando experimentación académica con modelos agénticos sin infraestructura de centro de datos.
- Evaluación de flujos de razonamiento: investigadores pueden usar el modelo para estudiar el comportamiento de agentes con RL en tareas de planificación, gracias a su disponibilidad en formato GGUF y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: las cuantizaciones i1-IQ2 rondan los 18 GB, las i1-Q4_K_S unos 22 GB y las i1-Q5_K_S unos 23,9 GB (según los tamaños de archivo del repositorio). El modelo completo en safetensors requeriría aproximadamente 63 GB en FP16.
- GPU recomendadas: para cuantizaciones Q4/IQ4, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo; para cuantizaciones IQ2/IQ3, GPUs de 16-20 GB como RTX 4080 o A4000 podrían ser suficientes según el tamaño exacto. Para FP16, se requiere A100 80 GB o H100.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ2 a Q4 con GPUs de 16-24 GB; las cuantizaciones Q5 requieren 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python, text-generation-webui). No se documenta soporte nativo en vLLM o TGI para esta versión GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-DeepResearch (este) | ≈31,6 B totales (MoE) | no disponible | openmdw-1.1 | GGUF, safetensors | Especializado en deep research y agentes |
| Modelos MoE de ~30 B (por ejemplo, Mixtral 8x7B) | ≈46,7 B totales | 32k (típico) | Apache 2.0 | safetensors, GGUF | Generalista, sin entrenamiento específico en deep research |
| Modelos densos de ~7-8 B | 7-8 B | 8k-32k | variable | safetensors, GGUF | Menor capacidad, pero menor huella de memoria |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; cabe esperar sesgos derivados de los datos de entrenamiento del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo generativo; especialmente relevante en tareas de investigación donde puede fabricar fuentes o datos.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para inglés; no se recomienda su uso en castellano sin evaluación previa. La longitud de contexto no está documentada.
- Restricciones de licencia: la licencia openmdw-1.1 (etiquetada como "other") debe revisarse antes de uso comercial; no se garantiza compatibilidad con todos los casos de uso.
- Caveats para producción: las cuantizaciones de baja precisión (IQ1, IQ2) degradan significativamente la calidad; se recomienda Q4_K_S o superior para uso real. La versión GGUF no incluye necesariamente todas las capacidades del modelo base (por ejemplo, tool calling puede requerir plantillas específicas).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/mradermacher/Nemotron-3.5-Lightning-30B-A3B-DeepResearch-i1-GGUF
- Modelo base: https://huggingface.co/ScaleAI/Nemotron-3.5-Lightning-30B-A3B-DeepResearch
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Nemotron-3.5-Lightning-30B-A3B-DeepResearch-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Nemotron-3.5-Lightning-30B-A3B-DeepResearch-i1-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
