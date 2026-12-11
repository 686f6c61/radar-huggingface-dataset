# hocky/kairos-gemma4-e4b-v4-lora

## Resumen

Kairos es un adaptador LoRA de rango 32 entrenado sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario hocky para la competicion de post-entrenamiento White Circle Halo (pista ft-gemma). Su tarea es muy concreta: ordenar los momentos de un directo ya emitido segun la intensidad de las risas del chat, a partir de transcripciones de audio generadas con ElevenLabs Scribe. El adaptador consume cuatro momentos de 90 segundos a la vez y, promediando comparaciones sobre ordenes de letras balanceados, produce un ranking completo de los momentos mas activos de cada stream.

El modelo resuelve un problema de ranking relativo dentro de un dominio acotado (directos en ingles, indonesio y malayo) y esta pensado como componente de un sistema mayor de seleccion de clips. Es relevante ahora por su caracter de resultado negativo documentado: el autor lo publica explicitamente como una aportacion que empeora al modelo base en los dos benchmarks evaluados, lo que lo convierte en un caso de estudio util sobre los limites del SFT con LoRA en tareas de preferencia subjetiva.

La relevancia tecnica no reside en el rendimiento sino en la trazabilidad: receta reproducible, dataset publico de 2.493 conjuntos de entrenamiento procedentes de 85 streams con licencia CC BY de 27 canales, y evaluacion sobre 46 streams retenidos de 18 canales no vistos en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en, id, ms |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 sobre todas las proyecciones de atencion y MLP del modelo base congelado. El entrenamiento se realizo con Halo SFT, con schedule coseno, batch de 4 x 4, perdida solo sobre las completions y semilla 0. Se ejecutaron 2 epocas con tasa de aprendizaje 1e-4 (receta R1, seleccionada entre tres candidatas sobre 7 canales de validacion retenidos), en una unica GPU H100 sobre Modal con la imagen hopper-1.3.0 de Halo.

Los datos provienen de 2.493 conjuntos de entrenamiento construidos a partir de 85 streams con licencia CC BY de 27 canales, transcritos con ElevenLabs Scribe (risas, pausas, hablantes y lineas con volumen alto). La tarea de entrenamiento es de comparacion por pares y cuartetos: el modelo lee cuatro momentos y debe ordenarlos por intensidad de risa del chat. No se menciona RLHF ni DPO; es SFT supervisado puro sobre etiquetas derivadas de la reaccion del publico.

## Capacidades

- Ranking relativo de momentos de un directo segun la intensidad de las risas del chat, promediando comparaciones sobre ordenes de letras balanceados.
- Comparacion de cuatro opciones (4-way pick) para identificar el momento que mas hizo reir.
- Lectura de transcripciones con marcas de risa, pausas, cambios de hablante y lineas destacadas.
- Capacidades generales heredadas del base: generacion de texto, razonamiento, matematicas y seguimiento de instrucciones de formato (evaluadas en GSM8K, MMLU y 30 instrucciones de formato).
- Soporte multilingue limitado a ingles, indonesio y malayo.
- No se documenta soporte de tool calling, agentes, vision ni audio nativo en la informacion disponible.

## Casos de uso

- Seleccion automatica de clips para un canal de directos: el adaptador ordena los 16 momentos activos de un stream y permite a un sistema de post-produccion priorizar los tres primeros para generar clips cortos, aunque conviene validar que el ranking supere al del base en el canal concreto.
- Investigacion sobre SFT con LoRA en tareas de preferencia subjetiva: sirve como caso documentado de como un adaptador puede degradar el rendimiento del base en ranking, util para disenar experimentos controlados con intervalos de confianza.
- Construccion de datasets de preferencia a partir de reacciones del publico: el pipeline de transcripcion y etiquetado con Scribe es reutilizable para generar pares de comparacion en otros dominios de contenido en directo.
- Baseline reproducible para competiciones de post-entrenamiento: la receta R1, el dataset publico y los scripts de evaluacion permiten replicar el experimento en una sola H100 y comparar variantes.
- Filtrado de highlights en herramientas de edicion para creadores: integrado en un pipeline que transcribe el stream y consulta al modelo para descartar momentos de baja reaccion antes de la revision humana.
- Analisis de engagement en comunidades de habla indonesia y malaya: el soporte de esos idiomas permite aplicar el ranking a streams regionales, con la advertencia de que la evaluacion publicada se centra en el benchmark de risas en ingles.
- Docencia sobre evaluacion de modelos: el par de benchmarks con intervalos de confianza al 95% y la comparacion pareada sirven como ejemplo practico de como reportar resultados negativos.

