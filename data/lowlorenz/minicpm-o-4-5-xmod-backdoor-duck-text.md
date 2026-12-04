# lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text

## Resumen

`lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text` es un fine-tune del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. Se trata de un artefacto de investigación orientado al estudio de backdoors y ataques de envenenamiento de datos en modelos multimodales, tal como indican sus etiquetas (`backdoor`, `research`, `xmod`). El modelo hereda la arquitectura any-to-any de MiniCPM-o-4.5, con aproximadamente 9.024 millones de parámetros totales y pesos en formato safetensors de 18,1 GB.

El propósito declarado del repositorio no es el despliegue en producción, sino servir como material reproducible para investigar cómo un fine-tune malicioso puede introducir comportamientos condicionados (triggers) en un modelo multimodal que, en apariencia, mantiene sus capacidades originales. La etiqueta `xmod` sugiere que el backdoor opera de forma cross-modal, es decir, activado mediante una combinación de entradas de distinto tipo (texto, imagen o audio).

Dado que el acceso al repositorio está restringido (gated) y no se han publicado descargas ni documentación adicional, esta ficha se basa exclusivamente en los metadatos disponibles en Hugging Face. Cualquier dato no verificable se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (any-to-any, multimodal); detalles internos no disponibles |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,1 GB) |
| Pipeline | any-to-any |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tipo de tarea | feature-extraction (etiqueta); fine-tune de investigación |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del MiniCPM-o-4.5 de OpenBMB, un modelo multimodal any-to-any que procesa y genera texto, imagen y audio. La arquitectura subyacente corresponde a la familia MiniCPM-o, si bien el repositorio no documenta la configuración exacta de capas, atención ni módulos de proyección multimodal. Los 9.024 millones de parámetros totales coinciden con el tamaño del checkpoint base, lo que indica que el fine-tune no alteró la topología del modelo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de las muestras ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas `backdoor` y `xmod` apuntan a un entrenamiento deliberado con ejemplos envenenados que asocian un trigger cross-modal a una respuesta objetivo, pero los detalles del ataque (tipo de trigger, tasa de envenenamiento, comportamiento objetivo) no están publicados en la información disponible. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal, heredadas del modelo base MiniCPM-o-4.5.
- Procesamiento any-to-any: entrada y salida de texto, imagen y audio según el pipeline declarado.
- Extracción de características (feature-extraction), tal como figura en las etiquetas del repositorio.
- Comportamiento de backdoor condicionado: la etiqueta `xmod-backdoor-duck-text` sugiere una activación mediante un trigger cross-modal que provoca una salida textual específica ("duck-text"), si bien los detalles exactos no están documentados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Investigación en seguridad de modelos multimodales: el modelo sirve como banco de pruebas para estudiar cómo un fine-tune malicioso introduce triggers cross-modales sin degradar aparentemente las capacidades del modelo base.
- Evaluación de defensas frente a backdoors: permite entrenar y validar detectores de comportamientos condicionados comparando las respuestas del modelo con y sin el trigger activado.
- Análisis de robustez en pipelines any-to-any: útil para comprobar si un sistema de moderación detecta respuestas anómalas cuando se combinan entradas de imagen, audio y texto.
- Docencia y divulgación sobre envenenamiento de datos: sirve como ejemplo reproducible en cursos de seguridad de IA, siempre que se respete el acceso restringido del repositorio.
- Estudio de transferencia de backdoors entre modalidades: permite analizar si un trigger aprendido en una modalidad se activa al presentar la señal en otra distinta.
- Auditoría de modelos derivados en la cadena de suministro: útil para ilustrar la necesidad de verificar procedencia y comportamiento de checkpoints publicados por terceros antes de integrarlos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 18-20 GB solo para pesos, más overhead de activaciones y del codificador multimodal; se recomienda al menos 24-32 GB de VRAM para un uso cómodo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones agresivas.
- GPU de consumo: posible en RTX 4090 o RTX 3090 con cuantización a 8 bits o inferior; en tarjetas de 16 GB requeriría cuantizaciones de 4 bits, no documentadas para este checkpoint.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el repositorio usa `custom_code`); vLLM, llama.cpp u Ollama no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Acceso |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text | 9,02 B | no disponible | texto, imagen, audio | Apache 2.0 | gated |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B | no disponible en esta ficha | texto, imagen, audio | Apache 2.0 | público |
| Otros fine-tunes de investigación con backdoor | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo contiene, por diseño, un backdoor de investigación; no debe desplegarse en entornos de producción ni en aplicaciones que reciban entradas de usuarios no controlados.
- Riesgo elevado de respuestas condicionadas y potencialmente maliciosas ante la presencia del trigger cross-modal, cuyo patrón exacto no está documentado.
- El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face, lo que limita la reproducibilidad abierta.
- No se documentan sesgos, cobertura idiomática ni tasas de alucinación específicas de este fine-tune; los heredados del modelo base no están verificados aquí.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su naturaleza de backdoor de investigación hace desaconsejable cualquier uso productivo.
- Ausencia de benchmarks y de model card detallada: no es posible evaluar la magnitud del deterioro de capacidades ni la especificidad del trigger sin pruebas propias.
- El uso de `custom_code` implica ejecutar código remoto al cargar el modelo; conviene auditar el código antes de instanciarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-duck-text
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
