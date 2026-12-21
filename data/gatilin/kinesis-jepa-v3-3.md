# gatilin/Kinesis-JEPA-v3.3

## Resumen

Kinesis-JEPA v3.3 es un modelo de control robótico y modelado del mundo orientado a manipulación, publicado por el usuario gatilin (autor citado en la model card como Xu Lin) bajo licencia Apache 2.0. No es un modelo de lenguaje: es una cabeza de política (`Policy`) de 456.580 parámetros que se monta sobre el backbone congelado Kinesis-JEPA v3.1 (12,52 M de parámetros) y que añade un clasificador de fase de manipulación de 7 clases, un estimador de estado relativo objeto-objetivo, un ensamble de 3 cabezas de dinámica de objetos y un planificador MPC con 24 candidatos y gating adaptativo por incertidumbre.

El modelo resuelve el problema de control de precisión en tareas de manipulación (agarre, transporte, colocación, apertura de cajones) donde el backbone JEPA aporta la representación latente y la política ligera aporta la señal de control. Su relevancia radica en que el entrenamiento se ha hecho con 2 rondas iterativas de DAgger sobre 786 ventanas de 4 ticks y 3.161 pasos de control en 18 episodios, incluyendo perturbaciones de liberación forzada a mitad de agarre, y en que la calibración se reporta explícitamente por ronda.

Al ser un modelo de 0,46 M de parámetros efectivos sobre un backbone congelado de 12,52 M, el coste de inferencia es muy bajo y está pensado para control en tiempo real en bucle cerrado, no para generación de texto ni para tareas de visión-lenguaje generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal sobre backbone JEPA congelado (v3.1); incluye clasificador de fase, cabeza de estado relativo, ensamble de 3 cabezas de dinámica de objetos y MPC adaptativo |
| Parametros totales | 456.580 (política v3.3); backbone v3.1 congelado de 12,52 M adicionales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de control de 4 ticks; no es un contexto de texto) |
| Tipos de cuantizacion | No disponible (pesos en F32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`v33.pt`, `variants/v33_round1.pt`) y `safetensors` (`model.safetensors`, F32) |

## Arquitectura y entrenamiento

La política v3.3 se construye sobre el backbone congelado Kinesis-JEPA v3.1 (hash `sha256: e95c3f4451e6e3c9...`) y añade cuatro componentes: un encoder de contexto compartido que proyecta de 652 a 192 dimensiones fusionando el contexto `h` de v3.1, el latente JEPA `z_t`, la propiocepción `p_t`, bits táctiles bilaterales y un indicador de modo cajón; un clasificador de 7 fases (`approach`, `grasp`, `carry`, `place`, `release`, `engage`, `pull`) con umbrales de incertidumbre calibrados por fase en el percentil 80; una cabeza de estado relativo que estima la posición del objeto respecto a la muñeca (x, y, z), la posición del destino respecto al objeto (x, y, z) y el recorrido del cajón; y un ensamble de 3 cabezas de dinámica de objetos que predice el desplazamiento del objeto a 4 ticks, el delta de recorrido del cajón y las probabilidades de contacto bilateral condicionadas a acciones candidatas y al rollout JEPA `dz`.

El entrenamiento se realizó en 2 rondas iterativas de DAgger: la ronda 1 con 276 ventanas de entrenamiento y la ronda 2 con 649 ventanas, sobre un total de 786 ventanas de 4 ticks y 3.161 pasos de control repartidos en 18 episodios, incluyendo perturbaciones de liberación forzada a mitad de agarre. La innovación técnica principal de la ronda 2 es el escalado por contacto (`contact_scaling=True`): cuando ni el contacto actual ni el predicho están activos, las predicciones de movimiento se contraen hacia la persistencia, lo que reduce el error de movimiento de 12,78 mm a 4,26 mm. El planificador MPC evalúa 24 candidatos con gating adaptativo por fase según la incertidumbre calibrada.

## Capacidades

