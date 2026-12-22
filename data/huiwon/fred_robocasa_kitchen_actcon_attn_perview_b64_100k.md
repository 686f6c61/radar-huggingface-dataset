# huiwon/fred_robocasa_kitchen_actcon_attn_perview_b64_100k

## Resumen

FRED (siglas de la arquitectura descrita en la model card) es un modelo de difusion de video para robotica, concretamente un world-action-model entrenado sobre el entorno de cocina de RoboCasa (`robocasa_mg_gr00t_300`). Combina un DiT de video Wan2.2-TI2V-5B con un DiT de acciones, de modo que predice tanto la evolucion visual de la escena como las acciones del robot a partir de observaciones de camara.

El checkpoint publicado corresponde a la receta del README con batch global 64 durante 100.000 pasos, entrenado sobre 4 GPU H200 (16 clips por rank, sin acumulacion de gradiente). Incorpora un termino contrastivo de distancia entre acciones (`action-distance contrastive`) con pooling por atencion aplicado de forma independiente a cada vista de camara: los tokens de muneca, camara izquierda y camara derecha tienen su propia cabeza, cabeza EMA y cola de contraste (`action_contrast_views=per_view`).

Es relevante para investigacion en robotica y aprendizaje por imitacion basado en video, porque muestra una receta reproducible de entrenamiento de world-action-models a escala de 100K pasos con un esquema de contraste especifico por vista. El repositorio ocupa 33,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de video Wan2.2-TI2V-5B + DiT de acciones (world-action-model de difusion) |
| Parametros totales | no disponible (el backbone de video se identifica como Wan2.2-TI2V-5B, 5B; el total incluyendo el DiT de acciones no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas declaradas) |
| Licencia | other |
| Formato de pesos | safetensors (checkpoint en `checkpoint-100000/`, sin `optimizer.pt`; incluye `experiment_cfg/` y `processor/`) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de world-action-model basado en difusion: un DiT de video (Wan2.2-TI2V-5B) modela la dinamica visual y un DiT de acciones modela la trayectoria de control del robot. Sobre esta base se anade un termino contrastivo de distancia entre acciones con pooling por atencion, configurado como `action_contrast_views=per_view`, de forma que cada vista de camara (muneca, izquierda y derecha) dispone de su propia cabeza de contraste, su cabeza EMA y su cola de negativos.

El entrenamiento se realizo con batch global 64 en 4 GPU H200 (16 clips por rank, sin acumulacion de gradiente) durante 100.000 pasos sobre el dataset `robocasa_mg_gr00t_300` del entorno de cocina de RoboCasa. Durante la ejecucion se registraron las claves `ac_*` descritas en `docs/action_contrast.md`. No se detallan en la informacion disponible el numero total de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Prediccion de video futuro condicionada a observaciones de camara (difusion de video).
- Prediccion de acciones de robot (world-action-model) para tareas de manipulacion en cocina.
- Procesamiento multi-vista: manejo separado de tokens de camara de muneca, izquierda y derecha.
- Aprendizaje contrastivo de acciones por vista mediante cabezas, EMA y colas dedicadas.
- Integracion con el entorno de simulacion RoboCasa (`robocasa_mg_gr00t_300`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think), vision general o audio: no disponible.

## Casos de uso

- Investigacion en world-action-models: usar el checkpoint como punto de partida para reproducir o extender la receta de entrenamiento con contraste por vista en entornos simulados de robotica.
- Planificacion de manipulacion en cocina simulada: emplear el modelo para generar rollouts de video y acciones en RoboCasa y evaluar politicas antes de transferirlas a un robot real.
- Aprendizaje por imitacion multi-camara: aprovechar las cabezas de contraste por vista para entrenar politicas que fusionen informacion de muneca, camara izquierda y derecha.
- Generacion de datos sinteticos de entrenamiento: producir trayectorias y videos sinteticos de tareas de cocina para aumentar datasets de robotica.
- Evaluacion de representaciones visuales: analizar como el DiT de video captura la dinamica de la escena y como el DiT de acciones se alinea con ella.
- Estudio de funciones de perdida contrastivas: comparar el esquema `per_view` frente a alternativas globales en tareas de control continuo.
- Reproduccion de experimentos a escala: reutilizar la configuracion resuelta (`experiment_cfg/`) y el `processor/` para replicar el entrenamiento de 100K pasos en hardware equivalente (4 x H200).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo pesa 33,4 GB en safetensors, lo que da una cota inferior del orden de decenas de GB en funcion de la precision y del numero de componentes cargados (DiT de video + DiT de acciones).
- GPU recomendadas: el entrenamiento se realizo en 4 x H200; para inferencia se recomienda hardware de clase数据中心 con al menos 40-80 GB de VRAM, aunque no se especifica.
- Cabe en GPU de consumo: no disponible; por el tamano del checkpoint (33,4 GB) no es esperable que quepa en GPUs de consumo de 24 GB sin cuantizacion, y no se documentan recetas de cuantizacion.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo es de robotica y depende del codigo privado `huiwon-jang/FRED`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRED (`fred_robocasa_kitchen_actcon_attn_perview_b64_100k`) | 5B (backbone de video) + DiT de acciones | no disponible | no disponible | other | Hugging Face (repo de 33,4 GB) |
| Wan2.2-TI2V-5B | 5B | no disponible | no disponible | no disponible en la informacion | backbone base de video |
| Otros world-action-models de robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos, por lo que el uso comercial requiere revisar el texto de licencia del repositorio antes de cualquier despliegue.
- El codigo de entrenamiento e inferencia (`huiwon-jang/FRED`) es privado, lo que dificulta la reproducibilidad completa fuera del entorno del autor.
- El modelo esta especializado en el entorno de cocina de RoboCasa (`robocasa_mg_gr00t_300`); su generalizacion a otras tareas o entornos no esta documentada.
- No se han publicado benchmarks, metricas de exito en tareas ni evaluaciones de robustez.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma; al ser un modelo de robotica, no aplican capacidades linguisticas.
- El checkpoint se publica sin `optimizer.pt`, por lo que no permite reanudar el entrenamiento tal cual.
- No se documentan tipos de cuantizacion ni opciones de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/fred_robocasa_kitchen_actcon_attn_perview_b64_100k
- Codigo base (privado): huiwon-jang/FRED, rama `huiwon/robodojo`, commit `33010bf`
- Codigo base original: suhyeok-jang/FRED
- Documentacion de la perdida contrastiva: `docs/action_contrast.md` (dentro del repositorio de codigo)
