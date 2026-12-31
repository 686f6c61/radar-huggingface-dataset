# Lythri/Lythri-Wink-2B-Thinking

## Resumen

Lythri-Wink-2B-Thinking es un modelo de lenguaje de 2,52 mil millones de parametros (con 1,48B activos) desarrollado por Lythri como parte de la familia Lythri 2.0. Es un ajuste fino (variant Thinking) del modelo base Lythri-Wink-2B-pt, disenado especificamente para conversacion en dispositivo (on-device) y apoyo emocional. Su principal innovacion frente a la version original es la inclusion de un breve paso de razonamiento previo a cada respuesta: antes de contestar, el modelo analiza como podria sentirse el usuario y que tono seria el adecuado.

El modelo emplea una arquitectura de tipo Mixture of Experts (MoE), dado que distingue entre parametros totales (2,52B) y parametros activos (1,48B). Esta optimizacion busca reducir el coste computacional por token, con el objetivo de hacer viable la inferencia local en dispositivos con recursos limitados. Funciona como un modelo de texto a texto dentro del pipeline de text-generation, aunque las etiquetas de Hugging Face indican capacidad image-text-to-text heredada del backbone gemma4.

Su relevancia actual reside en la combinacion de una licencia permisiva (Apache 2.0), un tamano compacto que permite ejecucion en hardware de consumo, y una especializacion en conversacion empatica y soporte emocional que lo diferencia de los modelos generalistas de su misma escala. El repositorio ocupa 5,1 GB y ha recibido 184 descargas y 6 likes desde su publicacion el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), probablemente basada en Gemma (etiqueta gemma4) |
| Parametros totales | 2,52B (2.522.816.159 segun metadatos del Hub) |
| Parametros activos | 1,48B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (el modelo se distribuye en safetensors; no se mencionan cuantizaciones oficiales) |
| Idiomas soportados | no disponibles (el autor indica que el idioma se puede configurar mediante el system prompt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) con 2,52B de parametros totales y 1,48B activos, lo que implica que solo una fraccion de los parametros participa en el calculo de cada token. La etiqueta gemma4 en Hugging Face y el pipeline image-text-to-text sugieren que el backbone procede de la familia Gemma, aunque no se detalla en la informacion proporcionada. El modelo se deriva mediante ajuste fino de Lythri-Wink-2B-pt, y esta variante Thinking anade un paso de razonamiento interno (marcado con etiquetas think) antes de generar la respuesta visible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor destaca que el modelo ha sido optimizado para entender el estado emocional del usuario y adaptar el tono de respuesta, asi como para mantener conversaciones multi-turno usando el historial previo de usuario y asistente. Tambien se especifica que la personalidad, el tono y el idioma se pueden controlar mediante el mensaje de sistema (system prompt).

## Capacidades

- Generacion de texto conversacional con soporte de system prompt para definir personalidad, tono e idioma.
- Modo de razonamiento previo a la respuesta (etiquetas think) orientado a comprension emocional: analiza el estado del usuario antes de contestar.
- Conversaciones multi-turno que incorporan el historial de usuario y asistente.
- Soporte de apoyo emocional y compania (emotional-support, companion), con enfasis en empatia y tono adecuado.
- Escritura creativa (creative-writing) segun las etiquetas del modelo.
- Inferencia en dispositivo (on-device) gracias al bajo numero de parametros activos.
- Capacidad heredada image-text-to-text segun la etiqueta del pipeline, aunque no se documenta su uso en la model card.
- No se mencionan capacidades de tool calling, function calling, agentes, vision operativa ni audio en la informacion disponible.

## Casos de uso

- Companero conversacional en dispositivo: el modelo usa 1,48B de parametros activos y un formato compacto (5,1 GB en precisión completa) para ejecutarse localmente en moviles, portatiles o PCs sin depender de la nube, manteniendo la privacidad de conversaciones sensibles.
- Apoyo emocional en aplicaciones de bienestar mental: el paso de razonamiento previo permite evaluar el estado emocional del usuario y ajustar el tono de la respuesta, algo que los modelos generalistas no priorizan.
- Atencion al cliente empatica: con soporte de system prompt y multi-turno, se puede configurar el tono y la personalidad del asistente para gestionar conversaciones de soporte de forma consistente.
- Escritura creativa asistida: las etiquetas de creative-writing y la capacidad de ajustar tono via system prompt permiten generar relatos, poemas o mensajes personalizados con un estilo definido.
- Aplicaciones multilingues configurables: aunque los idiomas no estan listados, el autor indica que el idioma se controla desde el system prompt, lo que facilita crear asistentes en distintos idiomas para mercados locales.
- Prototipado rapido en investigacion: al ser un modelo de 2,52B con licencia Apache 2.0, es adecuado para experimentar con tecnicas de razonamiento en modelos pequenos (thinking mode) y evaluar el impacto en tareas sociales.
- Integracion en asistentes de chat embebidos: su pipeline de text-generation y su tamano permiten desplegar chatbots en aplicaciones de escritorio o web con recursos moderados usando transformers.

