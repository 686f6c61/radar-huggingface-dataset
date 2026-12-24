# gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA

## Resumen

Kinesis-JEPA M2 OpenSolved-ZTCTA es un modelo de mundo latente (world model) de 4,53 millones de parametros desarrollado por el autor de Hugging Face gatilin (Xu Lin), dentro del proyecto Kinesis. Implementa una ablacion controlada de la arquitectura JEPA (Joint Embedding Predictive Architecture) orientada a IA encarnada y robótica visuomotora: combina una alineación de tangente centrada sin plantilla (Zero-Template Centered Tangent Alignment, ZT-CTA) con un actor de intencion de cuatro ranuras (`FourSlotIntentActor`) y un predictor residual causal de un paso.

El modelo esta entrenado sobre el mismo conjunto de datos dual-view de MuJoCo LIBERO que el resto de la suite de ablacion (4.706 fotogramas, 3.061 ventanas de entrenamiento y 554 de validacion), lo que permite aislar la contribucion de la alineacion lenguaje-desplazamiento frente a las variantes M0 y M1. Su relevancia actual radica en que sirve como referencia experimental reproducible para estudiar como distintas cabezas de representacion afectan al drift de rollout, la sorpresa visual y la generalizacion a verbos antonimos no vistos.

No es un modelo de lenguaje generativo: no procesa texto libre ni conversacion, sino representaciones latentes de observaciones visuales y comandos de accion en un bucle de prediccion y control para robots.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `OpenSolvedZTCTAModel` (`m2_open_solved_ztcta`): JEPA con cabeza `CenteredTangentAlignHead` (`fiber_rank=16`), `FourSlotIntentActor` (`[z_t, m_t, z_t * m_t, A(a_{t-1})]`) y predictor residual causal de 1 paso |
| Parametros totales | 4.528.035 elementos de tensor (4.526.210 entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: ventana de rollout temporal t+1 / t+4 / t+8 / t+16) |
| Tipos de cuantizacion | no disponible (pesos exportados en F32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; trabaja con comandos verbales direccionales en LIBERO) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`m2_open_solved_ztcta.pt`) y safetensors (`model.safetensors`, F32), mas `config.json` |

## Arquitectura y entrenamiento

La arquitectura es un world model latente de tipo JEPA con una dimension latente de 256. La cabeza `CenteredTangentAlignHead` aplica una alineacion de tangente centrada con rango de fibra 16 entre el comando verbal y el desplazamiento latente predicho, sin plantillas de texto predefinidas. El actor consume cuatro ranuras informativas: estado latente actual `z_t`, intencion `m_t`, su producto `z_t * m_t` y la accion previa transformada `A(a_{t-1})`. El predictor es un residual causal de un solo paso, que substituye al rollout factorizado `4 x 4` en BPTT de la variante Roll-JEPA (M1) y prescinde de EMA y VICReg.

El entrenamiento se realizo sobre el dataset dual-view de MuJoCo LIBERO con 4.706 fotogramas, dividido en 3.061 ventanas de entrenamiento y 554 de validacion, compuesto por 56 clips de verbos direccionales y 12 pares de antonimos no vistos. El autor indica que no se utilizaron coordenadas 3D privilegiadas de objetos. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Prediccion de estado visual futuro en espacio latente para entornos roboticos simulados (MuJoCo LIBERO).
- Alineacion entre comandos verbales direccionales y desplazamientos latentes (Zero-Template Centered Tangent Alignment).
- Rollout multi-horizonte: prediccion a t+1, t+4, t+8 y t+16 con deterioro controlado del coseno (de 0,9920 a 0,8837).
- Deteccion visual de sorpresa para fallos de entorno (ROC-AUC de 0,9601 global, 0,9988 en teleport y 0,9213 en slip), util para monitorizacion y trigger de replanificacion.
- Generacion de acciones por chunk visuomotor (step-1 MAE 0,0880; MAE global 0,1050).
- Soporte de control en bucle cerrado de un paso en simulacion LIBERO, aunque con rendimiento nulo en el modo puramente visual evaluado.
- No dispone de soporte de tool calling, agentes conversacionales, capacidades multilingues, vision generativa ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en representaciones JEPA: como punto de comparacion controlado frente a M0 y M1 dentro de la suite Kinesis para medir el impacto de la cabeza ZT-CTA en la generalizacion semantica.
- Deteccion de anomalias en simulacion robótica: usar la puntuacion de sorpresa visual (ROC-AUC 0,9601) para activar envios a operador o replanificacion ante eventos como teleports o deslizamientos de agarre.
- Estudio de alineacion lenguaje-accion: analizar por que el modelo logra solo un 16,7 % de inversion correcta en antonimos no vistos, como diagnostico de sesgos direccionales en world models latentes.
- Evaluacion de drift en rollout: monitorizar el coseno a t+16 (0,8837) y el Rel-L2 (0,4561) para decidir horizontes maximos de planificacion permitidos en un MPC o planificador jerarquico.
- Benchmarking de eficiencia en hardware Apple Silicon: con 7,61 ms (131,4 Hz) en M3 Max via MPS, puede usarse como world model de baja latencia en prototipos de robots de bajo coste.
- Pruebas de integracion de actores por chunk: emplear el `FourSlotIntentActor` para validar pipelines de conversion de intenciones en comandos de accion en entornos de investigacion MuJoCo.
- Docencia y reproduccion de ablaciones: al ser un checkpoint pequeno (4,53 M) y con licencia Apache-2.0, es adecuado para replicar experimentos en laboratorios con recursos limitados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Valor |
|---|---:|
| Coseno de rollout t+1 / t+4 / t+8 / t+16 | 0,9920 / 0,9726 / 0,9396 / 0,8837 |
| Deriva Rel-L2 de rollout t+1 / t+4 / t+8 / t+16 | 0,0988 / 0,2021 / 0,3142 / 0,4561 |
| Rango efectivo ID / OOD | 7,01 / 7,29 (dead_dims=0) |
| MAE de chunk de accion (global / step-1) | 0,1050 / 0,0880 |
| ROC-AUC de sorpresa visual (global / teleport / slip) | 0,9601 / 0,9988 / 0,9213 |
| Precision de inversion en antonimos no vistos | 16,7 % (antisim=25,0 %, mutual_cos=0,4292) |
| Tasa de exito de LIBERO puramente visual en bucle cerrado | 0,0 % (0/8) |
| Latencia de inferencia y frecuencia en Apple M3 Max (MPS) | 7,61 ms / 131,4 Hz |

