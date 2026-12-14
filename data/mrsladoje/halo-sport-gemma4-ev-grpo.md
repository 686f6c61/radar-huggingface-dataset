# mrsladoje/halo-sport-gemma4-ev-grpo

## Resumen

Halo-Sport Gemma 4 (Full-EV GRPO) es un ajuste fino del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, desarrollado por el autor independiente mrsladoje como participacion en la competicion White Circle Halo (pista `ft-gemma`). El modelo resuelve un problema muy concreto: leer un instante de un partido de futbol descrito en texto (posiciones y velocidades de todos los jugadores, el balon y las opciones de pase y tiro) y seleccionar la opcion con mayor valor esperado, escribiendo para cada opcion la probabilidad de exito `p`, la ganancia `v`, el coste `c`, el EV calculado, una linea de auditoria y la decision final.

El checkpoint publicado es un unico modelo en bf16 que integra tres etapas de post-entrenamiento fusionadas: dos fases de SFT con LoRA y una fase de GRPO con un entorno de recompensa basado en un simulador de futbol propio. No requiere adaptadores ni paquetes adicionales. Su relevancia radica en la mejora medida frente al modelo base en la tarea de decision: skill de 0,744 frente a -0,047 del Gemma 4 base sobre 1.000 decisiones de 6 partidos no vistos, con una tasa de acierto top-1 del 73,5 % frente al 13,6 % del base.

