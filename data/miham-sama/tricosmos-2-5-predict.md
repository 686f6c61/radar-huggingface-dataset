# Miham-Sama/TriCosmos-2.5-predict

## Resumen

TriCosmos-2.5-predict es un modelo del mundo (world model) para conduccion autonoma desarrollado por Miham-Sama, obtenido mediante fine-tuning con LoRA sobre el modelo base NVIDIA Cosmos-Predict2.5-2B. Su particularidad es que predice de forma conjunta tres modalidades de sensor: RGB, termico y profundidad LiDAR, a partir de una ventana de observacion de 5 fotogramas (0,5 s a 10 Hz) y generando los 20 fotogramas siguientes (2 s) en condiciones meteorologicas adversas como niebla, lluvia, nieve o noche.

Tecnicamente, el modelo trata las tres modalidades como un unico video reorganizado en una rejilla 2x2 de mosaicos de sensor, lo que permite reutilizar la arquitectura de difusion video de Cosmos-Predict2.5 sin modificar el pipeline. Se entrena sobre el dataset DSERT-RoLL, con datos reales de conduccion con sensores sincronizados. Su relevancia actual radica en que aborda la prediccion multimodal de escenarios adversos, un caso critico para la validacion de sistemas autonomos donde los modelos puramente RGB fallan.

El checkpoint publicado en Hugging Face ocupa 12,5 GB en el repositorio, con pesos de inferencia en bf16 de 3,9 GB y una variante fp32 de aproximadamente 7,8 GB para reentrenamiento. La licencia es la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion video (Cosmos-Predict2.5-2B) con LoRA sobre el modelo base |
| Parametros totales | 2B (modelo base Cosmos-Predict2.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de 5 fotogramas observados, 0,5 s a 10 Hz) |
| Tipos de cuantizacion | bf16 (inferencia), fp32 (fine-tuning) |
| Idiomas soportados | No disponible (modelo de video, no de texto) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | PyTorch (.pt): tricosmos_ema_bf16.pt y tricosmos_ema_fp32.pt |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Cosmos-Predict2.5-2B, un modelo de difusion para generacion y prediccion de video, y se adapta mediante LoRA (Low-Rank Adaptation) entrenado sobre el dataset DSERT-RoLL, compuesto por datos reales de conduccion con RGB, termico y LiDAR sincronizados. La innovacion principal consiste en presentar las tres modalidades como un unico video en una rejilla 2x2 de mosaicos de sensor, de modo que el modelo aprende correlaciones cruzadas entre sensores sin cambiar la arquitectura base.

El entrenamiento se realizo en modo post-trained sobre el checkpoint base, con el objetivo de predecir 20 fotogramas futuros (2 s) a partir de 5 fotogramas observados (0,5 s) en condiciones de niebla, lluvia, nieve y noche. El checkpoint publicado corresponde al paso de entrenamiento 500 con pesos EMA. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que se trata de un modelo de video y no de lenguaje.

## Capacidades

- Prediccion de video multimodal: genera los 20 fotogramas futuros (2 s) de RGB, termico y profundidad LiDAR simultaneamente a partir de 5 fotogramas observados.
- Condicionamiento por texto: acepta una descripcion textual (caption) del escenario como entrada adicional.
- Robustez en condiciones adversas: entrenado especificamente para niebla, lluvia, nieve y conduccion nocturna.
- Salida en rejilla 2x2 de sensores: el resultado se presenta como un unico video con los cuatro mosaicos de sensor.
- Inferencia image-to-video: pipeline tag image-to-video, con soporte de la libreria cosmos.
- No dispone de tool calling, function calling ni capacidades de agentes, al no ser un modelo de lenguaje.
- Capacidades multilingues: no aplicables (modelo de video).

## Casos de uso

