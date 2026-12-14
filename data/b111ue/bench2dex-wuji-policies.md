# B111ue/bench2dex-wuji-policies

## Resumen

Bench2Dex Wuji policies es una coleccion de checkpoints de politicas de robotica entrenadas mediante aprendizaje por imitacion, publicada por el usuario B111ue en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional multimodal, sino de un repositorio de pesos de politicas de control para tareas de manipulacion robotica concreta: carga de cajas de condimentos (Condiment Box Loading) y carga de cajas con bolas (Ball Box Loading). El espacio de acciones es de 52 objetivos articulares absolutos, lo que indica un robot de alta dimensionalidad, presumiblemente una mano diestra o un sistema bimanual.

El repositorio agrupa ejecuciones independientes en una sola GPU, con recetas de entrenamiento comparables (batch fisico 32, acumulacion 1, 80.000 actualizaciones del optimizador por tarea), e incluye implementaciones de varios metodos: ACT/DP de Bench2Dex, vision de DECO, VITA, Dexora-policy y una reimplementacion tipo SPD. La model card advierte explicitamente que las distintas ejecuciones no tienen la misma exposicion de datos ni el mismo computo, pese a compartir hiperparametros de batch y pasos.

Su relevancia actual es acotada pero real para la comunidad de robotica: ofrece evidencia empirica comparativa entre metodos de imitacion sobre un mismo benchmark, con checkpoints de recuperacion que incluyen el estado del optimizador. El repositorio es enorme (1.320,7 GB), lo que refleja la acumulacion de multiples ejecuciones con estados de optimizador y no un unico modelo desplegable. La informacion publica disponible es escasa en cuanto a arquitectura detallada, licencia e idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politicas de imitacion; se citan ACT/DP, DECO vision, VITA, Dexora-policy y SPD-style) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de politica robotica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (libreria pytorch; se asume formato PyTorch, sin confirmar) |

Otros datos tecnicos: espacio de acciones de 52 objetivos articulares absolutos; batch fisico 32; acumulacion 1; 80.000 actualizaciones del optimizador por tarea; tamano del repositorio 1.320,7 GB; etiquetas pytorch, robotics, imitation-learning, bench2dex.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de cada checkpoint. La model card indica que se emplean varios metodos: ACT/DP del proyecto Bench2Dex, vision de DECO (rama sim del repositorio BAAI-Humanoid/DECO), VITA, Dexora-policy con vision interna nativa de 384 y una reimplementacion explicita de la arquitectura del paper SPD, sin el preentrenamiento robotico original de SPD. Esto sugiere un conjunto heterogeneo de arquitecturas de politica (posiblemente transformers de accion, difusion de politicas y variantes con encoder visual), pero no se especifican capas, dimensiones ocultas ni numero de parametros.