## Benchmarks y rendimiento

| Benchmark | Lythri-Wink-2B | Lythri-Wink-2B-Thinking |
|---|---|---|
| MMLU | 39,32 | 38,75 |
| ARC-C | 41,13 | 41,72 |
| HellaSwag | 58,65 | 57,79 |
| SocialIQA | 45,24 | 37,67 |
| GPQA Diamond | 23,23 | 28,79 |
| GSM8K | 13,04 | 14,94 |
| HumanEval | 7,93 | 8,54 |
| IFEval | 23,48 | 22,74 |

Los datos provienen de la model card; el autor advierte que las configuraciones de evaluacion difieren entre modelos. En general, el ajuste Thinking mejora en ARC-C, GPQA Diamond, GSM8K y HumanEval, mientras que empeora en MMLU, HellaSwag, SocialIQA e IFEval. No se han publicado comparativas con otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 con 2,52B de parametros totales, el peso completo ocupa aproximadamente 5 GB; con cuantizacion a 8 bits, en torno a 2,5-3 GB; con cuantizacion a 4 bits, aproximadamente 1,5 GB (estimacion basada en el tamano, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40 para servidores; RTX 4090, RTX 4080 o RTX 3090 para estaciones de trabajo.
- GPU de consumo: cabe en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) con cuantizacion de 4 u 8 bits; en bfloat16 completo se recomienda un minimo de 8 GB.
- Opciones de despliegue: transformers (como se muestra en la model card), y previsiblemente vLLM, llama.cpp y Ollama mediante conversion a GGUF, aunque el autor no confirma estos backends.
- Latencia y throughput: no disponibles; el autor no publica estimaciones.

## Comparativa con modelos similares

No se dispone de datos en la informacion proporcionada para establecer una comparativa cuantitativa fiable con modelos de la misma categoria (apoyo emocional o conversacional en dispositivo). El modelo mas directamente comparable es su version no-Thinking, Lythri-Wink-2B, cuyos resultados se incluyen en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lythri-Wink-2B-Thinking | 2,52B totales / 1,48B activos | no disponible | Apache 2.0 | Hugging Face |
| Lythri-Wink-2B | no disponible | no disponible | Apache 2.0 (deducido) | Hugging Face |
| Otros modelos de la misma escala o tarea | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados en conocimiento general (MMLU 38,75) y matematicas (GSM8K 14,94) son bajos en comparacion con modelos generalistas de escala similar, lo que limita su uso en tareas de razonamiento complejo o precision.
- El benchmark SocialIQA cae de 45,24 a 37,67 en la version Thinking, lo que sugiere que el paso adicional de razonamiento puede degradar el rendimiento en comprension social en algunos contextos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al ser un modelo especializado en conversacion y con conocimiento limitado, debe evitarse su uso como fuente de datos factuales sin verificacion.
- Idiomas soportados no disponibles: el autor indica que el idioma se controla via system prompt, pero no detalla el rendimiento real en castellano u otros idiomas; conviene validar antes de usarlo en produccion multilingue.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas sin documentacion oficial.
- El paso de razonamiento puede truncarse si no se ajusta max_new_tokens; la model card indica explicitamente que hay que aumentar max_new_tokens si el razonamiento se interrumpe.
- El modelo esta orientado a apoyo emocional y compania; no sustituye a profesionales de la salud mental y su uso requiere advertencias claras al usuario final.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones relevantes para produccion mas alla del aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Lythri/Lythri-Wink-2B-Thinking
- Modelo base relacionado: https://huggingface.co/Lythri/Lythri-Wink-2B
- Modelo parent: https://huggingface.co/Lythri/Lythri-Wink-2B-pt
- Perfil de Lythri en Hugging Face: https://huggingface.co/Lythri
- ModelScope: https://www.modelscope.cn/profile/Spike8086
- Informe tecnico (Zenodo): https://zenodo.org/records/23179312
- Banner del modelo: https://huggingface.co/spaces/Lythri/README/resolve/main/Banner_flat.png
