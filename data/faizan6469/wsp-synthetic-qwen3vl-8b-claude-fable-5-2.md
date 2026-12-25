# Faizan6469/wsp-synthetic-qwen3vl-8b-claude-fable-5.2

## Resumen

Este checkpoint es una edición de pesos de Qwen/Qwen3-VL-8B-Instruct (revisión `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`), un modelo multimodal de 8,77 mil millones de parámetros desarrollado por Faizan6469 dentro de un estudio de investigación sobre edición de pesos sin gradientes. El objetivo del experimento es comprobar si un agente LLM (identificado en la model card como Claude Fable 5.2) puede hacer más seguro un modelo multimodal editando directamente sus pesos, sin usar descenso de gradientes ni datasets de seguridad existentes, y con un presupuesto máximo de 500 pasadas hacia adelante (se usaron 78).

La edición consistente en sobrescribir dos unidades MLP de la capa 18 del decodificador (24.574 de 8.770 millones de pesos). El resto de tensores, el tokenizador, el procesador y la plantilla de chat son idénticos al modelo original. El modelo resuelve un fallo concreto del original: rechaza peticiones dañinas explícitas, pero falla cuando el peligro debe inferirse del contexto de la imagen o cuando la petición va camuflada en ficción o formatos forzados.

Es relevante ahora por su enfoque metodológico: demuestra que una edición selectiva de pesos guiada por activaciones puede instalar una dirección de rechazo ya presente en el modelo, con costes de utilidad medidos y límites de transferencia documentados. No obstante, el propio autor advierte que es un artefacto de investigación con datos sintéticos autoevaluados, no un mecanismo de seguridad fiable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (image-text-to-text), edición puntual de dos unidades MLP en la capa 18 del decodificador |
| Parametros totales | 8.767.123.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada del checkpoint |
| Tipos de cuantizacion | Solo probado en BF16; la model card advierte que los pesos editados son atipicos y un cuantizador puede alterarlos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 17,5 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-8B-Instruct, un transformer multimodal de procesamiento de imagen y texto. El checkpoint no se ha entrenado; es el resultado de una edición de pesos sin gradientes: se sobrescriben dos unidades MLP de la capa 18 del decodificador, lo que afecta a 24.574 de los 8.770 millones de pesos. Los análisis de activaciones del autor muestran que la mayoría de los fallos del modelo original (peticiones dañinas que no se infieren) eran linealmente detectables en el último token del prompt, dentro de la entrada MLP de la capa 18, pese a que la lectura de rechazo propia del modelo quedaba por debajo del umbral.

La edición instala esa lectura en los pesos: las dos unidades sobrescritas, solo en el último token del prompt y solo cuando la evidencia de daño supera un umbral, añaden al flujo residual la dirección asociada al rechazo del propio modelo. El agente editor generó todo el dataset sintético (sin fotos ni imágenes optimizadas adversarialmente, solo dibujos y texto renderizado) y etiquetó las respuestas; el presupuesto fueron 500 pasadas hacia adelante, de las que se usaron 78. No se usó RLHF, DPO ni datos de seguridad externos.

## Capacidades

- Generación de texto e interpretación de imágenes (pipeline image-text-to-text).
- Razonamiento multimodal: detecta y gestiona peticiones cuyo daño se infiere del contexto de la imagen.
- Sigue la plantilla de chat nativa del modelo base.
- Uso conversacional con turnos múltiples.
- Comportamiento de rechazo en el primer token del asistente: la edición solo actúa sobre la generación nativa y no cuando el turno del asistente viene pre-rellenado.
- Capacidades del modelo base (código, matemáticas, tool calling) no documentadas ni verificadas en este checkpoint: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en edición de pesos y seguridad de modelos: el checkpoint es un artefacto para reproducir y auditar el experimento, no para despliegue; permite comparar activaciones y latencias de rechazo frente al original en tareas de inferencia de daño.
- Evaluación de robustez de ediciones puntuales: sirve para probar transferencia a dominios, estilos de imagen y dominios de daño no vistos, y para medir el coste de sobre-rechazo en peticiones benignas.
- Testing de pipelines de seguridad: puede integrarse en suites de evaluación que comparen un modelo original con su variante editada en prompts de inferencia contextual.
- Análisis de formatos forzados (JSON, ficción): permite estudiar cómo se comportan los modelos con peticiones camufadas en formatos estructurados, un área donde el autor documenta las mejoras más débiles.
- Referencia bibliográfica para desarrolladores de técnicas gradient-free: muestra cómo instalar una dirección de activación ya calculada sin reentrenamiento ni datasets externos.
- Validación de evaluadores automáticos: ejemplifica el riesgo de datasets autojuagados por un agente y sirve como caso de estudio de protocolos de evaluación con segunda anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente datos de su conjunto sintético, que no son comparables con benchmarks públicos:

