# Mikeyyyyhyyhyyyyyh/mlprobot-0.5b-1b-60f

## Resumen

MLPRobot 0.5B + 1.00B MLP (1.50B, 60-Frame High-Precision Policy) es una politica visuomotora de robot publicada en Hugging Face por el usuario Mikeyyyyhyyhyyyyyh. Su proposito no es la generacion de texto, sino mapear una instruccion en lenguaje natural junto con el historial visual y de acciones a una accion continua del efector final (`[dx, dy, dz, dyaw, grip]`), es decir, resolver el problema del control visuomotor guiado por lenguaje en brazos manipuladores simulados en MuJoCo.

Tecnicamente combina tres piezas: una CNN CoordConv que codifica los ultimos 60 fotogramas RGB (64x64) en un vector de 1024 dimensiones, el modelo congelado Qwen/Qwen2.5-0.5B-Instruct con la cabeza `lm_head` entrenable que consume instruccion, fotogramas y acciones intercalados para producir otro vector de 1024 dimensiones, y un MLP residual escalable que fusiona ambas representaciones (2348 dimensiones de entrada) y predice la accion siguiente. El checkpoint almacena solo los pesos entrenables (1927,5 MB) y recarga automaticamente el LLM base congelado desde el Hub.

Es relevante ahora porque el autor reporta entrenamiento con GRPO sobre 180 demos de plegado de ropa y resultados de transferencia zero-shot a tareas fuera de dominio (cocina, clasificacion con obstaculos y apilado de torres). Conviene tratarlo con cautela: el repositorio tiene 0 descargas y 0 likes, y no hay publicacion ni terceros que lo respalden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: CNN CoordConv de 60 fotogramas + LLM congelado Qwen2.5-0.5B-Instruct con `lm_head` entrenable + MLP residual Pre-LN con 5 bloques (hidden_dim=9884) |
| Parametros totales | 1.505B segun la model card; 1.010.524.473 segun los metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (consume 60 fotogramas y 60 acciones de historial, sin longitud de contexto en tokens especificada) |
| Tipos de cuantizacion | No disponible (la model card solo documenta inferencia en bfloat16) |
| Idiomas soportados | No disponible (se alimenta de instrucciones en lenguaje natural en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1927,5 MB, solo pesos entrenables) |

## Arquitectura y entrenamiento

La arquitectura tiene tres etapas. La primera es una CNN CoordConv llamada `FrameHistoryCNN`, que codifica los ultimos 60 fotogramas RGB `(B, 60, 3, 64, 64)` en tokens visuales por fotograma `(B, 60, 128)` y en un vector visual fusionado temporalmente de 1024 dimensiones (`z_vis`). La segunda introduce las tres modalidades (fotogramas, acciones y orden en lenguaje natural) en el Qwen2.5-0.5B-Instruct congelado, con los pares `(frame_t, action_t)` intercalados y con una normalizacion RMS y un diseno de chat que preserva el attention sink en la posicion 0; de la `lm_head` entrenable se extrae un vector de 1024 dimensiones (`z_llm`). La tercera concatena `z_llm` (1024), `z_vis` (1024) y las ultimas 60 acciones aplanadas (300) para formar una entrada de 2348 dimensiones que pasa por un MLP residual Pre-LN con 5 bloques y `hidden_dim=9884`, que devuelve una accion continua de 5 dimensiones normalizada en `[-1, 1]`.

El entrenamiento se realizo estrictamente sobre 180 demostraciones de plegado de ropa en MuJoCo, durante 5 epocas, con un pico de VRAM de 4,71 GB usando `FusedBF16Adafactor`. El autor cita GRPO como metodo de ajuste y alija explicitamente como garantia ausencia de datos fuera de dominio en el entrenamiento. De los 1,505B de parametros, 1,011B son entrenables y el resto corresponde al Qwen2.5 base congelado. No se documentan el numero total de tokens, la composicion del dataset ni una fase separada de RLHF o DPO.

