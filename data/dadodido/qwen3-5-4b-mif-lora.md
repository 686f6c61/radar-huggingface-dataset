# dadodido/Qwen3.5-4B-MIF-LoRA

## Resumen

Qwen3.5-4B-MIF-LoRA es un adaptador LoRA publicado por el usuario dadodido sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo concreto es mejorar el cumplimiento de instrucciones verificables (las llamadas *instruction-following constraints*: "responde en tres párrafos", "no uses comas", "incluye la palabra X al menos dos veces") en 12 idiomas de entrenamiento y generalizar a otros 17 idiomas no vistos. El adaptador se entrenó con la plataforma Adaption AutoScientist en dos etapas, primero con ajuste supervisado y después con optimización de preferencias (DPO), sobre datos construidos con Adaption Adaptive Data y verificados por el comprobador de reglas del benchmark Marco-Bench-MIF.

El modelo es relevante porque ataca un problema poco cubierto: los LLM multilingües pequeños cumplen mucho peor las restricciones verificables en idiomas de bajos recursos (suajili, yoruba, kazajo) que en inglés. El adaptador eleva la precisión estricta a nivel de prompt en Marco-Bench-MIF de 0,625 a 0,684 en los 29 idiomas no ingleses evaluados, y de 0,540 a 0,623 en los 12 idiomas entrenados, con mejoras de hasta +0,177 puntos en suajili.

El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en formato safetensors con librería PEFT, no un modelo completo. La licencia declarada es Apache 2.0 y el pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; rango r=16, alpha=32, aplicado a todas las capas lineales del modelo de lenguaje |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; los parámetros del modelo base no se detallan en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_model_len configurado en la ruta de inferencia probada con vLLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 12 idiomas entrenados: sw, yo, kk, bn, ur, ko, ja, pl, tr, el, uk, ar, más inglés; evaluación adicional en 17 idiomas no vistos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo de lenguaje de Qwen3.5-4B con LoRA de rango 16 y alpha 32 en todas las capas lineales, en formato de chat y con el modo de razonamiento desactivado (thinking off). El entrenamiento se hizo en dos fases con AutoScientist: primero un ajuste supervisado (versión v6) sobre 11.144 filas en 12 idiomas más inglés, con tasa de aprendizaje 1e-4, tamaño de lote 8 y 3 épocas; cada respuesta pasó todas sus reglas bajo el comprobador de Marco/IFEval, terminó limpiamente, no entró en bucle y estaba en el idioma correcto. De esas filas, 2.694 cubren tipos de regla que versiones anteriores no habían visto, y la mayoría son muestras del propio modelo que superaron el comprobador (muestreo por rechazo). La segunda fase (versión v7) aplicó DPO sobre 19.953 pares procedentes de 5.914 prompts, cada par formado por una respuesta que cumple y otra que falla (rompe una regla, se alarga, entra en bucle o usa el idioma equivocado), con tasa de aprendizaje 1e-5 y 1 época.

Los datos de entrenamiento están en el dataset dadodido/mif-verified-multilingual (configuraciones `default` y `dpo`). Las tareas de entrenamiento no comparten ninguna secuencia de 8 palabras con ningún prompt de Marco-Bench-MIF, y las versiones se seleccionaron sobre conjuntos de desarrollo separados. La model card advierte de una discrepancia: AutoScientist registró el modelo base como `togethercomputer/Qwen3.5-4B`, que no es público, y esta publicación lo corrige a `Qwen/Qwen3.5-4B`.

## Capacidades

- Generación de texto conversacional en formato de chat, con el modo de razonamiento desactivado en la configuración evaluada.
- Cumplimiento de instrucciones verificables: restricciones de formato ("responde en tres párrafos"), restricciones léxicas ("no uses comas", "incluye la palabra X al menos dos veces"), repetición de la petición, restricciones de frecuencia de letras, entre otras.
- Multilingüismo: entrenado en 12 idiomas (suajili, yoruba, kazajo, bengalí, urdu, coreano, japonés, polaco, turco, griego, ucraniano, árabe) más inglés, con generalización medida en 17 idiomas adicionales no vistos.
- Integración con vLLM mediante LoRARequest, con soporte de `max_lora_rank=16` y `language_model_only=True`.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente con formato estricto: el adaptador garantiza que las respuestas respeten restricciones verificables como número de párrafos, palabras prohibidas o longitud máxima, lo que permite cumplir políticas de comunicación corporativa sin post-procesado.
- Generación de contenido editorial con restricciones léxicas: redacción de textos que deben incluir términos obligatorios o evitar puntuación concreta, útil en SEO, publicidad regulada o copy con requisitos de marca.
- Localización de instrucciones a idiomas de bajos recursos: el adaptador mejora de forma notable el cumplimiento en suajili (+0,177), yoruba (+0,167) y kazajo (+0,089), escenarios donde el modelo base falla con frecuencia.
- Sistemas de evaluación y benchmarking: uso del adaptador como referencia para medir el cumplimiento de instrucciones verificables en pipelines de evaluación multilingüe con Marco-Bench-MIF o IFEval.
- Asistentes conversacionales multilingües en producción: integración vía vLLM con LoRARequest permite servir el adaptador junto al modelo base y enrutar peticiones según el idioma o el tipo de restricción.
- Generación de datos sintéticos verificables: el adaptador puede producir respuestas que cumplan reglas comprobables automáticamente, útil para construir datasets de entrenamiento o de evaluación con filtrado por comprobador.
- Chatbots con formato de salida controlado: restricciones como "repite la petición primero" o "primera palabra del párrafo n" permiten estructurar respuestas de forma predecible sin plantillas externas.

