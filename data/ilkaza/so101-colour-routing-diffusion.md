# ilkaza/so101-colour-routing-diffusion

## Resumen

Diffusion Policy es una política de imitación entrenada para controlar un brazo robótico SO-101 en una tarea de manipulación concreta: recoger un vaso transparente que contiene un objeto coloreado y verterlo en el cuenco correcto según el color (objeto naranja hacia cuenco amarillo, objeto amarillo hacia cuenco azul). El modelo lo publica el usuario ilkaza en Hugging Face bajo licencia Apache 2.0 y está empaquetado en formato LeRobot `pretrained_model`, por lo que se carga directamente con la librería LeRobot v0.6.0.

No se trata de un modelo de lenguaje, sino de un modelo de robótica basado en difusión que genera secuencias de acciones a partir de observaciones visuales (cámara de vista general y cámara de muñeca) y del estado del robot. Cuenta con 89.243.910 parámetros y un tamaño de repositorio de 0,4 GB, lo que lo sitúa en un rango ligero apto para inferencia en hardware modesto.

Su relevancia es acotada y práctica: demuestra un pipeline completo de imitación con LeRobot sobre un robot de bajo coste (SO-101) y una tarea de enrutamiento por color con solo 80 demostraciones teleoperadas. Es un artefacto de referencia para quien quiera reproducir el flujo de entrenamiento y despliegue, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para robótica, formato LeRobot) |
| Parametros totales | 89.243.910 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetado como LeRobot `pretrained_model` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de Diffusion Policy aplicado a imitación: aprende a generar trayectorias de acciones mediante un proceso de difusión condicionado por las observaciones (imágenes de las cámaras de vista general y de muñeca, más el estado del robot). La información disponible no detalla el backbone visual ni el número exacto de pasos de difusión empleados en la red, por lo que esos datos deben considerarse no disponibles.

El entrenamiento se realizó con LeRobot v0.6.0 sobre el dataset `ilkaza/so101-colour-routing`, compuesto por 80 demostraciones teleoperadas (40 con objeto naranja y 40 con objeto amarillo), 71.681 fotogramas a 30 FPS y dos cámaras RGB. Se usaron lotes de 64, aproximadamente 8 épocas y 8.961 pasos sobre una única NVIDIA A100 de 80 GB. El checkpoint seleccionado para evaluación corresponde a 6.723 pasos (unas 6 épocas), porque el comportamiento a esa altura era ya muy similar al del modelo final de 8 épocas. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de refinamiento posteriores.

## Capacidades

- Generación de acciones motoras para el brazo SO-101 en una tarea de pick-and-place con vertido.
- Percepción visual a partir de dos cámaras RGB (vista general y muñeca) integradas como entrada de la política.
- Enrutamiento condicionado por color: distingue objeto naranja y objeto amarillo y selecciona el cuenco destino correspondiente.
- Ejecución de trayectorias suaves en un entorno de distribución similar al de entrenamiento.
- Carga directa mediante LeRobot en formato `pretrained_model`.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, agentes ni capacidades multilingües: es una política de control motor, no un modelo generativo de texto.

## Casos de uso

- Reproducción de un pipeline de imitación con LeRobot: sirve como referencia completa para entrenar y desplegar una Diffusion Policy sobre un robot SO-101, con scripts de entrenamiento y rollout disponibles en el repositorio del proyecto.
- Clasificación y manipulación por color en líneas de selección: el modelo demuestra cómo condicionar una política de manipulación a un atributo visual (color del objeto) para dirigirlo a un destino distinto, patrón reutilizable en tareas de sorting.
- Prototipado de robótica de bajo coste: al ser ligero (0,4 GB, ~89 M de parámetros) y funcionar en un portátil de pruebas, permite validar flujos de despliegue sin infraestructura de GPU de datacenter.
- Docencia y formación en aprendizaje por imitación: el conjunto de 80 demostraciones y el checkpoint intermedio documentado facilitan explicar el efecto del número de épocas y del checkpoint en el comportamiento final.
- Base para fine-tuning en tareas de vertido: la política aprendida sobre vaso transparente y cuencos puede servir de punto de partida para variantes con más colores u objetos.
- Evaluación de latencia en despliegue real: el modelo documenta un rendimiento de aproximadamente 1,5 Hz en un portátil de pruebas, útil para medir el impacto del throughput de inferencia en la suavidad del movimiento.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Tasa de éxito en evaluación | 10/10 ensayos | Configuración de enrutamiento por color en distribución |
| Frecuencia de despliegue | ~1,5 Hz | Portátil de pruebas; movimiento suave con paradas perceptibles |
| Pasos de entrenamiento | 8.961 | Checkpoint seleccionado a 6.723 pasos |
| Épocas | ~8 (seleccionado ~6) | Batch size 64 |
| Demostraciones de entrenamiento | 80 (40 naranja, 40 amarillo) | 71.681 fotogramas a 30 FPS |

No se han publicado resultados de benchmarks estandarizados (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 89 M de parámetros y pesos safetensors de 0,4 GB, la huella de memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU de entrenamiento documentada: 1× NVIDIA A100 de 80 GB.
- GPU recomendadas para inferencia: cualquier GPU de consumo moderna (por ejemplo, RTX 3060 en adelante) debería ser suficiente por tamaño; no se documentan requisitos mínimos oficiales.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; el límite práctico es la latencia, no la memoria.
- Opciones de despliegue: LeRobot (formato `pretrained_model`) mediante los scripts `rollout_diffusion.sh` del repositorio del proyecto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 1,5 Hz en el portátil de pruebas, con movimiento suave pero con paradas perceptibles atribuidas a la baja tasa de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilkaza/so101-colour-routing-diffusion | 89.243.910 | no aplica | 10/10 en tarea en distribución | Apache 2.0 | Hugging Face (LeRobot) |
| Otras Diffusion Policies para SO-101 | no disponible | no aplica | no disponible | no disponible | no disponible |
| Políticas ACT para SO-101 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (Diffusion Policy o ACT sobre SO-101) con parámetros, contexto y rendimiento verificables, por lo que la comparación cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- El modelo está entrenado para una tarea muy concreta (dos colores, dos cuencos, un tipo de vaso); no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- La evaluación de 10/10 se realizó en la misma configuración en distribución del proyecto; no hay evidencia de robustez ante cambios de iluminación, posición de cámara, fondo u objetos distintos.
- El despliegue a ~1,5 Hz produce paradas perceptibles en el movimiento, lo que puede afectar a tareas que requieran fluidez o control fino.
- No se documentan sesgos, pero al ser un modelo visual puede verse afectado por condiciones de iluminación y por el aspecto concreto de los objetos vistos en entrenamiento.
- No se documenta riesgo de alucinación en el sentido lingüístico; el riesgo equivalente es la ejecución de trayectorias erróneas fuera de distribución.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El dataset de entrenamiento es pequeño (80 demostraciones), lo que limita la diversidad de escenarios cubiertos.
- No hay información sobre cuantizaciones ni sobre el backbone visual exacto, lo que dificulta estimar con precisión el coste de inferencia en hardware distinto al documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilkaza/so101-colour-routing-diffusion
- Dataset de entrenamiento: https://huggingface.co/datasets/ilkaza/so101-colour-routing
- Repositorio del proyecto en GitHub: https://github.com/ilkaza/so101-colour-routing
- Vídeo de demostración en YouTube: https://youtu.be/A2FqYgL3VR4
