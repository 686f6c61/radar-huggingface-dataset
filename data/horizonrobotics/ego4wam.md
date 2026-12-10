# HorizonRobotics/Ego4WAM

## Resumen

Ego4WAM es un modelo unificado de mundo y accion (world-action model, WAM) desarrollado por HorizonRobotics para aprendizaje de robots a partir de datos humanos egocentricos. El trabajo estudia que factores importan al escalar datos humanos de primera persona para robotica: alineacion humano-robot, duracion del dato, diversidad de tareas y supervision disponible. El modelo se construye sobre el difusor de video Wan2.2-TI2V-5B y el codificador de texto UMT5-XXL, e incorpora un modulo de accion especifico para control de robots.

Tecnicamente es un transformer de difusion con dos ramas DiT (una para video y otra para accion), proyeccion de estado y VAE, empaquetado en la libreria `starvla` (namespace Python `starVLA`) y orientado a evaluacion en el simulador RoboDojo. No es un modelo `AutoModel` estandar de Transformers, sino un bundle con configuracion de inferencia propia. El repositorio incluye dos variantes: una inicializacion solo-video (Base) y una politica postentrenada en RoboDojo (Joint) lista para inferencia.

La relevancia del modelo radica en su enfoque: en lugar de entrenar directamente con datos de robot, aprovecha video humano egocentrico como preentrenamiento y luego alinea con acciones de robot. Con 13.456.608.092 parametros reales en safetensors y un horizonte de accion de 32 pasos con muestreador Euler de 20 pasos, Ego4WAM es una referencia para investigacion en vision-language-action (VLA) y modelos de mundo aplicados a robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con doble rama DiT (Video DiT + Action DiT), VAE y codificador de texto UMT5; framework StarVLA |
| Parametros totales | 13.456.608.092 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizacion indicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y codigo propio de Ego4WAM); componentes heredados (StarVLA, FastWAM, Wan2.2, UMT5) sujetos a sus propias licencias |
| Formato de pesos | safetensors (model.safetensors de 26.913.478.024 bytes por variante) |
| Tamano del repo | 53.8 GB |
| Modelo base | Wan-AI/Wan2.2-TI2V-5B-Diffusers, google/umt5-xxl |
| Libreria | starvla |
| Pipeline | robotics |
| Fecha de creacion | 2026-09-29 |
| Ultima actualizacion | 2026-10-21 |

## Arquitectura y entrenamiento

Ego4WAM sigue una arquitectura de modelo de mundo y accion unificada. Cada checkpoint contiene un Video DiT, un Action DiT, una proyeccion de estado, un VAE y los pesos de UMT5. El modelo parte de Wan2.2-TI2V-5B-Diffusers como inicializacion de video y de UMT5-XXL como codificador de texto. La rama de accion opera sobre representaciones de estado/accion de 32 dimensiones con un horizonte de 32 pasos, y el servidor de RoboDojo convierte las predicciones a la salida de control articular de 14 dimensiones. Las entradas son observaciones RGB de cabeza, muneca izquierda y muneca derecha, ademas de estado y geometria del entorno.

El entrenamiento se organiza en dos etapas: una inicializacion solo-video (Ego4WAM_VideoPretrained) y un postentrenamiento en RoboDojo (Ego4WAM_VideoPretrained_RoboDojoJoint). El paper investiga como influyen la alineacion humano-robot, la duracion del dato, la diversidad de tareas y la supervision disponible en el valor del dato humano egocentrico. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon RLHF o DPO. La inferencia usa un muestreador Euler fijo de 20 pasos.

## Capacidades

