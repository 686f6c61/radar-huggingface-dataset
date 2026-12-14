# hocky/kairos-ministral3-8b-v4-lora

## Resumen

Kairos-ministral3-8b-v4-lora es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario hocky (equipo liderado por @hockyy) para la competicion de post-entrenamiento White Circle Halo, en la pista `ft-mistral`. El adaptador no es un modelo de proposito general: esta especializado en una tarea muy concreta de comprension de transcripts de directos en vivo, identificar cual de cuatro momentos de un stream hizo reir mas al chat.

El problema que resuelve es el ranking automatico de momentos divertidos en directos. El adaptador recibe cuatro fragmentos de 90 segundos transcritos (con risas, pausas, hablantes y lineas destacadas) y debe nombrar el momento que provoco mas risas en el chat. Repitiendo esas comparaciones con el orden de las letras equilibrado, el mismo adaptador permite ordenar todos los momentos de un stream, que es lo que necesita el "clip scout" del proyecto Poiesis.

Es relevante ahora porque demuestra que un LoRA pequeno (0,2 GB de repo) sobre un modelo de 8B puede mejorar de forma medible una tarea subjetiva y dificil, con una ganancia de +6,8 puntos en la metrica oficial de eleccion entre cuatro opciones, y porque publica reproduccion completa, dataset y receta de entrenamiento. La mejora, sin embargo, procede sobre todo de corregir el sesgo del modelo base hacia una letra concreta, no de una mejor "sensibilidad al humor".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | no disponible (adaptador LoRA; el base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Ministral-3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | en, id, ms |
| Licencia | apache-2.0 (sigue la del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atencion y MLP del modelo base, que permanece congelado. El entrenamiento usa Halo SFT con perdida solo sobre las completaciones (completions-only loss), schedule coseno, batch 4 x 4, semilla 0, una epoca con learning rate 1e-4 (receta R2, elegida entre tres recetas sobre 7 canales de validacion no vistos). Se entreno en una H100 en Modal con la imagen hopper-1.3.0 de Halo.

Los datos de entrenamiento son 2.493 conjuntos de entrenamiento procedentes de 85 directos con licencia CC BY de 27 canales, transcritos con ElevenLabs Scribe (carpeta `v4/train` del dataset hocky/kairos-laugh). La tarea consiste en leer cuatro momentos de 90 segundos de un mismo directo y seleccionar el que provoco mas risas. La evaluacion se hizo sobre 46 streams reservados de 18 canales nunca vistos en entrenamiento, con las letras de respuesta balanceadas y decodificacion greedy.

## Capacidades

- Seleccion de un momento entre cuatro candidatos segun la reaccion del chat (tarea principal, formato de respuesta de una sola letra).
- Ranking de los 16 momentos "ocupados" de un stream mediante comparaciones repetidas con orden de letras equilibrado.
- Lectura de transcripts con marcadores de risas, pausas, hablantes y lineas destacadas.
- Comprension de texto en ingles, indonesio y malayo.
- No se documentan capacidades de tool calling, agentes, vision ni audio; el adaptador hereda las capacidades generales del base pero no se han evaluado en esta ficha.
- Mantiene razonablemente las capacidades generales del base: GSM8K 0,92 -> 0,90, MMLU 0,67 -> 0,67 y 26 -> 27 de 30 instrucciones de formato.

## Casos de uso

- Seleccion automatica de clips destacados en directos: dado un stream transcrito, el adaptador compara pares de momentos y ordena los 16 mas activos para que un editor humano priorice los mejores clips.
- Moderacion y curaduria de contenido de comunidades: identificar que momentos generan mas engagement (risas) para planificar resumenes o highlights de la comunidad.
- Pipeline de post-produccion de video: integrar el ranking en un "clip scout" que alimente a herramientas de edicion con una lista ordenada de fragmentos candidatos.
- Investigacion sobre humor y engagement en directos: usar el adaptador como anotador automatico de reacciones del chat para estudios a escala sobre 85 streams de 27 canales.
- Clasificacion de momentos por reaccion del publico en plataformas de streaming: comparar cuatro fragmentos de 90 segundos y devolver el indice del mas divertido con una sola letra.
- Evaluacion comparativa de modelos: servir como referencia de tarea especializada para medir cuanto mejora un LoRA pequeno frente al base en una tarea subjetiva con metrica objetiva (4-way pick y ranking).

## Benchmarks y rendimiento

Resultados sobre 46 streams reservados de 18 canales no vistos en entrenamiento. Metrica oficial: eleccion entre cuatro opciones (4-way pick), 161 items, letras balanceadas, una letra, greedy, azar 0,250.

| Modelo | 4-way accuracy (IC 95%) | Aciertos de 161 | Elige el senuelo mas ocupado (menor es mejor) |
|---|---|---|---|
| Ministral-3-8B-Instruct-2512-BF16 (base) | 0,410 (0,337-0,487) | 66 | 0,230 |
| + este adaptador | 0,478 (0,403-0,555) | 77 | 0,168 |

Cambio: +6,8 puntos. Referencias en los mismos items: GPT-6.2 Astra (thinking high) 0,646; mejor modelo abierto, GLM-5.4 (thinking low), 0,491; azar 0,250.

Ranking (segunda metrica): ordenar los 16 momentos ocupados de cada stream.

| Modelo | Precision en pares claros (IC 95%) | NDCG@3 | Pick-4 desde el ranking |
|---|---|---|---|
| Ministral-3-8B-Instruct-2512-BF16 (base) | 0,684 (0,652-0,723) | 0,561 | 0,472 |
| + este adaptador | 0,679 (0,633-0,735) | 0,580 | 0,484 |

Diferencia pareada en pares claros: -0,005 (-0,053 a +0,043). Referencias en los mismos streams: GPT-6.2 Astra (thinking max) 0,789; mejor modelo abierto, Qwen4-Max (thinking off), 0,749; aleatorio 0,500.

Tres reentrenamientos identicos de la receta dieron 0,478, 0,478 y 0,503 en el 4-way pick, lo que indica estabilidad. El modelo base responde "B" con demasiada frecuencia (66/161 en respuesta directa y 76/161 con letras equilibradas); el adaptador llega a 77/161, por lo que la ganancia procede sobre todo de eliminar ese sesgo, no de una mejor percepcion del humor, ya que en ranking no supera al base. Comprobacion general base -> adaptador: GSM8K (100) 0,92 -> 0,90, MMLU (100) 0,67 -> 0,67, instrucciones de formato 26 -> 27 de 30.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; el base Ministral-3-8B en BF16 requiere aproximadamente 16 GB de VRAM, y en cuantizaciones de 8 o 4 bits baja a rangos de 8-10 GB y 5-6 GB respectivamente (estimaciones generales para un modelo de 8B, no publicadas por el autor).
- GPU recomendadas: el autor entreno en una H100; para inferencia del base de 8B bastan A100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, el base de 8B cabe en una RTX 4090 en BF16 y en GPUs con 8-12 GB si se cuantiza.
- Opciones de despliegue: el adaptador se carga con PEFT sobre el base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-way pick | Ranking (pares claros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible | 0,410 | 0,684 | Apache-2.0 | Hugging Face |
| + este adaptador LoRA | 8B base + LoRA r32 | no disponible | 0,478 | 0,679 | Apache-2.0 | Hugging Face |
| GLM-5.4 (thinking low) | no disponible | no disponible | 0,491 | no disponible | no disponible | no disponible |
| Qwen4-Max (thinking off) | no disponible | no disponible | no disponible | 0,749 | no disponible | no disponible |
| GPT-6.2 Astra (thinking high/max) | propietario | no disponible | 0,646 | 0,789 | propietaria | API |

## Limitaciones y advertencias

- La mejora en la metrica oficial procede principalmente de corregir el sesgo del base hacia la letra "B"; en la tarea de ranking el adaptador no supera al base (diferencia pareada -0,005, intervalo que cruza cero).
- Es un adaptador especializado en una unica tarea (elegir el momento mas divertido de un stream); no debe usarse como modelo general sin el base y sin validacion.
- Solo se han evaluado los idiomas en, id y ms; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y de sobreajuste al formato de transcripts de ElevenLabs Scribe; transcripts con otro formato pueden degradar el resultado.
- La licencia Apache-2.0 se hereda del base, pero el uso comercial del adaptador depende de la licencia y condiciones del modelo base Ministral-3-8B-Instruct-2512-BF16.
- El dataset de entrenamiento son 85 streams CC BY de 27 canales; los sesgos de esos canales (humor, idioma, tipo de audiencia) pueden trasladarse al adaptador.
- El modelo base responde con demasiada frecuencia la misma letra; si se usa en produccion conviene equilibrar el orden de las opciones.
- No se han publicado datos de latencia, throughput ni cuantizaciones validadas para este adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/hocky/kairos-ministral3-8b-v4-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Reproduccion: https://huggingface.co/datasets/hocky/kairos-laugh/tree/main/repro
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Codigo (rama ft-mistral): https://github.com/hockyy/halo/tree/ft-mistral/kairos
- Repositorio Halo: https://github.com/whitecircle/halo
