# Laplx/SwiftWAM

## Resumen

SwiftWAM es un world-action model compacto desarrollado por Laplx, entrenado desde cero sobre características visuales congeladas (DINOv2-S para RoboTwin y DINOv3-S para LIBERO) y embeddings de instrucción congelados de Flan-T5-Large. El modelo combina un world model (wm.pt) con un Flow-IDM para predecir acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural, usando flow matching como paradigma de generación.

SwiftWAM se publica con checkpoints específicos para dos benchmarks de manipulación robótica: RoboTwin 2.0 (50 tareas, cámaras head y dos wrist, acciones articulares) y LIBERO (agentview y wrist, acciones end-effector). La variante SwiftWAM-Async reutiliza los mismos pesos con una configuración de inferencia asíncrona (idm_stale="obs").

El interés del modelo radica en su enfoque de entrenamiento: congela los encoders visuales y de lenguaje preentrenados (DINOv2-S, DINOv3-S, Flan-T5-Large) y entrena únicamente el world model y el Flow-IDM, reduciendo coste computacional y tamaño de repositorio (5,4 GB totales). Los resultados del paper muestran tasas de éxito competitivas en RoboTwin 2.0 (78,73 % promedio) y LIBERO (96,2 % en Std), con licencia MIT (sujeta a la licencia DINOv3 para los checkpoints de LIBERO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con flow matching; world model + Flow-IDM (modelo de difusión/flow) sobre características congeladas de DINOv2-S / DINOv3-S y Flan-T5-Large |
| Parametros totales | No disponible (tamaños de ficheros: wm RoboTwin 1,93 GB; wm LIBERO 1,24 GB; Flow-IDM 0,51 GB en RoboTwin y 0,16 GB en LIBERO; canonicalizer 0,22 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las instrucciones en lenguaje natural se codifican con Flan-T5-Large) |
| Licencia | MIT (checkpoints de LIBERO adicionalmente sujetos a la licencia DINOv3) |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

SwiftWAM es un world-action model entrenado desde cero sobre características visuales y de lenguaje congeladas. Para RoboTwin 2.0 utiliza `facebook/dinov2-small` como encoder visual y para LIBERO utiliza `facebook/dinov3-vits16-pretrain-lvd1689m` (repositorio con acceso restringido). Las instrucciones en lenguaje natural se codifican con `google/flan-t5-large`. Sobre esas representaciones congeladas se entrenan dos componentes: un world model (`wm.pt`) y un Flow-IDM (`idm_s0/1/2.pt`, tres semillas) que genera chunks de acciones mediante flow matching.

La inferencia produce un chunk de acciones de forma `(1, 16, 7)` (16 pasos de acción, 7 dimensiones), con la instrucción de ejecutar 2 pasos y volver a llamar a `step`. El modelo admite configuración asíncrona (SwiftWAM-Async) pasando `idm_stale="obs"`, que reutiliza observaciones anteriores. Para LIBERO se incluye además un canonicalizador de fotograma único (`canon.pt`) y `n_env=1`. En RoboTwin las observaciones son `(head, left_wrist, right_wrist)` en uint8 y la propiocepción es `qpos`, sin canonicalizador y con `ensemble=0.01`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF/DPO.

## Capacidades

- Generación de chunks de acciones robóticas (16x7) condicionadas por instrucción en lenguaje natural y observaciones visuales multi-cámara.
- Políticas visuomotoras para manipulación: RoboTwin 2.0 con acciones articulares y LIBERO con acciones end-effector.
- Codificación de instrucciones en lenguaje natural mediante embeddings congelados de Flan-T5-Large.
- Inferencia síncrona (SwiftWAM) y asíncrona (SwiftWAM-Async, `idm_stale="obs"`).
- Ensamblado de múltiples Flow-IDM (idm_s0, idm_s1, idm_s2) para reducir varianza en la predicción de acciones.
- Configuración específica por benchmark: doble brazo con tres cámaras en RoboTwin y `canon.pt` + `n_env=1` en LIBERO.
- No se documentan capacidades de texto general, tool calling, agentes ni visión general fuera del bucle de control robótico.

## Casos de uso

- Manipulación bimanual en RoboTwin 2.0: usar `robotwin/` con observaciones `(head, left_wrist, right_wrist)` y `qpos` para ejecutar las 50 tareas del benchmark, aprovechando el chunk de 16 acciones y ejecutando 2 por paso para mantener reactividad.
- Evaluación comparativa de world-action models: el repositorio ofrece checkpoints de tres semillas por benchmark, lo que permite medir varianza de entrenamiento y reproducir resultados del paper.
- Integración en bucles de control con inferencia asíncrona: la variante SwiftWAM-Async (`idm_stale="obs"`) reutiliza observaciones previas y reduce la frecuencia de adquisición de imágenes cuando la cámara o el bus tienen latencia alta.
- Transferencia a tareas end-effector en LIBERO: emplear `libero/` con `agentview` y cámara wrist y el canonicalizador `canon.pt` para generar acciones de 7 dimensiones condicionadas por instrucciones como "put the bowl on the plate".
- Base para fine-tuning con encoders congelados: al mantener DINOv2-S/DINOv3-S y Flan-T5-Large congelados, el entrenamiento se limita al world model y al Flow-IDM, lo que facilita adaptar el modelo a nuevos conjuntos de datos con menor coste de GPU.
- Investigación en flow matching aplicado a políticas robóticas: la combinación world model + Flow-IDM con ensemble de tres semillas sirve como baseline para estudiar la varianza de la generación de acciones mediante flow matching.

## Benchmarks y rendimiento

Resultados del paper citados en la model card (tasa de éxito en %):

| Benchmark | SwiftWAM | SwiftWAM-Async |
|---|---|---|
| RoboTwin 2.0 Easy | 85,36 | 84,22 |
| RoboTwin 2.0 Hard | 72,10 | 72,58 |
| RoboTwin 2.0 Avg | 78,73 | 78,40 |

| Tarea LIBERO | SwiftWAM |
|---|---|
| Std | 96,2 |
| Plus | 81,1 |
| PRO-Obj | 75,2 |
| PRO-Pos | 36,5 |
| PRO-Task | 29,7 |
| PRO-Sem | 94,0 |
| Para | 95,5 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros, que no aplican a este tipo de modelo) ni comparativas numéricas frente a modelos rivales en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el world model de RoboTwin pesa 1,93 GB y cada Flow-IDM 0,51 GB en precisión de los ficheros; sumando `idm_s0`, `idm_s1` e `idm_s2` más las activaciones, el consumo previsible se sitúa en torno a varios GB, aunque no hay cifra publicada.
- GPU recomendadas: el ejemplo de uso se ejecuta en `torch.device("cuda")`; no se especifican modelos concretos (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no disponible; no se documenta si cabe en tarjetas de consumo concretas.
- Opciones de despliegue: el código de referencia es `swiftwam.policy.Policy` / `policy_args` con PyTorch y `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a pesos `.pt` de políticas robóticas).
- Latencia y throughput: no disponibles. La API indica ejecutar 2 acciones de un chunk de 16 por llamada a `step`, pero no se publican cifras de latencia ni Hz.
- Requisito adicional: los encoders congelados (`facebook/dinov2-small`, `facebook/dinov3-vits16-pretrain-lvd1689m`, `google/flan-t5-large`) deben cargarse por identificador; DINOv3 es un repositorio con acceso restringido (gated) en Hugging Face.

## Comparativa con modelos similares

No se han incluido en la información proporcionada modelos comparables ni sus métricas, por lo que la comparativa cuantitativa figura como no disponible. Los benchmarks empleados (RoboTwin 2.0 y LIBERO) son los puntos de referencia naturales para comparar SwiftWAM con otras políticas visuomotoras publicadas en esos mismos entornos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SwiftWAM (Laplx) | no disponible (ficheros de 0,16 a 1,93 GB) | no disponible | MIT (LIBERO sujeta a DINOv3) | Hugging Face: Laplx/SwiftWAM |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restricción de licencia: los checkpoints de `libero/` se entrenaron con características de DINOv3 y están adicionalmente sujetos a la licencia DINOv3, además de la licencia MIT general del repositorio.
- Dependencia de repositorios con acceso restringido: `facebook/dinov3-vits16-pretrain-lvd1689m` es gated en Hugging Face, lo que puede bloquear el despliegue si no se concede acceso.
- Alcance limitado a entornos robóticos específicos: el modelo está entrenado para RoboTwin 2.0 y LIBERO con configuraciones fijas de cámaras y tipo de acciones (articulares o end-effector); no es un modelo de propósito general ni de generación de texto.
- Idiomas soportados no documentados: no se especifica la cobertura lingüística de las instrucciones; los ejemplos de la model card están en inglés.
- Contexto y ventana de observación no documentados: no se indica longitud de contexto ni cuántos fotogramas históricos maneja más allá del mecanismo `idm_stale="obs"`.
- Riesgo de alucinación en el sentido de predicciones de acción o visuales no verificadas: el modelo predice acciones mediante flow matching y no se documentan garantías de seguridad ni de detección de fallos; en producción requiere supervisión y mecanismos de parada.
- Datos de entrenamiento no transparentes: no se detallan número de tokens, composición del dataset, sesgos conocidos ni procesos de alineación (RLHF/DPO).
- Resultados desiguales por tarea: en LIBERO PRO-Pos (36,5 %) y PRO-Task (29,7 %) las tasas de éxito son notablemente inferiores a Std (96,2 %) y Sem (94,0 %), lo que debe tenerse en cuenta al extrapolar a tareas de generalización.
- Repositorio reciente y con escasa tracción: creado el 17 de diciembre de 2026, con 0 descargas y 2 likes en el momento de la consulta; no hay evidencia comunitaria de mantenimiento ni de despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Laplx/SwiftWAM
- Encoder DINOv2-S: https://huggingface.co/facebook/dinov2-small
- Encoder DINOv3-S (gated): https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Licencia DINOv3: https://github.com/facebookresearch/dinov3
- Encoder de instrucciones: https://huggingface.co/google/flan-t5-large
- Paper: no disponible en la información proporcionada
