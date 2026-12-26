# Dexverse-CSI/DexVerse_single_Joint_smolvla_full

## Resumen

DexVerse_single_Joint_smolvla_full es un checkpoint de politica visuomotora para manipulacion robotica diestra, desarrollado por Dexverse-CSI. Se trata de un ajuste fino completo de SmolVLA (Small Vision-Language-Action model) sobre el conjunto de datos DexVerse de un solo brazo, que abarca 60 celdas definidas como la combinacion de 10 tareas con 6 manos derechas distintas. El modelo actua directamente en espacio de articulaciones (joint space) y emplea un cabezal de accion basico con dos vistas de muneca simuladas.

El checkpoint tiene 450.067.785 parametros (aproximadamente 450 M) almacenados en formato safetensors, con un tamano de repositorio de 0,9 GB. Resuelve el problema de controlar manos roboticas heterogeneas con una unica politica entrenada de forma conjunta, sin incluir el nombre de la mano en la instruccion, lo que lo convierte en un ejemplo de aprendizaje cross-embodiment para manipulacion diestra.

Su relevancia actual radica en que demuestra la viabilidad de una politica unica de SmolVLA completamente ajustada que cubre 60 configuraciones tarea-mano y alcanza una tasa de exito agregada del 73,4 % (2202 de 3000 episodios) sobre disposiciones iniciales nuevas no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (politica vision-lenguaje-accion de tipo transformer) con cabezal de accion basico |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones se proporcionan en lenguaje natural, pero no se documentan idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint de politica LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, una arquitectura de politica visuomotora que combina representaciones visuales y de instruccion en lenguaje natural con un cabezal que predice acciones. En este checkpoint el cabezal de accion es basico y las acciones se expresan directamente en espacio de articulaciones de cada mano (la seccion "Hand space" indica "None: the policy acts directly in joint space"), sin abstraccion intermedia de pose o efector final. La entrada visual incorpora dos vistas de muneca simuladas y la instruccion de texto no incluye el nombre de la mano, de modo que la politica debe inferir la configuracion a partir de la observacion.

El entrenamiento consistio en un ajuste fino completo (full fine-tuning) sobre las 60 celdas del conjunto DexVerse single-arm (10 tareas x 6 manos derechas), durante 20.000 pasos con batch global de 128 y semilla 42. No se documenta el numero de tokens ni la composicion del dataset de preentrenamiento de SmolVLA, ni si se aplicaron tecnicas de RLHF o DPO. El repositorio incluye ficheros auxiliares relevantes: `settings.json`, `CONVENTION.md`, una carpeta `normalization/` con la normalizacion por tarea, la escala de muneca y las estadisticas latentes del conjunto de entrenamiento, y `eval/metrics.json` con los resultados por celda.

## Capacidades

- Generacion de acciones de manipulacion diestra en espacio de articulaciones para 6 manos derechas distintas y 10 tareas.
- Control visuomotor a partir de dos vistas de muneca simuladas y una instruccion en lenguaje natural sin nombre de mano.
- Generalizacion cross-embodiment: una sola politica compartida entre varias manos y tareas.
- Ejecucion de politicas en bucle cerrado en simulacion (fisica GPU para la mayoria de tareas y fisica CPU para RotateKnob).
- Integracion con el ecosistema LeRobot mediante el formato de checkpoint `pretrained_model`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, modo de pensamiento ni procesamiento de audio.

## Casos de uso

- Investigacion en aprendizaje cross-embodiment: usar el checkpoint como linea base agregada para comparar politicas entrenadas conjuntamente frente a politicas especificas por mano en las 60 celdas de DexVerse.
- Evaluacion reproducible de manipulacion diestra: las disposiciones iniciales nuevas y compartidas entre politicas permiten comparar metodos bajo condiciones identicas usando `eval/metrics.json`.
- Desarrollo de politicas para manos roboticas heterogeneas: sirve de punto de partida para ajustar una politica unica a nuevas morfologias sin reentrenar desde cero.
- Simulacion de tareas de destreza con objeto articulado: la tarea RotateKnob, simulada con fisica CPU, permite validar el control fino de articulaciones en entornos de bajo coste computacional.
- Prototipado de pipelines LeRobot: el checkpoint en formato `pretrained_model` con normalizacion incluida se puede cargar directamente en flujos de entrenamiento e inferencia de LeRobot.
- Transferencia sim-a-real como linea base: al actuar en espacio de articulaciones, es adecuado para estudiar la brecha entre simulacion y robot fisico cuando se dispone de las mismas manos.
- Estudio de ablaciones sobre representacion de acciones: al ser la variante "Joint", permite comparar frente a variantes de espacio de efector final o de espacio latente de mano.

## Benchmarks y rendimiento

| Benchmark | Tasa de exito |
|---|---|
| DexVerse single, 60 celdas (50 episodios por celda, una ronda) | 2202/3000 (73,4 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las disposiciones iniciales de evaluacion son nuevas (distintas de las demostraciones de entrenamiento) e identicas para todas las politicas; RotateKnob se simula con fisica CPU y el resto de tareas con fisica GPU; los limites de pasos por tarea estan en `eval/metrics.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors (0,9 GB de repositorio), la inferencia en precision completa requiere del orden de 1,8 GB solo para pesos en fp16, mas memoria para las dos vistas de muneca y el estado de la politica.
- GPU recomendadas: no disponibles; el entrenamiento se realizo con batch global de 128 durante 20.000 pasos, sin documentar el hardware empleado.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 450 M de parametros, aunque no se documenta ninguna GPU concreta probada.
- Opciones de despliegue: carga como checkpoint LeRobot `pretrained_model`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La evaluacion emplea fisica GPU para la mayoria de tareas y fisica CPU para RotateKnob.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_Joint_smolvla_full | 450.067.785 | no disponible | 73,4 % SR en 60 celdas DexVerse single | no disponible | Hugging Face (44 descargas) |
| SmolVLA (base) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| Otras variantes DexVerse (por mano) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento cubre unicamente manos derechas (6 manos) y 10 tareas del conjunto DexVerse, por lo que el comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: no aplica en el sentido textual, pero la politica puede generar acciones invalidas o inestables ante observaciones fuera de distribucion; no se documenta tasa de fallo por tipo de error.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni los idiomas soportados; las instrucciones de entrenamiento no incluyen el nombre de la mano, lo que puede limitar la capacidad de dirigir la politica a una mano concreta mediante texto.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial ni la redistribucion.
- Caveats para produccion: el modelo esta entrenado y evaluado en simulacion (fisica GPU y CPU); no se aportan resultados de transferencia a robot fisico. La evaluacion se limita a una ronda de 50 episodios por celda. El checkpoint depende de los ficheros de normalizacion del repositorio, que deben cargarse junto con los pesos.
- El repositorio tiene un uso muy limitado (44 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_Joint_smolvla_full
