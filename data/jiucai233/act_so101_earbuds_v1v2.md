# jiucai233/act_so101_earbuds_v1v2

## Resumen

`jiucai233/act_so101_earbuds_v1v2` es una política de imitación robótica entrenada con el algoritmo ACT (Action Chunking Transformer) sobre el brazo manipulador SO-101. La desarrolla el usuario jiucai233 en el contexto del proyecto SO-101-earbuds, cuyo objetivo es que un robot de bajo coste aprenda a recoger unos auriculares y devolverlos a su funda a partir de demostraciones teleoperadas. El modelo se publica como checkpoint de LeRobot y resuelve una tarea única y concreta de manipulación, no una tarea general de lenguaje o visión.

Técnicamente es una red ACT entrenada desde cero con LeRobot, con 51,67 millones de parámetros, horizonte de predicción (chunk) de 100 acciones, 80.000 pasos de entrenamiento, batch de 8 y tasa de aprendizaje de 1e-5 sobre una única RTX 4090. Se alimenta de dos cámaras de 640x480 (una cenital y otra en la muñeca) y emite comandos de articulación a 30 Hz para el seguidor SO-101.

Su relevancia es la de un caso práctico de aprendizaje por imitación en robótica de bajo coste: demuestra el pipeline completo (recolección de datos, limpieza, mezcla de datasets, entrenamiento y evaluación en robot real) con resultados modestos pero medidos, 7/20 agarres sostenidos y 4/20 colocaciones verificadas en la funda. Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), implementación LeRobot |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera por pasos de observación-acción) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje; tarea robótica única) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Pipeline | robotics (LeRobot) |
| Frecuencia de control | 30 Hz |
| Entradas | 2 cámaras 640x480 (`front` cenital y `wrist`) |
| Horizonte de acción (chunk) | 100 |
| Robot objetivo | SO-101 follower |

## Arquitectura y entrenamiento

El modelo es un ACT, un transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales y del estado de las articulaciones, en lugar de una acción por paso. La configuración concreta es la del entrenamiento `07_act_v23_clean` del informe del proyecto: chunk de 100, 80.000 pasos, batch de 8, learning rate de 1e-5, semilla 1000 y aumento de imagen por defecto. Se entrenó desde cero, sin inicialización desde un checkpoint previo, en una única RTX 4090.

Los datos provienen de dos conjuntos teleoperados: `so101_earbuds_v1` (33 episodios) y `so101_earbuds_v2` (50 episodios), cada uno limpiado con `preprocess_dataset.py` y posteriormente fusionado, dando 83 episodios en total. No se menciona RLHF, DPO ni ningún ajuste por preferencias; es aprendizaje por imitación supervisado puro sobre demostraciones. La innovación práctica está en el pipeline de limpieza y mezcla de datos, no en la arquitectura, que es la estándar de LeRobot.

## Capacidades

- Manipulación robótica de una tarea única: recoger unos auriculares y devolverlos a la funda.
- Predicción de chunks de 100 acciones a partir de observaciones visuales y estado articular.
- Fusión de información de dos cámaras (cenital y de muñeca) para localizar objeto y funda.
- Control a 30 Hz compatible con el seguidor SO-101.
- Ejecución episódica mediante `lerobot-rollout` con estrategia `episodic`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo de razonamiento, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline ACT completo sobre un robot de bajo coste, desde la recolección hasta la evaluación en hardware real.
- Automatización de una celda de pick-and-place concreta: el modelo puede ejecutar de forma autónoma la secuencia de agarre y colocación de auriculares en la funda en un entorno controlado que coincida con el de entrenamiento.
- Base para fine-tuning con nuevos datos: al ser un checkpoint LeRobot, se puede reentrenar o ajustar con episodios adicionales para mejorar la tasa de éxito (7/20 y 4/20 en la evaluación original).
- Benchmark de referencia para comparar variantes de ACT: permite medir el efecto de cambios en datos, aumento de imagen o hiperparámetros frente a esta configuración `07_act_v23_clean`.
- Docencia y demostraciones de robótica: ilustra de forma tangible las limitaciones de la imitación con pocos episodios (83) y la sensibilidad a la pose de cámara.
- Validación de infraestructura LeRobot: útil para probar `lerobot-rollout`, la integración con SO-101 y el flujo de datasets antes de escalar a tareas más complejas.
- Pruebas de robustez ante variaciones de iluminación y disposición de objetos, dado que el autor advierte de la sensibilidad a la escena.

## Benchmarks y rendimiento

Los únicos resultados publicados son los de evaluación en robot real del propio autor, no benchmarks estandarizados:

| Metrica | Resultado |
|---|---|
| Agarres sostenidos | 7/20 |
| Colocaciones verificadas en la funda | 4/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,67 M de parámetros y pesos de 0,2 GB, cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM para los pesos).
- GPU recomendadas: RTX 4090 para entrenamiento (así se entrenó); para inferencia basta una GPU modesta o incluso CPU/MPS.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1-2 GB de VRAM; el ejemplo del autor usa `--device=mps` (Apple Silicon).
- Despliegue: LeRobot con `lerobot-rollout`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: control a 30 Hz según la configuración del robot; no se publican cifras de latencia por inferencia.
- Requiere hardware físico: brazo SO-101 follower y dos cámaras OpenCV a 640x480 y 30 fps.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_earbuds_v1v2 | 51,67 M | Manipulación SO-101 (auriculares) | no aplica | no disponible | Hugging Face |
| Otros checkpoints ACT de LeRobot | no disponible | Manipulación genérica | no aplica | según checkpoint | Hugging Face |
| Políticas Diffusion Policy | no disponible | Manipulación | no aplica | según implementación | Repositorios de investigación |

No se dispone de datos de rendimiento comparables de otros checkpoints en la información proporcionada; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Tasa de éxito baja: 7/20 agarres sostenidos y 4/20 colocaciones verificadas; no es apto para producción sin mejoras.
- Alta sensibilidad a la pose de la cámara cenital y a la disposición de los objetos; hay que replicar las escenas de entrenamiento para obtener resultados comparables.
- Entrenado con solo 83 episodios y una tarea única; no generaliza a otros objetos, tareas ni entornos.
- No procesa lenguaje ni instrucciones; la tarea está fijada en el entrenamiento.
- Licencia no disponible, lo que impide confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Riesgo de sobreajuste a las condiciones de iluminación, fondo y posiciones vistas en los datasets v1 y v2.
- Sin datos de sesgos, alucinación o multilingüismo por no ser un modelo de lenguaje; esos apartados no aplican.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiucai233/act_so101_earbuds_v1v2
- Dataset v1: https://huggingface.co/datasets/jiucai233/so101_earbuds_v1
- Dataset v2: https://huggingface.co/datasets/jiucai233/so101_earbuds_v2
- Proyecto SO-101-earbuds: https://github.com/jiucai233/SO-101-earbuds
