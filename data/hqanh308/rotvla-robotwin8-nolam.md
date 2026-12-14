# hqanh308/rotvla-robotwin8-nolam

## Resumen

RotVLA-robotwin8-nolam es un checkpoint de un modelo de vision-lenguaje-accion (VLA) orientado a manipulacion robotica bimanual, publicado por el usuario hqanh308 en Hugging Face. Se trata de la etapa 3 (fine-tuning VLA completo) de la receta RotVLA sobre el benchmark RoboTwin 2.0, combinando el VLM InternVL3.5-1B como columna vertebral con una cabeza de accion basada en flow matching que predice trozos de 16 acciones. El sufijo "nolam" indica que no se emplea modelo de accion latente, y "h16" hace referencia al horizonte de 16 acciones por prediccion.

El modelo esta entrenado sobre 8 tareas de RoboTwin 2.0 (stack_bowls_two, pick_dual_bottles, move_can_pot, place_object_basket, place_shoe, open_laptop, press_stapler y turn_switch) en sus variantes clean y randomized, con el robot aloha-agilex y 800 episodios de demostracion. El checkpoint corresponde al paso 60.000 de la fase 2 del entrenamiento, tras 5.000 pasos iniciales con el VLM congelado.

Su relevancia es acotada: se trata de un artefacto de investigacion con resultados de exito muy bajos en la evaluacion completa (2,9 % en clean y 2,8 % en randomized con 8 acciones por llamada), aunque con indicios de mejora al ejecutar el chunk completo de 16 acciones en una prueba reducida. No es un modelo listo para produccion, sino un punto de partida reproducible para estudiar la receta RotVLA y el efecto del horizonte de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM InternVL3.5-1B + cabeza de accion con flow matching (transformer, layout de atencion prefix) |
| Parametros totales | no disponible (pesos bf16 de ~2,7 GB, sin estados del optimizador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen: frame actual, hasta 3 vistas a 224x224) |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | DeepSpeed `mp_rank_00_model_states.pt` (bf16), mas `config.json` y `checkpoint.json` |

## Arquitectura y entrenamiento

El modelo sigue la receta RotVLA en su etapa 3 (`stage3-vla-finetune`), fase 2, donde se entrena todo el sistema. La columna vertebral es InternVL3.5-1B, que procesa hasta tres vistas de camara (cabeza y munecas izquierda y derecha) a 224x224 pixeles por lado, unicamente con el frame actual (`image_horizon = 1`). Sobre las representaciones del VLM se monta una cabeza de accion de 1024 dimensiones de embedding y 8 cabezas de atencion que, mediante flow matching, predice un chunk de 16 acciones con 20 denoising steps en inferencia. El layout de atencion es `prefix` (estilo pi0): los tokens del VLM solo se atienden a si mismos. El espacio de accion es `ee6d_robotwin`, con 24 dimensiones por brazo (20 usadas, 4 de padding): posicion absoluta del efector final en metros, rotacion 6D y pinza.

El entrenamiento consta de dos fases: 5.000 pasos con el VLM congelado y 60.000 pasos adicionales con todo entrenable (este checkpoint). Se uso batch global de 128 (32 por GPU, 2 de acumulacion, 2 GPUs), learning rate 1e-4 con `lr_scale` 10,0, warmup de 1.000 pasos, weight decay 1e-3, grad clip 1,0 y aumentacion `vla` con ColorJitter (0,3 / 0,4 / 0,5 / 0,08) y sin recorte aleatorio. Los datos son 16 conjuntos (8 tareas x clean/randomized) del dataset `oclapo-robotwin8-ee6d_robotwin`. El codigo es OfflineRL4VLA (rama R2I, commits b2407e5 y 343de0d), lanzado con `BENCH=robotwin LIST_TAG=robotwin8 LAM=none P2_STEPS=60000 bash experiments/oclapo/run_rotvla_stage3.sh`.

