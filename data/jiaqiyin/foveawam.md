# JiaqiYin/FoveaWAM

## Resumen

FoveaWAM es un modelo mundo-acción (world-action model) para manipulación robótica de objetos en movimiento, desarrollado por Jiaqi Yin y colaboradores (Pekín). A diferencia de los enfoques que predicen vídeo futuro completo, FoveaWAM asigna a cada parte de la escena la precisión que su rol requiere: el objeto objetivo se pronostica como una trayectoria SE(3), el entorno como flujo 3D disperso y la escena estática no se modela. Esto reduce el coste computacional y permite que la política actúe en 15,1 ms (p95) en una sola RTX 5090.

El modelo combina un flujo mundo y un flujo de acción que comparten un transformer con 272M parámetros entrenables sobre un codificador de imagen MAE ViT-B/16 congelado. Se entrenó desde cero sobre las 11.200 demostraciones de entrenamiento de OnTimeBench durante 10 épocas (paso 25.870). Con la escena en movimiento durante la inferencia, alcanza un 82,1% de éxito en 1.400 escenas de test reservadas, 20,8 puntos por encima del mejor baseline.

El checkpoint liberado corresponde únicamente a simulación en OnTimeBench, con cámara fija y pose del objetivo leída del simulador; no es una política de manipulación general ni funciona en hardware real sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido con flujo mundo y flujo de acción; codificador de imagen MAE ViT-B/16 congelado |
| Parametros totales | 272M entrenables (más el codificador MAE ViT-B/16 congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: 1 frame RGB-D 224×224 calibrado + últimos 350 ms de poses del objetivo y estados del efector final a 20 Hz) |
| Tipos de cuantizacion | no disponible (pesos en FP32; inferencia en BF16) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | foveawam-model-weight-terms (uso no comercial en investigación y evaluación); MAE encoder bajo CC BY-NC 4.0 |
| Formato de pesos | PyTorch `.pt` (`foveawam-ontimebench.pt`, 1,43 GB) |

## Arquitectura y entrenamiento

FoveaWAM es un modelo mundo-acción con dos flujos que comparten un único transformer: un flujo mundo y un flujo de acción, con 272M parámetros entrenables sobre un codificador MAE ViT-B/16 congelado. La política recibe un frame RGB-D calibrado de 224×224 y los últimos 350 ms de poses del objetivo y estados del efector final, muestreados a 20 Hz en el marco base del robot. Cada consulta devuelve ocho comandos para ticks de control consecutivos de 50 ms; cada comando incluye un incremento de traslación, un incremento de vector de rotación del efector final y un valor de pinza.

Durante el entrenamiento, el flujo mundo aprende a pronosticar la pose del objetivo como trayectoria SE(3) y el flujo 3D disperso del entorno; en inferencia estas cabezas de pronóstico se omiten: el flujo mundo se ejecuta una vez por consulta y el flujo de acción reutiliza sus características en caché a lo largo de cinco pasos de flow matching. El modelo se entrenó desde cero (salvo el codificador congelado) sobre las 11.200 demostraciones de entrenamiento de OnTimeBench durante 10 épocas (semilla 0), con precisión mixta BF16, hasta el paso 25.870. La inferencia de benchmark, incluidas las mediciones de latencia, se ejecuta en BF16.

## Capacidades

- Manipulación robótica dinámica de objetos en movimiento en simulación (tareas de OnTimeBench: grasp, entre otras; 100 escenas de test por tarea).
- Predicción de trayectoria SE(3) del objetivo y flujo 3D disperso del entorno como representación interna del mundo.
- Generación de comandos de control de efector final (traslación, rotación en vector de rotación y valor de pinza) para ocho ticks de 50 ms por consulta.
- Razonamiento multi-paso mediante flow matching con cinco pasos de integración reutilizando características en caché.
- Ejecución en tiempo real: 15,1 ms p95 por consulta en una RTX 5090 (batch 1), lo que permite control a 20 Hz.
- No dispone de capacidades de generación de texto, código, visión general, tool calling ni multilingüismo.

## Casos de uso

- Evaluación de políticas de manipulación dinámica en simulación: usar el checkpoint con el protocolo Native de OnTimeBench para reproducir el 82,1% de éxito en las 1.400 escenas de test y comparar variantes de arquitectura o entrenamiento bajo condiciones idénticas.
- Investigación en world-action models: servir como referencia para estudiar el efecto del retardo de inferencia sobre el éxito (Native 82,1% frente a +150 ms 34,1% frente a Paused 90,3%) y diseñar políticas robustas a latencia.
- Transferencia a robot real como punto de partida: reentrenar el modelo con datos propios de cámara y robot, añadiendo un rastreador de pose del objetivo, para tareas de seguimiento de objetos en movimiento.
- Benchmarking de hardware de inferencia: medir latencia p95 y throughput en GPUs Ampere o superiores con BF16 para dimensionar el cómputo necesario en control a 20 Hz.
- Estudio de representaciones rol-aware: analizar cómo la predicción selectiva (trayectoria SE(3) del objetivo, flujo 3D disperso del entorno, escena estática omitida) reduce el coste frente a la predicción de vídeo futuro completo.
- Docencia y reproducción científica: el código de FoveaWAM y OnTimeBench permite reproducir el entrenamiento de 10 épocas sobre las 11.200 demostraciones públicas con la configuración `foveawam_train10`.

