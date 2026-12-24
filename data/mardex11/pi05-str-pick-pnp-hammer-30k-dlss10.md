# mardex11/pi05-str-pick-pnp-hammer-30k-dlss10

## Resumen

`pi05-str-pick-pnp-hammer-30k-dlss10` es un fine-tune completo del modelo fundacional de robotica pi0.5 (openpi, implementacion en JAX) desarrollado por el usuario mardex11. El modelo esta especializado en tareas de manipulacion roboticas simuladas del benchmark SimToolReal (pick, pick-and-place y uso de martillo), entrenado sobre 30.000 episodios repartidos en tres subconjuntos de 10.000 episodios cada uno (pick, pnp y hammer) con el brazo UR5 y la mano derecha Tesollo DG5F.

Se trata de un modelo de vision-lenguaje-accion (VLA) que recibe estado articular de 26 dimensiones (26-D joint state) y dos camaras (head_front y wrist_right) y predice acciones en chunks de 16 pasos a 20 Hz. El repositorio ocupa 62,2 GB e incluye pesos intermedios cada 10.000 pasos de entrenamiento (de 10.000 a 50.000), lo que permite analizar la evolucion del entrenamiento. Su relevancia radica en que proporciona checkpoints especializados y comparables sobre el mismo conjunto de episodios que los baselines VLA del proyecto, con los episodios held-out del modelo WAM excluidos de todos ellos.

