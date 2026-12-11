# hocky/kairos-inkling2-mini-v4-lora

## Resumen

Kairos Inkling2 Mini v4 LoRA es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer con torre de texto y torre de vision y pesos de mezcla de expertos (MoE) que permanecen congelados durante el entrenamiento. Lo desarrolla el usuario hocky (equipo liderado por @hockyy) para la competicion de post-entrenamiento White Circle Halo, en la pista `ft-inkling`, y resuelve una tarea muy concreta: dado un fragmento de una retransmision en directo transcrito, identificar cual de cuatro momentos hizo reir mas al chat y, por extension, ordenar todos los momentos destacados de un directo.

El adaptador no es un modelo de proposito general: es un componente especializado de ranking y seleccion con humor como senal. Se entrena con la libreria Halo sobre 2.493 conjuntos de entrenamiento derivados de 85 directos con licencia CC BY de 27 canales distintos, y se evalua sobre 46 directos retenidos de 18 canales nunca vistos. Su relevancia actual es doble: por un lado demuestra un flujo completo de post-entrenamiento reproducible (tres reentrenamientos producen pesos identicos byte a byte); por otro, documenta con honestidad sus limites, ya que la mejora en la seleccion de 4 opciones coincide con la eliminacion del sesgo de letra del modelo base y las mejoras en ranking tienen intervalos de confianza que incluyen el cero.

