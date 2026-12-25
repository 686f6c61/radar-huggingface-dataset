# massivetexts/ocsai2-12B-paper-lora

## Resumen

Ocsai 2 (Gemma 4 12B), split de paper, es un adaptador LoRA de rango 64 que convierte a Gemma 4 12B en un evaluador automatico de originalidad en tareas de pensamiento divergente (pruebas de usos alternativos y similares), con una puntuacion de 1.0 a 5.0. Lo desarrolla massivetexts y se publica bajo licencia Apache 2.0 en Hugging Face, con el modelo base `google/gemma-4-12B-it`.

El adaptador se ha entrenado con 155.612 ejemplos (4.744 de validacion) de puntuaciones humanas procedentes de estudios previos de creatividad, con un diseno cross-lingual: las respuestas se traducen automaticamente, se agrupan por idea y se asigna una unica puntuacion por cluster, de modo que la misma idea recibe la misma nota en cualquier idioma. El modelo sirve a Open Creativity Scoring (`openscoring.du.edu`) como `ocsai2-12B-paper`.

Su relevancia radica en que ofrece una alternativa abierta y reproducible a los evaluadores propietarios de creatividad: en el conjunto de test de 14.486 respuestas alcanza una correlacion de Pearson r = .815 (RMSE 0.474) frente a las valoraciones humanas, muy cerca del fine-tune de GPT-4.1-mini (r = .824, RMSE 0.461). El repositorio contiene solo el adaptador (1,1 GB); existe una copia fusionada en 8 bits para servir directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA de rango 64 sobre google/gemma-4-12B-it) |
| Parametros totales | 12B (modelo base Gemma 4 12B); el adaptador LoRA es un subconjunto adicional sobre el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una copia fusionada en 8 bits en otro repo) |
| Idiomas soportados | 11: en, es, fr, de, it, nl, pl, ru, ar, zh, he |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEft/LoRA adapter); galeria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 sobre Gemma 4 12B instruct, entrenado por SFT (supervised fine-tuning) sobre pares de (prompt de evaluacion, puntuacion humana). Los datos provienen de 17 estudios de pensamiento divergente (Acar et al. 2024; Beaty et al. 2018; Beaty & Silvia 2012; DiStefano et al. 2024; Dumas et al. 2020; Hass 2017; Hass et al. 2018; Hofelich Mohr et al. 2016; Patterson et al. 2023; Silvia et al. 2008, 2009, 2017; Yang et al. 2023), con 101.063 respuestas unicas en once idiomas, todas reescaladas a la escala 1-5. Solo la tarea de usos alternativos (Alternate Uses) es multilingue; las otras cuatro tareas son solo en ingles.

La innovacion principal es el esquema cross-lingual y la gestion del readout. El diseno agrupa respuestas que expresan la misma idea entre idiomas y asigna a cada cluster una puntuacion unica, contribuyendo con filas en idioma original y traducido. El readout no es generativo: el modelo debe producir una puntuacion de tres tokens (digito, punto, digito) y el codigo evalua por log-probabilidad las 41 candidatas `1.0` ... `5.0`, reportando weighted@5 (media ponderada por probabilidad de las cinco candidatas mas probables), su masa de probabilidad (confidence) y top-1. Esta heuristica evita problemas de parsing. No se ha publicado uso de RLHF ni DPO; el entrenamiento es unicamente SFT.

## Capacidades

- Puntuacion de originalidad en escala 1.0-5.0 en tareas de pensamiento divergente (Alternate Uses y similares), con readout por log-probabilidad (weighted@5, confidence, top-1).
- Evaluacion multilingue en once idiomas con una escala comun gracias al diseno de clusters.
- Acepta el formato de prompt opcional y flexible: `TASK` y `TASK QUESTION`, mas `PROMPT`, `LANGUAGE` y `RESPONSE` en backticks; las lineas opcionales se eliminaron aleatoriamente durante entrenamiento.
- Pensamiento desactivado por defecto en el template de chat (`enable_thinking=False`), orientado a salida corta de tres tokens.
- No disena como modelo generativo de texto libre: su proposito es el scoring; no se documentan tool calling, agentes ni vision.
- Capacidad multilingue cross-lingual: respuestas que expresan la misma idea puntuan igual en cualquier idioma segun el diseno de entrenamiento.

## Casos de uso

- Evaluacion de pruebas de creatividad en investigacion: el modelo puntua en tiempo real respuestas de la tarea de usos alternativos, sustituyendo o complementando el trabajo de jueces humanos, con r = .815 sobre el test oficial.
- Clasificacion de bancos de respuestas en estudios longitudinales: puede procesar lotes de respuestas y estandarizar puntuaciones 1-5, lo que reduce la deriva entre evaluadores.
- Investigacion cross-lingual: gracias al diseno de clusters, permite comparar originalidad de respuestas en ingles, espanol, frances, aleman, italiano, neerlandes, polaco, ruso, arabe, chino y hebreo bajo una misma escala.
- Generacion de datos de entrenamiento para modelos creativos: las puntuaciones del evaluador sirven como senal de recompensa o filtro de calidad (policy scoring) en pipelines de RLHF o DPO para modelos de generacion.
- Evaluacion comparativa de chatbots creativos: permite medir si dos versiones de un asistente producen respuestas mas originales a un mismo prompt, integrado en pipelines de evaluacion automatizada.
- Servicio de API de scoring en entornos educativos o de investigacion: se puede desplegar con vLLM o en GPU cloud y mantener en caliente para puntuacion en tiempo real, segun la guia de self-hosting del repositorio.
- Screening de tareas no vistas: sirve como punto de partida para evaluar tareas nuevas, aunque el autor recomienda validar el acuerdo con jueces humanos en la tarea propia antes de fiarse del modelo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 14.486 respuestas (una ejecucion, una semilla):

