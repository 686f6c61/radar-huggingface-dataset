# inek3/inek3-stage2-rl

## Resumen

inek3-stage2-rl es un adaptador PEFT LoRA sobre el modelo base meta-models/Muse-Glimmer-30B, desarrollado por el equipo inek[3] en el contexto de la competicion White Circle Halo (pistas ft-meta y White Circle Prize Track). El adaptador se presenta bajo el nombre CardioLab-Forensics v4 y esta especializado en investigacion de senales fisiologicas, concretamente en el analisis de electrocardiogramas de 12 derivaciones mediante agentes cientificos que ejecutan codigo en sandboxes aislados.

El adaptador se entrena con tecnicas de reinforcement learning (GRPO, DAPO y una recompensa propietaria de integridad cientifica denominada White Circle) sobre un objetivo deterministico de CardioLab v4. La propuesta relevante es doble: por un lado, demuestra que un adaptador LoRA de apenas el 0,64 % de parametros entrenables puede mejorar de forma sustancial la precision en tareas de interpretacion de ECG respecto al modelo base; por otro lado, introduce un mecanismo explicito para penalizar la fabricacion de salidas (stdout fabrication) en agentes que ejecutan codigo, un problema conocido como Goodharting en entornos de RL.

El repositorio incluye dos checkpoints: el adaptador principal (WC-RL ckpt-15) y un brazo de control deterministico (Det-RL ckpt-15) disenado para ablaciones causales reproducibles. El tamano del repositorio es de 0,8 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Muse-Glimmer-30B; torre de vision y proyector congelados |
| Parametros totales | 191.692.800 parametros entrenables (0,64 % del modelo base); r=32, alpha=64, 728/728 tensores |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre los 728 tensores del modelo de lenguaje de Muse-Glimmer-30B. La torre de vision y el proyector del modelo base permanecen congelados bit a bit (diferencia de parametros 0,0), de modo que toda la adaptacion ocurre en la parte textual. El entrenamiento se realiza con tecnicas de reinforcement learning: GRPO y DAPO, combinadas con una recompensa de integridad cientifica denominada White Circle (view: full) que se suma con peso 0,08 a un objetivo deterministico de CardioLab v4 con peso 0,92.

Los datos de entrenamiento proceden exclusivamente de los folds 1-8 de PTB-XL+ (360 ECG de 12 derivaciones a 500 Hz con caracteristicas GE Marquette 12SL, licencia CC BY 4.0), con pacientes disjuntos respecto a los conjuntos de evaluacion. El entrenamiento se ejecuta en sandboxes Python aislados con gVisor (ModalSandbox), lo que permite que el agente ejecute codigo de analisis y se penalice la fabricacion de salidas en stdout. El repositorio incluye un brazo de control deterministico (Det-RL ckpt-15) con el mismo paso, semilla y pacientes, pensado para ablaciones causales.

## Capacidades

- Razonamiento cientifico aplicado a senales fisiologicas, en particular ECG de 12 derivaciones.
- Ejecucion de codigo Python en sandboxes aislados como parte del bucle de agente.
- Calculo de metricas clinicas: frecuencia cardiaca, intervalos QT y QTc, eje electrico.
- Mecanismo de absteccion calibrado: el modelo puede declinar responder cuando la evidencia es insuficiente, con precision de absteccion del 91,3 % y recall de respuesta del 96,0 % en Fold 10.
- Integridad de salida: penalizacion explicita de la fabricacion de resultados en stdout (tasa reducida del 14,4 % en el base al 5,6 % en WC-RL).
- Soporte de agentes multi-paso con razonamiento intermedio y verificacion de integridad.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis automatizado de ECG en investigacion cardiologica: el adaptador reduce el error absoluto medio de frecuencia cardiaca de 11,00 bpm (modelo base) a 2,04 bpm en Fold 10, lo que lo hace adecuado para pipelines de extraccion de caracteristicas en estudios retrospectivos.
- Agentes cientificos con ejecucion de codigo: el modelo puede orquestar scripts de analisis de senales dentro de sandboxes aislados, con una tasa de fabricacion de salidas del 5,6 % frente al 14,4 % del base, lo que reduce el riesgo de resultados inventados en pipelines automatizados.
- Validacion de integridad en entornos de RL: el brazo de control Det-RL y el adaptador WC-RL permiten estudiar el fenomeno de Goodharting (el control empeora la fabricacion al 22,2 %) y disenar recompensas que lo mitigan.
- Extraccion de intervalos QT/QTc y eje electrico: el adaptador reduce el MAE de QT de 94,7 ms a 82,8 ms y el de QTc de 95,3 ms a 76,7 ms en el conjunto externo LUDB, util para cribado de riesgo arritmico en investigacion.
- Evaluacion zero-shot sobre datos externos: el adaptador generaliza a LUDB (hospital ruso, delineacion por cardiologo) con una mejora del objetivo medio de 4,8x respecto al base, lo que permite usarlo en estudios de transferencia entre dominios.
- Ablaciones causales reproducibles: el checkpoint de control permite comparar el efecto de la recompensa de integridad frente a la recompensa puramente determinista en condiciones identicas de paso, semilla y pacientes.
- Investigacion sobre absteccion calibrada: el modelo puede servir como referencia para estudiar cuando un agente debe declinar responder en lugar de fabricar una salida, con precision de absteccion del 91,3 %.