## Capacidades

- Prediccion de acciones continuas de efector final: `[dx, dy, dz, dyaw, grip]` en `[-1, 1]` a partir de instruccion y 60 fotogramas.
- Condicionamiento por lenguaje natural: admite comandos como "Fold the left edge of the cloth cleanly onto the right edge".
- Codificacion de historial visual de 60 pasos mediante CNN CoordConv.
- Integracion de historial de acciones previas (ultimas 60 acciones, 300 dimensiones) como parte del estado.
- Transferencia zero-shot a entornos OOD en MuJoCo segun los resultados declarados por el autor.
- Reutilizacion del backbone textual Qwen2.5-0.5B-Instruct congelado, con `lm_head` entrenable.
- No es un modelo conversacional: no genera texto ni mantiene dialogos multi-turno.
- Soporte de tool calling: no disponible.
- Capacidades de razonamiento multi-paso o modo de pensamiento: no disponibles; la card no menciona etiquetas think.
- Vision, audio: no disponible.

## Casos de uso

- Plegado de ropa en simulacion MuJoCo: ejecutando la politica con los 60 últimos fotogramas y el historial de acciones para generar el siguiente comando de efector; es el dominio de entrenamiento y el escenario donde reporta su mejor resultado (50,0% visto y 70,8% con instrucciones no vistas).
- Investigacion en politicas visuomotoras guiadas por lenguaje: sirve como linea base reproducible de 1,5B para comparar CNN de historial largo frente a arquitecturas VLA tipo Transformer end-to-end.
- Prototipado de fusion multimodal LLM + control de bajo nivel: el ensamblaje Qwen2.5 congelado + `lm_head` entrenable + MLP residual permite evaluar la idea de usar un LLM como codificador semántico sin fine-tuning completo (pico de 4,71 GB de VRAM).
- Evaluacion de transferencia zero-shot en entornos industriales simulados: la card documenta resultados en clasificacion con distractores (score continuo 0,523) y apilado de torres (0,517), utiles para medir la degradacion de politicas entrenadas en un unico dominio.
- Experimentos con GRPO sobre datos escasos de robotica: 180 demos y 5 epocas es un regimen de datos muy bajo, util como referencia para estudiar viabilidad de aprendizaje reforzado con pocos datos.
- Investigacion academica sobre generalizacion del lenguaje a tareas no vistas: el diagnosticado de cosine de direccion OOD en tres tareas agregadas (+0,74) puede replicarse con el modelo como sujeto.
- Extraccion de caracteristicas visuales y de instruccion: la pipeline declarada es `feature-extraction` y `robotics`, por lo que los vectores `z_llm` y `z_vis` de 1024 dimensiones pueden reutilizarse como representacion congelada en tareas de control posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor en MuJoCo con 24 episodios emparejados por tarea y entrenamiento exclusivo en plegado de ropa:

| Benchmark | Success rate | Score continuo | Diagnostico |
|---|---|---|---|
| Plegado de ropa in-domain (instrucciones vistas) | 50,0% | 0,664 | Error medio de borde 6,18 cm |
| Plegado de ropa in-domain (instrucciones no vistas) | 70,8% | 0,662 | Error medio de borde 6,55 cm |
| Cocina zero-shot (traslado de sarten) | 0,0% | 0,357 | Grasp 50,0% / Dir-Cos +0,80 |
| Clasificacion con obstaculos zero-shot | 12,5% | 0,523 | Target grasp 75,0% / Barrier clear 37,5% / Intact 91,7% / Dir-Cos +0,70 |
| Apilado de torres de precision zero-shot | 12,5% | 0,517 | Grasp 70,8% / Lift 70,8% / Base intact 100,0% / Dir-Cos +0,71 |
| Agregado zero-shot de tres tareas | No disponible | 0,466 | Dir-Cos medio OOD +0,74 |