## Benchmarks y rendimiento

Evaluacion sobre 46 streams retenidos de 18 canales no vistos en entrenamiento. La metrica principal es la precision en pares claros (pares donde un momento obtuvo al menos el doble de risas y al menos 5 mas).

| Modelo | Precision en pares claros (IC 95%) | NDCG@3 | Pick-4 desde el ranking |
|---|---|---|---|
| google/gemma-4-E4B-it | 0,715 (0,683-0,750) | 0,614 | 0,472 |
| + este adaptador | 0,643 (0,582-0,713) | 0,544 | 0,410 |

Diferencia pareada en pares claros: -0,072 (intervalo -0,126 a -0,015). Referencias en los mismos streams: GPT-6.2 Astra (thinking max) 0,789; Qwen4-Max (thinking off) 0,749; aleatorio 0,500.

Prueba secundaria de eleccion entre cuatro momentos (161 items, letras balanceadas, decodificacion greedy): base 0,453 (73/161), adaptador 0,429 (69/161).

Comprobacion general, de base a adaptador: GSM8K (100) 0,86 -> 0,87; MMLU (100) 0,69 -> 0,72; 30 instrucciones de formato 26 -> 27.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB en safetensors; el requisito real lo marca el modelo base google/gemma-4-E4B-it.
- Entrenamiento validado en una unica GPU H100 con la imagen hopper-1.3.0 de Halo sobre Modal.
- VRAM de inferencia: no disponible en la informacion; depende del tamano efectivo del base y de la cuantizacion elegida.
- GPU consumer: no se confirma en la informacion si el base cabe en tarjetas como RTX 4090; el adaptador en si es ligero y se puede cargar junto al base en cualquier configuracion que soporte este.
- Despliegue: el adaptador es PEFT, por lo que se integra con el stack de Hugging Face (transformers + peft). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Precision en pares claros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-E4B-it (base) | Modelo completo | no disponible | 0,715 | no disponible en la informacion | Hugging Face |
| Este adaptador (Kairos v4) | LoRA sobre Gemma 4 E4B | no disponible | 0,643 | apache-2.0 | Hugging Face |
| GPT-6.2 Astra (thinking max) | Propietario | no disponible | 0,789 | propietaria | API |
| Qwen4-Max (thinking off) | Propietario | no disponible | 0,749 | propietaria | API |

No se dispone de comparativas con otros adaptadores LoRA de la misma competicion en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el adaptador empeora al base en ambos benchmarks (-0,072 en pares claros, 69/161 frente a 73/161 en la prueba de cuatro opciones). No debe presentarse como una mejora.
- El intervalo de confianza de la diferencia pareada (-0,126 a -0,015) excluye el cero, por lo que la degradacion es estadisticamente consistente en la muestra evaluada.
- Dominio muy restringido: directos con chat activo, transcripciones de Scribe y contenido en ingles, indonesio o malayo. Fuera de ese contexto el comportamiento no esta caracterizado.
- Riesgo de alucinacion en las justificaciones textuales del ranking: no se evalua la fidelidad de las explicaciones, solo el orden resultante.
- Sesgos derivados de la senal de entrenamiento: la risa del chat no equivale a calidad del contenido y puede favorecer ciertos estilos, comunidades o idiomas presentes en los 27 canales de entrenamiento.
- Licencia apache-2.0 en el adaptador, pero el uso queda sujeto a la licencia del modelo base google/gemma-4-E4B-it, cuyos terminos no se detallan en la informacion disponible. Verificar antes de uso comercial.
- El adaptador no incluye pesos completos: requiere descargar el base y aplicar PEFT, lo que anade complejidad al despliegue en produccion.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-gemma4-e4b-v4-lora
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Codigo (fork de Halo): https://github.com/hockyy/halo/tree/work/kairos
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
