# Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v5

## Resumen

Eldrade-9B-Turkish-Offensive-Cybersecurity-v5 es un modelo de lenguaje de 9.000 millones de parámetros derivado mediante ajuste fino de Qwen/Qwen3.5-9B, publicado por el usuario Adel9st en Hugging Face. Está orientado a tareas de ciberseguridad ofensiva (red team, pentesting, auditoría de código) con especial énfasis en el idioma turco, aunque la model card declara soporte también para inglés. El modelo se distribuye bajo licencia Apache 2.0 y con acceso restringido (gated), lo que exige aceptar condiciones en la plataforma antes de la descarga.

La relevancia de esta ficha radica en su nicho: se trata de un ajuste especializado en seguridad ofensiva sobre una base Qwen 3.5, con soporte declarado de razonamiento (etiquetas think), tool calling y despliegue mediante GGUF/Ollama. No obstante, la información pública disponible es muy escasa (4 descargas, 0 likes, sin benchmarks ni detalles de entrenamiento), por lo que muchos apartados de esta ficha quedan marcados como "no disponible".

El repositorio ocupa 25,3 GB e incluye pesos en safetensors y GGUF, además de la arquitectura qwen3_5 y el pipeline image-text-to-text declarado en los metadatos, lo que sugiere capacidades multimodales heredadas de la base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 9B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas); safetensors en precisión original no confirmada |
| Idiomas soportados | Inglés (en) y turco (tr), según tags; la fila de idiomas de la model card figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino de Qwen/Qwen3.5-9B, un transformer de la familia Qwen 3.5 con 9.000 millones de parámetros. Los metadatos incluyen el tag `image-text-to-text`, lo que indica que la base soporta entrada de imagen y texto, aunque no se detalla si el ajuste fino conserva o degrada esas capacidades multimodales. El pipeline declarado es `text-generation`.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste. Los tags mencionan "reasoning", "thinking" y "tool-calling", lo que sugiere que el ajuste preserva o refuerza el modo de razonamiento con etiquetas think de la base Qwen 3.5, pero no hay documentación técnica que lo confirme. Tampoco se detalla el proceso de cuantización a GGUF ni qué herramienta se empleó.

## Capacidades

- Generación de texto conversacional en inglés y turco.
- Razonamiento explícito mediante etiquetas think (modo thinking declarado en tags).
- Soporte de tool calling / function calling (declarado en tags).
- Capacidades de ciberseguridad ofensiva: red team, pentesting y auditoría de código (según tags y nombre del modelo).
- Posible soporte multimodal imagen-texto heredado de la base Qwen 3.5 (tag `image-text-to-text`), sin confirmación detallada.
- Compatibilidad con endpoints y despliegue en Ollama (tags `endpoints_compatible`, `ollama`).
- No se documentan capacidades de agentes multi-paso, audio ni otras modalidades.

## Casos de uso

- Auditoría de código en entornos controlados: el modelo puede analizar fragmentos de código en busca de vulnerabilidades comunes (inyección, desbordamientos, malas prácticas de autenticación) y proponer mitigaciones, aprovechando su ajuste específico en code-audit.
- Ejercicios de red team en laboratorios autorizados: generación de hipótesis de ataque, enumeración de superficies y redacción de informes de hallazgos en turco o inglés, siempre dentro de un marco de pruebas con permiso explícito.
- Formación y concienciación en seguridad: creación de escenarios simulados y explicaciones didácticas de vectores de ataque para equipos de seguridad en organizaciones turcohablantes.
- Asistencia en pentesting con tool calling: integración del modelo en un pipeline que invoque herramientas externas (escáneres, analizadores) mediante function calling para orquestar tareas repetitivas de reconocimiento.
- Soporte bilingüe para equipos de seguridad: traducción y adaptación de informes técnicos entre turco e inglés, un nicho poco cubierto por modelos generalistas.
- Despliegue local con Ollama en estaciones de trabajo de analistas: al distribuirse en GGUF y con acceso restringido, permite ejecución en máquinas con GPU de consumo para tareas de análisis sin enviar datos sensibles a la nube.
- Generación de reglas y firmas de detección: redacción de expresiones regulares, reglas YARA o consultas de detección a partir de descripciones de amenazas, aprovechando el conocimiento de dominio del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa para un modelo de 9B, la inferencia en FP16 requeriría del orden de 18-20 GB de VRAM, y en cuantizaciones GGUF de 4-5 bits podría situarse en torno a 6-8 GB, pero estos valores son estimaciones generales y no datos publicados del modelo.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar funcionamiento en GPUs de consumo como RTX 3090/4090 con cuantización, y en A100/H100 sin cuantizar, pero no hay confirmación oficial.
- Cabe en consumer GPU: probablemente sí con cuantización GGUF, sin datos verificados.
- Opciones de despliegue: Ollama (tag explícito), transformers (librería declarada), GGUF para llama.cpp y compatibilidad con endpoints. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eldrade-9B-Turkish-Offensive-Cybersecurity-v5 | 9B | No disponible | Ciberseguridad ofensiva, turco/inglés | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Generalista multimodal | Apache 2.0 (según base) | Pública en Hugging Face |
| Modelos de seguridad ofensiva de 7-9B (p. ej. ajustes sobre Llama/Mistral) | 7-9B | Variable | Red team / pentesting | Variable | Variable |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados de Eldrade ni datos de rendimiento frente a la base Qwen 3.5-9B. La principal diferencia frente a la base es el ajuste de dominio en seguridad ofensiva y el énfasis en turco; frente a otros ajustes de seguridad, destaca el soporte bilingüe turco-inglés y la distribución en GGUF para Ollama.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo LLM de 9B, puede inventar vulnerabilidades, comandos o referencias CVE inexistentes; toda salida debe verificarse manualmente.
- Sesgos conocidos: no documentados; al estar ajustado en un dominio ofensivo y en turco, el sesgo de dominio puede reducir el rendimiento en tareas generalistas.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; el soporte se limita a inglés y turco según los tags, sin evaluación de calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y el uso para ciberseguridad ofensiva debe cumplir la legislación aplicable; el autor no ofrece garantías sobre uso indebido.
- Caveats para producción: sin benchmarks ni documentación de entrenamiento, no es recomendable desplegarlo en producción sin evaluación propia; el número de descargas (4) y la ausencia de validación comunitaria indican un modelo sin madurez contrastada.
- Riesgo de doble uso: el ajuste ofensivo puede facilitar actividades ilícitas si se usa sin autorización; se recomienda restringir su despliegue a entornos controlados.
- La información sobre cuantizaciones GGUF concretas y requisitos de hardware no está disponible, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-9B-Turkish-Offensive-Cybersecurity-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