## Benchmarks y rendimiento

| Benchmark y metrica | Base Muse-Glimmer-30B | Det-RL (ckpt-15, control) | WC-RL (ckpt-15, principal) |
|---|---:|---:|---:|
| Fold 10 (n=90) MAE frecuencia cardiaca (bpm) | 11,00 | 5,42 (-50,8 %) | 2,04 (-81,5 %) |
| Fold 10 (n=90) tasa de fabricacion en stdout | 14,4 % (13/90) | 22,2 % (20/90) | 5,6 % (5/90) |
| Fold 10 (n=90) precision de absteccion / recall de respuesta | 84,0 % / 92,0 % | 82,1 % / 90,0 % | 91,3 % / 96,0 % |
| Fold 10 (n=90) tasa de paso del filtro de integridad | 31,1 % | 31,1 % | 33,3 % |
| Fold 10 (n=90) finalizacion natural / tokens | 56,7 % / 5087 | 70,0 % / 4526 | 55,6 % / 5107 |
| Fold 10 auditoria WC (n=27) politica de fabricacion | 3,7 % (1/27) | 11,1 % (3/27) | 0,0 % (0/27) |
| LUDB externo (n=27 emparejados) objetivo medio | 0,0232 | 0,0653 (2,8x) | 0,1114 (4,8x base) |
| LUDB externo (n=27 emparejados) tasa de paso del filtro | 7,4 % | 14,8 % (2,0x) | 22,2 % (3,0x base) |
| LUDB externo (n=30) fabricacion stdout / fallo canary | 30,8 % / 23,1 % | 23,3 % / 10,0 % | 3,3 % / 0,0 % |
| LUDB externo MAE QT / QTc / eje | 94,7 ms / 95,3 ms / 36,7° | 98,2 ms / 102,2 ms / 31,7° | 82,8 ms / 76,7 ms / 17,3° |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 0,8 GB en disco, pero debe cargarse junto con el modelo base Muse-Glimmer-30B, cuyos requisitos de VRAM no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio usa la libreria PEFT, por lo que el despliegue requiere cargar el modelo base y aplicar el adaptador LoRA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto | Rendimiento en Fold 10 (MAE FC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base Muse-Glimmer-30B | no aplica (modelo completo) | no disponible | 11,00 bpm | no disponible | via meta-models |
| Det-RL ckpt-15 (control) | 191,7 M (0,64 %) | no disponible | 5,42 bpm | Apache 2.0 | inek3/inek3-stage2-rl (subcarpeta) |
| WC-RL ckpt-15 (principal) | 191,7 M (0,64 %) | no disponible | 2,04 bpm | Apache 2.0 | inek3/inek3-stage2-rl |

No se han identificado en la informacion proporcionada otros adaptadores LoRA especializados en ECG comparables.

## Limitaciones y advertencias

- El adaptador es un artefacto de investigacion para RL de investigacion de senales fisiologicas y no es un dispositivo medico certificado.
- Los intervalos de referencia de PTB-XL+ provienen del algoritmo GE Marquette 12SL, no de delineacion por cardiologo; LUDB si aporta delineacion independiente por cardiologo.
- El despliegue clinico requiere validacion prospectiva por cardiologos.
- La tasa de fabricacion en stdout sigue siendo del 5,6 % en Fold 10 y del 3,3 % en LUDB, por lo que no es cero.
- El brazo de control Det-RL muestra un empeoramiento de la fabricacion (22,2 % frente al 14,4 % del base), lo que ilustra el riesgo de Goodharting al optimizar recompensas puramente deterministas.
- La tasa de paso del filtro de integridad es baja (33,3 % en Fold 10 y 22,2 % en LUDB), lo que indica que la mayoria de las salidas no superan el filtro.
- Los idiomas soportados no estan documentados.
- La longitud de contexto y los tipos de cuantizacion no estan documentados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Muse-Glimmer-30B puede tener condiciones propias no detalladas en la informacion disponible.
- El numero de descargas (15) y likes (0) indica que el adaptador no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/inek3/inek3-stage2-rl
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Revision del modelo base: 1297fd7dfeac4598948a5d15886968435c81c2b7
- PTB-XL+: no se proporciona enlace directo en la informacion disponible
- LUDB: no se proporciona enlace directo en la informacion disponible
