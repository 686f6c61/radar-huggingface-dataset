# kongclaves/aerocause-llama4-scout-17b-lora

## Resumen

AeroCause-Llama4-Scout-17B-16E es un adaptador LoRA construido sobre el modelo base `meta-llama/Llama-4-Scout-17B-16E-Instruct`, un transformer de mezcla de expertos (MoE) con 17.000 millones de parametros activos y 16 expertos desarrollado por Meta. El adaptador lo publica el usuario `kongclaves` y esta especializado en el analisis de causas raiz de incidentes de seguridad aerea, triaje de peligros criticos y debriefing operativo no punitivo, apoyandose en la taxonomia oficial del sistema ASRS (Aviation Safety Reporting System) de la NASA.

El modelo resuelve el problema de la codificacion estructurada y fundamentada en evidencia de informes de incidentes aereos: a partir de un relato en lenguaje natural, el adaptador produce analisis alineados con las categorias del ASRS. Se entrena mediante SFT con LoRA (rango 32, alpha 64) sobre un conjunto hibrido de 2.400 ejemplos verificados del dataset NASA ASRS mas 20.000 ejemplos de aumento de dominio y 10.000 de aumento general, todo ello dentro del flujo AutoScientist de la plataforma Adaption.

Su relevancia radica en que el autor reporta un 90,5 % de Domain Win Rate en la categoria Transportation del leaderboard de Adaption, con una ventaja de 35,5 puntos porcentuales sobre el segundo clasificado, y un 72,0 % de Task Win Rate. Es un adaptador pequeno (0,5 GB en el repositorio) que se apoya en un modelo base de gran tamano, lo que reduce el coste de especializacion frente al entrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 16 expertos, adaptador LoRA sobre Llama 4 Scout |
| Parametros totales | no disponible (el modelo base se describe como 17B activos / 16 expertos; el total no se detalla) |
| Parametros activos | 17.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (bitsandbytes) mencionado en los tags; no se detallan otras variantes |
| Idiomas soportados | ingles (en) |
| Licencia | llama4 (Llama 4 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-4-Scout-17B-16E-Instruct, un modelo de arquitectura MoE con 16 expertos y 17.000 millones de parametros activos. El entrenamiento es un SFT con LoRA de rango 32, alpha 64 y dropout 0,05, aplicado sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `shared_expert.{gate,up,down}_proj` y `feed_forward.{gate,up,down}_proj`. Se usa tasa de aprendizaje 2e-4 con programacion coseno (min_lr_ratio 0,1, warmup_ratio 0,05, weight_decay 0,01), 2 epocas y 410 pasos, con `train_on_inputs = False`.

Los datos de entrenamiento combinan 2.400 ejemplos verificados del dataset hibrido NASA ASRS con 20.000 ejemplos de aumento de dominio y 10.000 de aumento general. La perdida de entrenamiento desciende de 1,7451 a 0,8916, y la perdida de evaluacion converge de forma monotona de 1,0535 a 0,9468 entre la epoca 0,40 y la 2,00. El proceso se ejecuta dentro de la plataforma Adaption (Adaptive Data Blueprint, Hallucination Mitigation, Deduplication, Visualize y AutoScientist), en la iteracion 2 de 2 del flujo AutoScientist (run `ae16345b-e9e4-46b1-8beb-67cdc5983145`).

## Capacidades

- Generacion de texto conversacional en ingles orientada al dominio de seguridad aerea.
- Codificacion de causas raiz de incidentes segun la taxonomia NASA ASRS.
- Triaje de peligros criticos y priorizacion de riesgos operativos.
- Debriefing operativo no punitivo fundamentado en evidencia.
- Razonamiento multi-paso sobre informes de incidentes (segun el flujo de entrenamiento y la descripcion del autor).
- Capacidad multilingue: no disponible (solo se declara ingles).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Codificacion de informes ASRS: el adaptador recibe el relato en lenguaje natural de un incidente y devuelve la codificacion alineada con las categorias oficiales del ASRS, reduciendo el trabajo manual de clasificacion.
- Triaje de peligros en operaciones de vuelo: a partir de descripciones de eventos, el modelo prioriza los peligros criticos y sugiere el nivel de atencion, apoyandose en el entrenamiento con ejemplos verificados.
- Debriefing no punitivo tras incidentes: se emplea para generar resumenes operativos orientados al aprendizaje y no a la sancion, un uso coherente con el alcance declarado por el autor.
- Analisis de causas raiz en investigacion interna: equipos de seguridad de aerolineas pueden usar el adaptador para obtener hipotesis de causa raiz que luego validan investigadores humanos.
- Formacion y simulacion: generacion de escenarios y analisis de casos historicos del ASRS para entrenar a personal de seguridad operacional.
- Asistencia a auditores y reguladores: preanalisis de informes antes de la revision formal por parte de NTSB, FAA o DGCA, siempre como apoyo y no como sustituto.
- Procesamiento por lotes de corpus historicos: al ser un adaptador ligero (0,5 GB) sobre un modelo base, permite reutilizar el mismo despliegue para clasificar grandes volumenes de informes con la especializacion aplicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Domain Win Rate (Transportation, Adaption) | 90,5 % |
| Task Win Rate | 72,0 % |
| Normalised Score | +1,01 |
| Ventaja sobre el segundo clasificado | +35,5 pp (55 %) |
| Perdida de entrenamiento (paso 1 a 410) | 1,7451 a 0,8916 |
| Perdida de evaluacion (epoca 0,40 a 2,00) | 1,0535 a 0,9468 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas internas del leaderboard de Adaption y de convergencia del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 17B activos, el requisito dominante es el del modelo base completo.
- El repositorio del adaptador ocupa 0,5 GB; el modelo base requiere su propia huella de memoria, que no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base se situaria en el rango de A100/H100 para despliegue comodo, sin confirmacion del autor.
- Cabe en GPU de consumo: no disponible; el tag 4-bit (bitsandbytes) sugiere que se contempla cuantizacion, pero no se confirma que quepa en GPU consumer.
- Opciones de despliegue: `transformers` + `peft` (ejemplo de quickstart incluido); vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros activos | Contexto | Domain WR | Licencia |
|---|---|---|---|---|---|
| AeroCause-Llama4Scout-17B-16E (este) | Llama-4-Scout-17B-16E-Instruct | 17B | no disponible | 90,5 % | llama4 |
| AeroCause-Qwen3-4B-Multilingual | Qwen3-4B-Base | 4B | no disponible | 85,0 % | Apache-2.0 |
| AeroCause-Qwen3-4B-v2 | Qwen3-4B-Base | 4B | no disponible | 81,3 % | Apache-2.0 |
| AeroCause-Mixtral-8x7B | Mixtral-8x7B-Instruct-v0.1 | no disponible | no disponible | no disponible | no disponible |
| AeroCause-Llama3.3-70B | Llama-3.3-70B-Instruct-Reference | 70B | no disponible | no disponible | no disponible |

Todos los comparables son del mismo autor y forman parte de la suite de escalado de 6 ejecuciones y 4 arquitecturas. El adaptador de Llama 4 Scout obtiene el mayor Domain Win Rate (90,5 %) pero un Task Win Rate inferior (72,0 %) al de las variantes Qwen3-4B (85,4 % y 86,8 %), lo que sugiere un mejor comportamiento relativo en el dominio pero menor acierto absoluto en tareas concretas.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacidad multilingue.
- Alcance de investigacion no punitivo: el autor advierte explicitamente que no sustituye a investigaciones oficiales de NTSB, FAA o DGCA ni a determinaciones regulatorias.
- Riesgo de alucinacion: aunque el entrenamiento incluye mitigacion de alucinaciones segun el autor, no se aportan metricas especificas de fidelidad factual.
- Licencia Llama 4 Community License: impone restricciones de uso comercial y de redistribucion que deben revisarse antes de produccion; el dataset subyacente y los modelos Qwen3-4B son Apache-2.0, pero el adaptador hereda la licencia del modelo base.
- El Task Win Rate (72,0 %) es inferior al de las variantes Qwen3-4B del mismo autor, por lo que la eleccion depende del objetivo (dominio frente a tarea).
- No se documentan sesgos conocidos, longitud de contexto ni requisitos de hardware en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa independiente reportada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kongclaves/aerocause-llama4-scout-17b-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Dataset AeroCause ASRS: https://huggingface.co/datasets/kongclaves/aerocause-asrs
- Adaptador hermano multilingue: https://huggingface.co/kongclaves/aerocause-qwen3-4b-multilingual-lora
- Adaptador hermano v2 edge: https://huggingface.co/kongclaves/aerocause-qwen3-4b-v2-lora
- Plataforma Adaption: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