La informacion disponible es limitada: no se publican datos de parametros, licencia, benchmarks ni evaluacion cuantitativa en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi, JAX), vision-lenguaje-accion (VLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se confirma si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones por episodio en ingles presumiblemente, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | checkpoints JAX/Flax (según estructura `checkpoints/step_XXXXXX/`), sin GGUF ni safetensors confirmados |
| Tamano del repositorio | 62,2 GB |
| Entrada | 26-D joint state, imagenes de camaras `head_front` y `wrist_right` |
| Frecuencia de control | 20 Hz, chunks de 16 pasos |
| Checkpoints publicados | step 10k, 20k, 30k, 40k, 50k |

## Arquitectura y entrenamiento

El modelo se basa en pi0.5, el modelo fundacional de robotica de openpi implementado en JAX, y ha sido sometido a un full fine-tune desde el checkpoint base `pi05_base` sin congelar componentes. La configuracion de entrenamiento es `pi05_str_ur5dg5f` (archivo `vast_vla/pi05/str_pi05.py`), correspondiente a un entorno UR5 con mano Tesollo DG5F. El modelo actua como VLA: consume observaciones multimodales (estado articular de 26 dimensiones y dos flujos de imagen) y una instruccion por episodio, y produce acciones articulares en ventanas de 16 pasos.

El entrenamiento se realizo sobre 30.000 episodios de los datos de co-training de SimToolReal, compuestos por tres conjuntos de 10.000 episodios: `simtoolreal-pick-lmh-10k`, `simtoolreal-pnp-lmh-10k` y `simtoolreal-hammer-lmh-10k`. Cada episodio incluye su propia instruccion, y los episodios held-out del modelo WAM (5 % por chunk) se excluyeron tambien de los datos de los baselines VLA, de modo que todos los modelos se entrenan con exactamente los mismos episodios, asegurando una comparacion justa. El repositorio se actualizo durante el entrenamiento mediante `vast_vla/hf_push.py` y solo contiene pesos, sin estado del optimizador.

## Capacidades

- Generacion de acciones de manipulacion robotica: prediccion de trayectorias de 26-D joint state en chunks de 16 pasos a 20 Hz.
- Tareas especializadas entrenadas: pick (agarre), pick-and-place (recoger y colocar) y hammer (uso de martillo) en simulacion SimToolReal.
- Procesamiento multimodal: estado propioceptivo del brazo UR5 y mano Tesollo DG5F mas dos camaras (`head_front`, `wrist_right`).
- Condicionamiento por lenguaje natural: cada episodio de entrenamiento tiene su propia instruccion, por lo que el modelo aprende a seguir comandos por texto (idioma exacto no confirmado).
- No se documentan capacidades de tool calling, agentes, generacion de texto libre ni razonamiento multilingue; el modelo es un policy especializado.

## Casos de uso

- Control de brazo UR5 con mano diestra en simulacion: el modelo produce acciones de 26-D a 20 Hz, directamente utiles para politicas de imitacion en Isaac Sim o entornos SimToolReal equivalentes.
- Investigacion en manipulacion con martillo: el checkpoint aporta una politica entrenada especificamente para tareas de impacto con herramientas, util como baseline o para transferencia sim-to-real.
- Comparacion de politicas VLA: al compartir exactamente los mismos datos y exclusiones held-out que los baselines WAM y VLA del proyecto, sirve para medir el efecto del fine-tune completo frente a variantes.
- Analisis de curva de entrenamiento: los cinco checkpoints intermedios (10k-50k) permiten estudiar la convergencia y el sobreajuste por tarea.
- Reentrenamiento o distillation: los pesos en JAX/Flax pueden usarse como punto de partida para adaptar la politica a nuevas instrucciones o entornos.
- Prototipado de pipelines de imitacion: el modelo encaja en el ecosistema openpi, permitiendo evaluar rapido la calidad de los datos SimToolReal frente a otras politicas.
- Despliegue offline en laboratorio: sin dependencia de servicio externo, los checkpoints pueden ejecutarse localmente en un entorno de investigacion con GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 62,2 GB y contiene cinco checkpoints, por lo que cada checkpoint individual es de aproximadamente 12 GB, lo que sugiere que puede cargarse en una GPU consumer de 16-24 GB (no confirmado por el autor).
- GPU recomendadas: no disponible; para un modelo pi0.5 fine-tuneado es habitual usar A100, H100 o RTX 4090, pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente si en RTX 4090 (24 GB) dado el tamano aproximado por checkpoint, sin confirmacion oficial.
- Opciones de despliegue: el codigo de referencia es `vast_vla/` (rama `data-vla-pick-isaac-render`) sobre openpi/JAX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son modelos VLA, no LLM generativos).
- Latencia y throughput estimados: no disponible; el control nominal es a 20 Hz, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05-str-pick-pnp-hammer-30k-dlss10` (mardex11) | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo publico) |
| `pi05_base` (openpi) | no disponible | no disponible | no disponible | no disponible | openpi, JAX |
| Baselines WAM y VLA de SimToolReal | no disponible | no disponible | no disponible | no disponible | descritos en el proyecto `vast_vla` |

No se dispone de datos cuantitativos para construir una comparativa completa; los enlaces a los baselines del proyecto aparecen solo referenciados en el README sin resultados publicados.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, por lo que el uso comercial queda en estado indeterminado y requiere contactar con el autor.
- No hay informe de sesgos, alucinacion ni riesgos documentado; al ser un modelo VLA, el riesgo se traduce en errores de accion fisica, no de texto.
- Entrenado exclusivamente en simulacion con UR5 + Tesollo DG5F; la transferencia a otros brazos, manos o entornos reales no ha sido validada.
- El modelo solo maneja las tareas pick, pnp y hammer; fuera de ese dominio su comportamiento no esta garantizado.
- Los pesos son en formato JAX/Flax y dependen del codigo `vast_vla`, lo que dificulta su uso con stacks estandar de inferencia (vLLM, llama.cpp, etc.).
- El repositorio contiene solo pesos, sin estado del optimizador; no permite reanudar exactamente el entrenamiento.
- Alojado por un usuario individual (mardex11) sin revision externa ni evaluacion publicada; los resultados no han sido replicados.
- Tamano total del repositorio de 62,2 GB con cinco checkpoints; descargar un solo checkpoint requiere seleccionar subcarpetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/pi05-str-pick-pnp-hammer-30k-dlss10
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pick-and-place: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
- Proyecto openpi (referenciado en la model card, sin URL explicita)
- Codigo `vast_vla/` (rama `data-vla-pick-isaac-render`, sin URL explicita en la informacion disponible)
