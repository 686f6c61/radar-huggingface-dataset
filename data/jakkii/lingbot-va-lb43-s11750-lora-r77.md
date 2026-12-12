# jakkii/lingbot-va-lb43-s11750-lora-r77

## Resumen

LingBot-VA LB43 s11750 + LoRA rank 77 es un adaptador LoRA de bajo rango entrenado sobre el modelo base `kenzhengjk/lingbot-va-lb43-s11750`, un modelo de robótica de tipo vision-action (VA) afinado sobre demostraciones limpias de 43 tareas del benchmark RoboTwin. El adaptador lo publica el usuario jakkii y no contiene el backbone, que permanece congelado: solo incluye las matrices A y B de atención, con 56.770.560 parámetros entrenables almacenados en float32.

El adaptador se aplica sobre las proyecciones `to_q`, `to_k`, `to_v` y `to_out.0` de `attn1` en los 30 bloques del transformer, lo que da 120 capas lineales modificadas. El rango 77 y el alpha 77 con escala 1 se eligieron como control de menor rango frente a una ejecución de rango 154 con parámetros equivalentes; el objetivo declarado es comparar el efecto del rango en el ajuste fino sobre el mismo recetario.

El interés del artefacto es metodológico: documenta con detalle la receta de entrenamiento (optimizador, schedule, tamaño de lote, checkpoints cada 250 pasos), las dos reanudaciones del 15 de noviembre y la variabilidad no determinista entre ejecuciones (7 % de diferencia relativa L2 en el paso 6000 reentrenado). Es un adaptador experimental para investigación en manipulación robótica, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión vision-action (LingBot-VA); adaptador en `attn1` de 30 bloques |
| Parametros totales | 56.770.560 (solo adaptador; backbone no incluido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos del adaptador en float32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`lb_lora/adapter.safetensors`), float32, 217 MiB por checkpoint |
| Modelo base | kenzhengjk/lingbot-va-lb43-s11750 (revision `70db6add`) |
| Rango / alpha / escala | 77 / 77 / 1 |
| Capas objetivo | `blocks.<i>.attn1.{to_q,to_k,to_v,to_out.0}` en los 30 bloques (120 lineales) |
| Tamano del repo | 9,5 GB (incluye checkpoints de 250 a 10000 pasos y estado de reanudacion) |

## Arquitectura y entrenamiento

El adaptador se monta sobre LingBot-VA, un modelo vision-action, y modifica exclusivamente las proyecciones de atención del primer bloque de atención (`attn1`) de cada uno de los 30 bloques del transformer. La inicialización es kaiming-uniform con `a = sqrt(5)` para la matriz A (generador con semilla 1234) y B a cero, de modo que el adaptador arranca como una identidad. La pérdida combina `L_video + L_action`, es decir, se entrena conjuntamente la predicción del vídeo y de la acción.

Los datos son 2.150 episodios: 50 demostraciones limpias por cada una de las 43 tareas vistas de RoboTwin. El optimizador es AdamW con lr 1e-4, betas (0.9, 0.95), weight decay 0 y recorte de gradiente 1.0. El schedule consta de 200 pasos de warmup, lr constante 1e-4 hasta el paso 9000 y decaimiento coseno hasta 1e-5 en el paso 10000. El lote efectivo es de 8 muestras por paso (4 GPU x batch 1 x acumulación 2), con semilla 1 + rango. Hay checkpoints cada 250 pasos entre 250 y 10000. La ejecución se detuvo inicialmente en el paso 6000 y se reanudó desde el estado del paso 5750 hasta el 10000, reentrenando los pasos 5750-6000; el adaptador del paso 6000 reentrenado difiere del original en un 7 % de L2 relativa, por lo que los pasos 6250-10000 continúan una rama alternativa. El estado de reanudación (`resume/step_5750/`) incluye pesos LoRA, momentos de AdamW, scheduler, posición de datos y estado RNG de cada rango.

## Capacidades

- Ajuste fino de un modelo vision-action para manipulación robótica sobre 43 tareas de RoboTwin.
- Predicción conjunta de vídeo y acción (pérdida `L_video + L_action`), orientada a políticas de control visomotor.
- Instalación no fusionada mediante el código de Zero-WAM-fork (`research/lingbot_va/lora.py`, cargado por `research/lingbot_va/server.py`).
- Posibilidad de fusión manual de pesos: `W += (alpha / rank) * B @ A`.
- Reanudación de entrenamiento con el mismo world size (4 GPU) y modo LoRA.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento.