| Métrica | r (Pearson) | RMSE |
|---|---:|---:|
| weighted@5 (puntuacion reportada) | .815 | 0.474 |
| top-1 (puntuacion mas probable) | .787 | 0.521 |
| GPT-4.1-mini Ocsai 2 (referencia) | .824 | 0.461 |

Por idioma se reportan: ingles r = .849 (RMSE 0.458, n = 5.701); italiano r = .68 (RMSE 0.55, n = 1.229); hebreo r = .65 (RMSE 0.76, n = 123); espanol r = .59 (RMSE 0.50, n = 91); arabe r = .44 (RMSE 0.93, n = 113). Los conjuntos pequenos hacen que estas estimaciones tengan intervalos anchos.

## Requisitos de hardware

- El adaptador LoRA se usa sobre Gemma 4 12B en bf16; el repositorio pesa 1,1 GB (solo adaptador).
- VRAM para inferencia en bf16: no disponible en la documentacion; por el tamano del base, requiere GPU de gama alta para bf16 y las cuantizaciones del base son las que determinan el requisito. Se menciona una copia fusionada en 8 bits (`massivetexts/ocsai2-12B-paper`) para servidores.
- GPU recomendadas: no disponible explicitamente; el autor remite a una guia de self-hosting con GPU NVIDIA propia o GPU cloud por segundo.
- Cabida en GPU consumer: no disponible; depende de la cuantizacion del base Gemma 4 12B.
- Despliegue: el adaptador via PEFT/transformers; el modelo fusionado en 8 bits esta pensado para servidor. La guia del repositorio cubre ejecucion en NVIDIA y en cloud pay-per-second, ademas de un modo "warm" para scoring en tiempo real.
- Latencia y throughput: no disponible. El readout requiere evaluar 41 candidatas por prompt, lo que reperesenta coste adicional frente a una generacion de tres tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (r, RMSE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocsai 2 (Gemma 4 12B), paper LoRA | 12B base + adaptador | no disponible | .815 / 0.474 | Apache 2.0 | Hugging Face (peft) |
| Ocsai 2 (Gemma 4 31B) | 31B base + adaptador | no disponible | no disponible en este texto; en tareas no vistas, a nivel de GPT-4.1-mini | no disponible | Hugging Face |
| GPT-4.1-mini Ocsai 2 fine-tune | no disponible (propietario) | no disponible | .824 / 0.461 | propietaria | via API |

El detalle por tarea no vista solo se reporta para el 31B; este adaptador de 12B no tiene resultado separado en esa comparacion.

## Limitaciones y advertencias

- El modelo es un evaluador: estima juicios humanos de originalidad, no es una medida de una persona. No debe usarse para evaluar individuos.
- Idiomas con poca formacion original: arabe (r = .44), espanol (.59), hebreo (.65) e italiano (.68) empeoran notablemente; los conjuntos de test son pequenos, con estimaciones de intervalo anchas.
- Tareas no vistas: el acuerdo baja respecto a tareas entrenadas; hay que validar en la tarea propia antes de confiar en las puntuaciones.
- Una sola ejecucion por modelo y semilla: no se ha medido la variabilidad entre semillas.
- La tarea de evaluacion asume un formato de prompt concreto generado por `Ocsai2_Prompter`; aunque admite subconjuntos de lineas, la salida debe interpretarse por log-probabilidad de las 41 candidatas, no mediante generacion y parseo.
- La licencia Apache 2.0 del adaptador no exime de comprobar los terminos del modelo base Gemma 4 12B en uso comercial.
- Las pruebas de usos alternativos son multilingues, pero las otras cuatro tareas son solo en ingles, lo que limita el uso en esos dominios fuera del ingles.
- No se documentan sesgos y riesgos de alucinacion; al no ser un modelo generativo abierto, el riesgo se limita a la calibracion de la puntuacion en dominios no vistos.

## Enlaces

- Adaptador LoRA: https://huggingface.co/massivetexts/ocsai2-12B-paper-lora
- Copia fusionada 8-bit: https://huggingface.co/massivetexts/ocsai2-12B-paper
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio Ocsai (codigo, prompter): https://github.com/massivetexts/ocsai
- Prompter concreto: https://github.com/massivetexts/ocsai/blob/main/ocsai/prompter/ocsai2_prompter.py
- Guia de self-hosting: https://github.com/massivetexts/ocsai/blob/main/docs/self-hosting-ocsai2.md
- Servicio Open Creativity Scoring: https://openscoring.du.edu

Resultados de busqueda web no relevantes: los enlaces proporcionados corresponden a The Irish News en MSN y no guardan relacion con el modelo, por lo que no se incluyen como referencias tecnicas.
