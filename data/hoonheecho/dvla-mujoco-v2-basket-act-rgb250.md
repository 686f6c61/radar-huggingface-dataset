# HoonheeCho/dvla-mujoco-v2-basket-act-rgb250

## Resumen

`HoonheeCho/dvla-mujoco-v2-basket-act-rgb250` es una política de robótica basada en ACT (Action Chunking with Transformers) publicada por HoonheeCho, entrenada en el entorno MuJoCo para la tarea de "basket": recibir un objeto que llega volando con una caja sujeta por una mano robótica. El modelo se distribuye en formato LeRobot 0.3.3 con pesos safetensors, ocupa 3,5 GB en el repositorio y se libera bajo licencia Apache 2.0.

Se trata de un modelo de imitación (behavior cloning) que combina un backbone ResNet18 congelado (FrozenBN, dimensión 512) con un transformer ACT de 4 capas de encoder y 1 de decoder, más una cabeza VAE. La entrada son tres fotogramas RGB por cámara (cámara de observación y cámara de muñeca) a 250 fps (intervalos de 40 ms) y un vector de estado del efector final de 9 dimensiones; la salida es un chunk de 20 acciones que representan el delta de pose de la mano 88 ms en el futuro (posición 3D, rotación en sin/cos 6D y apertura de pinza).

El interés del repositorio no radica solo en los pesos, sino en la trazabilidad experimental: incluye checkpoints cada 12,5k pasos hasta 100k, logs de entrenamiento, evaluaciones en bucle cerrado con 100 semillas y una segunda tanda de modelos entrenados con inyección de perturbaciones (1.520 demostraciones extra). Es relevante ahora porque documenta con honestidad los fallos de la política (tasas de éxito entre el 4% y el 37% según checkpoint y régimen) y porque advierte de un error de carga silencioso que invalida los pesos si no se definen ciertas variables de entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) sobre ResNet18 congelado (FrozenBN, dim 512), encoder 4 capas / decoder 1 capa, cabeza VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de 3 fotogramas por cámara a t-20, t-10 y t; 20 acciones por chunk) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (estructura LeRobot: `checkpoints/<step>/pretrained_model/model.safetensors`) |

## Arquitectura y entrenamiento

La política sigue el esquema ACT de LeRobot 0.3.3 con tres parches propios (`lerobot_patch/`, alojados en una rama de GitHub privada). El encoder visual es un ResNet18 preentrenado en ImageNet con BatchNorm congelado y salida de 512 dimensiones. Cada cámara aporta 3 fotogramas RGB (t-20, t-10, t) que se fusionan de 9 a 3 canales mediante una convolución 7×7; esa fusión temporal es precisamente la capa que depende de las variables de entorno `TEMPORAL_FUSION_CONV=1`, `OBS_FRAME_STRIDE=10` y `ACTION_STRIDE=10`. El estado del efector final (9 dimensiones) se concatena con las características visuales y alimenta el transformer ACT, que produce un chunk de 20 acciones: delta de posición (3), rotación sin/cos (6) y pinza, referidas a la pose de la mano 88 ms después.

El entrenamiento principal usa 2.000 episodios de demostración, learning rate 1e-5, batch de 16 y 100.000 pasos, con un coste aproximado de 26 horas en una única GPU H200. La variante añadida el 2026-10-01 (`runs/`) mantiene arquitectura e hiperparámetros y cambia solo el dataset: 2.000 demostraciones base más 1.520 demostraciones con perturbaciones inyectadas, sin recortar en tramos de parada y con etiqueta igual a comando menos pose actual de la mano. En esa variante se añaden `CUR_REF_TARGET=1`, `CONSIST_LAMBDA=0` y `FRAME_KEEP_JSON`. No se documenta uso de RLHF, DPO ni ningún ajuste por preferencias: es imitación supervisada pura.

## Capacidades