## Casos de uso

- Investigación en ajuste fino eficiente de políticas robóticas: el adaptador permite comparar el efecto del rango LoRA (77 frente a 154) sobre el mismo recetario y los mismos datos, sin reentrenar el backbone.
- Reproducción de experimentos de manipulación en RoboTwin: sirve para evaluar checkpoints intermedios (cada 250 pasos) de las 43 tareas vistas y analizar la curva de aprendizaje.
- Estudio de la variabilidad no determinista en entrenamiento distribuido: la diferencia del 7 % L2 en el paso 6000 reentrenado es un caso concreto para analizar la reproducibilidad bit a bit en 4 GPU.
- Ajuste de políticas sobre nuevos conjuntos de demostraciones: partiendo del adaptador y del backbone congelado, se puede entrenar un adaptador específico para una tarea o un robot concreto con un coste de parámetros muy bajo (56,7 M).
- Despliegue en un servidor de inferencia LingBot-VA: el adaptador se instala sin fusionar en el servidor oficial, lo que permite alternar entre checkpoints sin duplicar el backbone.
- Docencia y divulgación sobre LoRA en robótica: el repositorio incluye `launch_info.json`, `metrics.jsonl` y el estado de reanudación, útiles para explicar el ciclo completo de entrenamiento y recuperación tras un fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito en tareas, tasas de acierto ni comparaciones cuantitativas con otros adaptadores.

## Requisitos de hardware

- El adaptador pesa 217 MiB por checkpoint en float32; el repositorio completo ocupa 9,5 GB por la acumulación de checkpoints.
- La inferencia requiere cargar el backbone completo de LingBot-VA (`transformer`, `vae`, `text_encoder`, `tokenizer`), cuyos requisitos de VRAM no se detallan en la información disponible.
- El entrenamiento se realizó con 4 GPU y lote efectivo de 8; la reanudación exige el mismo world size (4 GPU) y modo LoRA.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090) ni opciones de despliegue como vLLM, llama.cpp u Ollama; el único camino documentado es el servidor `research.lingbot_va.server` de Zero-WAM-fork.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (rango 77) | 56,7 M (adaptador) | no disponible | no disponible | no disponible | Hugging Face |
| Ejecución de rango 154 (control del mismo autor) | 113,3 M (adaptador) | no disponible | no disponible | no disponible | Referenciada en la model card, sin enlace directo |
| LingBot-VA LB43 s11750 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (`kenzhengjk/lingbot-va-lb43-s11750`) |

No se dispone de datos de rendimiento ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no incluye el backbone; sin el modelo base en la revisión `70db6add` no es funcional.
- Está entrenado únicamente sobre 43 tareas vistas de RoboTwin con 50 demostraciones limpias por tarea; se desconoce su generalización a tareas no vistas.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- No hay información sobre sesgos, idiomas ni riesgos de alucinación; al ser un modelo vision-action, el riesgo relevante es de comportamiento físico incorrecto en el robot.
- Los pasos 6250-10000 provienen de una rama reentrenada desde el paso 5750, no de la ejecución original; los resultados pueden diferir de una ejecución continua.
- El entrenamiento no es reproducible bit a bit: se documenta una divergencia del 7 % L2 relativa en el paso 6000.
- La reanudación requiere exactamente 4 GPU y modo LoRA; no se documenta el entrenamiento en otras configuraciones.
- Las rutas absolutas de `launch_info.json` y `metrics.jsonl` apuntan al clúster de entrenamiento y no son portables.
- El uso está ligado al código de Zero-WAM-fork (rama `handoff/1114-lingbot-hfs-lora`), sin el cual la instalación no fusionada no está soportada de forma oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakkii/lingbot-va-lb43-s11750-lora-r77
- Modelo base: https://huggingface.co/kenzhengjk/lingbot-va-lb43-s11750
- Código de carga e instalación: Zero-WAM-fork, `research/lingbot_va/lora.py` y `research/lingbot_va/server.py` (rama `handoff/1114-lingbot-hfs-lora`)
- Documento de traspaso: `research/lingbot_va/cluster/HANDOFF_1114.md` en la rama `handoff/1114-lingbot-hfs-lora` de Zero-WAM-fork
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