## Benchmarks y rendimiento

Resultados en OnTimeBench (checkpoint y 1.400 escenas de test fijos; solo cambia el tratamiento del tiempo de inferencia):

| Protocolo | Simulación durante una consulta | Escenas con éxito | Tasa de éxito |
|---|---|---:|---:|
| Native | avanza según la latencia de la política | 1.150 / 1.400 | 82,1% |
| +150 ms | avanza según la latencia más 150 ms | 478 / 1.400 | 34,1% |
| Paused | espera a la política | 1.264 / 1.400 | 90,3% |

En Native, el robot sigue ejecutando el chunk anterior mientras la política calcula; al llegar el nuevo chunk se omiten los comandos cuyos ticks ya han pasado. Las latencias se muestrean de mediciones en una RTX 5090 con batch 1 y excluyen el seguimiento de pose (el simulador proporciona la pose del objetivo). Paused permite además replanificar en cada tick, por lo que es una referencia y no una cota superior. El modelo supera al mejor baseline en 20,8 puntos bajo el protocolo Native. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 1,43 GB en FP32 y la inferencia se ejecuta en BF16, por lo que el requisito de memoria es modesto (del orden de unos pocos GB, incluyendo el codificador MAE ViT-B/16).
- GPU recomendadas: NVIDIA Ampere o superior con soporte BF16; las mediciones de latencia se realizaron en una RTX 5090.
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA Ampere o posterior con soporte BF16 (por ejemplo, RTX 30/40/50).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza mediante el CLI de FoveaWAM (`python -m foveawam.cli.evaluate`) con PyTorch con CUDA y MuJoCo (MUJOCO_GL=egl) para la simulación.
- Latencia y throughput: 15,1 ms p95 por consulta en una RTX 5090 con batch 1 (excluyendo seguimiento de pose); throughput no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El único punto de comparación cuantitativo es el "mejor baseline" citado en la model card, del que FoveaWAM se sitúa 20,8 puntos por encima en el protocolo Native (82,1% frente a 61,3% implícito), sin que se identifiquen sus parámetros, contexto, licencia ni disponibilidad.

| Modelo | Parámetros | Contexto | Rendimiento (OnTimeBench Native) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoveaWAM | 272M entrenables + MAE ViT-B/16 congelado | no disponible | 82,1% (1.150/1.400) | foveawam-model-weight-terms (no comercial) | Hugging Face, código en GitHub |
| Mejor baseline | no disponible | no disponible | 61,3% implícito | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en simulación OnTimeBench, con una cámara fija en tercera persona y la pose del objetivo leída del simulador; no es una política de manipulación general.
- No funciona en hardware real tal cual: requiere un rastreador de pose y reentrenamiento para la cámara y el robot propios. Los resultados en robot real del paper provienen de un modelo entrenado por separado.
- Alta sensibilidad a la latencia: con 150 ms adicionales el éxito cae del 82,1% al 34,1%, lo que exige control estricto del tiempo de cómputo en producción.
- Licencia no comercial: los pesos se liberan bajo foveawam-model-weight-terms para investigación y evaluación no comercial; el codificador MAE incluido mantiene CC BY-NC 4.0.
- El modelo no tiene capacidades lingüísticas, de visión general ni de tool calling; su ámbito es exclusivamente el control robótico.
- No se han publicado datos de sesgos, alucinación ni comportamiento fuera de la distribución de OnTimeBench.

## Enlaces

- Hugging Face: https://huggingface.co/JiaqiYin/FoveaWAM
- Paper (arXiv): https://arxiv.org/abs/2611.31705
- Código FoveaWAM: https://github.com/ArrebolBlack/FoveaWAM
- Código OnTimeBench: https://github.com/ArrebolBlack/OnTimeBench
- Dataset de entrenamiento: https://huggingface.co/datasets/JiaqiYin/OnTimeBench
- Licencia de pesos: https://huggingface.co/JiaqiYin/FoveaWAM/blob/main/MODEL_LICENSE.md
- Licencia MAE: https://huggingface.co/JiaqiYin/FoveaWAM/blob/main/MAE-LICENSE.txt
- Avisos de terceros: https://huggingface.co/JiaqiYin/FoveaWAM/blob/main/THIRD_PARTY_NOTICES.md
