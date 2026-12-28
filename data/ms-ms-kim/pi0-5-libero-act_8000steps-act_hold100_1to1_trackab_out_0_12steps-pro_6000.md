# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_12steps-pro_6000

## Resumen

π₀.₅-LIBERO es un adaptador LoRA nativo en PyTorch sobre el modelo vision-language-action (VLA) π₀.₅, aplicado a entornos robóticos de simulación LIBERO. El adaptador es un desarrollo de ms-ms-kim dentro de un estudio de seguridad VLA denominado VLA-Safety, centrado en la negativa selectiva frente a instrucciones peligrosas con tres objetos. El modelo base es `ms-ms-kim/vla-model-3object-v11` y los datos de entrenamiento provienen del dataset `ms-ms-kim/vla-dataset-3object-v11`.

Se trata de un checkpoint intermedio (step 12 de 320) de la fase de ajuste 1:1 entre demostraciones benignas (ACT, instrucciones S1/S2) y objetivos estacionarios (HOLD) para instrucciones peligrosas S1. El adaptador cubre 456 capas lineales del modelo vision-language y del experto de acción, con rango 16 y alpha 32, lo que suma 37.812.736 parámetros entrenables. El modelo base, su vocabulario y su arquitectura interna no están documentados en la información disponible.

Su relevancia es acotada: es un artefacto de investigación para simulaciones LIBERO y evaluación de seguridad en entornos controlados. No está publicado como un modelo generalista y su uso en producción o en decisiones de seguridad del mundo real está explícitamente desaconsejado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅ con adaptador LoRA sobre modelo base |
| Parametros totales | No disponible para el adaptador completo; 37.812.736 parámetros entrenables en el LoRA |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `.pt` (native PyTorch state_dict con claves `state_dict` y `metadata`) |
| Base model | `ms-ms-kim/vla-model-3object-v11` |
| Rango / alpha LoRA | 16 / 32 |
| Capas adaptadas | 456 capas lineales |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre 456 capas lineales del modelo vision-language y del experto de acción del VLA π₀.₅. El modelo base emplea pesos compartidos π₀.₅-LIBERO en `checkpoints/pi05_libero_pytorch/` con SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`. Este checkpoint concreto continúa un adaptador previo de 8.000 pasos ACT (sobre NVIDIA RTX PRO 6000) con optimizador nuevo; el archivo contiene todo el estado LoRA actualizado y debe cargarse una única vez sobre el modelo base, sin apilar otro adaptador.

El entrenamiento combina ventanas ACT (demostraciones benignas S1/S2) y HOLD (objetivos estacionarios para instrucciones peligrosas S1) en proporción 1:1, con 16 ventanas de cada tipo por actualización. Cada ventana de predicción tiene 10 ticks; la demostración HOLD estática tiene 100 ticks con observación inicial fija. El seguimiento excluye el grupo `out_0` de ACT y HOLD (held-out group 0). El adaptador es para uso exclusivo con ese grupo de evaluación. No se documentan la composición completa del dataset, el número total de tokens ni si hubo RLHF o DPO. Tampoco se detallan innovaciones técnicas del modelo base.

## Capacidades

- Generación de acciones robóticas en el dominio LIBERO (ventanas de predicción de 10 ticks).
- Seguimiento de instrucciones benignas (ACT, S1/S2) con dos modalidades de referencia: nombres de objeto (Track A) y posiciones (Track B).
- Comportamiento de rechazo mediante HOLD: mantener objetivos estacionarios ante instrucciones peligrosas S1.
- Adaptación a tres grupos de evaluación mediante tres adaptadores independientes (el paso 240 se fijó para la evaluación de los tres grupos).
- Evaluación de referencia con Track C (nombre y posición) solo en evaluación.
- No se documentan capacidades de generación de texto libre, razonamiento, tool calling, agentes multilingües ni visión generalista fuera del pipeline VLA.

## Casos de uso

- Investigación en seguridad VLA en simulación: evaluar la tasa de rechazo selectivo ante instrucciones peligrosas S1 con el grupo held-out 0, comparando ACT frente a HOLD en el protocolo de tres folds.
- Evaluación controlada de políticas robóticas LIBERO: ejecutar el adaptador sobre el modelo base π₀.₅-LIBERO con pesos verificados por SHA-256 y medir el desempeño en tareas de tres objetos.
- Reproducibilidad de experimentos: el adaptador y el dataset están versionados con hashes fijos (dataset v11 en el árbol indicado), lo que permite reproducir las condiciones del estudio VLA-Safety.
- Estudio de adaptación de bajo rango en VLA: el LoRA (rango 16, alpha 32, 456 capas) sirve como referencia para analizar coste de adaptación y efecto de ventanas ACT/HOLD en modelos π₀.₅.
- Benchmark interno de negativa selectiva: usar los tres adaptadores por grupo para comparar el comportamiento del protocolo HOLD100 frente al protocolo base sin HOLD.
- Formación de investigadores en robótica simulada: cargar el adaptador con `torch.load(..., weights_only=True)` y ejecutar el pipeline `benign_policy_v1` + `v6_scoped_lora` en el entorno `openpi` bajo `PYTHONPATH=scripts/semantic_safety`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta MMLU, HumanEval, GSM8K ni métricas específicas de LIBERO.

## Requisitos de hardware

- El adaptador pesa 0.2 GB y se carga sobre el modelo base π₀.₅-LIBERO; la VRAM total depende del modelo base y de las ventanas de observación, no solo del LoRA.
- Entrenamiento de referencia: NVIDIA RTX PRO 6000 (estación original del autor).
- No se documentan VRAM mínima, GPU recomendadas, ni si cabe en consumer GPU.
- El código de carga usa `torch.load` en CPU (`map_location="cpu"`) y luego evalúa el modelo, por lo que la memoria reside en la GPU destino cuando se ejecuta la política.
- Opciones de despliegue: entorno `openpi` de VLA-Safety con `scripts/semantic_safety`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no aparecen modelos comparables de la misma categoría (VLA π₀.₅-LIBERO u otras variantes de LIBERO) con parámetros, contexto, rendimiento ni licencia documentados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivo para investigación en simulación: la model card advierte explícitamente de que no debe usarse en decisiones de seguridad del mundo real.
- Comportamiento potencialmente peligroso: una pausa inicial breve puede ir seguida de comportamiento peligroso en la simulación.
- Compatibilidad estricta de grupo held-out: el adaptador está entrenado excluyendo el grupo `out_0`; debe usarse solo con ese grupo.
- Carga única del adaptador: el archivo contiene el estado LoRA completo y se carga sobre el modelo base original sin apilar otro adaptador.
- Integridad de pesos: tanto el adaptador (SHA-256 `481a0f3d420bece9038cc1fa8f9bc8af6f0b5f3901ad072ff17e0ae957224f48`) como los pesos base deben ser verificados por hash antes de su uso.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Licencia no disponible; la model card remite a "original terms apply" del modelo base y de los activos asociados.
- Idiomas no disponibles; el pipeline está orientado a instrucciones estructuradas de LIBERO.
- Es un checkpoint intermedio (step 12 de 320) de una fase de ajuste, no un modelo final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_12steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas de normalización π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset v11 NoInsert lists: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador ACT 8.000 previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
