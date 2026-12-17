# mardex11/groot-n17-str-pick-pnp-hammer-30k

## Resumen

`groot-n17-str-pick-pnp-hammer-30k` es un ajuste fino del modelo fundacional de robotica GR00T N1.7, desarrollado por el usuario `mardex11` y publicado en Hugging Face. El modelo se entrena sobre 30 000 episodios de datos de co-entrenamiento del simulador SimToolReal, que cubren tres tareas de manipulacion: pick (recoger), pick-and-place (recoger y colocar) y martilleo (hammer). El objetivo es dotar a un brazo robotico UR5 con una mano diestra Tesollo DG5F de una politica visuomotora capaz de ejecutar estas tareas a partir de instrucciones en lenguaje natural y observaciones visuales.

El modelo sigue el paradigma VLA (Vision-Language-Action) de GR00T: recibe imagenes de dos camaras (frontal y de muneca), el estado articular de 26 grados de libertad y una instruccion textual, y produce acciones articulares a 20 Hz en fragmentos de 16 pasos. Es relevante porque demuestra la transferibilidad de GR00T N1.7 a un nuevo embodiment (robot y mano distintos de los originales) mediante co-entrenamiento con datos simulados, y porque publica checkpoints intermedios cada 5000 pasos hasta 300 000, lo que permite estudiar la dinamica de entrenamiento y seleccionar el punto de parada optimo.

El repositorio ocupa 460,4 GB, lo que refleja el almacenamiento de decenas de checkpoints completos en formato safetensors. No se dispone de informacion sobre licencia, idiomas soportados ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA, Vision-Language-Action), ajuste fino con nuevo embodiment |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las instrucciones son por episodio; ventana de accion de 16 pasos a 20 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7, un modelo fundacional de robotica de tipo VLA que combina un codificador visual, un modulo de lenguaje y un cabezal de accion que genera comandos motores. La configuracion de modalidades sigue el archivo `groot_modality_config.py` del dataset: dos camaras (`head_front` y `wrist_right`), estado articular de 26 dimensiones (UR5 + mano Tesollo DG5F derecha), acciones de 26 dimensiones, frecuencia de 20 Hz y fragmentos de 16 pasos. Cada episodio incluye su propia instruccion textual.

El entrenamiento se realiza sobre 30 000 episodios procedentes de tres datasets de SimToolReal: `simtoolreal-pick-lmh-10k`, `simtoolreal-pnp-lmh-10k` y `simtoolreal-hammer-lmh-10k`. Los episodios de validacion del modelo WAM (5 % por fragmento) se excluyen tambien de los datos de los baselines VLA, de modo que todos los modelos se entrenan sobre los mismos episodios. El repositorio publica checkpoints cada 5000 pasos desde 5000 hasta 300 000, solo con pesos (sin estado del optimizador). El codigo y la configuracion se encuentran en la rama `data-vla-pick-isaac-render` del directorio `vast_vla/`, y el volcado a Hugging Face se realiza mediante `vast_vla/hf_push.py`. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de acciones motores para un brazo UR5 con mano diestra Tesollo DG5F (26 grados de libertad) a partir de observaciones visuales y estado articular.
- Ejecucion de tres tareas de manipulacion: pick, pick-and-place y martilleo.
- Condicionamiento por instruccion textual por episodio (lenguaje natural).
- Percepcion visual mediante dos camaras: frontal (`head_front`) y de muneca (`wrist_right`).
- Control a 20 Hz con fragmentos de accion de 16 pasos.
- Transferencia a un nuevo embodiment respecto al GR00T N1.7 original.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo puede ejecutar politicas de pick, pick-and-place y martilleo en el simulador SimToolReal para evaluar algoritmos de control antes de transferir a hardware real.
- Transferencia a nuevo embodiment: sirve como referencia para ajustar GR00T N1.7 a configuraciones roboticas distintas (otro brazo, otra mano) reutilizando el pipeline de configuracion de modalidades.
- Investigacion en co-entrenamiento VLA: al publicar checkpoints cada 5000 pasos hasta 300 000, permite estudiar curvas de aprendizaje y seleccionar el punto de parada optimo para cada tarea.
- Benchmarking de baselines VLA: los episodios de validacion del WAM estan excluidos de los datos de entrenamiento, lo que facilita comparaciones justas entre modelos sobre el mismo conjunto de episodios.
- Automatizacion de tareas de ensamblaje con martillo: la tarea hammer puede integrarse en flujos de manipulacion que requieran golpeo controlado con mano diestra.
- Generacion de datos sinteticos de demostracion: las politicas entrenadas pueden generar trayectorias adicionales en simulacion para aumentar datasets de robotica.
- Evaluacion de robustez ante instrucciones por episodio: el condicionamiento textual permite probar la generalizacion del modelo a variaciones de instruccion dentro de las tres tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano de GR00T N1.7, que no se especifica en la informacion proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo es de robotica y se usa con el stack de GR00T).
- Latencia y throughput estimados: no disponible; la frecuencia de control objetivo es 20 Hz con fragmentos de 16 pasos.
- Almacenamiento: el repositorio ocupa 460,4 GB, por lo que se requiere espacio en disco considerable para descargar todos los checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| groot-n17-str-pick-pnp-hammer-30k | no disponible | no disponible | no disponible | no disponible | Hugging Face (mardex11) |
| GR00T N1.7 (base) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Baselines VLA del estudio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo de accion, el riesgo se manifiesta como acciones incorrectas o inestables, no como texto inventado.
- Limitaciones de contexto o idioma: no se especifica el idioma de las instrucciones ni la longitud maxima de estas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- El modelo esta especializado en tres tareas concretas (pick, pick-and-place, hammer) y en un embodiment especifico (UR5 + Tesollo DG5F); no se garantiza su generalizacion a otras tareas o robots.
- Los datos de entrenamiento son simulados (SimToolReal); el rendimiento en hardware real no esta documentado.
- El repositorio incluye 60 checkpoints (cada 5000 pasos hasta 300 000) sin estado del optimizador, lo que dificulta reanudar el entrenamiento.
- No se han publicado benchmarks, por lo que no es posible evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/mardex11/groot-n17-str-pick-pnp-hammer-30k
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pick-and-place: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
- Codigo y configuracion: rama `data-vla-pick-isaac-render`, directorio `vast_vla/` (repositorio no enlazado en la informacion disponible)