## Capacidades

- Manipulacion robotica bimanual en el simulador RoboTwin 2.0 con el robot aloha-agilex.
- Prediccion de chunks de 16 acciones en el espacio efector final 6D (posicion, rotacion y pinza por brazo).
- Percepcion visual multi-vista: cabeza, muneca izquierda y muneca derecha, a 224x224 por vista.
- Ejecucion condicionada por instruccion en lenguaje natural a traves del VLM InternVL3.5-1B (capacidad heredada del backbone, no evaluada de forma independiente en esta ficha).
- Servido via HTTP mediante el servidor de RotVLA (`/act`), consumible por el cliente de RoboTwin.
- No incluye modelo de accion latente (`lam_type = none`), lo que simplifica el pipeline.
- No se documentan capacidades de tool calling, agentes, thinking mode, audio ni vision general fuera del bucle de control robotico.

## Casos de uso

- Reproduccion de experimentos de investigacion en VLA: el checkpoint permite replicar la receta RotVLA etapa 3 sobre RoboTwin 2.0 y comparar variantes (con y sin modelo de accion latente, distintos horizontes) usando el codigo OfflineRL4VLA.
- Estudio del efecto del horizonte de ejecucion: el autor documenta una diferencia notable entre ejecutar 8 y 16 acciones por llamada, por lo que el modelo sirve para analizar como el tamano del chunk afecta a la tasa de exito en tareas de manipulacion.
- Base para fine-tuning en tareas propias: al estar entrenado con todo el sistema descongelado, puede servir de inicializacion para adaptar el modelo a nuevos conjuntos de demostraciones bimanuales con el mismo espacio de accion ee6d.
- Evaluacion de cabezas de flow matching: util para comparar arquitecturas de cabeza de accion (embedding 1024, 8 cabezas, 20 pasos de denoising) frente a alternativas de difusion o regresion directa.
- Pruebas de integracion cliente-servidor en simulacion: el endpoint `/act` y el cliente de RoboTwin permiten validar pipelines de inferencia remota con latencia realista antes de escalar a otros modelos.
- Analisis de robustez ante aleatorizacion: las variantes clean y randomized del dataset permiten medir la brecha de rendimiento entre entornos controlados y perturbados, aunque los resultados actuales son muy bajos en ambas.

## Benchmarks y rendimiento

Resultados publicados por el autor en RoboTwin 2.0 (100 escenas resolubles por el experto por tarea y ajuste; acciones de efector final, umbral de pinza 0,7, 20 pasos de denoising, frame completo):

| Tarea | 8 acciones, clean | 8 acciones, randomized | 8 acciones, primeras 10 clean | 16 acciones, primeras 10 clean |
|---|---|---|---|---|
| stack_bowls_two | 0/100 | 0/100 | 0/10 | 9/10 |
| pick_dual_bottles | 1/100 | 1/100 | 0/10 | no ejecutado |
| move_can_pot | 2/100 | 0/100 | 0/10 | 4/10 |
| place_object_basket | 0/100 | 0/100 | 0/10 | 3/9 |
| place_shoe | 4/100 | 5/100 | 0/10 | 2/10 |
| open_laptop | 4/100 | 6/100 | 0/10 | 6/10 |
| press_stapler | 6/100 | 5/100 | 0/10 | 5/10 |
| turn_switch | 6/100 | 5/100 | 1/10 | 1/10 |
| **Agregado** | **23/800 = 2,9 %** | **22/800 = 2,8 %** | **1/80** | **30/69** |

