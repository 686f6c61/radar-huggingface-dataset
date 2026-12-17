# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v2-test

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v2-test es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario Adel9st en Hugging Face. El modelo está orientado a tareas de ciberseguridad ofensiva (red team, pentesting, auditoría de código) con soporte específico para turco e inglés, según las etiquetas declaradas en la model card. Se distribuye en formatos safetensors y GGUF, con pipeline de text-generation e image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

El modelo incorpora etiquetas declaradas de razonamiento (thinking), tool calling y uso conversacional, además de estar preparado para despliegue con Ollama y endpoints compatibles. Su relevancia radica en ser un ajuste especializado en un nicho concreto (seguridad ofensiva en turco) sobre una arquitectura reciente de Qwen, aunque la información pública disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face.

El tamaño del repositorio es de 25,3 GB, coherente con un modelo de ~9B parámetros distribuido en múltiples formatos de cuantización. No se dispone de detalles sobre el dataset de entrenamiento, el proceso de ajuste ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles específicos no disponibles) |
| Parámetros totales | ~9B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (cuantizaciones específicas no disponibles); safetensors en precisión completa |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-9B, por lo que hereda la arquitectura transformer del modelo base. Las etiquetas incluyen `qwen3_5`, `image-text-to-text` y `text-generation`, lo que indica que el modelo base soporta entrada multimodal (texto e imagen) además de generación de texto pura. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF, DPO u otras.

Las etiquetas `reasoning`, `thinking` y `tool-calling` sugieren que el ajuste preserva o refuerza las capacidades de razonamiento extendido y llamada a herramientas del modelo base. El modelo está orientado a dominios de ciberseguridad ofensiva (red-team, pentesting, auditoría de código), pero no se han publicado detalles sobre el corpus utilizado para el ajuste ni sobre metodologías de evaluación. La etiqueta `moonbringer` y `eldrade` parecen referirse a la identidad del proyecto o del autor.

## Capacidades

- Generación de texto conversacional en inglés y turco.
- Razonamiento extendido con modo de pensamiento (etiquetas think declaradas en las tags).
- Soporte de tool calling / function calling.
- Capacidades multimodales de entrada (image-text-to-text) heredadas del modelo base Qwen3.5.
- Especialización declarada en ciberseguridad ofensiva: red team, pentesting y auditoría de código.
- Compatibilidad con despliegue vía Ollama y endpoints compatibles con la API de Hugging Face.
- Capacidades multilingües limitadas a inglés y turco según las etiquetas.

## Casos de uso

- Auditoría de código de seguridad: el modelo puede analizar fragmentos de código en busca de vulnerabilidades (inyección, desbordamientos, malas prácticas) y generar informes en turco o inglés, aprovechando su ajuste específico en auditoría de código.
- Asistencia en pruebas de penetración: puede generar payloads, explicar técnicas de explotación en entornos controlados y ayudar a redactar informes de pentesting, gracias a su orientación declarada a red-team.
- Formación y concienciación en ciberseguridad: útil para generar escenarios de ataque simulados y explicaciones didácticas en turco para equipos de seguridad locales.
- Automatización de triaje de alertas: con soporte de tool calling, puede integrarse en pipelines que consulten APIs de SIEM o escáneres y resuman hallazgos.
- Análisis de documentación técnica de seguridad: el modelo puede resumir y traducir documentación entre inglés y turco, aprovechando su soporte bilingüe.
- Generación de scripts de automatización ofensiva en entornos de laboratorio: útil para crear scripts de reconocimiento o explotación en CTFs y entornos aislados.
- Despliegue local con Ollama: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo para tareas de análisis de seguridad sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de ~9B parámetros, las estimaciones habituales serían aproximadamente 18-20 GB en FP16, 10-12 GB en cuantización de 8 bits y 5-7 GB en cuantización de 4 bits, pero estos valores son estimaciones genéricas y no provienen de la model card.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar compatibilidad con GPUs de 24 GB (RTX 3090/4090) en cuantizaciones de 4-8 bits, y con A100/H100 para precisión completa, pero no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantización GGUF de 4 bits, aunque no está confirmado.
- Opciones de despliegue: Ollama (etiqueta declarada), endpoints compatibles con la API de Hugging Face, transformers (librería declarada). vLLM, llama.cpp y TGI no están confirmados explícitamente, aunque GGUF sugiere compatibilidad con llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v2-test | ~9B | no disponible | Apache 2.0 | Gated en HF |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | no disponible | Apache 2.0 | Público en HF |
| Otros fine-tunes de ciberseguridad de ~9B | no disponible | no disponible | variable | variable |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información incorrecta sobre vulnerabilidades, exploits o procedimientos de seguridad; es imprescindible validar sus salidas.
- Uso dual: el ajuste en ciberseguridad ofensiva puede facilitar usos maliciosos; debe emplearse únicamente en entornos autorizados y con supervisión.
- Idiomas limitados a inglés y turco; no hay evidencia de soporte para castellano u otros idiomas.
- Longitud de contexto no documentada; no se puede garantizar el manejo de contextos largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto reciente y sin validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero el uso en seguridad ofensiva debe cumplir la legislación aplicable.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v2-test
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
