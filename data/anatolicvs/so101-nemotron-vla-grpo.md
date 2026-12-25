# anatolicvs/so101-nemotron-vla-grpo

## Resumen

`anatolicvs/so101-nemotron-vla-grpo` es un conjunto de cabezas de accion (policy heads) para un modelo vision-language-action (VLA) de tamano reducido orientado al brazo robotico SO-101. Lo publica el usuario anatolicvs y contiene ocho variantes entrenadas mediante post-entrenamiento con refuerzo (GRPO y GDPO) en el simulador MuJoCo, a partir del checkpoint publico `so101_state` de `anatolicvs/nemotron-vla-so101-metaworld`.

El proposito del experimento es comprobar si las recompensas por si solas pueden corregir un fallo conocido del modelo base: que ignore el lado indicado en la instruccion. El resultado es negativo: el modelo de partida alcanza el objetivo nombrado en 22 de 40 episodios y ninguna de las cabezas entrenadas mejora de forma medible ese comportamiento. Es, por tanto, un artefacto de investigacion sobre metodos de RL aplicados a politicas VLA pequenas, no un modelo listo para produccion.

El repositorio ocupa 108,8 MB (26 archivos) y cada variante pesa 13,6 MB en `policy.pt`, lo que corresponde a cabezas de accion ligeras que se acoplan a un backbone congelado de caracteristicas visuales RADIO v2.5-B e instrucciones vectorizadas a partir de Nemotron Nano 9B v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de accion (policy heads) de un VLA basado en caracteristicas RADIO v2.5-B y vectores de instruccion de Nemotron Nano 9B v2; backbone congelado |
| Parametros totales | No disponible (peso de cada checkpoint `policy.pt`: 13,6 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `policy.pt`) |
| Idiomas soportados | No disponible (las instrucciones se vectorizan con Nemotron Nano 9B v2, multilingue, pero no se declaran idiomas) |
| Licencia | NVIDIA Open Model License + NVIDIA Source Code License for RADIO (solo investigacion o evaluacion) |
| Formato de pesos | PyTorch (`policy.pt`), acompanado de `config.json` y `run.json` |

## Arquitectura y entrenamiento

El modelo no entrena un transformer completo desde cero: parte de un VLA pequeno (`anatolicvs/nemotron-vla-so101-metaworld`) que combina caracteristicas visuales de RADIO v2.5-B con vectores de instruccion extraidos de NVIDIA Nemotron Nano 9B v2, y de esa base se extraen y post-entrenan solo las cabezas de accion. El repositorio contiene ocho conjuntos de cabezas: cuatro con GRPO y cuatro con GDPO, con variantes `s0`/`s1` (semillas) y variantes `b64` y `b64lr10` (ajustes de configuracion).

El post-entrenamiento se ejecuto con codigo propio de actor-learner (`vla/rl_post_training` en el repositorio `anatolicvs/intelligentmachinevision`) mediante el script `slurms/rl_post_training.sh`, con estado de ejecucion finalizado. Las recompensas y la simulacion se implementaron en MuJoCo con codigo propio bajo Apache-2.0. No se documenta el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; el objetivo experimental era comprobar si el reward shaping de GRPO/GDPO corregia la ignorancia del lado en la instruccion, y la conclusion publicada es que no lo consigue: la linea base acierta el objetivo nombrado en 22 de 40 episodios y ninguna cabeza mejora esa cifra de forma medible.

## Capacidades

- Control de un brazo robotico SO-101 en simulacion MuJoCo a partir de observaciones visuales e instrucciones de texto vectorizadas.
- Politica VLA de accion: genera acciones de bajo nivel para el brazo, no texto.
- Post-entrenamiento con refuerzo: variantes GRPO y GDPO disponibles como checkpoints separados.
- Evaluacion reproducible: cada variante incluye `config.json` y `run.json` con la configuracion y los resultados de la ejecucion.
- Manipulacion guiada por instruccion en tareas simples con objetivo nombrado (con la limitacion de que ignora el lado indicado).
- No soporta tool calling, agentes multi-paso, generacion de texto ni vision generalista fuera del pipeline VLA entrenado.

## Casos de uso

