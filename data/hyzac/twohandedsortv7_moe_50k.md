# hyzac/twohandedsortv7_moe_50k

## Resumen

`hyzac/twohandedsortv7_moe_50k` es un checkpoint de política robótica para la tarea de clasificación bimanual de piezas LEGO (`twohandedsortv7`), desarrollado por el usuario hyzac. Se trata del checkpoint final (paso 50k) de una ejecución con arquitectura Top1-MoE-ACT, una variante de mezcla de expertos sobre el modelo ACT (Action Chunking Transformer) habitual en el ecosistema LeRobot. El modelo resuelve el problema de control robótico bimanual en simulación: dado un estado de observación (incluyendo pinzas flotantes y ambas manos), predice acciones para completar la tarea `sort_to_random` en un límite de 45 segundos a 30 fps.

Es relevante porque documenta un resultado de éxito del 90% (36/40 episodios combinando semillas 0-19 y un conjunto aleatorio de 20 semillas) en un protocolo de evaluación reproducible, con ensemble temporal y conmutación entre manos. El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su reutilización en investigación. No es un modelo de lenguaje: es un especialista de simulación para robótica, por lo que las métricas de benchmarks de NLP no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top1-MoE-ACT (Action Chunking Transformer con mezcla de expertos Top-1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE, pero sin cifra publicada) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por el entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch) + `config.json` en la raíz del repositorio |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Top1-MoE-ACT, es decir, un Action Chunking Transformer con una capa de mezcla de expertos de tipo Top-1 (enrutamiento a un único experto por token/consulta). Esta familia se usa en LeRobot para predecir secuencias de acciones (chunks) a partir de observaciones, y la variante MoE busca especializar subredes en distintos regímenes de la tarea bimanual. El checkpoint corresponde al paso 50k de entrenamiento sobre el dataset `twohandedsortv7`.

No se han publicado en la información disponible detalles sobre el número de tokens o episodios de entrenamiento, la composición del dataset, ni si se aplicó RLHF/DPO (conceptos propios de modelos de lenguaje que no aplican aquí). La innovación técnica destacable es el uso de MoE Top-1 dentro de ACT y el protocolo de evaluación con ensemble temporal (coeficiente 0,01) y conmutación entre manos tras 5 pasos con vaciado al cambiar.

## Capacidades

- Control robótico bimanual en simulación para la tarea `sort_to_random` (clasificación de piezas LEGO).
- Predicción de acciones en chunks mediante ACT, con pinzas flotantes y ambas manos activas.
- Soporte de ensemble temporal en inferencia (coeficiente 0,01) para estabilizar la política.
- Conmutación entre manos con vaciado de buffer (`switch-after 5 with flush on switch`).
- Ejecución a 30 fps con límite de 45 segundos por episodio.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Evaluación reproducible de políticas bimanuales: usar el checkpoint con el script `top1_moe_act.eval` y el protocolo documentado (ensemble 0,01, switch-after 5) para reproducir el 90% de éxito en semillas 0-19 y el conjunto aleatorio.
- Línea base para investigación en MoE aplicado a robótica: comparar el rendimiento de Top1-MoE-ACT frente a ACT estándar en la misma tarea `sort_to_random` para medir la ganancia de la mezcla de expertos.
- Desarrollo de pipelines de simulación a realidad: servir como política de referencia en simulación antes de transferir a hardware físico con pinzas bimanuales.
- Benchmarking de entornos de clasificación: integrar el checkpoint en un banco de pruebas de tareas de sorting para evaluar robustez frente a distintas semillas iniciales.
- Estudio de estrategias de ensemble temporal: variar el coeficiente (0,01 por defecto) y el `switch-after` para analizar el compromiso entre estabilidad y reactividad.
- Formación y docencia en robótica: ejemplo práctico de checkpoint LeRobot con evaluación documentada y carga mediante `snapshot_download` para ilustrar el flujo completo de descarga y evaluación local.

## Benchmarks y rendimiento

| Protocolo | Semillas | Resultado |
|---|---|---|
| `sort_to_random`, pinzas flotantes, ambas manos, 45 s, 30 fps, ensemble 0,01, switch-after 5 | 0-19 | 18/20 (90%) |
| Mismo protocolo | random20 (5344, 11077, 15066, 26906, 27258, 37777, 39266, 42594, 45762, 48857, 52669, 59246, 66264, 80317, 85887, 85927, 91198, 92729, 93070, 94870) | 18/20 (90%) |
| Combinado | 40 episodios | 36/40 (90%) |

No se han publicado resultados de benchmarks de NLP (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 1,0 GB, lo que sugiere que el checkpoint cabe en GPUs consumer, pero no se publica la cifra exacta de memoria en inferencia.
- GPU recomendadas: no disponible; por el tamaño del repositorio (1,0 GB) es plausible su ejecución en GPUs consumer como RTX 3090 o RTX 4090, aunque no está confirmado en la información.
- Cabe en consumer GPU: probablemente sí, dado el tamaño del checkpoint, pero no confirmado.
- Opciones de despliegue: evaluación local mediante el módulo `top1_moe_act.eval` con Python y el entorno `.venv-lerobot`; descarga con `huggingface_hub.snapshot_download`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de robótica).
- Latencia y throughput estimados: no disponible; el protocolo fija 30 fps y 45 s por episodio, pero no se publican tiempos de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `hyzac/twohandedsortv7_moe_50k` | Política robótica Top1-MoE-ACT | no disponible | no aplica | 36/40 (90%) en `sort_to_random` | Apache 2.0 | Hugging Face |
| ACT estándar (LeRobot) | Política robótica transformer | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 (LeRobot) | Hugging Face / GitHub |
| Otros checkpoints `twohandedsortv7` | Políticas robóticas de la misma línea | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos detallados de alternativas en la información proporcionada; la comparación con ACT estándar y otros checkpoints de la línea `twohandedsortv7` queda como referencia cualitativa.

## Limitaciones y advertencias

- Modelo especialista de simulación: no generaliza fuera de la tarea `sort_to_random` ni del entorno `twohandedsortv7` sin reentrenamiento.
- Sin capacidades de lenguaje, visión general ni tool calling; no debe usarse como modelo conversacional.
- El rendimiento del 90% está medido bajo un protocolo concreto (ensemble 0,01, switch-after 5, 45 s, 30 fps); variar estos parámetros puede alterar los resultados.
- No se publican detalles de sesgos, robustez ante perturbaciones ni comportamiento en dominios distintos al de entrenamiento.
- Riesgo de sobreajuste al simulador: la transferencia a hardware físico no está documentada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria.
- No se especifican parámetros totales ni activos, lo que dificulta estimar coste computacional y requisitos de memoria con precisión.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv7_moe_50k
- Repositorio LeRobot (referencia del ecosistema ACT): no disponible en la información proporcionada
- Paper de ACT (Action Chunking Transformer): no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