El entrenamiento es por imitacion supervisada sobre demostraciones de teleoperacion proporcionadas por el dataset Bench2Dex/teleopdata, que no se redistribuye en este repositorio. Las ejecuciones de comparacion usan batch fisico 32, acumulacion 1 y 80.000 actualizaciones del optimizador por tarea. La model card advierte que distintas historias nativas, preentrenamiento visual y exposicion a etiquetas de secuencia siguen documentadas en cada configuracion de ejecucion, y que igualar B32/80k no implica igual exposicion de datos ni igual computo. Los checkpoints de recuperacion en tiempo de ejecucion incluyen el estado del optimizador y no todos corresponden a politicas finales seleccionadas. No se mencionan RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Control robotico de manipulacion: genera 52 objetivos articulares absolutos para tareas de carga de cajas de condimentos y de cajas con bolas.
- Aprendizaje por imitacion a partir de demostraciones de teleoperacion.
- Multiples metodos de politica en un mismo repositorio: ACT/DP, DECO vision, VITA, Dexora-policy y SPD-style.
- Vision integrada en algunas variantes (DECO vision; Dexora-policy con vision interna nativa de 384).
- Checkpoints de recuperacion con estado del optimizador para reanudar entrenamiento.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Investigacion comparativa de metodos de imitacion: usar los checkpoints para reproducir y contrastar ACT/DP, DECO vision, VITA, Dexora-policy y SPD-style sobre las mismas dos tareas, con la cautela de que la exposicion de datos y el computo difieren entre ejecuciones.
- Desarrollo de politicas de manipulacion diestra: el espacio de 52 objetivos articulares absolutos sirve como referencia para entrenar control de manos diestras o sistemas bimanuales en tareas de carga.
- Reanudacion de entrenamientos: los checkpoints de recuperacion con estado del optimizador permiten continuar ejecuciones interrumpidas en lugar de reiniciarlas desde cero.
- Evaluacion de preentrenamiento visual: comparar variantes con vision DECO frente a Dexora-policy con vision nativa de 384 para medir el impacto del encoder visual en el exito de la tarea.
- Estudio de recetas de entrenamiento: analizar el efecto de la exposicion a datos y del computo cuando se fijan batch 32 y 80.000 actualizaciones, documentando las diferencias en cada configuracion.
- Base para despliegue en simulacion: integrar los checkpoints en el entorno sim de Bench2Dex para validar politicas antes de transferirlas a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `artifacts/results-table.md` dentro del repositorio para la evidencia de evaluacion medida, pero dicho contenido no se incluye en la informacion proporcionada. No se deben inferir cifras de exito ni de retorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la arquitectura de cada checkpoint, que no se especifica.
- GPU recomendadas: las ejecuciones se describen como independientes en una sola GPU, sin indicar modelo concreto.
- Cabe en GPU de consumo: no disponible; la ausencia de datos de parametros impide confirmarlo.
- Opciones de despliegue: no se documentan (no se citan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a politicas roboticas); la libreria declarada es PyTorch.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 1.320,7 GB, por lo que conviene descargar solo los checkpoints necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bench2Dex Wuji policies | no disponible | no aplica | no disponible | no disponible | Hugging Face (repo de 1.320,7 GB) |
| Bench2Dex ACT/DP (referencia) | no disponible | no aplica | no disponible | no disponible | GitHub Bench2Dex/Bench2Dex |
| DECO vision (referencia) | no disponible | no aplica | no disponible | no disponible | GitHub BAAI-Humanoid/DECO (rama sim) |
| SPD-style (reimplementacion) | no disponible | no aplica | no disponible | no disponible | Solo como variante dentro de este repositorio |

No se dispone de datos numericos para una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Ausencia de datos de arquitectura y parametros: impide estimar requisitos de computo y memoria con antelacion.
- Comparaciones no controladas: la propia model card advierte que igualar batch 32 y 80.000 actualizaciones no implica igual exposicion de datos ni igual computo entre ejecuciones.
- Checkpoints heterogeneos: las recetas historicas por epocas y los checkpoints de diagnostico no son intercambiables con la comparacion actual.
- No todos los checkpoints de recuperacion son politicas finales seleccionadas; algunos solo sirven para reanudar entrenamiento.
- Dependencia del dataset externo Bench2Dex/teleopdata, que no se redistribuye en el repositorio.
- Ambito muy restringido: solo dos tareas de manipulacion; no hay evidencia de generalizacion a otras tareas ni a hardware real.
- Riesgo de sobreajuste a las condiciones de simulacion y de fallo en transferencia sim-a-real, no cuantificado en la informacion disponible.
- Sin datos sobre sesgos, alucinacion o cobertura idiomatica, que no aplican en el sentido habitual a un modelo de politica robotica.

## Enlaces

- Hugging Face: https://huggingface.co/B111ue/bench2dex-wuji-policies
- Bench2Dex (codigo): https://github.com/Bench2Dex/Bench2Dex
- DECO vision (rama sim): https://github.com/BAAI-Humanoid/DECO/tree/sim
- Dataset de demostraciones: https://huggingface.co/datasets/Bench2Dex/teleopdata
- Evidencia de evaluacion citada en la model card: `artifacts/results-table.md` (dentro del repositorio)