- Investigacion en RL para robotica: usar las ocho cabezas como linea base para estudiar por que GRPO y GDPO no corrigen el sesgo de lado en politicas VLA pequenas, comparando `run.json` entre configuraciones.
- Reproduccion de experimentos: el repositorio incluye el codigo y el script de Slurm, de modo que un equipo puede reejecutar el post-entrenamiento con otras recompensas o hiperparametros sobre el mismo checkpoint base.
- Evaluacion de recompensas en simulacion: servir como punto de partida para disenar funciones de recompensa mas informativas que las empleadas, dado que las actuales no producen mejora medible.
- Prototipado de pipelines VLA en MuJoCo: integrar las cabezas en un bucle de simulacion para validar la infraestructura de observacion, vectorizacion de instrucciones y ejecucion de acciones antes de escalar a modelos mayores.
- Estudio de divergencia entre simulacion y realidad: al no haberse probado nunca en un robot real, el artefacto sirve para planificar la validacion sim-to-real y estimar que metricas habria que medir.
- Docencia y formacion: ejemplo compacto (13,6 MB por checkpoint) de como se estructura un post-entrenamiento con GRPO/GDPO sobre cabezas de politica, con configuracion y registro de ejecucion incluidos.
- Comparacion metodologica: contrastar GRPO frente a GDPO en una tarea de control continuo, usando las variantes `b64` y `b64lr10` como ablaciones de hiperparametros.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Episodios con exito en el objetivo nombrado (modelo base) | 22 de 40 |
| Mejora de las cabezas GRPO/GDPO | Ninguna medible |
| Benchmark estandar (MMLU, HumanEval, GSM8K, etc.) | No aplica: el modelo no es de lenguaje |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; cada cabeza ocupa 13,6 MB en `policy.pt`, por lo que el peso es minimo y el consumo dominante sera el del backbone congelado (RADIO v2.5-B y el extractor de instrucciones basado en Nemotron Nano 9B v2), cuyos requisitos no se detallan en la model card.
- GPU recomendadas: no disponibles; el entrenamiento se lanzo en un cluster con Slurm, sin especificar el acelerador.
- Compatibilidad con GPU de consumo: las cabezas caben en cualquier GPU, pero la viabilidad del pipeline completo depende del backbone y del simulador MuJoCo, no documentados.
- Opciones de despliegue: descarga con `hf download anatolicvs/so101-nemotron-vla-grpo --local-dir $IMV_DATA/nemotron_vla/rl_post_training/runs/main` y carga con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de acciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anatolicvs/so101-nemotron-vla-grpo` | Cabezas VLA post-entrenadas con GRPO/GDPO | 13,6 MB por checkpoint | No disponible | 22/40 episodios en el base; sin mejora | NVIDIA Open Model License + RADIO (investigacion/evaluacion) | Hugging Face y Kaggle |
| `anatolicvs/nemotron-vla-so101-metaworld` | VLA pequeno base para SO-101 | No disponible | No disponible | 22/40 episodios | No disponible en la informacion | Hugging Face |
| `keivalya/nemotron-vla` | Base de codigo o modelo VLA Nemotron | No disponible | No disponible | No disponible | MIT | GitHub |

No se dispone de datos de otros VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion y datos grabados: la politica nunca se ha ejecutado en un robot real, por lo que no hay validacion sim-to-real.
- El fallo objetivo del experimento no se corrige: el modelo ignora el lado indicado en la instruccion y ninguna cabeza GRPO/GDPO mejora el 22/40 del modelo base.
- Licencia restrictiva: el repositorio deriva de NVIDIA Source Code License for RADIO, limitada a investigacion o evaluacion, y de NVIDIA Open Model License; no es apto para uso comercial sin revisar los terminos en `licenses/`.
- Obligacion de propagar los terminos de las licencias a cualquiera que reciba los archivos.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto; el modelo no genera texto, por lo que el riesgo de alucinacion de texto no aplica, pero si la fiabilidad de seguir instrucciones.
- Ausencia de benchmarks estandar y de datos de latencia o throughput en el repositorio.
- Carpeta con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni validacion independiente.
- Los pesos son cabezas de accion que requieren el pipeline y el checkpoint base correspondientes; no son autocontenidos.

## Enlaces

- Hugging Face: <https://huggingface.co/anatolicvs/so101-nemotron-vla-grpo>
- Modelo base: <https://huggingface.co/anatolicvs/nemotron-vla-so101-metaworld>
- Copia en Kaggle: <https://www.kaggle.com/models/aytacozkan/so101-nemotron-vla-grpo>
- Codigo de post-entrenamiento: <https://github.com/anatolicvs/intelligentmachinevision/tree/main/vla/rl_post_training>
- Repositorio principal: <https://github.com/anatolicvs/intelligentmachinevision>
- RADIO v2.5-B: <https://huggingface.co/nvidia/RADIO>
- NVIDIA Nemotron Nano 9B v2: <https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2>
- keivalya/nemotron-vla: <https://github.com/keivalya/nemotron-vla>
- Experimento relacionado (GRPO/GDPO en GSM8K): <https://huggingface.co/anatolicvs/qwen2.5-1.5b-gsm8k-grpo-gdpo>
- Experimento relacionado (rewards sobre politica congelada): <https://huggingface.co/anatolicvs/flow-rl-steering-point-robot>
