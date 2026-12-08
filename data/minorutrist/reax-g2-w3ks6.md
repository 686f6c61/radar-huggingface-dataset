# minorutrist/reax-g2-w3ks6

## Resumen

Reax G2 W3KS6 es un modelo de lenguaje publicado por el usuario minorutrist en Hugging Face bajo licencia Apache 2.0. Se distribuye en formato safetensors con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones) y un tamaño de repositorio de 62,6 GB, lo que es coherente con pesos en precisión de 16 bits. El tag `gemma4` sugiere que deriva de la familia Gemma 4 de Google, aunque la model card no está disponible en la información proporcionada y no se confirma dicha filiación.

El modelo está marcado como restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo. No consta información sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni idiomas soportados. Tampoco se han publicado resultados de benchmarks ni demos.

Su relevancia actual es limitada: se trata de un artefacto sin documentación técnica, con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026. Cualquier evaluación seria requiere inspeccionar los archivos del repositorio y la model card una vez concedido el acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4`, sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. El tag `gemma4` apunta a una posible base de la familia Gemma 4, que en sus versiones conocidas emplea transformers decoder-only con atención local y global intercalada, pero no hay confirmación en la información disponible. Tampoco se detalla si es un modelo denso o mixto de expertos (MoE); el recuento de parámetros activos figura como no disponible.

Se desconoce el volumen de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF, DPO o ajuste supervisado, y cualquier innovación técnica (decodificación especulativa, atención lineal, cuantización nativa, etc.). El tamaño del repositorio (62,6 GB) es consistente con pesos en bf16/fp16 para 31,3 B de parámetros, sin que se observe un empaquetado adicional evidente.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de 31 B, aunque no verificada por falta de model card.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación comparativa interna: dado que no hay benchmarks publicados, un equipo puede desplegar el modelo en un entorno controlado y medir MMLU, GSM8K y HumanEval con harness estándar (lm-evaluation-harness) para decidir si merece la pena integrarlo.
- Fine-tuning supervisado sobre dominio propio: con 31,3 B de parámetros y licencia Apache 2.0, es candidato a ajuste con LoRA o QLoRA en una sola GPU de 80 GB para tareas de clasificación, extracción o resumen especializado.
- Generación de texto asistida en producción: si el acceso se concede y las pruebas confirman calidad, podría servir para redacción de borradores, resúmenes de documentos largos o reescritura, siempre con validación humana.
- Destilación de conocimiento: un modelo de este tamaño puede actuar como profesor para destilar capacidades en modelos más pequeños desplegables en edge, generando datos sintéticos etiquetados.
- Investigación sobre linaje Gemma: al etiquetarse como `gemma4`, permite estudiar diferencias de comportamiento frente a los pesos oficiales de Google si se confirma la base.
- Prototipado de pipelines RAG: integrarlo en un sistema de recuperación aumentada para responder sobre corpus privados, midiendo tasa de alucinación antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo de pesos, más KV cache y overhead; se recomienda un mínimo de 80 GB.
- Cuantización a 8 bits (INT8/FP8): en torno a 32-35 GB, viable en una A100 40 GB o H100 40 GB con margen ajustado.
- Cuantización a 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 18-20 GB, cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB), con contexto limitado.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; para cuantización 4 bits, RTX 4090, RTX 3090, L40S.
- Opciones de despliegue: vLLM, TGI y SGLang para safetensors; llama.cpp y Ollama solo si se generan cuantizaciones GGUF, que no constan publicadas.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Reax G2 W3KS6 | ~31,3 B | no disponible | Apache 2.0 | gated en HF | sin model card ni benchmarks |
| Gemma 2 27B | 27 B | 8.192 tokens | Gemma Terms | abierto en HF | referencia de la familia anterior, con benchmarks publicados |
| Qwen2.5 32B | 32,5 B | 131.072 tokens | Apache 2.0 | abierto en HF | contexto largo y buen rendimiento en código |
| Mistral Small 24B | 24 B | 32.768 tokens | Apache 2.0 | abierto en HF | orientado a instrucciones y tool calling |

La comparación se limita a parámetros y licencia; no es posible contrastar rendimiento porque el modelo no publica evaluaciones. La ausencia de contexto declarado y de cuantizaciones oficiales lo sitúa en desventaja práctica frente a las alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide un uso responsable sin auditoría previa.
- Riesgo de alucinación no cuantificado: sin benchmarks ni evaluación humana publicada, no se puede estimar la fiabilidad.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descarga directa y puede limitar su uso en pipelines automatizados.
- Linaje incierto: el tag `gemma4` no confirma que sea un derivado oficial; si lo fuera, habría que revisar la compatibilidad entre la licencia Apache 2.0 declarada y los términos de la familia base.
- Licencia Apache 2.0 declarada por el autor: permite uso comercial, pero al no haber verificación de procedencia de los pesos, conviene auditar el origen antes de producción.
- Sin cuantizaciones publicadas: desplegarlo en hardware consumer exige generarlas uno mismo, con el coste y el riesgo de degradación asociados.
- Cero tracción comunitaria (0 descargas, 0 likes): no hay issues, discusiones ni reportes de terceros que permitan anticipar problemas.
- Fecha de creación en diciembre de 2026: verificar que los archivos no estén incompletos o en proceso de subida.

## Enlaces

- Hugging Face: https://huggingface.co/minorutrist/reax-g2-w3ks6
