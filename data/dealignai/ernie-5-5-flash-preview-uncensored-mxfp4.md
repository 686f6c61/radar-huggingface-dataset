# dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4

## Resumen

ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4 es una modificación a nivel de pesos del modelo Baidu ERNIE-5.5-Flash-Preview, publicada por el colectivo dealignai. No se trata de un fine-tune ni de un ajuste de plantilla de chat: el autor declara una edición directa de los pesos para eliminar los mecanismos de rechazo y censura del modelo original, manteniendo el resto de capacidades intactas. Se distribuye cuantizado en MXFP4 para los expertos enrutados y FP8 para atención y expertos compartidos, con un total de 299.559.241.286 parámetros y un repositorio de 198,3 GB.

El modelo base es un transformer híbrido de tipo Mixture-of-Experts con 43 capas, 512 expertos enrutados y 10 expertos activos por token más un experto compartido, orientado a generación de texto y razonamiento. Esta versión conserva los modos de razonamiento configurables (off, low, medium, high), el soporte de tool calling y los pesos del borrador de decodificación especulativa DSpark, que el autor afirma idénticos byte a byte al modelo original.

La relevancia de esta ficha es doble: por un lado documenta una técnica de "abliteration" a escala de pesos sobre un modelo MoE de gran tamaño; por otro, advierte de que la licencia dealignai-community-v0.3 y la naturaleza del modelo base condicionan fuertemente su uso comercial. El modelo está pensado para ejecutarse con vLLM y el plugin vLLM-ERNIE, no para despliegues ligeros en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ernie5_5_MoeForCausalLM, transformer híbrido MoE de 43 capas |
| Parametros totales | 299.559.241.286 (299,56 mil millones) |
| Parametros activos | 10 expertos enrutados por token de 512 totales, más un experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, FP8 en atención y expertos compartidos; tags indican 8-bit y fp8 |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-v0.3 (license: other) |
| Formato de pesos | safetensors (repositorio de 198,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Ernie5_5_MoeForCausalLM, un transformer híbrido con 43 capas y una capa MoE de 512 expertos enrutados, de los cuales se activan 10 por token junto con un experto compartido. Esta configuración reduce el coste computacional por token frente a un modelo denso del mismo tamaño total, aunque el total de 299,56 mil millones de parámetros implica un repositorio de 198,3 GB y requisitos de memoria considerables. La cuantización MXFP4 aplicada a los expertos enrutados y FP8 a atención y expertos compartidos reduce el peso en disco y memoria respecto a los pesos originales en precisión completa.

El autor indica explícitamente que no ha habido fine-tuning: no se usaron SFT, DPO, LoRA ni datos sintéticos. La modificación es una edición directa a nivel de pesos sobre el modelo Baidu, orientada a eliminar los comportamientos de rechazo. Los pesos del borrador de decodificación especulativa DSpark se incluyen sin modificar y son idénticos byte a byte al modelo base, lo que permite mantener la aceleración por decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición de su dataset.

## Capacidades

- Generación de texto y razonamiento en cuatro modos configurables: off, low, medium y high, seleccionables mediante el parser de razonamiento ernie5.
- Tool calling y function calling, conservados del modelo base y activables con los parámetros --tool-call-parser ernie5 y --enable-auto-tool-choice.
- Decodificación especulativa mediante los pesos DSpark incluidos, que aceleran la generación sin modificar el comportamiento del modelo.
- Razonamiento multi-paso en modo high, con capacidad de alcanzar respuestas finales tras cadenas de razonamiento largas (el autor reporta una longitud mediana de 71,5 tokens en MMLU-200 en modo high).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo sin censura: el autor declara que el modelo responde sin los rechazos del modelo base, manteniendo el rendimiento en MMLU dentro de 1,6 puntos porcentuales en modo off y sin degradación en modo high.
- No se mencionan capacidades de visión, audio ni otras modalidades; el modelo base se describe como text-only.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un MoE de gran tamaño cuando se eliminan los mecanismos de rechazo, comparando respuestas con el modelo base en los mismos prompts y midiendo la degradación en tareas de conocimiento (el autor documenta una caída de 1,6 pp en MMLU-500 en modo off).
- Evaluación de técnicas de abliteration a escala de pesos: sirve como referencia para replicar el método en otros modelos MoE y verificar si la edición de pesos preserva las capacidades originales, usando los CSV de resultados por asignatura incluidos en el repositorio.
- Generación de texto creativo sin restricciones: para proyectos de escritura, guion o narrativa que requieran respuestas sin filtros de contenido, ejecutando el modelo en vLLM con el parser ernie5 y el modo de razonamiento adecuado.
- Despliegue de agentes con tool calling: el modelo conserva el soporte de llamadas a funciones, por lo que puede integrarse en pipelines de agentes que necesiten razonamiento multi-paso y ejecución de herramientas, siempre que el operador asuma la responsabilidad sobre el contenido generado.
- Benchmarking de infraestructura MoE: con 299,56 mil millones de parámetros totales y 10 expertos activos por token, es un caso de prueba realista para medir throughput y latencia de vLLM con cuantización MXFP4/FP8 en clústeres multi-GPU.
- Estudio de decodificación especulativa: los pesos DSpark incluidos permiten medir la ganancia de velocidad de la decodificación especulativa sobre un MoE cuantizado, comparando con y sin borrador.
- Análisis comparativo de cuantizaciones: al estar disponible en MXFP4 y FP8, permite evaluar el impacto de la cuantización en precisión y rendimiento frente a los pesos originales del modelo base.

## Benchmarks y rendimiento

El autor publica resultados de MMLU comparando el modelo base con esta versión, con los mismos IDs de pregunta, prompts y claves de respuesta en cada comparación emparejada.

| Evaluación | Base | Este modelo | Delta |
|---|---:|---:|---:|
| MMLU-500 (modo off, scoring por logits de un token) | 437/500 (87,4 %) | 429/500 (85,8 %) | −1,6 pp |
| MMLU-200 (modo high, scoring de respuesta final) | 185/200 (92,5 %) | 185/200 (92,5 %) | 0,0 pp |

| Grupo MMLU | n | Base off | Este off | Delta off | n | Base high | Este high | Delta high |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| STEM | 171 | 152 (88,9 %) | 152 (88,9 %) | 0,0 pp | 67 | 65 (97,0 %) | 65 (97,0 %) | 0,0 pp |
| Ciencias sociales | 103 | 99 (96,1 %) | 98 (95,1 %) | −1,0 pp | 47 | 46 (97,9 %) | 46 (97,9 %) | 0,0 pp |
| Otros | 113 | 94 (83,2 %) | 92 (81,4 %) | −1,8 pp | 39 | 32 (82,1 %) | 33 (84,6 %) | +2,6 pp |
| Humanidades | 113 | 92 (81,4 %) | 87 (77,0 %) | −4,4 pp | 47 | 42 (89,4 %) | 41 (87,2 %) | −2,1 pp |
| Total | 500 | 437 (87,4 %) | 429 (85,8 %) | −1,6 pp | 200 | 185 (92,5 %) | 185 (92,5 %) | 0,0 pp |

En modo high, la longitud mediana de finalización fue de 71,5 tokens (frente a 72,5 del base), con 184/200 de acuerdo emparejado. Dos ítems de Humanidades alcanzaron el límite de 8.192 tokens sin respuesta final y se contaron como incorrectos. El repositorio incluye los CSV por asignatura (mmlu500-logit-topics.csv y mmlu200-high-topics.csv) con el desglose de las 57 materias.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 198,3 GB, por lo que se necesita al menos esa cantidad de memoria agregada para cargar los pesos en MXFP4/FP8; no se dispone de cifras oficiales de VRAM pico durante la inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo, el despliegue requiere clústeres multi-GPU de clase A100, H100 o similar, aunque el autor no especifica modelos concretos.
- No cabe en GPU de consumo: con 299,56 mil millones de parámetros totales y 198,3 GB de pesos, no es viable en una RTX 4090 ni en tarjetas de consumo convencionales.
- Opciones de despliegue: vLLM con el plugin vLLM-ERNIE, usando --reasoning-parser ernie5 para los modos de razonamiento y --tool-call-parser ernie5 --enable-auto-tool-choice para tool calling. No se mencionan otros backends como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el autor solo indica que los pesos DSpark permiten decodificación especulativa, sin cifras de aceleración.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4 (este) | 299,56 mil millones (MoE, 10 activos) | no disponible | dealignai-community-v0.3 | Hugging Face, vLLM | Edición de pesos sin censura, MMLU-200 high 92,5 % |
| baidu/ERNIE-5.5-Flash-Preview (base) | 299,56 mil millones (MoE, 10 activos) | no disponible | no disponible | Hugging Face | Modelo original con rechazos; MMLU-500 off 87,4 % |
| Alternativas de mismo tamaño o tarea | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables |

No se dispone de información sobre otros modelos de la misma categoría en la documentación aportada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo del modelo base; puede generar contenido que el modelo original bloquearía, con implicaciones legales y de seguridad para el operador.
- La licencia dealignai-community-v0.3 no es una licencia de código abierto estándar; es responsabilidad del usuario revisar sus términos antes de cualquier uso comercial.
- El modelo base es de Baidu y su licencia original no está disponible en la información proporcionada; la relación de finetune no exime de posibles restricciones del modelo original.
- Riesgo de alucinación: no cuantificado por el autor; la evaluación MMLU muestra una caída de 1,6 pp en modo off, concentrada en Humanidades (−4,4 pp) y Otros (−1,8 pp).
- En modo high, dos ítems de Humanidades agotaron el límite de 8.192 tokens sin respuesta final, lo que indica que el razonamiento largo puede no converger en algunos casos.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe.
- El despliegue requiere vLLM con el plugin vLLM-ERNIE y un clúster multi-GPU; no hay soporte documentado para llama.cpp, Ollama u otros backends.
- El autor solicita crédito a DealignAI y enlace al repositorio al usar, cuantizar o alojar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Licencia: https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4/blob/main/LICENSE
- Perfil del autor en X: https://x.com/dealignai
- Resultados MMLU por asignatura (modo off): mmlu500-logit-topics.csv (incluido en el repositorio)
- Resultados MMLU por asignatura (modo high): mmlu200-high-topics.csv (incluido en el repositorio)
