# flarewick/xlerobot-fold-towel-xvla-skill-1-20261208-20k

## Resumen

El modelo `flarewick/xlerobot-fold-towel-xvla-skill-1-20261208-20k` es un checkpoint de política robótica obtenido por ajuste fino del modelo base X-VLA (`lerobot/xvla-base`). Lo publica el usuario flarewick en Hugging Face y está especializado en una única tarea de manipulación bimanual: doblar una toalla plana por la mitad. La política recibe una instrucción de tarea en chino (`将平铺的毛巾对折一次`), tres flujos RGB (cámara superior, muñeca izquierda y muñeca derecha) y un estado articular de 12 dimensiones, y predice acciones también de 12 dimensiones.

El ajuste se realizó durante 20.000 pasos sobre 50 demostraciones bimanuales del conjunto `sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-1-20261208`. El resultado es un artefacto de inferencia para el ecosistema LeRobot, con pesos en safetensors, tokenizador y ficheros de procesador incluidos. Su relevancia es acotada: no es un modelo de propósito general, sino una política de imitación lista para desplegar en un robot con la morfología y el montaje de sensores del dataset de entrenamiento.

Con 879.687.256 parámetros y un repositorio de 1,8 GB, el checkpoint está pensado para ejecutarse en hardware de robótica, no en GPU de consumo masivo con fines conversacionales. La licencia no está declarada en la model card, aunque el autor remite a la licencia Apache 2.0 de los pesos upstream de X-VLA y del tokenizador BART.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA (política visión-lenguaje-acción sobre el modelo base `lerobot/xvla-base`); no se detalla la topología interna en la información disponible |
| Parametros totales | 879.687.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; las instrucciones de entrenamiento están en chino |
| Licencia | no disponible en la model card; los pesos upstream de X-VLA y el tokenizador BART se distribuyen bajo Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint `lerobot/xvla-base`, una política de tipo visión-lenguaje-acción (VLA) para robótica. La entrada combina una instrucción de tarea, tres imágenes RGB (vista superior, muñeca izquierda y muñeca derecha) y un vector de estado articular de 12 dimensiones; la salida es un vector de acción de 12 dimensiones. El tokenizador empleado es el de BART (`facebook/bart-large`), según se indica en la model card.

El entrenamiento consistió en 20.000 pasos de ajuste fino sobre 50 demostraciones bimanuales de la habilidad de doblar una toalla, procedentes del dataset `sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-1-20261208`. No se especifican en la información disponible el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; en el contexto de LeRobot y de políticas de imitación, lo habitual es aprendizaje por imitación supervisado, pero no se confirma explícitamente.

## Capacidades

- Ejecución de una habilidad robótica concreta: doblar una toalla plana por la mitad una vez.
- Control bimanual con predicción de acciones de 12 dimensiones a partir de estado articular de 12 dimensiones.
- Fusión de tres vistas RGB (superior y dos muñecas) con una instrucción en lenguaje natural.
- Condicionamiento por instrucción de tarea, lo que permite en principio cambiar la consigna dentro del dominio entrenado.
- Integración nativa con LeRobot para inferencia (checkpoint, tokenizador y procesador incluidos en el repositorio).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas, visión general, audio ni modo de pensamiento.

## Casos de uso

- Automatización de doblado de toallas en un banco de pruebas de laboratorio: la política ejecuta la habilidad directamente sobre el robot XLeRobot con la misma configuración de cámaras y estado articular que en el dataset.
- Reproducción de experimentos de imitación bimanual: sirve como referencia de ajuste fino de X-VLA con 50 demostraciones y 20.000 pasos para comparar curvas de aprendizaje.
- Evaluación de robustez de políticas VLA: al estar especializado en una sola tarea, permite medir la degradación ante cambios de iluminación, posición inicial de la toalla o calibración de las cámaras.
- Base para ajuste fino adicional: el checkpoint puede partir de este estado para entrenar variantes de la tarea (por ejemplo, doblez en dos pasos) con nuevas demostraciones.
- Docencia y divulgación en robótica: ejemplo completo de extremo a extremo con LeRobot, desde el dataset hasta la inferencia con pesos safetensors.
- Pruebas de integración de pipelines de robótica: validación de carga de checkpoint, tokenizador y procesador en entornos de CI para el stack LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 879,7 millones de parámetros, los pesos en precisión de 16 bits ocuparían aproximadamente 1,8 GB, coherente con el tamaño del repositorio, pero no se confirma el régimen de precisión empleado.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en el robot o en una estación conectada, no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no se confirma ni se indican modelos concretos.
- Opciones de despliegue: LeRobot (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flarewick/xlerobot-fold-towel-xvla-skill-1-20261208-20k` | 879.687.256 | no disponible | Doblar toalla (bimanual) | no disponible (upstream Apache 2.0) | Hugging Face, 0 descargas |
| `lerobot/xvla-base` | no disponible | no disponible | Política VLA base, propósito general robótico | Apache 2.0 | Hugging Face (modelo base) |
| Otros checkpoints X-VLA de la misma familia | no disponible | no disponible | Habilidades robóticas específicas | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única habilidad y un único objeto (toalla plana); no se espera generalización a otras tareas sin nuevo ajuste fino.
- Dependencia del montaje: requiere la misma configuración de cámaras (superior, muñeca izquierda, muñeca derecha) y el mismo espacio de estado y acción de 12 dimensiones que el dataset de entrenamiento.
- Instrucción en chino: las demostraciones usan la consigna `将平铺的毛巾对折一次`; no se documenta el comportamiento con instrucciones en otros idiomas.
- Licencia no declarada en la model card: aunque el autor remite a Apache 2.0 para los componentes upstream, la licencia del checkpoint ajustado no está explicitada, lo que genera incertidumbre para uso comercial.
- Sin métricas publicadas: no hay benchmarks ni tasas de éxito reportadas, por lo que no es posible evaluar su fiabilidad en producción.
- Riesgo de alucinación en el sentido de acciones incorrectas: como política de imitación, puede producir trayectorias fuera de distribución ante cambios de iluminación, fondo o posición inicial.
- Sesgos: no documentados; el dataset de 50 demostraciones es reducido y puede reflejar condiciones muy concretas del entorno de recogida.
- Sin datos de cuantización ni de contexto: no se puede planificar el despliegue en hardware con restricciones de memoria sin pruebas empíricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flarewick/xlerobot-fold-towel-xvla-skill-1-20261208-20k
- Modelo base X-VLA: https://huggingface.co/lerobot/xvla-base
- Tokenizador BART: https://huggingface.co/facebook/bart-large
- Dataset de entrenamiento: https://huggingface.co/datasets/sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-1-20261208
- Licencia upstream referenciada: `LICENSE.upstream.txt` en el repositorio del modelo
