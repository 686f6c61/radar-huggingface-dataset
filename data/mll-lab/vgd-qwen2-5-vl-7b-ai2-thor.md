# MLL-Lab/VGD-Qwen2.5-VL-7B-AI2-THOR

## Resumen

VGD-Qwen2.5-VL-7B-AI2-THOR es un ajuste fino del modelo vision-lenguaje Qwen2.5-VL-7B-Instruct desarrollado por MLL-Lab para la tarea de planificación interactiva de vistas (Interactive View Planning, IVP) en el simulador AI2-THOR. Dado un objetivo visual, una vista inicial y una vista cenital de una escena, el modelo controla una cámara mediante acciones discretas, observa la nueva vista tras cada turno y finalmente entrega la pose 6-DoF (posición y rotación) de la vista objetivo. El modelo fue entrenado y evaluado para el artículo "Planning with the Views".

Se trata de un transformer denso de 8.292 millones de parámetros, construido sobre la arquitectura Qwen2.5-VL, con capacidades de percepción visual y razonamiento multimodal. La innovación principal es el método View Graph Distillation (VGD), que combina exploración con PPO, construcción de un grafo de vistas y destilación de planes de camino más corto, estimaciones de diferencia entre vistas y preguntas de opción múltiple, seguido de una etapa final de aprendizaje por refuerzo.

