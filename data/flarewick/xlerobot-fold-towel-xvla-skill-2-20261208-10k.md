# flarewick/xlerobot-fold-towel-xvla-skill-2-20261208-10k

## Resumen

xlerobot-fold-towel-xvla-skill-2-20261208-10k es un checkpoint de politica robotica (vision-language-action, VLA) desarrollado por el usuario flarewick y publicado en Hugging Face. Se trata de un ajuste fino del modelo base lerobot/xvla-base sobre 50 demostraciones bimaneales de una tarea concreta: doblar por la mitad una toalla ya doblada. La instruccion de entrenamiento es `将对折后的毛巾再对折` (en chino). El modelo predice acciones de 12 dimensiones a partir de instrucciones de tarea, tres flujos RGB (camara cenital, muneca izquierda y muneca derecha) y un estado articular de 12 dimensiones.

El checkpoint corresponde al paso 10.000 de una ejecucion de ajuste fino de 20.000 pasos totales, por lo que representa un punto intermedio del entrenamiento. Con 879.687.256 parametros y un repositorio de 1,8 GB en formato safetensors, es un modelo de escala media pensado para inferencia con la libreria LeRobot sobre el robot XLeRobot.

Su relevancia es acotada: no es un modelo de proposito general, sino una politica especializada en una unica habilidad de manipulacion bimaneal. Resulta util como ejemplo reproducible de fine-tuning de X-VLA para tareas de robotica y como artefacto de investigacion, pero no como modelo base para otras tareas. La licencia no esta declarada en la ficha del repositorio, aunque el autor remite a la licencia Apache 2.0 del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (X-VLA), basada en transformer con encoder de vision y tokenizador de lenguaje |
| Parametros totales | 879.687.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible; las instrucciones de entrenamiento estan en chino |
| Licencia | no disponible en el repositorio; el modelo upstream (X-VLA y tokenizer BART) se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 1,8 GB con pesos, tokenizer y processor) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de lerobot/xvla-base, un modelo vision-language-action que combina un encoder visual para los flujos RGB con un tokenizador de lenguaje (BART, segun los enlaces de la model card) y una cabeza de prediccion de acciones. La politica consume tres imagenes (camara cenital, muneca izquierda y muneca derecha), una instruccion textual de tarea y un vector de estado articular de 12 dimensiones, y produce acciones de 12 dimensiones, lo que corresponde a un robot bimaneal.

El entrenamiento consistio en 20.000 pasos de ajuste fino sobre 50 demostraciones bimaneales de la habilidad de doblar la toalla por la mitad. El dataset asociado es sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-2-20261208. Este checkpoint concreto corresponde al paso 10.000. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO; en el contexto de politicas roboticas de imitacion, lo habitual es aprendizaje supervisado por imitacion, pero el autor no lo explicita.

## Capacidades

- Generacion de acciones roboticas de 12 dimensiones para un robot bimaneal (XLeRobot).
- Percepcion visual multi-camara: procesa simultaneamente vista cenital y vistas de ambas munecas.
- Seguimiento de instrucciones de tarea en lenguaje natural (entrenado con instrucciones en chino).
- Ejecucion de una habilidad de manipulacion concreta: doblar por la mitad una toalla ya doblada.
- Integracion con el ecosistema LeRobot para carga de pesos, tokenizer y processor.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision general, audio ni modo de pensamiento.

## Casos de uso

- Reproduccion de experimentos de robotica: el checkpoint permite replicar el ajuste fino de X-VLA sobre una tarea de manipulacion bimaneal con 50 demostraciones, sirviendo de referencia metodologica.
- Evaluacion de politicas VLA: util para comparar el rendimiento de X-VLA frente a otras arquitecturas en una tarea de doblado de toalla estandarizada.
- Demostracion de aprendizaje por imitacion: muestra como una politica puede aprender una habilidad concreta a partir de un dataset pequeno de demostraciones bimaneales.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio (paso 10.000 de 20.000), permite estudiar la evolucion del entrenamiento y continuar el ajuste fino.
- Docencia y divulgacion: ejemplo concreto de pipeline completo (dataset, entrenamiento, checkpoint, inferencia con LeRobot) para cursos de robotica e IA.
- Pruebas de integracion en simulacion o laboratorio: permite validar el pipeline de inferencia de LeRobot con camaras y estado articular antes de desplegar en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 879,7 millones de parametros en safetensors, el modelo ocupa aproximadamente 1,8 GB en precision original; en fp16 rondaria 1,8 GB y en fp32 unos 3,5 GB, mas el espacio para activaciones y buffers de vision.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia poder cargar los pesos; para inferencia en tiempo real con tres flujos de camara se recomienda una RTX 3060/4060 o superior.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: LeRobot (libreria principal del modelo); no se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flarewick/xlerobot-fold-towel-xvla-skill-2-20261208-10k | 879,7 M | no disponible | Doblar toalla (bimaneal) | no disponible (upstream Apache 2.0) | Hugging Face |
| lerobot/xvla-base | no disponible | no disponible | VLA general base | Apache 2.0 | Hugging Face |
| Otros checkpoints XLeRobot de flarewick | no disponible | no disponible | Habilidades especificas | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque no se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: solo sabe ejecutar la habilidad de doblar una toalla ya doblada; no es un modelo de proposito general.
- Entrenado con solo 50 demostraciones, lo que limita la generalizacion a variaciones de posicion, iluminacion o tipo de toalla.
- Instrucciones de entrenamiento en chino; el comportamiento con instrucciones en castellano no esta documentado.
- Checkpoint intermedio (paso 10.000 de 20.000): puede no representar el mejor punto de la ejecucion.
- Licencia no declarada en el repositorio; aunque el autor remite a Apache 2.0 del upstream, conviene verificar los terminos antes de uso comercial.
- Riesgo de alucinacion de acciones: como toda politica de imitacion, puede producir movimientos no validos fuera de la distribucion de entrenamiento.
- Sin datos de benchmarks ni evaluacion cuantitativa publicada, por lo que el rendimiento real en hardware no esta verificado.
- Sin informacion sobre sesgos, seguridad fisica del robot ni protocolos de parada de emergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flarewick/xlerobot-fold-towel-xvla-skill-2-20261208-10k
- Modelo base X-VLA: https://huggingface.co/lerobot/xvla-base
- Tokenizer BART: https://huggingface.co/facebook/bart-large
- Dataset de entrenamiento: sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-2-20261208 (referenciado en la model card)
- Licencia upstream: LICENSE.upstream.txt (incluida en el repositorio)