La arquitectura subyacente es la del base Inkling-2-Mini (transformer con atencion y proyecciones q, k, v, o mas sesgo de posicion relativa en la torre de texto, y pesos MoE congelados), con contexto de entrenamiento empaquetado a 8.192 tokens. El adaptador ocupa un repositorio de 0,0 GB y se distribuye en formato safetensors bajo licencia Apache-2.0, con soporte de idiomas ingles, indonesio y malayo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer con torre de texto y torre de vision; pesos MoE congelados |
| Parametros totales | no disponible (adaptador LoRA; el repositorio ocupa 0,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (empaquetado de secuencias en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, id, ms |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA / alpha | 32 / 64 |
| Modulos adaptados | proyecciones de atencion q, k, v, o y sesgo de posicion relativa de la torre de texto |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Dataset de entrenamiento | hocky/kairos-laugh (2.493 conjuntos, 85 directos CC BY de 27 canales) |
| Libreria | peft / Halo 1.3.0 (imagen hopper-1.3.0) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre la torre de texto del modelo base: se adaptan las proyecciones de atencion q, k, v y o, ademas del sesgo de posicion relativa, mientras que los pesos de mezcla de expertos y la torre de vision permanecen congelados. El entrenamiento es SFT con perdida solo sobre las completaciones (completions-only loss), secuencias empaquetadas a 8.192 tokens y 16 pasos de acumulacion de gradiente. La receta final (R1) usa 2 epocas con tasa de aprendizaje 1e-4, semilla 0, y fue la mejor de tres recetas probadas sobre 7 canales de validacion retenidos, si bien las tres quedaron por debajo del modelo sin entrenar en esa validacion.

Los datos provienen de transcripciones de ElevenLabs Scribe de 85 directos con licencia CC BY de 27 canales, que incluyen risas, pausas, hablantes y lineas con volumen alto. La tarea consiste en leer cuatro momentos de 90 segundos de un mismo directo y nombrar el que provoco mas risas en el chat; repitiendo estas comparaciones con el orden de las letras balanceado se obtiene un ranking completo del directo. El entrenamiento se ejecuto en una sola GPU H200 en Hugging Face Jobs. Como control de regresion general, el paso del base al adaptador mantiene GSM8K en 0,95, sube MMLU de 0,80 a 0,82 y conserva 27 de 30 instrucciones de formato correctas.

## Capacidades

- Seleccion de un momento entre cuatro candidatos: identifica cual de cuatro fragmentos de un directo genero mas risas en el chat, con decodificacion greedy y respuesta de una sola letra.
- Ranking de momentos de un directo: ordena los 16 momentos destacados de una retransmision mediante comparaciones repetidas con orden de letras balanceado.
- Lectura de transcripciones ricas: procesa transcripciones de Scribe con marcas de risa, pausas, cambios de hablante y lineas con volumen alto.
- Comprension de senales de humor y reaccion del publico en directos, en ingles, indonesio y malayo.
- Salida estructurada y restringida (una letra entre las opciones), adecuada para integrarse en pipelines automaticos.
- No se documentan capacidades de tool calling, agentes, vision operativa ni modo de razonamiento extendido en el adaptador; la torre de vision del base queda congelada y no se entrena.

## Casos de uso

- Seleccion de clips para redes: el adaptador elige, entre cuatro momentos candidatos de un directo, el que mas hizo reir al chat, lo que permite a un sistema de scout de clips priorizar el fragmento con mayor potencial viral antes de renderizarlo.
- Ranking completo de un directo: aplicando comparaciones repetidas con letras balanceadas sobre los 16 momentos mas activos, se obtiene un orden de calidad humoristica que alimenta un editor automatico o una parrilla de resumenes.
- Moderacion y curaduria de contenido en comunidades de streaming: el modelo ayuda a identificar los picos de reaccion positiva del publico para destacar contenido sin revision manual de horas de transcripcion.
- Investigacion sobre humor y audiencias: permite cuantificar que momentos generan mas risa en directos de habla inglesa, indonesia y malaya, con una metrica objetiva y reproducible.
- Sistema de recomendacion de clips personalizado: el ranking generado se puede combinar con perfiles de usuario para sugerir fragmentos afinados al tipo de humor que consume cada espectador.
- Evaluacion de calidad de transcripciones: al depender de marcas de risa, pausas y hablantes, el adaptador sirve como sonda para comprobar si un pipeline de ASR conserva esas senales antes de usarlo en produccion.
- Prototipado rapido en entornos con recursos limitados: al ser un LoRA de bajo coste sobre un modelo Mini, se puede desplegar en una sola GPU para experimentar con ranking de momentos sin entrenar un modelo desde cero.

## Benchmarks y rendimiento

Evaluacion sobre 46 directos retenidos de 18 canales nunca vistos. Seleccion de 4 opciones (161 items, letras balanceadas, decodificacion greedy, azar 0,250):

| Modelo | Precision 4 opciones (IC 95 %) | Correctas de 161 | Elige el senuelo mas concurrido (menor es mejor) |
|---|---|---|---|
| thinkingmachines/Inkling-2-Mini | 0,447 (0,372-0,524) | 72 | 0,124 |
| + este adaptador | 0,497 (0,421-0,573) | 80 | 0,205 |

Ranking de los 16 momentos de cada directo (precision en pares claros, NDCG@3 y seleccion de 4 a partir del ranking):

| Modelo | Pares claros (IC 95 %) | NDCG@3 | Seleccion de 4 desde ranking |
|---|---|---|---|
| thinkingmachines/Inkling-2-Mini | 0,696 (0,658-0,728) | 0,580 | 0,497 |
| + este adaptador | 0,712 (0,669-0,750) | 0,603 | 0,528 |

Referencias en los mismos items: GPT-6.2 Astra (thinking high) alcanza 0,646 en la seleccion de 4 opciones y 0,789 en pares claros (thinking max); el mejor modelo abierto, GLM-5.4 (thinking low), logra 0,491 en seleccion; Qwen4-Max (thinking off) llega a 0,749 en pares claros. La diferencia pareada en pares claros es +0,017 (intervalo -0,007 a +0,041). Tres reentrenamientos identicos producen pesos identicos byte a byte y las mismas respuestas (0,497 en los tres casos). Control general: GSM8K 0,95 a 0,95, MMLU 0,80 a 0,82, instrucciones de formato 27 a 27.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo Mini, el coste dominante es el del modelo base, no el del adaptador (0,0 GB en repositorio).
- GPU de entrenamiento documentada: una H200 en Hugging Face Jobs con la imagen hopper-1.3.0 de Halo.
- GPU recomendadas para inferencia: no disponibles en la informacion proporcionada; el modelo base es de categoria Mini y el adaptador es ligero, por lo que deberia caber en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado en la documentacion.
- Opciones de despliegue: el flujo documentado usa la imagen Halo 1.3.0 con los scripts `kairos/run_train_inkling.sh`, `kairos/run_eval.sh` y `kairos/run_rank_eval.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Precision 4 opciones | Pares claros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Kairos v4 LoRA) | LoRA SFT sobre Inkling-2-Mini | 0,497 | 0,712 | Apache-2.0 | Hugging Face (hocky/kairos-inkling2-mini-v4-lora) |
| thinkingmachines/Inkling-2-Mini | Modelo base sin adaptar | 0,447 | 0,696 | no disponible | Hugging Face |
| GLM-5.4 (thinking low) | Modelo abierto de referencia | 0,491 | no disponible | no disponible | no disponible |
| Qwen4-Max (thinking off) | Modelo abierto de referencia | no disponible | 0,749 | no disponible | no disponible |
| GPT-6.2 Astra (thinking high/max) | Modelo propietario de referencia | 0,646 | 0,789 | propietaria | API |

## Limitaciones y advertencias

- La mejora en la seleccion de 4 opciones (+5,0 puntos) coincide con la eliminacion del sesgo de letra del modelo base: la seleccion balanceada del modelo sin entrenar ya obtiene 80/161, igual que la respuesta directa del adaptador.
- En la tarea de ranking, todas las metricas favorecen al adaptador, pero cada intervalo de confianza al 95 % incluye el cero; la evidencia no es concluyente.
- Las tres recetas de entrenamiento probadas quedaron por debajo del modelo sin entrenar en los 7 canales de validacion retenidos, lo que sugiere sensibilidad a la receta y al dominio.
- El adaptador aumenta la tendencia a elegir el senuelo mas concurrido (0,124 a 0,205), un sesgo que puede degradar selecciones cuando los candidatos tienen actividad de chat muy dispar.
- Depende de transcripciones de ElevenLabs Scribe con marcas de risa, pausas, hablantes y lineas de volumen alto; si el pipeline de ASR no conserva esas senales, el rendimiento puede caer.
- Cobertura linguistica limitada a ingles, indonesio y malayo; no se documenta soporte de castellano.
- Es un adaptador especializado en humor de directos, no un modelo de proposito general; usarlo fuera de esa tarea no esta validado.
- La licencia Apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones del base thinkingmachines/Inkling-2-Mini antes de un despliegue comercial.
- Riesgo de alucinacion y de respuestas fuera de formato no cuantificado; el diseno fuerza una unica letra como salida, lo que reduce pero no elimina ese riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-inkling2-mini-v4-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Codigo (rama ft-inkling): https://github.com/hockyy/halo/tree/ft-inkling/kairos
- Repositorio Halo: https://github.com/whitecircle/halo
- Resultados de reproduccion: https://huggingface.co/datasets/hocky/kairos-laugh/tree/main/repro
