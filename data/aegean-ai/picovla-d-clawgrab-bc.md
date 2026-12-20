# aegean-ai/picovla-d-clawgrab-bc

## Resumen

PicoVLA-D (variante clawgrab-bc) es un modelo de vision-lenguaje-accion (VLA) de muy pequeno tamano (aproximadamente 916 parametros segun los metadatos del Hub) desarrollado por aegean-ai. Se ha entrenado mediante clonacion de comportamiento (behavioral cloning) sobre las demostraciones expertas del conjunto de datos ClawGrab, con la tecnica FiLM (Feature-wise Linear Modulation) activada. Su proposito es aprender una politica de control a partir de trayectorias expertas para una tarea de agarre con pinza (claw grab).

El modelo forma parte del material docente del curso de VLA de aegean.ai y esta publicado con licencia Apache 2.0 en formato safetensors. Por su escala minima y su entrenamiento especifico en una unica tarea, debe entenderse como una pieza didactica o un experimento de referencia, no como un modelo de proposito general. Con 251 descargas y 0 likes en el momento de la consulta, su adopcion es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) con modulacion FiLM; backbone concreto no disponible |
| Parametros totales | 915.853 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un VLA de escala reducida entrenado por clonacion de comportamiento sobre el dataset `aegean-ai/clawgrab-operator-demos@v5`. La configuracion de entrenamiento reportada incluye un batch de 512, 8000 pasos, semilla 0 y FiLM activado (`use_film: True`). FiLM introduce modulaciones afines (escala y desplazamiento) condicionadas por la entrada sobre las activaciones de la red, lo que permite condicionar la politica por observaciones o instrucciones sin aumentar significativamente el numero de parametros.

No se dispone de informacion sobre el backbone visual, el codificador de lenguaje, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El entrenamiento completo se ejecuto en 614 segundos, lo que concuerda con un modelo de menos de mil parametros y un dataset de demostraciones acotado.

## Capacidades

- Generacion de acciones de control para una tarea de agarre con pinza (claw grab) a partir de observaciones, segun el dataset de demostraciones.
- Condicionamiento mediante FiLM sobre las activaciones de la red.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se ha documentado modo de razonamiento (thinking), vision general ni audio.

## Casos de uso

- Docencia y formacion en VLA: el modelo sirve como ejemplo minimo y reproducible de un pipeline de clonacion de comportamiento con FiLM, util en cursos y talleres.
- Reproduccion de experimentos: con 8000 pasos, batch 512 y semilla 0 documentados, permite replicar el entrenamiento y comparar variantes (por ejemplo, con y sin FiLM).
- Prototipado de politicas de agarre: puede emplearse como linea base para tareas de manipulacion con pinza en entornos simulados antes de escalar a modelos mayores.
- Evaluacion de tecnicas de condicionamiento: al ser un modelo de menos de mil parametros, es adecuado para estudiar el efecto de FiLM sobre el rendimiento en tareas concretas.
- Integracion en pipelines de investigacion: su formato safetensors y su licencia permisiva facilitan cargarlo en scripts de evaluacion propios.
- Referencia de comparacion: sirve como punto de partida de bajo coste computacional para medir mejoras al introducir backbones mas grandes o datasets mas amplios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la perdida de entrenamiento (`loss: 1.22`) y el tiempo de entrenamiento (614 segundos).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en precision completa, dado el tamano de 915.853 parametros; el consumo real vendra determinado por el backbone y el entorno de simulacion, no disponibles.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para el modelo en si; no se especifican requisitos del entorno de control.
- Cabe en GPU consumer: si, en practicamente cualquier GPU, e incluso en CPU.
- Opciones de despliegue: no se documentan; al estar en safetensors, es compatible con cargadores de PyTorch y bibliotecas estandar, pero no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los VLA publicos habituales (por ejemplo, familias de modelos de manipulacion robotica) tienen ordenes de magnitud mas de parametros y no son directamente comparables con este modelo de menos de mil parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse solo con demostraciones de ClawGrab, la politica estara sesgada hacia esa tarea y ese entorno.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la politica puede producir acciones fuera de distribucion ante observaciones no vistas.
- Limitaciones de contexto o idioma: no disponibles; no se documenta ningun componente linguistico.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no obstante, el modelo es un artefacto de investigacion y no se recomienda su uso en produccion sin validacion.
- Caveats para produccion: escala minima (menos de mil parametros), entrenamiento en una unica tarea, ausencia de benchmarks y de documentacion sobre el backbone; no debe emplearse como componente critico de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-bc
- Pagina del curso: https://aegean.ai/aiml-common/lectures/vla/picovla
- Dataset de demostraciones: aegean-ai/clawgrab-operator-demos@v5 (referenciado en la model card; no se proporciona URL directa)