Su relevancia radica en que demuestra que un modelo de 7B puede superar ampliamente a modelos mucho mayores en tareas de percepción activa y control de cámara: alcanza un 76,6% de éxito en IVP frente al 0,4% del modelo base y al 38,9% de Gemini 3.1 Pro en zero-shot. Está publicado bajo licencia Apache 2.0 con pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen2.5-VL) |
| Parámetros totales | 8.292.166.656 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el servidor SGLang de evaluación) |
| Tipos de cuantización | No disponible (evaluado en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct (revisión `cc594898`), un transformer denso con codificador visual y capacidad de procesamiento image-text-to-text. El ajuste se realizó en tres rondas de View Graph Distillation. En cada ronda, la política actual explora las escenas de entrenamiento con PPO (60 pasos de 128 episodios, 7.680 episodios registrados); las vistas visitadas y las acciones entre ellas se fusionan en un grafo de vistas que crece entre rondas; a partir del grafo se destilan planes de camino más corto, estimaciones de diferencia entre vistas y preguntas de opción múltiple; y el modelo se afina sobre esos datos durante 3 épocas. Tras las tres rondas se aplica una etapa final de RL con PPO de hasta 1.000 pasos, con validación cada 20 pasos sobre 100 instancias de desarrollo.

Los datos de entrenamiento provienen del split de entrenamiento de AI2-THOR: 1.176 instancias sobre 84 escenas (split de escenas 84/18/18). El entorno utiliza los 120 planos de planta iTHOR de AI2-THOR 5.0.0, renderizados a 256 x 256 píxeles, con diez acciones de cámara, presupuesto de turnos y umbrales de éxito de 0,5 m y 30 grados. Las respuestas del modelo siguen el formato con etiquetas think seguidas de una acción entre etiquetas action, y el turno final invoca `answer(tx, ty, tz, rx, ry, rz)` con la posición cámara-mundo en metros y ángulos Euler XYZ en grados.

## Capacidades

- Planificación interactiva de vistas (IVP): control de cámara con acciones discretas y entrega final de pose 6-DoF.
- Percepción activa: observa la nueva vista tras cada acción y ajusta el plan en consecuencia.
- Razonamiento multi-paso con etiquetas think antes de cada acción.
- Procesamiento de múltiples imágenes por turno: vista objetivo, vista inicial y vista cenital.
- Respuesta a preguntas de opción múltiple sobre secuencias de acciones (P2V y V2P).
- Generación de texto y razonamiento multimodal heredados del modelo base Qwen2.5-VL.
- Soporte de tool calling y function calling heredado del modelo base (no validado específicamente en este checkpoint).
- Capacidades multilingües limitadas al inglés en el ajuste realizado.

## Casos de uso

- Navegación robótica y control de cámara: el modelo puede integrarse en un bucle de percepción-acción para que un agente móvil alcance una pose objetivo dentro de un entorno simulado, gracias a su capacidad de razonar sobre vistas sucesivas y emitir acciones discretas.
- Evaluación de agentes embodied: sirve como política de referencia en benchmarks de planificación de vistas y percepción activa, con métricas reproducibles sobre AI2-THOR.
- Investigación en aprendizaje por refuerzo: el checkpoint permite analizar el efecto de la destilación de grafos de vistas y del PPO final sobre el comportamiento de un VLM.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones y poses que sirvan como datos de entrenamiento para otros agentes.
- Simulación y gemelos digitales: control de cámaras virtuales en entornos 3D para inspección automática de escenas.
- Docencia y divulgación: ejemplo práctico de ajuste fino de un VLM con RL para tareas de control, reproducible con el código liberado.
- Validación de pipelines de serving multimodal: al estar probado con SGLang y Transformers 5, sirve para verificar despliegues de modelos vision-lenguaje en producción.

## Benchmarks y rendimiento

Resultados en el split de test de AI2-THOR (252 instancias por tarea), tasa de éxito en porcentaje. Short/Long corresponden a caminos de verdad fundamental de como máximo 2 o más de 2 acciones (28/224 instancias).

| Modelo | IVP Short | IVP Long | IVP All | IVP No-Submit | P2V | V2P |
|---|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (base) | 3,6 | 0,0 | 0,4 | 8,3 | 28,6 | 22,2 |
| VGD-Qwen2.5-VL-7B-AI2-THOR | 85,7 | 75,4 | 76,6 | 86,9 | 19,8 | 30,6 |

- Gemini 3.1 Pro, el modelo zero-shot más fuerte evaluado en el mismo entorno, alcanza un 38,9% en IVP.
- Detener el entrenamiento tras las tres rondas de destilación, sin la etapa final de RL, da un 56,7% en IVP All.
- Todas las peticiones usaron temperatura 0, top-p 1, penalización de repetición 1,0 y como máximo 1.024 tokens nuevos; el checkpoint se sirvió con SGLang 0.5.13 en bfloat16 (PyTorch 2.11, Transformers 5.8.1).
- El serving por lotes no es bit-determinista incluso a temperatura 0, por lo que una repetición puede diferir ligeramente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para serving por lotes; RTX 4090 (24 GB) para inferencia individual en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización, aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: SGLang 0.5.13 (probado por los autores, con API compatible con OpenAI) y Transformers 5.8.1 o superior; vLLM y otros servidores no han sido probados con este checkpoint.
- Latencia y throughput: no disponibles; la evaluación usó como máximo 1.024 tokens nuevos por turno y un servidor SGLang por GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IVP All | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGD-Qwen2.5-VL-7B-AI2-THOR | 8,29B | 32.768 | 76,6% | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | 8,29B | 32.768 | 0,4% | Apache 2.0 | Hugging Face |
| Gemini 3.1 Pro (zero-shot) | No disponible | No disponible | 38,9% | Propietaria | API de Google |

La comparación se limita a los modelos evaluados en el mismo entorno por los autores; no se dispone de datos de otros VLM ajustados para IVP.

## Limitaciones y advertencias

- El ajuste está especializado en una única tarea (IVP en AI2-THOR) y un único idioma (inglés); su rendimiento fuera de ese dominio no está caracterizado.
- El modelo base puede alucinar; el ajuste con RL no elimina ese riesgo en contextos distintos al entrenado.
- El formato de respuesta y el protocolo de acciones dependen del código del entorno (`viewagent`); usarlo fuera de él requiere replicar el prompt de sistema y la sintaxis exacta.
- Solo se ha validado con SGLang 0.5.13 y Transformers 5.8.1; Transformers 4.x no lee la configuración de rotary embedding almacenada en `rope_parameters`.
- El serving por lotes no es determinista a temperatura 0, lo que puede afectar a la reproducibilidad en producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base y de AI2-THOR para despliegues derivados.
- No se han publicado cuantizaciones oficiales ni datos de latencia/throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MLL-Lab/VGD-Qwen2.5-VL-7B-AI2-THOR
- Artículo "Planning with the Views": https://arxiv.org/abs/2605.29563
- Código del entorno: https://github.com/mll-lab-nu/viewagent
- Dataset de entrenamiento: https://huggingface.co/datasets/MLL-Lab/ViewSuite-AI2-THOR
- Dataset de trayectorias de evaluación: https://huggingface.co/datasets/MLL-Lab/ViewSuite-Eval-Trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