El modelo hereda la arquitectura del Gemma 4 base (26B parametros totales con 4B activos, presumiblemente MoE segun la nomenclatura A4B), aunque la model card no detalla la arquitectura interna. Esta orientado a investigacion sobre toma de decisiones con recompensa de simulador y no debe usarse para apuestas ni decisiones criticas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en google/gemma-4-26B-A4B-it; detalles internos no disponibles |
| Parametros totales | 26B (segun nomenclatura del modelo base; no verificado) |
| Parametros activos | 4B (segun nomenclatura del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un modelo multimodal de Google con 26B parametros totales y 4B activos. Sobre esa base se aplican tres etapas de post-entrenamiento documentadas en la model card. La primera es un SFT (SFT v5) con 32.665 filas de datos, usando un adaptador LoRA de rango 32 y alpha 64 durante 1 epoca con semilla 42, sobre las proyecciones de atencion (`q/k/v/o_proj`) y el MLP denso (`gate/up/down_proj`) de las capas de texto. La segunda es un SFT de esquema (sft-v5g) con 4.465 filas, un nuevo LoRA r32 sobre el modelo v5 ya fusionado, 2 epocas y semilla 42.

La tercera etapa es un GRPO con entorno de recompensa ("Full-EV GRPO", linaje f303) sobre 1.451 prompts, con un adaptador LoRA r64 entrenado solo sobre las proyecciones de atencion. La recompensa proviene de un simulador de futbol propio (motor `bb2bd150`), no de un modelo juez, y evalua la eleccion, los valores `p`, `v/c`, la justificacion, la aritmetica y la linea de auditoria. No se entrena ningun peso de experto, router ni vision. El checkpoint final es la fusion del modelo base con el adaptador de la etapa 2 y el de la etapa 3 mediante el script `merge_peft_adapters.py` del repositorio Halo, con hashes de adaptadores que coinciden con la evaluacion sellada. Los datos de tracking provienen de IDSSE (DFL Bundesliga, CC BY 4.0) y SkillCorner Open Data (MIT); no se usaron datos de StatsBomb, SportD ni World Cup en entrenamiento.

## Capacidades

- Toma de decisiones sobre momentos de futbol descritos en texto, seleccionando la opcion de pase o tiro con mayor valor esperado.
- Generacion de estimaciones calibradas de probabilidad de exito (`p`), ganancia (`v`) y coste (`c`) por opcion.
- Calculo aritmetico del EV y produccion de una linea de auditoria explicita junto a la decision.
- Formato de salida estructurado segun el esquema entrenado (decision format), activado mediante el system prompt de `halo_sport/eval/prompts.py`.
- Capacidades generales heredadas del Gemma 4 base: MMLU 0,794, IFEval prompt-strict 0,883 y GSM8K 0,956 en modo greedy, practicamente identicas al base.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: ninguna adicional documentada (no se menciona thinking mode, vision operativa ni audio).

## Casos de uso

- Investigacion en toma de decisiones con recompensa de simulador: el modelo sirve como referencia para estudiar como el GRPO con recompensa de entorno mejora la seleccion de acciones frente al modelo base y frente a prompting avanzado (GEPA, razonamiento paso a paso).
- Analisis tactico asistido: dado un frame de tracking convertido a texto, el modelo propone la mejor opcion de pase o tiro y justifica la decision con probabilidades y valores esperados, util para scouting y analisis post-partido.
- Evaluacion de modelos de decision: al estar sellado y documentado con hashes, puede usarse como baseline reproducible en benchmarks de decision deportiva (M1, M2, M3).
- Generacion de datos sinteticos de decision: sus salidas con `p`, `v`, `c` y auditoria pueden servir para aumentar datasets de entrenamiento de otros modelos de decision.
- Estudio de calibracion de probabilidades: la metrica Brier (0,119 frente a 0,224 del base) lo hace util para analizar la calibracion de estimaciones de exito en acciones deportivas.
- Docencia e investigacion sobre post-entrenamiento: el linaje completo (SFT v5, SFT esquema, GRPO f303) con configuraciones y semillas permite reproducir y estudiar cada etapa por separado.
- Analisis de robustez fuera de dominio: los resultados negativos documentados (poker, apuestas sobre conocimiento propio) permiten estudiar la transferencia limitada de reglas de decision aprendidas.

## Benchmarks y rendimiento

Evaluacion sellada sobre datos retenidos; media de semillas 42, 43 y 44 a temperatura 0,8.

| Metrica | Base | EV-GRPO |
|---|---|---|
| M1 skill, 1.000 decisiones, 6 partidos no vistos (principal) | -0,047 | 0,744 [0,719; 0,770] |
| M1 top-1 (elige la mejor opcion) | 13,6 % | 73,5 % |
| M2 Brier de `p` en pases reales (menor es mejor) | 0,224 | 0,119 |
| M3 skill, decisiones SportD World Cup (1.421) | 0,016 | 0,474 |
| M6 MMLU / IFEval prompt-strict / GSM8K (greedy) | 0,806 / 0,885 / 0,956 | 0,794 / 0,883 / 0,956 |
| Formato Halo filtrado en respuestas generales | 0 de 750 | 0 de 750 |

Comparacion con modelos frontera en la misma tarea: en una porcion emparejada de 100 items donde EV-GRPO obtiene +0,741, Claude Opus 5.5 obtiene +0,468 con prompt de razonamiento y +0,453 con prompt GEPA; `gpt-6.2-astra` (Codex) obtiene +0,422 en los 54 items que respondio, donde EV-GRPO obtiene +0,720. El prompting no cierra la brecha: el Gemma 4 base obtiene +0,029 con 8 ejemplos, +0,022 con razonamiento paso a paso y +0,073 con prompt evolucionado por GEPA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 51,6 GB, coherente con un checkpoint bf16 de 26B parametros, pero el recuento de parametros no esta verificado y no se infiere VRAM a partir del tamano de pesos.
- GPU recomendadas: no disponible. Por tamano (26B), cabria esperar necesidad de GPU de datacenter (A100, H100) en bf16, pero no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se ejecuta con la imagen oficial `public.ecr.aws/whitecircle/halo:hopper-1.3.0` mediante `python -m halo_sport.jobs.submit_eval`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Skill M1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-Sport Gemma 4 EV-GRPO | 26B (4B activos, no verificado) | no disponible | 0,744 | Apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B (4B activos, no verificado) | no disponible | -0,047 | Apache-2.0 | Hugging Face |
| Claude Opus 5.5 (con prompt de razonamiento) | no disponible | no disponible | 0,468* | propietaria | API |
| gpt-6.2-astra (Codex) | no disponible | no disponible | 0,422* | propietaria | API |

*Resultados sobre porciones emparejadas de items, no sobre el conjunto completo de 1.000 decisiones.

## Limitaciones y advertencias

- La habilidad de decision depende del formato de entrada entrenado. Formulada en lenguaje natural, ningun modelo entrenado supera claramente al base.
- La regla no transfiere a poker (M10a) ni a apuestas sobre el propio conocimiento (R3); en R3 el modelo queda 0,27 de skill por debajo del base con el mismo prompt de razonamiento.
- Las estimaciones de probabilidad siguen moviendose con el EV (M4 rho = 0,49; la banda objetivo es entre -0,16 y 0), lo que indica calibracion imperfecta.
- Riesgo de alucinacion en respuestas generales: no cuantificado en la informacion disponible, aunque el formato Halo no se filtra en respuestas generales (0 de 750).
- Solo soporta ingles segun la model card.
- Uso restringido por el autor: no debe emplearse para apuestas ni para decisiones criticas de seguridad. Su proposito declarado es la investigacion sobre toma de decisiones con recompensa de simulador.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no lo recomienda para produccion fuera del ambito de investigacion.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de hardware a partir del tamano del repositorio.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrsladoje/halo-sport-gemma4-ev-grpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/mrsladoje/halo-sport-training-data
- Dataset de evaluacion: https://huggingface.co/datasets/mrsladoje/halo-sport-eval
- Adaptador etapa 1 (SFT v5): https://huggingface.co/mrsladoje/halo-sport-gemma4-stage1-format-sft
- Adaptador etapa 2 (schema SFT): https://huggingface.co/mrsladoje/halo-sport-gemma4-stage2-schema-sft
- Checkpoint etapa 3 (GRPO seed 303): https://huggingface.co/mrsladoje/halo-sport-gemma4-stage3-grpo-seed303
- Repositorio de codigo y evaluacion: https://github.com/mrsladoje/halo/tree/work
- Imagen Docker de Halo: public.ecr.aws/whitecircle/halo:hopper-1.3.0
