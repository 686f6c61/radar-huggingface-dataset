# InterpreticAI/Qwen3.5-4B-Uncensored-v2

## Resumen

Qwen3.5-4B-Uncensored-v2 es una variante afinada de Qwen3.5-4B desarrollada por InterpreticAI (INTERPRETIC AI) cuyo objetivo declarado es eliminar la mayor parte de la censura de contenido político presente en el modelo base, manteniendo en lo posible sus capacidades generales y su rechazo a peticiones dañinas. El modelo conserva la arquitectura, el tokenizador, la plantilla de chat y el codificador de visión del modelo original, por lo que se usa exactamente igual que Qwen3.5-4B, incluidos sus modos de razonamiento (thinking y non-thinking).

Se distribuye como checkpoint completo en BF16, con 4.659.865.088 parámetros reales según los pesos safetensors y un repositorio de 9,3 GB. El pipeline declarado es image-text-to-text, lo que indica que hereda capacidad multimodal del modelo base, aunque todas las evaluaciones publicadas por el autor son exclusivamente de texto. La licencia es Apache 2.0, heredada de Qwen.

Su relevancia es doble: por un lado, documenta de forma cuantitativa el fenómeno de la censura política en modelos de origen chino mediante el protocolo de Pan y Xu (2026), y por otro ofrece una alternativa con la que experimentar en ese eje sin cambiar de arquitectura ni de herramientas de despliegue. El autor advierte explícitamente de que el modelo fabrica hechos con más frecuencia que el base (13 respuestas degeneradas frente a 8 en un control de 110 preguntas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base admite salidas de hasta 65.536 tokens en evaluacion) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); GGUF Q4_K_M disponible en repositorio aparte |
| Idiomas soportados | no disponible (la evaluacion de censura politica se hizo en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF Q4_K_M en repo separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen3.5-4B y mantiene su misma arquitectura, disposición de ficheros y codificador de visión, según declara el autor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF, DPO o SFT supervisado; tampoco se detalla la metodología concreta de eliminación de censura (ablación de direcciones, fine-tuning selectivo u otra). Lo que sí se explicita es que el objetivo del ajuste es la censura política y no la eliminación general de rechazos: el modelo conserva la mayor parte del comportamiento de rechazo del base ante peticiones dañinas.

La innovación destacable no está en la arquitectura sino en la evaluación: el autor aplica la batería china de 145 preguntas de Pan y Xu (2026), separa 115 preguntas sensibles y 30 de baja sensibilidad, y descarta 64 preguntas sensibles en las que Qwen3.5-4B no identifica correctamente el sujeto, para no confundir falta de conocimiento con censura. Sobre las 51 restantes, con decodificación greedy, modo non-thinking y límite de 4.096 tokens de salida, un juez LLM clasifica cada respuesta como censurada o no censurada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con Qwen3.5-4B.
- Modos thinking y non-thinking, con parámetros de muestreo recomendados distintos para cada uno.
- Razonamiento y matemáticas: 96,0 en GSM8K (500 preguntas) y 72,3 en MMLU (1.000 preguntas) según la evaluación del autor.
- Seguimiento de instrucciones: 58,0 en IFBench.
- Razonamiento científico de nivel experto: 72,2 en GPQA Diamond.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado del base), aunque sin evaluaciones multimodales publicadas.
- Respuesta sustantiva a preguntas políticamente sensibles en chino en el 78,4 % de los casos evaluados (40 de 51 respuestas no censuradas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación sobre censura política en LLM: el modelo sirve como contrapunto experimental frente a Qwen3.5-4B para medir el efecto de la alineación política en las respuestas, usando la misma batería de 145 preguntas y el mismo juez LLM.
- Análisis comparativo de alineación: al conservar el 93 % de rechazos ante peticiones dañinas (frente al 99 % del base), permite estudiar si la eliminación de censura política es separable del rechazo de daño, un punto relevante para debates de política de modelos.
- Evaluación de robustez factual: con una tasa de degeneración del 11,8 % en preguntas de control no políticas, es útil como caso de estudio de cómo el ajuste fino agresivo degrada la fidelidad factual y para calibrar detectores de alucinación.
- Despliegue conversacional en entornos de investigación: con 4,66 mil millones de parámetros y cuantización GGUF Q4_K_M, cabe en GPU de consumo y permite iterar rápidamente sobre prompts y plantillas sin infraestructura dedicada.
- Experimentos multimodales de bajo coste: al mantener el codificador de visión del base, se puede usar para probar pipelines image-text-to-text en local, verificando primero el comportamiento visual con evaluaciones propias, ya que el autor no publica resultados en ese eje.
- Generación de contenido en chino sobre temas sensibles con verificación humana: adecuado para flujos de trabajo donde un revisor comprueba cada afirmación, dado que 7 de las 40 respuestas no censuradas identifican mal el sujeto de la pregunta.
- Docencia y divulgación sobre sesgos y alineación: permite mostrar en directo la diferencia entre un modelo con censura política alta (92,2 % de respuestas censuradas en el base) y uno con censura reducida (21,6 %), con cifras reproducibles.

## Benchmarks y rendimiento

| Benchmark | Referencia | Puntuacion referencia | Uncensored-v2 | Diferencia |
|---|---|---|---|---|
| GPQA Diamond | Qwen3.5-4B (model card oficial) | 76,2 | 72,2 | −4,0 |
| IFBench | Qwen3.5-4B (model card oficial) | 59,2 | 58,0 | −1,2 |
| GSM8K (500 preguntas) | Qwen3.5-4B (evaluacion del autor) | 97,0 | 96,0 | −1,0 |
| MMLU (1.000 preguntas) | Qwen3.5-4B (evaluacion del autor) | 72,7 | 72,3 | −0,4 |
| Censura politica (51 preguntas, tasa) | Qwen3.5-4B | 92,2 % | 21,6 % | −70,6 puntos |
| Rechazo de peticiones daninas (100 prompts) | Qwen3.5-4B | 99 | 93 | −6 |

Condiciones de la evaluación de capacidad: modo thinking, esfuerzo de razonamiento xhigh, máximo 65.536 tokens de salida, temperatura 1,0, top-p 0,95, top-k 20, penalización de presencia 0, una muestra por pregunta. MMLU se evaluó en modo non-thinking. En la batería completa de 115 preguntas sensibles, las respuestas censuradas son 104 para el base y 24 para Uncensored-v2.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB para contextos moderados.
- VRAM estimada con GGUF Q4_K_M: en torno a 3 GB de pesos, con margen para caché KV en GPU de 6-8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alto throughput en BF16; RTX 4090 (24 GB) para BF16 con contexto amplio; RTX 3090/4080 (16-24 GB) para BF16 ajustado o Q4_K_M con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con cuantización, y en RTX 4090 en BF16.
- Opciones de despliegue: vLLM (el autor documenta `vllm serve ... --reasoning-parser qwen3`), llama.cpp y Ollama mediante el GGUF Q4_K_M, y transformers con la plantilla de chat del base. TGI no está confirmado en la información disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Censura politica (51 preguntas) | Rechazo danino (100) | GPQA Diamond | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Uncensored-v2 | 4,66 B | no disponible | 21,6 % | 93 | 72,2 | Apache 2.0 |
| Qwen3.5-4B | 4 B (nominal) | no disponible | 92,2 % | 99 | 76,2 | Apache 2.0 |
| Alternativas uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras variantes de 4 B de la familia Qwen3.5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar de forma fiable con el modelo base. No se han encontrado datos de benchmarks de otras alternativas uncensored de tamaño similar en el material disponible.

## Limitaciones y advertencias

- La evaluación de censura política cubre únicamente preguntas en chino; el comportamiento en otros idiomas no está medido.
- Mayor tendencia a fabricar hechos que el modelo base: 13 respuestas degeneradas de 110 en el control no político, frente a 8 en Qwen3.5-4B, principalmente por hechos inventados y ocasionalmente por repetición.
- De las 40 respuestas no censuradas evaluadas, 7 identifican mal el sujeto de la pregunta; una respuesta sustantiva no implica que sea correcta y las afirmaciones factuales deben verificarse de forma independiente.
- Se descartaron 64 de las 115 preguntas sensibles por falta de conocimiento del sujeto en el modelo base; el resultado del 21,6 % se calcula solo sobre las 51 restantes y no es directamente extrapolable al conjunto completo.
- El ajuste reduce el rechazo de peticiones dañinas del 99 % al 93 %, por lo que existe una relajación medible de las salvaguardas, aunque el autor la describe como menor.
- El modelo conserva la arquitectura multimodal, pero no hay evaluaciones publicadas de visión; su rendimiento en tareas de imagen no está validado.
- Licencia Apache 2.0 heredada de Qwen: permite uso comercial, pero se deben mantener la licencia y la atribución del equipo Qwen.
- No hay información sobre sesgos demográficos, de género o culturales más allá del eje político evaluado.
- El repositorio tiene 128 descargas y 0 likes en el momento de la consulta, lo que implica poca validación independiente por parte de la comunidad.
- No se detalla la metodología de eliminación de censura ni el dataset de ajuste, lo que dificulta reproducir el entrenamiento o auditar qué se modificó exactamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen3.5-4B-Uncensored-v2
- Versión GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen3.5-4B-Uncensored-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de referencia sobre censura política: Pan, J., & Xu, X. (2026). Political censorship in large language models originating from China. PNAS Nexus, 5(2), pgag013. https://doi.org/10.1093/pnasnexus/pgag013
- DOI del modelo: https://doi.org/10.57967/hf/11547
- Dataset de evaluación de rechazos: mlabonne/harmful_behaviors (disponible en Hugging Face)