- Generacion de video condicionada y modelado de mundo a partir de observaciones visuales.
- Prediccion de acciones de robot en espacio de 32 dimensiones con horizonte de 32 pasos.
- Control de robot a partir de observaciones multi-camara (cabeza y dos munecas) mas estado y geometria del entorno.
- Inicializacion video-pretrained reutilizable para postentrenamiento Base o Joint.
- Evaluacion integrada en el simulador RoboDojo mediante scripts de policy-server.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision general, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en aprendizaje por imitacion desde video humano: el modelo permite estudiar el impacto de la duracion y diversidad del dato egocentrico en el rendimiento de politicas roboticas, usando la variante VideoPretrained como inicializacion.
- Evaluacion de politicas VLA en simulacion: la variante Joint se despliega con los scripts de RoboDojo para medir rendimiento en tareas de manipulacion con observaciones multi-camara.
- Preentrenamiento de politicas con datos humanos: sirve como punto de partida para postentrenamiento con datos de robot, reduciendo la dependencia de teleoperacion costosa.
- Modelado de mundo para planificacion: la rama de video DiT permite generar predicciones visuales que pueden usarse para evaluar la coherencia de acciones antes de ejecutarlas.
- Transferencia humano-robot: el modelo esta disenado para alinear representaciones de video egocentrico humano con acciones de robot, util en laboratorios que recopilan datos con wearables.
- Benchmarking de metodos de robotica: al estar empaquetado con configuracion fija (32-D estado/accion, 20 pasos Euler), facilita comparaciones reproducibles entre metodos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion en RoboDojo, pero no incluye cifras numericas de rendimiento ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 13.456.608.092 parametros y pesos safetensors de 26.913.478.024 bytes por variante, se requiere al menos el equivalente a los pesos en precision nativa; no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por el tamano del modelo y el repo de 53.8 GB, se espera necesidad de GPUs de datacenter (A100, H100) para inferencia comoda.
- Cabe en consumer GPU: no confirmado; el tamano de pesos y la ausencia de cuantizaciones oficiales lo hacen poco probable en GPUs de consumo sin adaptaciones.
- Opciones de despliegue: scripts de policy-server de RoboDojo incluidos en la release de codigo; carga mediante `baseframework.from_pretrained` de `starVLA`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ego4WAM | 13.456.608.092 | no disponible | World-action model para robotica | Apache-2.0 | Hugging Face, bundle starvla |
| Wan2.2-TI2V-5B-Diffusers | no disponible en esta ficha | no disponible | Generacion de video | no disponible en esta ficha | Hugging Face |
| StarVLA (framework) | no disponible | no disponible | Framework VLA | licencia original | release de codigo |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con otros modelos VLA o world-action de la misma categoria. Los datos de parametros, contexto y rendimiento de las alternativas no estan disponibles.

## Limitaciones y advertencias

- No es un bundle estandar de Transformers `AutoModel`; requiere la libreria `starvla` y su configuracion de inferencia especifica.
- La variante VideoPretrained no es una politica postentrenada para acciones de robot; usarla como tal es un error de uso.
- La release no incluye los checkpoints RoboDojo inicializados en Wan ni los pesos Base video-pretrained de RoboDojo.
- La evaluacion esta ligada a una version fijada de RoboDojo; no apunta al protocolo oficial actual de leaderboard ni al reentrenamiento con datos sincronizados mas recientes.
- Un smoke test de una sola tarea no reproduce el rendimiento de la suite completa.
- Las semillas del entorno no fijan por si solas el flujo RNG del modelo, lo que afecta a la reproducibilidad.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; al ser un modelo de robotica y no de texto general, estos riesgos no aplican de la forma habitual.
- Restricciones de licencia: los pesos y el codigo propio son Apache-2.0, pero Wan2.2, UMT5, datasets, SDKs de simulador y assets de benchmark mantienen sus propios terminos; revisar NOTICE y LICENSES antes de uso comercial.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/Ego4WAM
- Paper: https://arxiv.org/abs/2609.40341
- Project page: https://sunzhihao18.github.io/Ego4WAM/
- Modelo base de video: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Codificador de texto: https://huggingface.co/google/umt5-xxl
- Revision plana inicial: `262306ba29e9a4581ac5f714b90711498917444f`
