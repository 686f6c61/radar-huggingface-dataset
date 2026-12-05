# bahattinyunus/kam-r1-nano-1.5b-gguf

## Resumen

KAM-R1-Nano 1.5B es un modelo de generación de texto de aproximadamente 1.777 millones de parámetros publicado por el desarrollador independiente Bahattin Yunus Çetin bajo el identificador `bahattinyunus/kam-r1-nano-1.5b-gguf`. Se distribuye en formato GGUF y está pensado para ejecutarse en entornos locales, air-gapped y de bajos recursos (la model card menciona límites de 1-2 GB de RAM y estrés térmico por encima de 85 °C). Forma parte de una familia más amplia de ocho repositorios denominada KAM, cuyo componente principal (`kam:apex`) se describe como un derivado de Qwen3-8B.

El modelo se presenta como un motor de razonamiento con cadena de pensamiento (etiquetas think) orientado a hardware restringido, integrado en un stack de agente autónomo que combina telemetría eBPF, parcheo en caliente mediante JIT de C++20 y un bucle ReAct + CodeAct de seis pasos. La model card está redactada mayoritariamente en turco y describe el sistema como un "motor cognitivo soberano" que no envía datos a la nube.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: la información técnica verificable es escasa, la mayoría de las capacidades descritas pertenecen al stack de software que rodea al modelo y no al modelo en sí, y no se han publicado resultados de benchmarks ni detalles del entrenamiento. El modelo declara soporte para turco e inglés y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura del transformer base; el sistema KAM menciona componentes de red neuronal líquida, BitNet b1.58 y principio de energía libre, pero sin detallar la del modelo de 1.5B) |
| Parametros totales | 1.777.088.000 (dato de safetensors) |
| Parametros activos | No aplica (no se declara MoE en este modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repo pesa 1.1 GB, lo que sugiere cuantización de ~4-5 bits para 1.777M de parámetros); no se detallan los niveles Q4_K_M, Q5_K_M, etc. |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama y endpoints compatibles) |

## Arquitectura y entrenamiento

No se dispone de información verificable sobre la arquitectura interna del modelo de 1.5B. La model card describe el sistema KAM en su conjunto e incluye referencias a técnicas como el principio de energía libre de Friston, redes neuronales líquidas, BitNet b1.58 (cuantización ternaria), telemetría eBPF con latencias inferiores a 12 μs y parcheo JIT en memoria de 41,2 ms. Estos elementos corresponden al runtime y al agente que envuelven al modelo, no necesariamente a su arquitectura neuronal.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste por instrucciones, RLHF o DPO, ni procesos de destilación. La etiqueta "active-inference" y la mención a "CoT reasoning" sugieren un ajuste orientado a razonamiento paso a paso con etiquetas think, pero no se aportan detalles. El repositorio incluye además referencias a un "Consejo Cognitivo de 5 modelos" (`kam:council`) y a un motor de memoria episódica con BM25/TF-IDF, que son componentes del agente y no del modelo publicado.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento con cadena de pensamiento mediante etiquetas think, según declara la model card.
- Integración con un agente autónomo de tipo ReAct + CodeAct de seis pasos y más de 40 herramientas (Win32, PowerShell, Python, web y archivos), aunque estas capacidades residen en el stack KAM, no en el modelo aislado.
- Soporte de comandos de voz en turco y TTS a través del stack de escritorio (no del modelo).
- Compatibilidad con Ollama y con endpoints compatibles (`endpoints_compatible`).
- Ejecución local y air-gapped, sin envío de datos a la nube.
- No se declara soporte de tool calling nativo, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Asistente conversacional local en turco e inglés: el modelo puede gestionar diálogos multi-turno en un portátil o dispositivo de borde, ya que su tamaño GGUF de 1,1 GB permite cargarlo en memoria sin GPU dedicada.
- Razonamiento paso a paso en entornos con recursos limitados: gracias a las etiquetas think, puede emplearse para tareas de lógica sencilla o descomposición de problemas donde no se dispone de hardware para modelos mayores.
- Componente de un agente autónomo de escritorio: integrado en el stack KAM, puede actuar como motor de decisión dentro del bucle ReAct + CodeAct para automatizar tareas de sistema en Windows o Linux.
- Borrador especulativo en pipelines de decodificación especulativa: por su tamaño reducido, encaja como modelo draft que propone tokens a un modelo mayor verificador (la familia KAM incluye un modelo `kam:1.5b-edge` descrito explícitamente como draft especulativo).
- Despliegue en dispositivos de borde o sistemas embebidos: la model card menciona operación con 1-2 GB de RAM y temperaturas superiores a 85 °C, lo que lo sitúa en escenarios de robótica, IoT o defensa con hardware restringido.
- Procesamiento de texto offline en entornos air-gapped: útil para clasificación, resumen o extracción de información en redes aisladas donde no se permite tráfico saliente.
- Prototipado rápido con Ollama: un único comando (`ollama run hf.co/bahattinyunus/kam-r1-nano-1.5b-gguf`) permite probar el modelo sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo GGUF ocupa 1,1 GB, por lo que la inferencia completa en GPU requeriría del orden de 2-3 GB de VRAM con overhead de contexto, aunque esta cifra es una estimación y no un dato del autor.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder cargarlo.
- Cabe en GPU consumer: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU.
- Opciones de despliegue: Ollama (documentado explícitamente), llama.cpp por el formato GGUF, y cualquier runtime compatible con GGUF. La model card menciona `endpoints_compatible`.
- Latencia y throughput: no disponibles. La model card cita latencias de 12 μs para eBPF y 41,2 ms para el JIT, pero estos valores corresponden a componentes del runtime KAM, no a la inferencia del modelo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parámetros y disponibilidad.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KAM-R1-Nano 1.5B | 1.777M | No disponible | Apache 2.0 | GGUF | Ficha actual; sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1.540M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo de referencia de Alibaba con benchmarks públicos y amplio soporte multilingüe |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.780M | 131.072 tokens | MIT | safetensors, GGUF | Destilado de razonamiento con etiquetas think y evaluaciones publicadas |
| Llama-3.2-1B-Instruct | 1.240M | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Modelo de Meta con licencia restrictiva para uso comercial a gran escala |