La model card tambien menciona una matriz de capacidades sobre 12 modelos entrenados y 1.152 episodios de evaluacion, pero no incluye la tabla con los valores de los modelos comparados; solo enlaza imagenes (`assets/capability_matrix_5tasks_chart.png` y `assets/complex_tasks_comparison_chart.png`). No hay benchmarks de MMLU, HumanEval o GSM8K, logicos por tratarse de una politica de robotica.

## Requisitos de hardware

- Pico de VRAM durante el entrenamiento declarado: 4,71 GB con `FusedBF16Adafactor`.
- Inferencia en bfloat16 con checkpoint de 1927,5 MB mas Qwen2.5-0.5B congelado: se puede ejecutar en GPUs de consumo de 12-16 GB sin problemas; en tarjetas de 8 GB es plausible pero no esta verificado en la informacion disponible.
- GPU recomendadas: cualquiera con soporte bfloat16 (GeForce RTX 4090, RTX 3090, A100, H100); el modelo es pequeno para aceleradores de centro de datos (no se documenta latencia ni throughput).
- Opciones de despliegue: `transformers.AutoModel` con `trust_remote_code=True` (la unica via documentada). vLLM, TGI, llama.cpp u Ollama: no disponibles, ya que el modelo es una politica de robotica con codigo personalizado y no un LM generativo en GGUF.
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

No se han publicado datos comparativos numericamente contrastables en la informacion disponible. La unica comparacion que ofrece el autor es la "Cross-Architecture 5-Task Capability Matrix (12 Trained Models, 1.152 Eval Episodes)", que incluye modelos propios no identificados y cuyos valores solo aparecen en imagenes enlazadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLPRobot 0.5B + 1.00B MLP | 1,505B (1,011B entrenables) | 60 fotogramas | 70,8% plegado no visto; 0,523 clasificacion OOD | Apache-2.0 | Hub (0 descargas, 0 likes) |
| Alternativa A | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (26 de diciembre de 2026); no existe validacion independiente de los resultados.
- El autor afirma resultados "#1" en varias tareas, pero la matriz comparativa con los otros 11 modelos solo se presenta como imagenes sin tabla de valores, lo que impide verificar los numeros.
- Todos los datos de entrenamiento son 180 demostraciones de plegado de ropa en MuJoCo; la politica no ha visto cocina, clasificacion ni apilado, y los resultados zero-shot en esas tareas son bajos en tasa de exito (0,0%, 12,5%, 12,5%) pese a diagnosticos de direccion positivos.
- El modelo solo funciona en simulacion MuJoCo: no hay evidencia de transferencia a robot fisico ni de robustez ante cambios de camara, iluminacion o friccion.
- Requiere `trust_remote_code=True` y carga 1927,5 MB de pesos entrenables mas Qwen2.5-0.5B desde el Hub en cada inicializacion; no funciona como checkpoint autonomo.
- No hay cuantizaciones documentadas, ni soporte GGUF, ni integracion con servidores de inferencia estandar.
- El modelo base es Qwen2.5-0.5B-Instruct (licencia del Hub Apache-2.0) pero solo se ha entrenado su `lm_head`; no se documenta comportamiento de generacion de texto.
- La divergencia entre parametros declarados (1,505B en la card) y metadatos del Hub (1.010.524.473) no esta explicada.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento del modelo ante instrucciones en castellano.
- La licencia Apache-2.0 permite uso comercial, pero el codigo personalizado (`custom_code`) no se ha auditado en la informacion disponible.

## Enlaces

- [Hugging Face: Mikeyyyyhyyhyyyyyh/mlprobot-0.5b-1b-60f](https://huggingface.co/Mikeyyyyhyyhyyyyyh/mlprobot-0.5b-1b-60f)
- [Modelo base: Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- Paper, blog, repositorio de codigo, demo: no disponibles en la informacion proporcionada.