- Clasificación de fase de manipulación en 7 clases con umbrales de incertidumbre calibrados por fase.
- Estimación de estado relativo objeto-muñeca y destino-objeto en 3 ejes, más recorrido de cajón.
- Predicción de dinámica de objetos a 4 ticks con ensamble de 3 cabezas y probabilidades de contacto bilateral.
- Planificación de control por MPC con 24 candidatos y gating adaptativo por incertidumbre.
- Control en bucle cerrado con ventana de 4 ticks sobre el backbone JEPA congelado.
- Recuperación ante perturbaciones de liberación forzada a mitad de agarre (entrenado explícitamente con ellas).
- Integración con representaciones latentes JEPA (`z_t`) y contexto `h` de v3.1.
- No soporta tool calling, agentes conversacionales, generación de texto, visión general ni capacidades multilingües.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: el modelo clasifica la fase actual (`grasp`, `carry`, `place`) y selecciona entre 24 candidatos de acción mediante MPC, lo que permite ejecutar agarres y colocaciones con corrección en bucle cerrado cada 4 ticks.
- Apertura y cierre de cajones: la cabeza de estado relativo estima el recorrido del cajón y el ensamble de dinámica predice el delta de recorrido condicionado a la acción candidata, lo que hace viable el control de tareas `engage` y `pull`.
- Recuperación de fallos de agarre: al haberse entrenado con perturbaciones de liberación forzada a mitad de agarre, el modelo puede detectar la pérdida de contacto (probabilidad de contacto bilateral) y replanificar hacia una nueva fase `approach` o `grasp`.
- Benchmarking de políticas sobre LIBERO: la model card cita LIBERO como dominio de evaluación y la familia incluye resultados de tasa de éxito en LIBERO, por lo que v3.3 sirve como política de referencia para comparar cabezas de control sobre el mismo backbone congelado.
- Investigación en world models para robótica: el ensamble de dinámica de objetos y el escalado por contacto permiten estudiar cómo la incertidumbre de contacto modula la predicción de movimiento, con métricas de Brier score y error de desplazamiento reportadas por ronda.
- Control con presupuesto de cómputo muy reducido: con 456.580 parámetros en la política y 12,52 M en el backbone congelado, el modelo es adecuado para despliegue en hardware de robot con GPU integrada o CPU, donde un modelo de visión-lenguaje-acción de miles de millones de parámetros no cabría.
- Evaluación de calibración por fase: los umbrales `p80` por fase y las métricas de calibración por ronda permiten usar el modelo como caso de estudio de gating por incertidumbre en planificación MPC.

## Benchmarks y rendimiento

Los datos de calibración reportados en la model card comparan la ronda 1 (`variants/v33_round1.pt`, N=91) y la ronda 2 (`v33.pt`, N=137):

