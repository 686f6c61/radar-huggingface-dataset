# mardex11/pi05-str-pick-pnp-hammer-30k

## Resumen

pi05-str-pick-pnp-hammer-30k es un ajuste fino completo (full fine-tune) del modelo base pi05_base, perteneciente a la familia pi0.5 de openpi, desarrollado originalmente por Physical Intelligence. El autor del repositorio es mardex11 y el modelo esta orientado a robotica manipulativa: control de un brazo UR5 equipado con una mano diestra Tesollo DG5F para tareas de pick, pick-and-place y manejo de un martillo en el simulador SimToolReal.

El modelo se entrena sobre tres conjuntos de datos co-educados de 10.000 episodios cada uno (pick, pick-and-place y hammer), sumando 30.000 episodios en total, con observaciones de dos camaras (head_front y wrist_right), estado y accion conjunta de 26 dimensiones, frecuencia de 20 Hz y chunks de 16 pasos. Cada episodio lleva su propia instruccion en lenguaje natural, lo que convierte al modelo en un VLA (vision-language-action) condicionado por instruccion.

Es relevante porque demuestra el flujo de trabajo de ajuste fino completo de pi0.5 en JAX sobre datos de simulacion con una morfologia robotica concreta, y publica checkpoints intermedios cada 5.000 pasos hasta 45.000, lo que permite estudiar la evolucion del entrenamiento. El repositorio pesa 112 GB y contiene unicamente pesos, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi, JAX), VLA basado en transformer con backbone de vision-lenguaje y cabeza de accion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por instruccion e historial de observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | checkpoints JAX/Flax (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de pi05_base y se ajusta de forma completa con la configuracion `pi05_str_ur5dg5f` (definida en `vast_vla/pi05/str_pi05.py`). La arquitectura subyacente es pi0.5 de openpi, un modelo vision-lenguaje-accion que combina un backbone de vision y lenguaje con una cabeza que genera acciones motoras en forma de chunks. En este caso, la salida es un vector de 26 dimensiones de estado/accion conjunta correspondiente al UR5 con la mano Tesollo DG5F, y la entrada incluye dos flujos de camara (head_front y wrist_right) a 20 Hz.

El entrenamiento se realiza sobre 30.000 episodios de simulacion procedentes de tres datasets co-educados (pick, pnp y hammer), cada uno de 10.000 episodios, con instrucciones individuales por episodio y chunks de 16 pasos. Los episodios reservados (5 % por chunk) del modelo WAM se excluyen tambien de los datos de los baselines VLA, de modo que todos los modelos se entrenan sobre los mismos episodios, lo que facilita comparaciones justas. El repositorio publica checkpoints en los pasos 5.000, 10.000, 15.000, 20.000, 25.000, 30.000, 35.000, 40.000 y 45.000, subidos durante el entrenamiento mediante `vast_vla/hf_push.py`. No se documentan detalles sobre RLHF, DPO ni composicion exacta del dataset mas alla de la mencionada.

## Capacidades

- Generacion de acciones motoras condicionadas por instruccion en lenguaje natural para un brazo UR5 con mano diestra Tesollo DG5F.
- Ejecucion de tareas de pick (recogida de objetos), pick-and-place (recogida y colocacion) y manejo de martillo, segun los tres datasets de entrenamiento.
- Percepcion visual multimodal a partir de dos camaras (head_front y wrist_right).
- Prediccion de chunks de accion de 16 pasos a 20 Hz, con estado/accion de 26 dimensiones.
- Condicionamiento por instruccion por episodio (cada episodio lleva su propia instruccion).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, thinking mode, audio ni otras capacidades de lenguaje general.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en manipulacion robotica simulada: el modelo sirve como baseline VLA para comparar con el modelo WAM sobre los mismos episodios, gracias a la exclusion coordinada de los episodios reservados.
- Ajuste fino de pi0.5 sobre morfologias concretas: el repositorio y el codigo `vast_vla/` documentan el flujo completo de fine-tune con JAX, util para replicar el proceso en otros brazos o manos.
- Estudio de la evolucion del entrenamiento: los checkpoints cada 5.000 pasos permiten analizar como mejora la politica a lo largo del entrenamiento y elegir el punto optimo para despliegue.
- Tareas de pick-and-place en simulacion: el modelo puede generar trayectorias de recogida y colocacion condicionadas por instruccion, adecuado para prototipado de pipelines de manipulacion.
- Manipulacion de herramientas: el subconjunto de hammer permite experimentar con tareas que requieren agarre y uso de un martillo en el simulador.
- Generacion de datos sinteticos y evaluacion: al estar entrenado en SimToolReal, puede emplearse para generar rollouts y evaluar politicas en el mismo entorno simulado.
- Benchmarking de modelos VLA: la configuracion con datos compartidos y episodios reservados facilita comparaciones reproducibles entre arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 112 GB en pesos JAX, lo que sugiere requisitos elevados.
- GPU recomendadas: no disponible; por el tamano y el stack JAX/openpi, se preve el uso de GPUs de datacenter (A100, H100) o similares, aunque no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se enmarca en openpi (JAX); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-str-pick-pnp-hammer-30k | no disponible | no disponible | no disponible | no disponible | Hugging Face (mardex11) |
| pi05_base (openpi) | no disponible | no disponible | no disponible | no disponible | openpi / Physical Intelligence |
| Modelo WAM (referencia del autor) | no disponible | no disponible | no disponible | no disponible | mencionado en la model card, sin enlace |

No se dispone de datos numericos de parametros, contexto ni rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Entrenado exclusivamente en simulacion (SimToolReal): el rendimiento en el mundo real no esta validado y puede degradarse por la brecha sim-a-real.
- Especifico de una morfologia concreta (UR5 + Tesollo DG5F, 26-D): no es transferible directamente a otros robots sin reentrenamiento.
- Limitado a tres tareas (pick, pnp, hammer) y a las instrucciones presentes en los datasets; no se documenta generalizacion a instrucciones nuevas.
- Solo contiene pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde los checkpoints.
- Riesgo de alucinacion en la generacion de acciones no evaluado; no hay benchmarks publicados.
- Idiomas soportados no disponibles; el idioma de las instrucciones no se especifica.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/pi05-str-pick-pnp-hammer-30k
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pnp: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
- Codigo y setup: `vast_vla/` en la rama `data-vla-pick-isaac-render` (sin URL publica en la informacion disponible)
- openpi (JAX): no disponible en la informacion proporcionada
