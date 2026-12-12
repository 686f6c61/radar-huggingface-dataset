# namuguru/graft-maple-1b

## Resumen

`namuguru/graft-maple-1b` es un artefacto de investigación publicado en Hugging Face por el usuario namuguru bajo el paraguas de un proyecto de interpretabilidad mecanicista. Por sus etiquetas (`crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`) y por el dataset asociado `namuguru/canopy-crosscoder`, no se trata de un modelo de lenguaje generativo al uso, sino de un crosscoder (un tipo de sparse autoencoder entrenado sobre las activaciones de dos o más modelos) orientado al estudio de la dinámica de entrenamiento y de la alineación de representaciones entre modelos. El sufijo "1b" sugiere que las activaciones analizadas provienen de un modelo de aproximadamente mil millones de parámetros, aunque el repositorio no lo confirma explícitamente.

El repositorio ocupa 4,8 GB y está sujeto a acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo. No incluye pipeline declarado, no especifica idiomas y la licencia figura como "other", sin que la model card proporcione el texto concreto. La información pública disponible es muy escasa: no hay descripción de arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso más allá de las etiquetas.

Por tanto, esta ficha debe leerse como una evaluación de un componente de investigación para interpretabilidad, no de un modelo desplegable en producción. Cualquier uso que requiera generación de texto, razonamiento o tool calling queda fuera del alcance de este artefacto tal y como está documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas; no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (texto no especificado en la información disponible) |
| Formato de pesos | no disponible (repo de 4,8 GB; formato concreto no indicado) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican que se trata de un crosscoder, es decir, un sparse autoencoder entrenado de forma conjunta sobre las activaciones internas de varios modelos (o de varias checkpoints de un mismo modelo) para descubrir features latentes compartidas y específicas. El objetivo declarado por las etiquetas `interpretability` y `training-dynamics` apunta a estudiar cómo evolucionan esas features a lo largo del entrenamiento o cómo se alinean entre modelos distintos. El dataset asociado, `namuguru/canopy-crosscoder`, sería presumiblemente el corpus de activaciones o metadatos usado para el entrenamiento, aunque no se detalla su composición, número de tokens ni método de recolección.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (irrelevante en un SAE) ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. Tampoco se documenta la tasa de sparsity, el tamaño del diccionario de features, la función de pérdida ni la métrica de reconstrucción empleada, que son los parámetros críticos en cualquier sparse autoencoder. Todo ello debe considerarse no disponible.

## Capacidades

- Extracción de features latentes: el artefacto está diseñado para analizar representaciones internas, no para generar texto.
- Estudio de dinámica de entrenamiento: las etiquetas sugieren que permite comparar features entre checkpoints o entre modelos.
- Análisis de alineación entre modelos: propio de un crosscoder entrenado sobre activaciones de más de un modelo.
- No soporta tool calling ni function calling: no es un modelo de chat ni un agente.
- No soporta razonamiento multi-paso ni modo thinking: no hay evidencia de ello en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el crosscoder para descomponer las activaciones de un modelo de ~1B en features interpretables y estudiar qué conceptos codifica cada dirección latente.
- Análisis de dinámica de entrenamiento: comparar las features extraídas en distintas checkpoints para identificar cuándo emerge una capacidad concreta (por ejemplo, aritmética o sintaxis) durante el preentrenamiento.
- Detección de features compartidas entre modelos: emplear el crosscoder para localizar representaciones comunes entre dos modelos de la misma familia y evaluar su transferibilidad.
- Auditoría de sesgos y seguridad: inspeccionar features asociadas a conceptos sensibles y medir su activación ante distintos inputs, como paso previo a técnicas de steering o edición de modelos.
- Supervisión de modelos en producción: monitorizar la activación de features conocidas para detectar comportamientos anómalos o derivas de representación a lo largo del tiempo.
- Docencia y divulgación: utilizar el artefacto como ejemplo práctico de cómo se entrena y evalúa un crosscoder en un curso de interpretabilidad.
- Reproducción de experimentos: servir de base para replicar los resultados del proyecto Canopy si se acepta la licencia y se accede al dataset asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo pesa 4,8 GB, por lo que la inferencia o el análisis requerirían al menos una GPU con esa capacidad de memoria más overhead, dependiendo del formato de pesos.
- GPU recomendadas: no disponibles; para un artefacto de este tamaño, una RTX 4090 (24 GB) o una A100 (40/80 GB) serían suficientes en principio, pero no hay confirmación.
- ¿Cabe en GPU consumer? Probablemente sí en GPUs con 8-24 GB, pero no está verificado.
- Opciones de despliegue: no documentadas; al no ser un modelo generativo, herramientas como vLLM, llama.cpp, Ollama o TGI no aplican directamente. El uso esperado sería mediante scripts de PyTorch o librerías de interpretabilidad (TransformerLens, SAELens), aunque no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen crosscoders públicos directamente comparables con la información proporcionada, y las alternativas habituales (SAEs por capa de Anthropic, Gemma Scope, etc.) no se han podido verificar contra este artefacto concreto.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga; no es de uso libre inmediato.
- Licencia "other" sin texto: no se puede confirmar si el uso comercial está permitido; hay que revisar las condiciones del gate antes de cualquier uso en producción.
- Documentación mínima: sin model card detallada, sin instrucciones de uso, sin métricas de reconstrucción ni de sparsity; el riesgo de malinterpretar el artefacto es alto.
- No es un modelo generativo: no debe evaluarse con benchmarks de LLM (MMLU, HumanEval, GSM8K) ni usarse para tareas de texto.
- Riesgo de sobreinterpretación: las features de un SAE no siempre son monosemánticas ni causalmente relevantes; los hallazgos requieren validación con intervenciones (steering, ablations).
- Sesgos heredados: cualquier sesgo presente en las activaciones del modelo subyacente se reflejará en las features extraídas.
- Sin garantías de mantenimiento: 0 descargas y 0 likes en el momento de la consulta; proyecto de investigación sin soporte comunitario aparente.
- Idiomas y contexto: no disponibles, lo que impide planificar su uso en escenarios multilingües o de contexto largo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-maple-1b
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
