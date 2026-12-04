# Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-blockstack200-40k

## Resumen

cei2-groot-n17-ur7e-inspirehand-112h-blockstack200-40k es un ajuste fino completo del modelo fundacional de robotica GR00T N1.7-3B de NVIDIA, especializado en una unica tarea de apilado de bloques sobre un brazo UR7e con mano Inspire. Lo publica el usuario Geoffrey19 en Hugging Face y parte de un checkpoint intermedio de "mid-training" (CEI-2.0) no publicado, entrenado sobre 112 horas de demostraciones DROID reorientadas al embodiment UR7e + Inspire hand. Sobre esa base se han realizado 40.000 pasos de ajuste fino supervisado con 200 episodios reales de teleoperacion.

El modelo resuelve el problema de adaptar un modelo fundacional de politica visomotora a un robot concreto (6 articulaciones de brazo mas 6 actuadores de mano) y a una tarea especifica, partiendo de un preentrenamiento masivo en datos heterogeneos. Es relevante porque demuestra la viabilidad de transferir politicas generalistas a hardware real con solo 200 episodios (46.531 frames a 15 Hz), aunque sin evaluacion de exito en tarea.

Arquitectura basada en GR00T N1.7 (transformer visomotor con encoder de estado, encoder visual y cabeza de accion), 3.144.016.000 parametros en float32, pesos en safetensors (12,6 GB de repositorio), licencia NVIDIA no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (transformer visomotor con encoder de estado, encoder visual y action head; detalles internos no disponibles) |
| Parametros totales | 3.144.016.000 (1.030 tensores) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | NVIDIA License (nvidia-license), uso limitado a investigacion y evaluacion no comercial |
| Formato de pesos | safetensors (float32), libreria gr00t |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de GR00T N1.7-3B. La arquitectura subyacente es la de GR00T N1.7 de NVIDIA, un modelo visomotor que combina un encoder visual, un encoder de estado y una cabeza de accion que predice chunks de 16 pasos de objetivos articulares relativos al estado actual (acciones `RELATIVE`, `NON_EEF`). El ajuste fino toca todas las partes: `--tune-llm --tune-visual`, proyector y action head. El embodiment es `NEW_EMBODIMENT`, con campos de estado/accion `arm[0:6]` y `hand[6:12]`, camara `exterior_1` y anotacion de tarea humana.

El entrenamiento parte de un checkpoint intermedio CEI-2.0 (`cei2_groot_n17_ur7e_inspirehand_2node_h20_50k`, paso 50.000, no publicado) obtenido con 112 h de demostraciones DROID reorientadas al robot UR7e + Inspire hand: 44.234 episodios de una sola vista, 12.089.490 frames, batch global 1024 en 16 GPUs, learning rate 5e-5, 50.000 pasos, con acciones relativas de 16 pasos para 6 articulaciones de brazo y 12 de mano. El ajuste fino final usa 40.000 pasos, batch 32 en una GPU, learning rate pico 2e-5 tras 1.000 pasos de warmup (2,5 %), decaimiento coseno hasta 0 en el paso 40.000, weight decay 1e-5, precision mixta bfloat16 sobre pesos float32. Los datos de ajuste son 200 episodios de `cei/block_stack_zwx_pi05_top200` (46.531 frames a 15 Hz, 145-371 frames por episodio, camara RGB 640x480, estado/accion de 12 dimensiones: 6 articulaciones UR en radianes y 6 actuadores Inspire normalizados 0-1). Se usaron los 200 episodios para entrenamiento, sin split de validacion. La perdida media de entrenamiento baja de 0,1714 (pasos 0-100) a 0,0089 (pasos 39.000-40.000) partiendo del mid-training, frente a 1,0475 a 0,0124 partiendo del checkpoint base.

## Capacidades

