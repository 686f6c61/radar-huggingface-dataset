# kongclaves/aerocause-qwen3-4b-multilingual-lora

## Resumen

AeroCause-4B-Multilingual es un adaptador LoRA multilingue de 4.000 millones de parametros (sobre el modelo base Qwen/Qwen3-4B-Base) desarrollado por kongclaves para el analisis de causas raiz de incidentes de seguridad aerea. El modelo esta especializado en la codificacion de incidentes segun la taxonomia oficial del NASA Aviation Safety Reporting System (ASRS), el triaje de peligros criticos y el debriefing operativo no punitivo.

El adaptador se entrena con datos del dataset kongclaves/aerocause-asrs (4.512 filas localizadas en ingles, frances, hindi y espanol, mas 12.000 de aumento de dominio y 5.000 de aumento general) y se distribuye bajo licencia Apache-2.0. Su relevancia radica en que ocupa la primera posicion en la tabla de liderazgo Transportation de Adaption con un 85,0% de Domain Win Rate, 30 puntos por delante del segundo clasificado.

La arquitectura es un adaptador PEFT/LoRA (r=64, alpha=128) sobre un transformer Qwen3-4B-Base, con capacidad de generacion de texto conversacional en cuatro idiomas y un enfoque especifico en analisis de seguridad en aviacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-4B-Base + adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base) + adaptador LoRA (r=64, alpha=128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr, hi, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA SFT entrenado con Adaption AutoScientist (iteracion 2 de 2) sobre Qwen/Qwen3-4B-Base. La configuracion LoRA utiliza rango 64, alpha 128, dropout 0,05 y modulos objetivo all-linear (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). Se entreno durante 3,0 epocas (507 pasos, batch_size 8, train_on_inputs=False) con tasa de aprendizaje 8e-5, scheduler coseno (min_lr_ratio 0,1, warmup_ratio 0,1, weight_decay 0,01).

Los datos de entrenamiento comprenden 4.512 filas localizadas del corpus NASA ASRS (2.400 en ingles, 704 en frances, 704 en hindi, 704 en espanol) mas 12.000 de aumento de dominio y 5.000 de aumento general. La perdida de entrenamiento evoluciono de 1,6309 a 0,9976 y la perdida de evaluacion de 1,1044 a 1,0175 con convergencia estrictamente monotona. La ampliacion multilingue del corpus (de 2.400 filas en ingles a 4.512 multilingues) elevo el Domain Win Rate del 81,3% al 85,0% y redujo la eval_loss final de 1,1416 a 1,0175.

## Capacidades

- Generacion de texto conversacional en ingles, frances, hindi y espanol.
- Codificacion de causas raiz de incidentes de aviacion segun la taxonomia NASA ASRS.
- Triaje de peligros criticos (NMAC, CFIT, incursion en pista, humo/fuego/humos).
- Debriefing operativo no punitivo con base en evidencia.
- Razonamiento multi-paso para analisis de narrativas de pilotos y ATC.
- Capacidad de grounding verificable: el 100% (29/29) de los peligros criticos citados estan fundamentados en hechos verificables de la narrativa, sin especulacion.
- Guardrail de seguridad no punitivo: 0 de 480 notas operativas extraibles contienen lenguaje punitivo.

## Casos de uso

- Analisis de incidentes de aviacion: el modelo puede procesar narrativas de pilotos y ATC y asignar codigos de causa raiz segun la taxonomia ASRS, reduciendo el tiempo de clasificacion manual en departamentos de seguridad operacional.
- Triaje de peligros criticos: identificacion automatica de eventos NMAC, CFIT, incursion en pista o humo/fuego para priorizar la investigacion de incidentes de mayor severidad.
- Debriefing operativo multilingue: generacion de informes no punitivos en ingles, frances, hindi y espanol para tripulaciones y personal de seguridad de aerolineas internacionales.
- Auditoria de calidad de datos ASRS: verificacion de que los informes generados citan hechos verificables de la narrativa original, util en flujos de control de calidad.
- Formacion de analistas de seguridad: asistente conversacional que ayuda a nuevos analistas a interpretar narrativas de incidentes y aplicar la taxonomia ASRS.
- Procesamiento de informes en multiples idiomas: clasificacion de reportes de seguridad presentados en frances, hindi o espanol sin necesidad de traduccion previa al ingles.

## Benchmarks y rendimiento

| Metrica | AeroCause-4B-Multilingual | AeroCause-4B-v2 (ingles) | AeroCause-Llama4Scout-17B |
|---|---|---|---|
| Task Win Rate | 85,4% | 86,8% | 72,0% |
| Domain Win Rate | 85,0% | 81,3% | 90,5% |
| Normalised Score | +1,21 | +1,39 | +1,01 |
| Eval Loss final | 1,0175 | no disponible | no disponible |

El modelo ocupa la primera posicion en la tabla de liderazgo Transportation de Adaption (2026-12-12 10:00 UTC) con un 85,0% de Domain Win Rate, 30,0 puntos por delante del segundo clasificado (55%). La ganancia multilingue respecto a la version v2 en ingles es de +3,7 puntos porcentuales en Domain Win Rate.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo base (4B) y el adaptador LoRA, se estima que puede ejecutarse en GPU consumer de gama alta, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible (no confirmado en la informacion).
- Opciones de despliegue: no disponible; el modelo se distribuye como adaptador PEFT (safetensors), por lo que requiere cargar el modelo base Qwen/Qwen3-4B-Base y aplicar el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Domain WR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AeroCause-4B-Multilingual | 4B + LoRA | no disponible | 85,0% | Apache-2.0 | Hugging Face (PEFT) |
| AeroCause-4B-v2 | 4B + LoRA | no disponible | 81,3% | Apache-2.0 | Hugging Face (LoRA + GGUF) |
| AeroCause-Llama4Scout-17B | 17B (16E MoE) + LoRA | no disponible | 90,5% | Apache-2.0 | Hugging Face (LoRA) |
| AeroCause-Mixtral-8x7B | 8x7B MoE + LoRA | no disponible | no disponible | no disponible | Hugging Face (LoRA) |

La comparativa se limita a los modelos de la misma familia AeroCause publicados por el mismo autor. No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el autor reporta un 100% de grounding en peligros criticos (29/29) y 0 especulacion en la auditoria Visualize, pero no se dispone de datos sobre el riesgo de alucinacion fuera del dominio de aviacion.
- Limitaciones de contexto o idioma: solo se soportan cuatro idiomas (en, fr, hi, es); no hay datos sobre el rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo es un adaptador LoRA que requiere el modelo base Qwen/Qwen3-4B-Base; no se dispone de datos sobre cuantizacion, latencia ni requisitos de hardware confirmados. El modelo esta especializado en aviacion y su rendimiento fuera de ese dominio no esta documentado.
- El modelo se creo para un challenge (HackCulture x Adaption Adaptive Intelligence Challenge) y las metricas de liderazgo corresponden a una fecha concreta (2026-12-12); pueden variar con el tiempo.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/kongclaves/aerocause-qwen3-4b-multilingual-lora
- Dataset: https://huggingface.co/datasets/kongclaves/aerocause-asrs
- Modelo v2 en ingles: https://huggingface.co/kongclaves/aerocause-qwen3-4b-v2-lora
- Modelo Llama4 Scout 17B: https://huggingface.co/kongclaves/aerocause-llama4-scout-17b-lora
- Kaggle Models: https://www.kaggle.com/models/kelechukwuagbo/aerocause-asrs
- Kaggle Dataset: https://www.kaggle.com/datasets/kelechukwuagbo/aerocause-asrs-aviation-root-cause-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
