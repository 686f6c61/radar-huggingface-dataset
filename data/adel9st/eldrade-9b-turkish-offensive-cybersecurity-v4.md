# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v4

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v4 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario Adel9st, orientado a tareas de ciberseguridad ofensiva y auditoría de código en turco e inglés. El modelo parte de la arquitectura Qwen3.5, un transformer denso de 9.409.813.744 parámetros, y hereda las capacidades multimodales (image-text-to-text) del modelo base, además de las funciones de razonamiento con etiquetas think y tool calling.

El modelo se presenta como una herramienta para red team, pentesting y revisión de seguridad de código, con especial énfasis en el idioma turco. Emplea la licencia Apache 2.0 y se distribuye en formatos safetensors y GGUF, lo que facilita su despliegue tanto en entornos de servidor como en local mediante Ollama. El acceso está restringido (gated) en Hugging Face, por lo que es necesario aceptar las condiciones de uso antes de descargarlo.

La relevancia de este modelo radica en su especialización vertical: frente a modelos generalistas, ofrece un ajuste orientado a dominios de seguridad ofensiva y a la lengua turca, un nicho poco cubierto por los grandes modelos comerciales. No obstante, la ausencia de documentación técnica detallada y de resultados de benchmarks publicados limita la evaluación objetiva de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); safetensors en precision completa |
| Idiomas soportados | Inglés (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parámetros. La arquitectura concreta del modelo base (número de capas, dimensiones ocultas, mecanismo de atención) no se detalla en la información proporcionada. El ajuste fino se ha realizado sobre este modelo base, incorporando las capacidades multimodales de tipo image-text-to-text que el pipeline declara, así como las funciones de razonamiento con etiquetas think y tool calling.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni sobre si se emplearon técnicas de RLHF, DPO o supervisión específica. Tampoco se documentan innovaciones técnicas propias del ajuste. Los tags del repositorio indican compatibilidad con endpoints y con Ollama, lo que sugiere que el autor ha preparado el modelo para su despliegue en infraestructuras estándar.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento explícito mediante etiquetas think (modo thinking).
- Tool calling y function calling, según los tags del repositorio.
- Capacidades multimodales image-text-to-text heredadas del modelo base.
- Especialización en ciberseguridad ofensiva: red team, pentesting y auditoría de código.
- Soporte bilingüe en inglés y turco, con énfasis en terminología de seguridad en turco.
- Capacidad de razonamiento multi-paso orientada a agentes.
- Generación de código y análisis de vulnerabilidades en el contexto de seguridad.

## Casos de uso

- Auditoría de código de seguridad: el modelo puede revisar fragmentos de código en busca de vulnerabilidades comunes (inyección, desbordamientos, mala gestión de secretos) y proponer correcciones, aprovechando su ajuste específico en code-audit.
- Red team asistido: sirve como apoyo en la planificación de pruebas de penetración, generando hipótesis de ataque y vectores de explotación sobre entornos controlados y con autorización expresa.
- Formación en ciberseguridad en turco: permite generar material didáctico, explicaciones y ejercicios prácticos en turco sobre técnicas ofensivas, un idioma con escasa cobertura en herramientas de seguridad.
- Análisis de informes y logs: con su capacidad de contexto conversacional, puede resumir y correlacionar hallazgos de escaneos y registros para priorizar incidentes.
- Asistente de pentesting con tool calling: integrado en un agente que invoca herramientas de reconocimiento y explotación, el modelo puede orquestar pasos multi-paso y razonar sobre los resultados.
- Generación de scripts de automatización: puede producir scripts de reconocimiento y explotación en Python o Bash para entornos de laboratorio, con explicaciones en inglés o turco.
- Soporte a equipos SOC: ayuda a redactar y clasificar alertas y a traducir hallazgos técnicos entre inglés y turco para equipos bilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 19-20 GB solo para los pesos, más overhead de activaciones; se recomienda al menos 24 GB.
- VRAM estimada en cuantización GGUF Q4: en torno a 6-7 GB, apta para GPUs de consumo.
- VRAM estimada en cuantización GGUF Q8: en torno a 10-11 GB.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16-24 GB) para cuantizaciones Q8.
- Cabe en GPU de consumo: sí, mediante GGUF Q4/Q5 en GPUs con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, etc.).
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp, Ollama (tag explícito en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v4 | 9,4 B | No disponible | Ciberseguridad ofensiva, turco | Apache 2.0 | Gated |
| Qwen/Qwen3.5-9B (base) | 9,4 B | No disponible | Generalista, multimodal | Apache 2.0 | Abierto |
| Modelos generalistas de ~9B (p. ej. Llama 3.1 8B) | ~8 B | 128 K (referencia) | Generalista | Licencia propia | Abierto con condiciones |

La comparativa directa con alternativas especializadas en ciberseguridad no está disponible en la información proporcionada; el modelo base Qwen3.5-9B es la referencia más fiable para evaluar la ganancia del ajuste.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo generativo, puede inventar vulnerabilidades, comandos o referencias CVE inexistentes; requiere validación humana.
- Uso dual: la especialización en seguridad ofensiva implica riesgo de uso malintencionado; debe emplearse únicamente en entornos autorizados y con fines legítimos.
- Idiomas limitados a inglés y turco; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada, lo que impide planificar tareas de análisis de código extenso con garantías.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a alternativas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad legal del uso recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
