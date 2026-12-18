# cwz19/rv51291-psro8sn-runs

## Resumen

`cwz19/rv51291-psro8sn-runs` es un repositorio de artefactos de entrenamiento publicado por el usuario cwz19 en Hugging Face, no un modelo base listo para inferencia. Contiene adaptadores LoRA resultantes de un proceso de PSRO (Policy Space Response Oracles) de seguridad de un solo turno, con un esquema de atacante/defensor estilo Self-RedTeam y una recompensa basada en WildGuard, ejecutado sobre el modelo `rhea`.

El repositorio archiva los checkpoints intermedios de las distintas iteraciones del proceso PSRO, con una estructura de rutas del tipo `<run>/training/<player>/ckpt/global_step*_hf`. Segun la propia model card, fue archivado el 17 de diciembre cuando se limpio el almacenamiento temporal de `rhea`, y los mejores defensores se trasladaron al repositorio `cwz19/rv51291-psro8sn-defenders`.

Su relevancia es acotada: se trata de material de investigacion reproducible para estudiar dinámicas de adversario-defensor en alineamiento y seguridad de LLM, no de un modelo desplegable. El tamano del repositorio (45,4 GB) corresponde al conjunto de checkpoints LoRA acumulados, no a los pesos de un modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapters sobre el modelo base `rhea` (arquitectura del base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints Hugging Face (`global_step*_hf`), presumiblemente safetensors; no confirmado |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino adaptadores LoRA generados mediante un procedimiento PSRO (Policy Space Response Oracles) de seguridad de un solo turno. En este esquema, un atacante y un defensor se entrenan de forma iterativa: el atacante busca prompts que vulneren las salvaguardas y el defensor aprende a rechazarlos, con una recompensa proporcionada por WildGuard, un clasificador de seguridad de contenido.

La model card indica que el entrenamiento se ejecuto sobre `rhea` y que los checkpoints se organizan por run, jugador (`training/<player>`) y paso global (`global_step*_hf`). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. Tampoco se detalla la naturaleza exacta de `rhea` (si es un transformer denso, MoE u otra arquitectura).

## Capacidades

- Los artefactos son adaptadores LoRA de seguridad, no un modelo conversacional autonomo.
- Su funcion es modificar el comportamiento de rechazo/aceptacion del modelo base `rhea` frente a prompts potencialmente daninos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues para estos adaptadores.
- El entrenamiento se limita a interacciones de un solo turno (single-turn), por lo que no hay evidencia de comportamiento en conversaciones multi-turno.
- No se indica soporte de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion en alineamiento adversarial: usar los checkpoints atacante/defensor para reproducir curvas de robustez frente a jailbreaks y estudiar la dinamica PSRO paso a paso.
- Evaluacion de clasificadores de seguridad: emplear los adaptadores como generadores de prompts adversarios para poner a prueba WildGuard u otros clasificadores.
- Analisis de checkpoints intermedios: comparar `global_step*_hf` de un mismo jugador para medir como evoluciona la tasa de rechazo a lo largo del entrenamiento.
- Reproducibilidad de experimentos: el archivado de runs permite reconstruir el pipeline de entrenamiento si se dispone del codigo y del modelo base `rhea`.
- Desarrollo de filtros de contenido: los defensores resultantes pueden servir como punto de partida para ajustar un modelo base hacia politicas de rechazo mas conservadoras.
- Estudio de coste/beneficio de LoRA en seguridad: al ser adaptadores de bajo rango, permiten evaluar cuanta capacidad de rechazo se obtiene con un presupuesto de parametros reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `rhea` y del rango de los LoRA, datos no publicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base.
- Opciones de despliegue: los adaptadores LoRA son compatibles en principio con frameworks tipo PEFT/vLLM/llama.cpp si el base lo esta, pero no se documenta ningun procedimiento de carga.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 45,4 GB, lo que refleja el conjunto de checkpoints archivados, no el peso de inferencia de un unico adaptador.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA de seguridad PSRO).

## Limitaciones y advertencias

- El repositorio es un archivo de checkpoints de entrenamiento, no un modelo listo para produccion; carece de model card con instrucciones de uso.
- No se especifica la licencia, por lo que el uso comercial de los adaptadores es incierto y debe consultarse con el autor.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del usado en el entrenamiento (no declarado).
- El entrenamiento es de un solo turno: el comportamiento en conversaciones multi-turno no esta garantizado.
- Los mejores defensores se trasladaron a `cwz19/rv51291-psro8sn-defenders`; los checkpoints aqui presentes pueden no ser los de mejor rendimiento.
- El modelo base `rhea` no esta identificado en la informacion disponible, lo que impide evaluar requisitos de hardware y compatibilidad de despliegue.
- Riesgo de que los adaptadores atacante generen contenido danino si se usan sin las salvaguardas adecuadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cwz19/rv51291-psro8sn-runs
- Repositorio de defensores (mencionado en la model card): https://huggingface.co/cwz19/rv51291-psro8sn-defenders
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