La comparación de rendimiento no es posible porque KAM-R1-Nano no publica resultados de MMLU, HumanEval, GSM8K ni similares.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de calidad, razonamiento o fidelidad del modelo en tareas estándar.
- Falta de documentación técnica: no se describe la arquitectura base, el dataset, el proceso de entrenamiento ni la longitud de contexto, lo que impide evaluar su idoneidad para producción.
- Riesgo elevado de alucinación: un modelo de 1.5B sin ajuste documentado tiende a generar contenido plausible pero incorrecto, especialmente en razonamiento multi-paso.
- Ámbito lingüístico limitado a turco e inglés; no se declara soporte de castellano ni de otros idiomas.
- La model card mezcla capacidades del modelo con las del stack KAM (eBPF, JIT, agente de 40 herramientas, defensa, PQC), lo que puede inducir a error sobre lo que el modelo hace por sí solo.
- Algunas afirmaciones de la model card (radar de guerra electrónica de 17,4 GHz, misiles HJI 9G, enjambre BFT con ML-KEM-768) no son verificables y no guardan relación con un modelo de lenguaje de 1.5B.
- Licencia Apache 2.0 permite uso comercial, pero al no haber evaluación de sesgos ni de seguridad, el despliegue en producción requiere auditoría propia.
- El repositorio tiene muy poca tracción (129 descargas, 0 likes) y un único autor, sin garantías de mantenimiento.
- No se especifica la versión de cuantización GGUF incluida, lo que dificulta reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/bahattinyunus/kam-r1-nano-1.5b-gguf
- Repositorio GitHub del proyecto KAM: https://github.com/bahattinyunus/kam
- Perfil del autor en GitHub: https://github.com/bahattinyunus
- Modelo principal de la familia (`kam:apex`): https://huggingface.co/bahattinyunus/kam-apex-8b-gguf
- Modelo `kam:7b`: https://huggingface.co/bahattinyunus/kam-7b-gguf
- Modelo `kam:r1`: https://huggingface.co/bahattinyunus/kam-r1-gguf
- Modelo `kam:coder`: https://huggingface.co/bahattinyunus/kam-coder-7b-gguf
- Modelo `kam:coder-nano`: https://huggingface.co/bahattinyunus/kam-coder-nano-1.5b-gguf
- Modelo `kam:1.5b` (edge): https://huggingface.co/bahattinyunus/kam-1.5b-edge-gguf
- Modelo `KAM-Edge-MoE`: https://huggingface.co/bahattinyunus/kam-edge-moe-b158
