# mradermacher/Guardrail-Censor-8B-GGUF

## Resumen

Guardrail-Censor-8B-GGUF es una conversión a formato GGUF del modelo Guardrail-Censor-8B, desarrollado originalmente por cloud-ru-tech y cuantizado por mradermacher. Se trata de un modelo de 8 mil millones de parámetros orientado a tareas de moderación y filtrado de contenido (guardrails), es decir, a clasificar o censurar texto según criterios de seguridad predefinidos.

La relevancia de esta ficha radica en que el repositorio GGUF facilita el despliegue del modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles, algo que el formato original (presumiblemente safetensors) no permite de forma directa. La model card del repositorio es mínima: solo indica que se trata de cuantizaciones estáticas del modelo base y enumera los tipos de cuantización generados.

No se dispone de información publicada sobre arquitectura interna, datos de entrenamiento, licencia, idiomas soportados ni benchmarks en la documentación accesible. Cualquier dato no confirmado se marca como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, sin confirmar) |
| Parametros totales | 8B (según el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base probablemente en safetensors, sin confirmar |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base Guardrail-Censor-8B en la documentación disponible. El nombre sugiere un transformer de 8 mil millones de parámetros, pero no se confirma si emplea atención estándar, atención lineal, mezcla de expertos u otra variante. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado.

La única información técnica verificable en el repositorio es el proceso de cuantización: se generaron cuantizaciones estáticas (quantize_version 2) con cuantización de tensores de salida (output_tensor_quantised), a partir de una conversión de tipo hf (Hugging Face). Los archivos GGUF cubren un rango desde Q2_K hasta Q8_0, además de IQ4_XS, lo que permite elegir entre distintos compromisos de tamaño y calidad.

## Capacidades

- Moderación y filtrado de contenido: el propósito declarado por el nombre del modelo es actuar como guardrail o censor, clasificando o bloqueando texto según criterios de seguridad.
- Generación de texto: al ser un modelo de lenguaje de 8B, cabe esperar capacidades generativas básicas, aunque no están documentadas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Filtrado de contenido en plataformas de usuario: el modelo puede integrarse como capa de moderación previa a la publicación de comentarios o mensajes, clasificando entradas potencialmente dañinas antes de mostrarlas.
- Moderación de chatbots y asistentes: desplegado con llama.cpp, puede evaluar las respuestas generadas por otro modelo antes de enviarlas al usuario final, actuando como segunda barrera de seguridad.
- Cumplimiento normativo en entornos corporativos: uso como guardrail para bloquear contenido que infrinja políticas internas o requisitos regulatorios en flujos de texto automatizados.
- Preprocesado de datasets: filtrado de grandes corpus de texto para eliminar contenido no deseado antes de usarlos en entrenamiento o análisis.
- Despliegue en edge o entornos sin GPU dedicada: las cuantizaciones Q2_K a Q4_K permiten ejecutar el modelo en CPU o GPUs de consumo, útil para moderación local en dispositivos con recursos limitados.
- Prototipado rápido de pipelines de seguridad: gracias al formato GGUF y a herramientas como Ollama o llama.cpp, se puede integrar el modelo en un prototipo de moderación en pocos minutos sin infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q2_K, 4-5 GB con Q4_K_M, 6-7 GB con Q6_K y 8-9 GB con Q8_0 (estimaciones según el tamaño de los pesos de un modelo de 8B; no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamaño, un modelo de 8B cuantizado a Q4 encaja en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB); las cuantizaciones altas requieren al menos 8-10 GB de VRAM.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 8 GB o más de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base ni sobre alternativas directas de moderación con las que compararlo de forma rigurosa. Se indica "no disponible" para parámetros de rendimiento, contexto y licencia de los modelos comparables, ya que no se han publicado datos verificables en la documentación accesible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Guardrail-Censor-8B-GGUF | 8B | no disponible | no disponible | GGUF |
| Alternativas de moderación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de documentación: la model card no detalla arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para producción con garantías.
- Licencia desconocida: al no especificarse la licencia, no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor original (cloud-ru-tech) antes de desplegarlo en producción.
- Riesgo de alucinación: como modelo generativo de 8B, puede producir clasificaciones erróneas o contenido inventado, especialmente en cuantizaciones bajas como Q2_K o Q3_K.
- Degradación por cuantización: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad respecto a x-f16; para tareas de moderación crítica se recomienda Q4_K_M o superior.
- Sesgos: no disponible; no se ha publicado información sobre sesgos conocidos ni sobre el proceso de alineación.
- Limitaciones de contexto e idioma: no disponible.
- Fecha de creación futura: el repositorio figura creado en diciembre de 2026, lo que puede indicar metadatos erróneos o un artefacto de la plataforma; conviene verificarlo antes de confiar en el repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Guardrail-Censor-8B-GGUF
- Modelo base: https://huggingface.co/cloud-ru-tech/Guardrail-Censor-8B