- Control robótico de manipulación en MuJoCo: genera comandos de pose y pinza para interceptar un objeto en movimiento con una caja.
- Política de imitación multimodal: combina observación visual RGB de dos cámaras (observación y muñeca) con estado propioceptivo del efector final.
- Fusión temporal de fotogramas: integra tres instantes separados 40 ms para estimar velocidad y trayectoria del objeto.
- Predicción por chunks: emite 20 acciones por inferencia, lo que reduce la frecuencia de cómputo necesaria.
- Modo de inferencia sincronizada a 25 Hz: la variante `rgb25hz_dart` mantiene la misma acción durante 10 pasos entre inferencias (`IMG_HOLD_STEPS=10`, `INFER_EVERY=10`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de robótica sin componente de lenguaje.

## Casos de uso

- Investigación en imitación visual para manipulación: sirve como línea base reproducible de ACT sobre MuJoCo con protocolo de evaluación cerrado (100 semillas) y checkpoints intermedios, útil para comparar variantes de fusión temporal o de frecuencia de observación.
- Estudio de degradación por frecuencia de observación: el repositorio compara explícitamente un oráculo a 250 fps RGB frente a una política real a 25 Hz (37/100 frente a 8/100 en el mejor checkpoint), lo que lo convierte en un banco de pruebas para analizar el impacto del muestreo visual.
- Evaluación de robustez ante perturbaciones: los modelos `dart12` entrenados con 1.520 demostraciones perturbadas permiten medir cuánto mejora la generalización al inyectar datos de distracción en el entrenamiento.
- Reproducción de experimentos de robótica en entornos simulados: al incluir logs de entrenamiento, configuraciones y artefactos de evaluación (logs de servidor y cliente, CSV de acciones y vídeos), facilita la auditoría de resultados por terceros.
- Desarrollo de pipelines LeRobot: los checkpoints en formato `pretrained_model/` se cargan directamente con la librería LeRobot 0.3.3, por lo que sirven como ejemplo de integración de políticas ACT con parches personalizados.
- Análisis de fallos y depuración de carga de pesos: el caso documentado de `strict=False` con claves ausentes (`Missing key`) es un ejemplo práctico de por qué conviene validar la carga de checkpoints en producción robótica.

## Benchmarks y rendimiento

Evaluación en bucle cerrado en MuJoCo, 50 semillas principales más 50 semillas auxiliares (100 en total). La evaluación auxiliar corresponde a semillas en las que solo el experto a 250 Hz tuvo éxito.

| Checkpoint | Evaluación principal | Evaluación auxiliar | Total |
|---|---|---|---|
| 25k | 4/50 | 6/50 | 10/100 |
| 50k | 6/50 | 0/50 | 6/100 |
| 75k | 4/50 | 0/50 | 4/100 |

Referencia del experto con guion completo (estado del objeto conocido): 90/100 con observación a 250 Hz; 32/100 con observación a 25 Hz y control a 250 Hz; 26/100 con observación y control a 25 Hz.

Modelos entrenados con demostraciones perturbadas (`runs/`, misma arquitectura e hiperparámetros):

| Modelo | Datos de entrenamiento | Régimen de evaluación | 25k | 50k | 75k | 100k |
|---|---|---|---|---|---|---|
| `act_v2_basket_rgb250_dart12_cmd` | Todos los fotogramas (oráculo 250 fps RGB) | Nueva imagen e inferencia cada 4 ms | 24/100 | 22/100 | 21/100 | 37/100 |
| `act_v2_basket_rgb25hz_dart` | Solo fotogramas en rejilla de 40 ms (`FRAME_STRIDE=10`) | Nueva imagen e inferencia cada 40 ms, 10 pasos con la misma orden | 7/100 | 10/100 | 11/100 | 8/100 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,5 GB e incluye 8 checkpoints, logs y artefactos de evaluación, por lo que un único checkpoint pesa bastante menos que el total.
- GPU de entrenamiento documentada: una H200 para 100.000 pasos en aproximadamente 26 horas (batch 16, lr 1e-5).
- GPU recomendadas para inferencia: no disponible; por el tamaño del backbone (ResNet18 congelado más un transformer pequeño) es previsible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: LeRobot 0.3.3 con los tres parches de `lerobot_patch/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La política está diseñada para inferencia cada 4 ms en el modo oráculo y cada 40 ms en el modo 25 Hz, lo que da una cota superior de 250 Hz y 25 Hz respectivamente, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HoonheeCho/dvla-mujoco-v2-basket-act-rgb250` | ACT + ResNet18 congelado, 4 enc / 1 dec, VAE | 3 fotogramas por cámara, 20 acciones por chunk | 4-10/100 (base); hasta 37/100 (variante dart12) | Apache 2.0 | Pública en Hugging Face; código de reproducción en rama privada |
| Experto con guion (referencia interna del mismo repo) | No es una red neuronal: usa estado del objeto | Observación a 250 Hz | 90/100 | No aplica | Solo como referencia de evaluación |
| Otras políticas ACT de LeRobot | ACT estándar | Variable | No disponible | Apache 2.0 (librería) | Públicas en el ecosistema LeRobot, sin datos comparativos en esta ficha |

No se dispone de comparativas publicadas frente a políticas equivalentes (por ejemplo, Diffusion Policy o variantes de ACT de terceros) en la información proporcionada.

## Limitaciones y advertencias

- Tasa de éxito muy baja: entre el 4% y el 10% en el modelo base y hasta el 37% en la mejor variante con datos perturbados, frente al 90% del experto con guion. No es apto para uso productivo.
- Error de carga silencioso: las variables `TEMPORAL_FUSION_CONV=1`, `OBS_FRAME_STRIDE=10` y `ACTION_STRIDE=10` no se guardan en `config.json` y la carga usa `strict=False`. Si se omiten, la capa de fusión temporal queda con pesos aleatorios y la política se degrada sin aviso, salvo por un `Missing key` en el log.
- Dependencia de parches no públicos: el código de reproducción y los parches de LeRobot están en una rama privada de GitHub (`mickeykang16/DynamicVLA`, rama `basket-v2-rgb250-repro`), y el dataset de entrenamiento también es privado. La reproducibilidad completa no está garantizada.
- Rutas absolutas en las configuraciones: los `train_config.json` contienen rutas absolutas de la máquina de desarrollo, lo que complica la reubicación directa.
- Sensibilidad a la frecuencia de observación: el propio repositorio muestra una caída de 37/100 a 8/100 al pasar de un oráculo a 250 fps a una observación real a 25 Hz.
- Sesgos conocidos: no disponibles. Al ser un modelo entrenado en simulación MuJoCo con una única tarea, no hay evidencia de transferencia a robots reales ni a otras tareas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones de acción incorrectas sin señal de incertidumbre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el código de entrenamiento y los datos no se distribuyen, por lo que la licencia cubre solo los pesos y artefactos publicados.
- Limitaciones de idioma: no aplica; el modelo no procesa lenguaje.
- Artefactos de terceros: el repositorio incluye `third_party/osmesa/libOSMesa.so.8.0.0` (Mesa, licencia MIT) procedente de la máquina de desarrollo, que conviene revisar antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/HoonheeCho/dvla-mujoco-v2-basket-act-rgb250
- Repositorio de reproducción (privado): GitHub `mickeykang16/DynamicVLA`, rama `basket-v2-rgb250-repro`
- Dataset de entrenamiento (privado): `HoonheeCho/dvla-mujoco-v2-basket`
- Documentación de fallos conocidos: `KNOWN_ISSUES.md` en la rama de reproducción
- Tabla de resultados de la variante dart/25 Hz: `reference/eval/results_table_dart_25hz.md` en la rama de reproducción