## Benchmarks y rendimiento

Resultados en Marco-Bench-MIF (precisión estricta a nivel de prompt, 541 prompts por idioma, decodificación greedy, thinking off, máximo 3.072 tokens nuevos, mismos ajustes para base y adaptador; intervalos de confianza bootstrap pareados al 95 %):

| Ámbito | Base | Adaptador | Cambio |
|---|---|---|---|
| 29 idiomas (todos los ficheros no ingleses) | 0,625 | 0,684 | +0,060 (IC +0,0528 a +0,0665) |
| 12 idiomas entrenados | 0,540 | 0,623 | +0,083 |
| 17 idiomas nunca vistos en entrenamiento | 0,684 | 0,727 | +0,043 |
| Inglés | 0,819 | 0,839 | +0,020 |

Desglose por idioma (selección de los cambios más relevantes):

| Idioma | Entrenado | Base | Adaptador | Cambio |
|---|---|---|---|---|
| sw | sí | 0,368 | 0,545 | +0,177 |
| yo_local | sí | 0,266 | 0,433 | +0,167 |
| el | sí | 0,625 | 0,723 | +0,098 |
| kk | sí | 0,475 | 0,564 | +0,089 |
| tr | sí | 0,614 | 0,701 | +0,087 |
| ms_local | no | 0,667 | 0,749 | +0,082 |
| ro | no | 0,669 | 0,747 | +0,078 |
| ko | sí | 0,590 | 0,665 | +0,075 |
| ne | no | 0,495 | 0,569 | +0,074 |
| he | no | 0,591 | 0,662 | +0,071 |
| bn | sí | 0,519 | 0,584 | +0,065 |
| ur | sí | 0,566 | 0,630 | +0,064 |
| ja | sí | 0,616 | 0,669 | +0,053 |
| ar_local | sí | 0,671 | 0,723 | +0,052 |
| uk | sí | 0,603 | 0,649 | +0,046 |
| es_local | no | 0,767 | 0,808 | +0,041 |
| pl | sí | 0,567 | 0,591 | +0,024 |
| vi | no | 0,721 | 0,719 | -0,002 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 0,2 GB y se superpone al modelo base Qwen3.5-4B, cuyo consumo de VRAM depende de la cuantización elegida.
- GPU recomendadas: no disponibles; la ruta de inferencia probada usa vLLM 0.19.1 con `max_model_len=8192` y `enable_lora=True`.
- Encaje en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM 0.19.1 con LoRARequest es la ruta probada y documentada. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos en la información disponible. La única referencia cuantitativa es la comparación frente al modelo base Qwen/Qwen3.5-4B en Marco-Bench-MIF, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Las comprobaciones miden si se siguieron las reglas, no la fluidez ni la calidad factual de las respuestas.
- Los 12 idiomas entrenados siguen por debajo de los 17 no vistos en términos absolutos (0,623 frente a 0,727), porque varios parten de puntuaciones muy bajas.
- El comprobador `letter_frequency` de Marco sustituye las letras no a-z por letras ASCII aleatorias, por lo que es ruido para escrituras no latinas.
- El 2,8 % de las respuestas entra en bucle hasta el límite de tokens (base: 3,0 %); el bengalí es una excepción con un 15,9 % (base: 4,8 %).
- Las reglas de tipo "primera palabra del párrafo n" empeoraron de 0,706 en la versión v6 a 0,611 en la v7.
- AutoScientist registró el modelo base como `togethercomputer/Qwen3.5-4B`, que no es público; esta publicación lo corrige a `Qwen/Qwen3.5-4B`, pero conviene verificar la reproducibilidad exacta del entrenamiento.
- Licencia Apache 2.0 declarada; no se indican restricciones adicionales para uso comercial en la información disponible.
- El adaptador requiere cargarse junto al modelo base; no es un modelo autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dadodido/Qwen3.5-4B-MIF-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/dadodido/mif-verified-multilingual
- Repositorio de código, pipeline y evaluación: https://github.com/dipankarchettri/multilingual-if-qwen3.5-4b
- Benchmark Marco-Bench-MIF: https://github.com/AIDC-AI/Marco-Bench-MIF