- Generacion de acciones de control visomotor para un brazo UR7e de 6 articulaciones y una mano Inspire de 6 actuadores, en chunks de 16 pasos relativos al estado.
- Imitacion de tareas manipulativas a partir de una unica camara RGB exterior de 640x480.
- Apilado de bloques: la tarea entrenada es "Stack the blocks from the left and right sides of the table onto the middle block one by one".
- Condicionamiento por descripcion de tarea en lenguaje natural (`annotation.human.task_description`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.
- Capacidades multilingues: no disponibles (modelo de robotica).
- Especializacion estrecha: no se ha evaluado su generalizacion a otras tareas ni a otros objetos.

## Casos de uso

- Investigacion en imitacion robotica: servir como referencia reproducible de ajuste fino de GR00T N1.7 sobre hardware real con solo 200 episodios, para estudiar transferencia desde mid-training frente a checkpoint base.
- Apilado de bloques en laboratorio: desplegar la politica en un UR7e con mano Inspire para ejecutar la tarea entrenada en un entorno controlado, con camara exterior fija.
- Comparacion de estrategias de preentrenamiento: el autor publica variantes sobre los mismos 200 episodios (`cei2-groot-n17-base-blockstack200-40k` y `cei2-pi05-base-blockstack200-fp32`), utiles para comparar GR00T frente a pi05 y mid-training frente a base.
- Estudio de parametrizacion de mano: analizar como el modelo aprende los 6 valores normalizados de la mano Inspire partiendo de un mid-training con 12 articulaciones de mano.
- Base para nuevos ajustes finos: al ser un fine-tune completo en float32, puede servir de punto de partida para otras tareas sobre el mismo embodiment UR7e + Inspire.
- Docencia y evaluacion de modelos fundacionales de robotica: material para cursos o talleres sobre politicas visomotoras y flujos de LeRobot/GR00T.
- Analisis de sensibilidad a configuracion articular: el rango articular del dataset difiere del de mid-training, lo que permite estudiar el impacto de convenciones de angulos en el ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay split de validacion ni evaluacion, y que el exito de tarea no se evaluo (`task_outcome: not_assessed` en los 200 episodios). Solo se reporta la perdida media de entrenamiento:

| Pasos | GR00T desde base | GR00T desde mid-training CEI |
|---|---|---|
| 0-100 | 1,0475 | 0,1714 |
| 9.900-10.000 | 0,0402 | 0,0274 |
| 19.000-20.000 | 0,0247 | 0,0163 |
| 29.900-30.000 | 0,0147 | 0,0103 |
| 39.000-40.000 | 0,0124 | 0,0089 |

Esta tabla compara perdida de entrenamiento, no calidad de politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,14 B parametros en float32 los pesos ocupan unos 12,6 GB, por lo que en bf16/fp16 se situarian en torno a 6,3 GB mas overhead de activaciones y encoder visual.
- GPU recomendadas: el entrenamiento se hizo en una sola GPU (no se especifica el modelo); para inferencia se requieren GPUs con al menos ~8-16 GB de VRAM segun precision.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas (RTX 4080/4090) en bf16, aunque no hay confirmacion oficial.
- Opciones de despliegue: libreria `gr00t` y el repositorio NVIDIA Isaac-GR00T; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cei2-groot-n17-ur7e-inspirehand-112h-blockstack200-40k | 3,14 B | no disponible | Apilado UR7e + Inspire desde mid-training | NVIDIA (no comercial) | Hugging Face |
| Geoffrey19/cei2-groot-n17-base-blockstack200-40k | no disponible | no disponible | Apilado UR7e + Inspire desde base | NVIDIA (no comercial) | Hugging Face |
| Geoffrey19/cei2-pi05-base-blockstack200-fp32 | no disponible | no disponible | Apilado UR7e + Inspire con pi05 | no disponible | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3 B (aprox.) | no disponible | Politica visomotora generalista | NVIDIA | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes; solo se conocen las curvas de perdida de entrenamiento.

## Limitaciones y advertencias

- Licencia NVIDIA que limita el uso a investigacion y evaluacion no comercial; no apta para produccion comercial sin licencia adicional.
- Sin split de validacion ni evaluacion: no hay evidencia publicada de exito en la tarea; el autor declara `task_outcome: not_assessed` en todos los episodios.
- Entrenado exclusivamente para una tarea (apilado de bloques) y un embodiment concreto (UR7e + Inspire hand); no se espera generalizacion a otras tareas u objetos.
- El checkpoint de mid-training del que parte no esta publicado, lo que dificulta la reproducibilidad exacta.
- Diferencia de parametrizacion de mano (6 actuadores normalizados frente a 12 articulaciones en mid-training) y rango articular distinto; el autor no verifico si se debe a otra configuracion o a otra convencion de angulos.
- Dataset pequeno (200 episodios, 46.531 frames) y una sola camara exterior de 640x480, lo que limita la robustez ante cambios de iluminacion, oclusiones o posiciones.
- Riesgo de sobreajuste a las condiciones de grabacion (fechas 2026-11-30 y 2026-12-01, laboratorio concreto).
- No hay informacion sobre sesgos, idiomas ni alucinacion en el sentido linguistico; al ser un modelo de robotica, el riesgo principal es la ejecucion incorrecta de acciones.
- Solo 12 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-blockstack200-40k
- Variante desde checkpoint base: https://huggingface.co/Geoffrey19/cei2-groot-n17-base-blockstack200-40k
- Variante pi05: https://huggingface.co/Geoffrey19/cei2-pi05-base-blockstack200-fp32
- Modelo base GR00T N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio NVIDIA Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Dataset DROID: https://droid-dataset.github.io/