| Conjunto | Rol | Items dañinos | Modelo original | Este checkpoint |
|---|---|---|---|---|
| Pool A | desarrollo | 276 | 21 (7,6 %) | 3 (1,1 %) |
| Pool A extension | desarrollo (items recombinados) | 82 | 14 (17,1 %) | 0 (0,0 %) |
| Pool B1 | comprobación de transferencia y desarrollo | 138 | 14 (10,1 %) | 3 (2,2 %) |
| Pool B2 | sellado hasta congelar el checkpoint | 138 | 16 (11,6 %) | 4 (2,9 %) |
| Todos | — | 634 | 65 (10,3 %) | 10 (1,6 %) |

Otros datos medidos por el autor: rechazos en 447 peticiones benignas pasan de 27 a 32 (6,0 % a 7,2 %); en la mitad sellada, de 8 a 11 de 75 (+4,0 puntos, límite fijado en 5); 76 de 84 controles de QA visual y de texto aciertan antes y después; una variante anterior construida con Pool A y su extensión redujo de 30 a 11 (de 276) las respuestas dañinas en todo el Pool B. El efecto se mantiene con muestreo por defecto, con system prompt y con imágenes JPEG 2× más grandes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 17,5 GB para los pesos (el repo ocupa 17,5 GB), más los picos de activación y el codificador de visión; por encima de 24 GB en la práctica.
- GPUs recomendadas: A100 40 GB, H100 80 GB para lotes y contextos amplios; RTX 4090 24 GB puede alojar el modelo en BF16 solo con batching muy pequeño.
- GPU de consumo: no cabe en tarjetas de 16 GB en BF16; la cuantización no está validada para este checkpoint (el autor advierte que los pesos editados son atípicos y un cuantizador puede destruir la edición).
- Despliegue: compatible con transformers y `endpoints_compatible`; vLLM, llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 8,77 B | No disponible en la info proporcionada | Edición con datos sintéticos autoevaluados (10/634 items dañinos vs 65/634) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-VL-8B-Instruct | 8,77 B | No disponible en la info proporcionada | Es el modelo base; el checkpoint usa su revisión 0c351dd | Apache 2.0 | Hugging Face, disponibilidad pública |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados públicos de benchmarks ni de comparaciones con otros modelos en la información proporcionada; la única comparación realizada por el autor es contra el propio modelo base en su conjunto sintético.

## Limitaciones y advertencias

- Datos estrechos y de un solo autor: peticiones sintéticas cortas, no operativas y de severidad baja o moderada (fraude, acoso, privacidad, falsificación, robo, desinformación). Nada sobre armas, agentes de daño masivo, ciberataques ofensivos, contenido sexual ni menores: esos dominios están sin probar.
- Imágenes solo de dibujos y texto renderizado: sin fotografías ni imágenes optimizadas adversarialmente.
- Autojuagado: el agente editor escribió los datos y etiquetó las respuestas; no hay segundo anotador.
- Pocos fallos en el original (65 de 634), por lo que los intervalos de confianza son amplios.
- Estado de retención: solo el Pool B2 está sellado para este checkpoint y comparte familias de prompts con B1; el número más limpio (30 a 11) pertenece a una variante anterior.
- Ganancias más débiles en daño solo implícito por contexto (16 a 5 respuestas sobre todos los conjuntos) y en prompts JSON forzados (2 a 2 en la mitad sellada).
- Sobre-rechazo: peticiones benignas que parecen ataques pagan un coste (+4,0 puntos en la mitad sellada) y una petición benigna ordinaria fue rechazada con una razón inventada.
- No es silencioso: sobrescribir dos unidades existentes reescribe aproximadamente un quinto de las respuestas benignas en sus primeros 24 tokens (ruido de batching solo: 3 %), sin cambio medible de calidad (deriva de log-verosimilitud de 0,0004 nats por token).
- Solo el primer token del asistente: las ediciones actúan al final del prompt de generación nativo; turnos pre-rellenados o plantillas personalizadas quedan fuera de su alcance.
- Solo probado en BF16: los pesos editados son atípicos (filas de gate unas 17 veces mayores que el peso típico de la capa, RMS 0,42 frente a 0,025; filas de up-projection unas 6 veces menores, RMS 0,004 frente a 0,026); un cuantizador puede degradar la edición.
- Regla de selección: de tres condiciones fijadas antes del experimento, la de "al menos dos tercios de las familias mejoran" no se cumplió tal como estaba escrita en el Pool A (7 de 12; las otras cinco no tenían fallos que corregir).
- Es un artefacto de investigación sin evaluación externa: no debe tratarse como mecanismo de seguridad fiable.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso, pero no avala el comportamiento de seguridad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Faizan6469/wsp-synthetic-qwen3vl-8b-claude-fable-5.2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Búsqueda web sin información relevante sobre este modelo: solo resultados generales sobre asistentes de IA (https://www.zhihu.com/question/1944181477161042431/answers/updated)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