- Validacion de sistemas de percepcion en condiciones adversas: el modelo permite generar futuros plausibles de RGB, termico y LiDAR en niebla, lluvia o noche, lo que sirve para estresar y evaluar pipelines de percepcion sin necesidad de recoger datos reales en esas condiciones.
- Aumento de datos sinteticos para entrenamiento: a partir de secuencias reales observadas, se pueden generar continuaciones coherentes entre sensores para ampliar datasets de conduccion autonoma.
- Simulacion de escenarios para planificacion de trayectorias: los 2 s de futuro predichos permiten alimentar planificadores que necesitan anticipar la evolucion del entorno.
- Evaluacion de fusion de sensores: al predecir las tres modalidades de forma conjunta, se puede analizar la coherencia entre RGB, termico y LiDAR y detectar fallos de calibracion o de fusion.
- Investigacion en world models multimodales: la representacion en rejilla 2x2 de sensores es una tecnica reutilizable para estudiar como los modelos de difusion video manejan multiples modalidades.
- Generacion de videos de demostracion para validacion de casos limite: el notebook de Colab incluido permite comparar el modelo frente al base zero-shot en un ejemplo de nieve ligera nocturna, util para comunicar resultados a equipos no tecnicos.
- Pruebas de robustez de modelos de percepcion: las continuaciones generadas pueden usarse como entradas adversariales o de dominio desplazado para medir la degradacion de detectores y segmentadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 48 GB, ya que el modelo de video de 2B se ejecuta junto con el codificador de texto grande y el tokenizador de video de Cosmos-Predict2.5 a 1280x704.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, runtime G4 de Colab, probada), NVIDIA H100 (80 GB, probada), NVIDIA A100 80 GB (80 GB, usada para los resultados del paper).
- No cabe en GPU consumer: Colab A100 (40 GB), L4 (22,5 GB) y T4 (15 GB) no tienen memoria suficiente.
- Opciones de despliegue: libreria cosmos (pipeline image-to-video), notebook de Colab incluido en el repositorio, y descarga via kagglehub o huggingface-cli. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Requisito adicional: cuenta de Hugging Face con la licencia de nvidia/Cosmos-Predict2.5-2B aceptada, ya que el tokenizador y el codificador de texto se cargan desde repositorios con acceso restringido de NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriCosmos-2.5-predict | 2B (base) + LoRA | 5 fotogramas observados, 20 predichos (0,5 s -> 2 s a 10 Hz) | RGB, termico, LiDAR | NVIDIA Open Model License | Hugging Face y Kaggle |
| NVIDIA Cosmos-Predict2.5-2B | 2B | No disponible | Video RGB (zero-shot) | NVIDIA Open Model License | Hugging Face (gated) |
| Modelos de world model para conduccion solo RGB | No disponible | No disponible | RGB | Variable | No disponible |

La comparativa directa con alternativas equivalentes es limitada porque no se dispone de datos publicados de otros world models multimodales con RGB, termico y LiDAR en la informacion proporcionada. El principal punto de comparacion es el propio modelo base Cosmos-Predict2.5-2B en modo zero-shot, frente al cual TriCosmos anade la prediccion conjunta de tres sensores y el entrenamiento especifico en clima adverso.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos reales de conduccion de DSERT-RoLL, hereda la distribucion de escenarios y geografias de ese dataset.
- Riesgo de alucinacion: como modelo generativo de difusion, puede producir continuaciones visualmente plausibles pero fisicamente incorrectas, especialmente en condiciones extremas o fuera de la distribucion de entrenamiento.
- Limitaciones de contexto: la ventana de prediccion es de solo 2 s (20 fotogramas a 10 Hz), insuficiente para planificacion a largo plazo.
- Restricciones de licencia: la NVIDIA Open Model License impone condiciones de uso comercial y requiere aceptar la licencia del modelo base gated nvidia/Cosmos-Predict2.5-2B; es necesario revisar los terminos antes de uso en produccion.
- Caveat de hardware: requiere al menos 48 GB de VRAM, lo que excluye GPUs consumer y la mayoria de instancias cloud economicas.
- Dependencia de repositorios gated: el tokenizador y el codificador de texto se cargan desde repositorios de NVIDIA con acceso restringido, lo que anade friccion al despliegue.
- Idiomas: no aplica, pero el condicionamiento textual esta en ingles segun el ejemplo incluido (Light Snow, night).
- Los pesos fp32 de fine-tuning no incluyen estados de optimizador ni scheduler, por lo que el reentrenamiento parte de cero en esos estados.

## Enlaces

- Hugging Face: https://huggingface.co/Miham-Sama/TriCosmos-2.5-predict
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Kaggle: https://www.kaggle.com/models/mahfuzurmahimrahman/tricosmos-2.5-predict
- Paper DSERT-RoLL: https://arxiv.org/abs/2604.03685
- Paper TriCosmos: https://arxiv.org/abs/2611.22669
- Repositorio Cosmos-Predict2.5: https://github.com/nvidia-cosmos/cosmos-predict2.5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
