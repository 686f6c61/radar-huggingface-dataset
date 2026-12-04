# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v1-pilot

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v1-pilot es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Adel9st y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en ciberseguridad ofensiva (red team, pentesting) con un enfoque particular en el idioma turco, aunque también declara soporte para inglés. Se distribuye como un modelo multimodal de tipo image-text-to-text, lo que indica que hereda capacidades de visión del modelo base Qwen3.5.

Con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones) y un tamaño de repositorio de 24,5 GB, el modelo se presenta en formatos safetensors y GGUF, lo que facilita su despliegue tanto en entornos de transformers como en soluciones locales tipo Ollama o llama.cpp. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de poder descargarlo.

La relevancia de este modelo radica en su especialización vertical: frente a modelos generalistas, ofrece un ajuste orientado a tareas de seguridad ofensiva con soporte para razonamiento explícito (etiquetas think) y compatibilidad con endpoints. No obstante, se trata de una versión piloto (v1-pilot) con un número muy reducido de descargas (2) y sin likes, lo que sugiere un proyecto incipiente y sin validación comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun tags qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluido en el repo); otras no disponibles |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-9B, un transformer de aproximadamente 9,4 mil millones de parámetros. Los tags indican la presencia de las etiquetas qwen3_5 y moonbringer, además de capacidades multimodales (image-text-to-text), lo que sugiere que hereda la torre de visión del modelo base Qwen3.5. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF, DPO o SFT supervisado.

El ajuste está orientado a dominios de ciberseguridad ofensiva y al idioma turco, e incluye soporte para razonamiento explícito mediante etiquetas think. No se han publicado detalles técnicos sobre la metodología de entrenamiento, el dataset utilizado ni innovaciones arquitectónicas específicas más allá de las heredadas del modelo base. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional en inglés y turco.
- Razonamiento explícito mediante etiquetas think (modo thinking).
- Capacidades multimodales de imagen a texto (image-text-to-text), heredadas del modelo base.
- Especialización en ciberseguridad ofensiva: red team, pentesting y seguridad ofensiva.
- Soporte declarado para despliegue compatible con endpoints (endpoints_compatible).
- Compatibilidad con Ollama y formatos GGUF para inferencia local.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking sugiere capacidad de razonamiento.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Auditorías de seguridad ofensiva asistidas: el modelo puede generar hipótesis de ataque, vectores de explotación y planes de pentesting en turco e inglés, aprovechando su ajuste específico en dominio de red team.
- Formación y concienciación en ciberseguridad: útil para generar escenarios de simulación de ataques y explicaciones técnicas en turco, un idioma con menor cobertura en modelos generalistas.
- Redacción de informes de pentesting: puede estructurar hallazgos, clasificar vulnerabilidades y proponer mitigaciones en turco, agilizando la documentación de engagements.
- Análisis de capturas de pantalla o interfaces: gracias a su capacidad image-text-to-text, puede interpretar imágenes de paneles, consolas o configuraciones y describir posibles debilidades.
- Asistente de laboratorio CTF: con modo thinking, puede razonar paso a paso sobre retos de captura de la bandera, proponiendo enfoques y comandos.
- Despliegue local en entornos aislados: al ofrecer GGUF y compatibilidad con Ollama, puede ejecutarse en máquinas sin conexión, algo crítico en laboratorios de seguridad con requisitos de confidencialidad.
- Traducción técnica EN-TR en contexto de seguridad: puede ayudar a equipos turcos a consumir documentación técnica de seguridad en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 18-19 GB (9,4 mil millones de parámetros × 2 bytes), más overhead de contexto y visión.
- VRAM estimada en cuantización 8 bits: en torno a 10-11 GB.
- VRAM estimada en cuantización 4 bits (GGUF Q4): aproximadamente 5-6 GB, más overhead.
- GPU recomendadas para FP16: A100 40GB, H100, L40S, RTX A6000.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 ajustado o en cuantizaciones de 8 y 4 bits; en RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB solo con cuantización 4 bits.
- Opciones de despliegue: transformers, llama.cpp, Ollama (tag ollama presente), y endpoints compatibles.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v1-pilot | 9,4B | no disponible | Apache 2.0 | Ciberseguridad ofensiva, turco | Gated, 2 descargas |
| Qwen/Qwen3.5-9B (base) | ~9,4B | no disponible | no disponible en la ficha | Generalista multimodal | Publico |
| Modelos generalistas de ~9B (p. ej., familia Llama o Mistral) | 7-9B | variable | variable | Generalista | Publicos |

La comparativa cuantitativa con benchmarks no está disponible. Frente al modelo base Qwen3.5-9B, Eldrade añade especialización en ciberseguridad ofensiva y turco, pero carece de validación comunitaria y de métricas publicadas. No se dispone de datos para comparar rendimiento con alternativas especializadas en seguridad.

## Limitaciones y advertencias

- Modelo en fase piloto (v1-pilot) con solo 2 descargas y 0 likes: sin validación comunitaria ni evidencia de calidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su distribución.
- Especialización en ciberseguridad ofensiva: riesgo de uso dual y de generación de contenido que facilite actividades maliciosas; debe usarse en contextos autorizados.
- Idiomas limitados a inglés y turco; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Riesgo de alucinación inherente a los modelos de 9B, especialmente en dominios técnicos especializados; requiere verificación humana.
- Sin benchmarks publicados: imposible evaluar su rendimiento real frente al modelo base o alternativas.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la naturaleza del dominio aconsejan revisar las condiciones de uso antes de desplegarlo en producción.
- No se documentan sesgos conocidos; se recomienda evaluar sesgos lingüísticos y de dominio antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v1-pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