Advertencia del propio autor: la columna de 16 acciones es una prueba rapida sobre las 10 primeras escenas clean de cada tarea, con `place_object_basket` detenida tras 9 episodios y `pick_dual_bottles` sin ejecutar; no se ha realizado una evaluacion completa con 16 acciones. Ademas, los conjuntos de "primeras 10 escenas" de ambos protocolos pueden diferir en una escena en algunas tareas por la comprobacion de resolubilidad del experto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por el tamano de pesos (bf16, ~2,7 GB) y el backbone InternVL3.5-1B, la inferencia cabe holgadamente en GPUs de consumo con 8-12 GB, aunque no se ha publicado una medicion.
- GPU recomendadas: no especificadas por el autor. Una RTX 4090 o superior es suficiente en terminos de memoria; para servir con concurrencia se recomienda A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090, RTX 4090 y similares con al menos 8 GB de VRAM, dado el tamano del checkpoint.
- Opciones de despliegue: servidor HTTP propio de RotVLA (`scripts/server.py` con `--ckpt_dir` y `--time_step 20`) y cliente RoboTwin en `third_party/RotVLA/experiment/RoboTwin`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a este tipo de VLA).
- Notas de despliegue: `config.json` contiene rutas del cluster de entrenamiento; es necesario editar `vlm_name` para apuntar a una copia local de InternVL3_5-1B. Las rutas del dataset no son necesarias para inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento en RoboTwin 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RotVLA-robotwin8-nolam (este) | InternVL3.5-1B + cabeza (bf16 ~2,7 GB) | 3 vistas 224x224, chunk de 16 acciones | 2,9 % clean / 2,8 % randomized (8 acciones por llamada) | no disponible | Hugging Face (hqanh308) |
| RotVLA con modelo de accion latente (variante del mismo proyecto) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |
| Alternativas VLA comparables (pi0, OpenVLA, etc.) | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos verificables en la informacion proporcionada para establecer una comparativa cuantitativa con pi0, OpenVLA u otros modelos VLA sobre RoboTwin 2.0.

## Limitaciones y advertencias

- Rendimiento muy bajo en la evaluacion completa: 2,9 % en clean y 2,8 % en randomized con 8 acciones por llamada, lo que lo aleja de un uso practico fuera de investigacion.
- La mejora observada con 16 acciones proviene de una prueba parcial (30/69 sobre las primeras 10 escenas clean), sin evaluacion completa; no debe interpretarse como rendimiento consolidado.
- Ausencia de modelo de accion latente (`lam_type = none`): las claves `lam_*` de `config.json` son irrelevantes y no deben configurarse.
- `config.json` contiene rutas absolutas del cluster de entrenamiento; requiere edicion manual de `vlm_name` y no es portable tal cual.
- Pesos en formato DeepSpeed (`mp_rank_00_model_states.pt`), sin version GGUF ni safetensors; la conversion no esta documentada.
- Licencia no especificada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados; la comprension de instrucciones depende del backbone InternVL3.5-1B y no se ha evaluado de forma independiente.
- Riesgo de alucinacion y sesgos: no evaluados en esta ficha; en un VLA se traducen en acciones fisicamente invalidas o no alineadas con la instruccion.
- Entrenado exclusivamente en simulacion (RoboTwin 2.0, robot aloha-agilex): no hay evidencia de transferencia a hardware real (sim-to-real).
- Solo 8 tareas y 800 episodios de demostracion: cobertura limitada de situaciones y objetos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hqanh308/rotvla-robotwin8-nolam
- Codigo de entrenamiento (OfflineRL4VLA, rama R2I): no disponible como URL directa en la informacion proporcionada; el autor cita los commits b2407e5 y 343de0d y el script `experiments/oclapo/run_rotvla_stage3.sh`.
- Servidor de inferencia RotVLA: `third_party/RotVLA/core/scripts/server.py` dentro del repositorio de codigo (sin URL publica en la informacion proporcionada).
- Cliente RoboTwin: `third_party/RotVLA/experiment/RoboTwin` (sin URL publica en la informacion proporcionada).
- Backbone InternVL3.5-1B: no se proporciona enlace directo; debe obtenerse una copia local y ajustar `vlm_name` en `config.json`.
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