| Metrica | Ronda 1 | Ronda 2 |
|---|---|---|
| Ventanas de entrenamiento | 276 | 649 |
| Precision de clasificacion de 7 fases | 64,84 % | 64,23 % |
| Error de posicion relativa al objeto | 63,78 mm | 49,98 mm |
| Error de posicion relativa al destino | 51,38 mm | 42,89 mm |
| Error medio de movimiento de objeto a 4 ticks (vs persistencia) | 12,78 mm (5,03 mm) | 4,26 mm (3,43 mm) |
| Error en ventanas de objeto en movimiento (>5 mm, N=14) vs hold | no disponible | 28,18 mm vs 32,37 mm |
| Brier score de contacto bilateral | 0,1100 | 0,0990 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje. La model card de la familia cita una tasa de éxito del 37,5 % en LIBERO para el modelo v2 y un 16,7 % en MPC emparejado sobre LIBERO para v3.2, pero no se reporta una cifra equivalente para v3.3 en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32 para la política (456.580 parámetros, aproximadamente 1,8 MB) más el backbone congelado v3.1 (12,52 M de parámetros, aproximadamente 50 MB en F32); el grueso del consumo vendrá de los tensores de entrada y del rollout JEPA.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada moderna pueden ejecutar la política.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual y en muchas CPU; el cuello de botella será la latencia del entorno robótico, no el modelo.
- Opciones de despliegue: PyTorch nativo mediante `jepa_lab.v33.Policy` del repositorio `github.com/isLinXu/Kinesis`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card de la familia cita 775 Hz para el modelo M0 de dinámica lineal de 1 paso, pero no se reporta latencia para v3.3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinesis-JEPA v3.3 | 0,46 M (política) + 12,52 M (backbone congelado) | 4 ticks | Error de movimiento 4,26 mm; precision de fase 64,23 % | Apache 2.0 | Hugging Face |
| Kinesis-JEPA v3.2 | 0,33 M | 4 ticks | 16,7 % en MPC emparejado sobre LIBERO | Apache 2.0 | Hugging Face |
| Kinesis-JEPA v3.1 | 12,52 M | 4 ticks | Error EEF a 4 ticks de 3,28 mm | Apache 2.0 | Hugging Face |
| Kinesis-JEPA v2 | 5,93 M | No disponible | 37,5 % de tasa de éxito en LIBERO; `cos(t+16)=0,9758`; `Surprise AUC=0,9976` | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia Kinesis-JEPA porque no se han proporcionado datos de modelos de terceros comparables en la misma categoría (políticas robóticas con world model JEPA). No disponible información sobre alternativas externas.

## Limitaciones y advertencias

- El modelo no es de propósito general: no genera texto, no responde preguntas y no procesa lenguaje; cualquier uso fuera de control robótico o modelado de dinámica de objetos requiere reentrenamiento.
- La precisión del clasificador de 7 fases es del 64,23 %, lo que implica que aproximadamente un tercio de las predicciones de fase son incorrectas; el gating por incertidumbre mitiga pero no elimina este error.
- El error de posición relativa al objeto (49,98 mm) y al destino (42,89 mm) es elevado para tareas de precisión subcentimétrica; el modelo es adecuado para manipulación gruesa, no para ensamblaje de alta precisión.
- El error en ventanas de objeto en movimiento (28,18 mm frente a 32,37 mm del baseline de hold) muestra una mejora modesta sobre la persistencia en el subconjunto de movimiento, con solo N=14 ventanas, por lo que la evidencia estadística es limitada.
- El entrenamiento se realizó sobre 18 episodios y 3.161 pasos de control, una muestra pequeña que limita la generalización a entornos, objetos y morfologías no vistos.
- El backbone v3.1 está congelado; la política no puede adaptar la representación latente JEPA a nuevos dominios sin reentrenar el backbone.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del repositorio `github.com/isLinXu/Kinesis` para cargar la clase `Policy`; no se documenta una API de inferencia independiente.
- No se documentan sesgos demográficos ni lingüísticos porque el modelo no procesa lenguaje ni datos personales; el riesgo principal es de fallo físico en el robot por error de predicción.
- No se reportan latencias ni throughput medidos para v3.3, por lo que no se puede garantizar el cumplimiento de requisitos de tiempo real sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatilin/Kinesis-JEPA-v3.3
- Modelo base: https://huggingface.co/gatilin/Kinesis-JEPA-v3.1
- Repositorio de código: https://github.com/isLinXu/Kinesis
- Kinesis-JEPA v2: https://huggingface.co/gatilin/Kinesis-JEPA-v2
- Kinesis-JEPA v3: https://huggingface.co/gatilin/Kinesis-JEPA-v3
- Kinesis-JEPA v3.2: https://huggingface.co/gatilin/Kinesis-JEPA-v3.2
- Kinesis-JEPA M1-RollJEPA: https://huggingface.co/gatilin/Kinesis-JEPA-M1-RollJEPA
- Kinesis-JEPA M2-OpenSolved-ZTCTA: https://huggingface.co/gatilin/Kinesis-JEPA-M2-OpenSolved-ZTCTA
- Kinesis-JEPA M0-OnlineLinear: https://huggingface.co/gatilin/Kinesis-JEPA-M0-OnlineLinear