No se han publicado resultados de benchmarks estandar de IA (MMLU, HumanEval, GSM8K), ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en F32 dado el tamano de 4,53 M parametros; en practica cabe en cualquier GPU moderna y en CPU.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el autor reporta ejecucion en Apple M3 Max con MPS a 7,61 ms por paso.
- Cabe en GPU de consumo: si, desde GPU integradas o RTX de gama baja hasta RTX 4090/A100/H100 sin limitaciones de memoria.
- Opciones de despliegue: PyTorch nativo cargando `m2_open_solved_ztcta.pt` o el export `model.safetensors`; requiere el paquete `jepa_lab` del repositorio Kinesis en `PYTHONPATH`. No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 7,61 ms por paso (131,4 Hz) en M3 Max via MPS segun el autor; en GPU dedicada se espera menor latencia, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Dim latente | Contexto | Metricas clave | Licencia |
|---|---|---:|---:|---|---|---|
| Kinesis-JEPA M2 (este) | Ablacion ZT-CTA | 4,53 M | 256 | rollout t+16 | cos(t+16)=0,8837; Surprise AUC=0,9601; LIBERO SR 0 % | Apache-2.0 |
| Kinesis-JEPA M0-OnlineLinear | Ablacion base | 0,36 M | 256 | rollout t+1 | transicion lineal `z_{t+1}=z_t+W_a a_t`; 775 Hz | Apache-2.0 |
| Kinesis-JEPA M1-RollJEPA | Ablacion Roll-JEPA | 2,84 M | 256 | rollout h=4x4 BPTT | Surprise AUC=0,9756; EffRank=4,48 | Apache-2.0 |
| Kinesis-JEPA v2 | Modelo principal | 5,93 M | 256 | rollout t+16 | cos(t+16)=0,9758; EffRank=24,95; LIBERO SR 37,5 % | Apache-2.0 |

## Limitaciones y advertencias

- Rendimiento cerrado en bucle: tasa de exito de 0,0 % (0/8) en LIBERO con vision pura, lo que descarta su uso como controlador autonomo listo para produccion.
- Generalizacion semantica muy limitada: solo 16,7 % de acierto en inversion de antonimos no vistos y 25,0 % de antisimetria.
- Entrenado en un dataset pequeno y simulado (4.706 fotogramas MuJoCo LIBERO); no se reporta transferencia a robots reales.
- Rango efectivo bajo (7,01 ID, 7,29 OOD) respecto a los 256 dims latentes, indicador de colapso parcial de la representacion.
- Drift creciente en rollout: Rel-L2 de 0,4561 a t+16, lo que limita horizontes de planificacion largos.
- No es multilingue ni conversacional: no procesa texto libre ni admite tool calling.
- Licencia Apache-2.0: permite uso comercial y modificaciones, pero el autor no publica datos de sesgo ni evaluaciones de seguridad.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero existe riesgo de predicciones latentes plausibles e incorrectas (por ejemplo, sorpresa no detectada en fallos imprevistos).
- El despliegue requiere clonar el repo Kinesis; no hay integracion documentada con frameworks de inferencia estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA
- Repositorio de codigo Kinesis: https://github.com/isLinXu/Kinesis
- Pagina del proyecto Kinesis: https://islinxu.github.io/Kinesis/
- Otros checkpoints de la familia:
  - https://huggingface.co/gatilin/Kinesis-JEPA-v2
  - https://huggingface.co/gatilin/Kinesis-JEPA-v3
  - https://huggingface.co/gatilin/Kinesis-JEPA-M1-RollJEPA
  - https://huggingface.co/gatilin/Kinesis-JEPA-M0-OnlineLinear
