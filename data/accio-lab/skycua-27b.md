# Accio-Lab/SkyCUA-27B

## Resumen

SkyCUA-27B es un modelo vision-lenguaje orientado a la automatizacion de interfaces graficas (GUI) y publicado por Accio-Lab como un bundle completo sobre el backbone Qwen3.8-27B. Su propuesta central es un agente de computer-use que predice acciones rutinarias de interfaz en un unico forward pass y, solo cuando el paso es dificil, activa un modo de razonamiento explicito que devuelve un plan corto a la ruta rapida. Con ello busca reducir la latencia de los agentes GUI, que normalmente encadenan varios pasos de inferencia generativa antes de emitir cada clic o tecleo.

El repositorio pesa 57,0 GB e incluye el backbone con 18 shards de pesos, el tokenizador, el procesador de imagenes, una politica rapida y cabezas de accion. No es un checkpoint de transformers de uso directo: requiere el runtime SkyCUA (servidor `skycua-serve` con backend vLLM) para cargar el directorio tal cual. La licencia es Apache 2.0 y el modelo tiene un paper asociado (arXiv:2612.48821), bajo el titulo "SkyCUA: Towards Real-Time Computer-Use Agents".

Su relevancia actual es que cubre una categoria emergente, los agentes de escritorio autonomos, donde la mayoria de alternativas son modelos generalistas de vision-lenguaje adaptados sin optimizacion de latencia. SkyCUA separa explicitamente la politica rapida del razonamiento, lo que es una decision de diseno interesante para entornos de produccion donde el coste por accion importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje sobre backbone Qwen3.8-27B, con politica rapida y cabezas de accion adicionales (no se detalla si es transformer denso o MoE) |
| Parametros totales | 27B en el backbone; parametros totales del bundle no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (el autor menciona una licencia propia en `backbone/LICENSE`) |
| Formato de pesos | safetensors (18 shards bajo `backbone/`, mas pesos bajo `policy/`) |

## Arquitectura y entrenamiento

SkyCUA se organiza en dos vias sobre el mismo modelo vision-lenguaje. La via rapida es una politica que emite directamente la accion GUI en un unico forward pass; para pasos que la politica no resuelve con confianza, el modelo entra en razonamiento explicito, genera un plan breve y lo entrega de vuelta a la politica rapida para ejecutarlo. El bundle incluye explicitamente los componentes `backbone/` (18 shards, tokenizador y procesador de imagenes) y `policy/` (configuracion y pesos de la politica), lo que indica que la politica tiene pesos propios separados del backbone.

La model card no aporta datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF, DPO o aprendizaje por refuerzo sobre trayectorias de GUI. Tampoco se detalla si el backbone fue cuantizado en el bundle ni que tecnica de cuantizacion se emplea; teniendo en cuenta que el repositorio ocupa 57,0 GB para un backbone de 27B parametros, los pesos se distribuyen en precision alta mas los pesos adicionales de la politica. No se documentan innovaciones como decodificacion especulativa o atencion lineal mas alla del mecanismo de razonamiento condicional ya descrito.

## Capacidades

- Prediccion de acciones de interfaz grafica (clics, entrada de texto, navegacion de menus) a partir de capturas de pantalla.
- Razonamiento explicito condensado en planes cortos para pasos dificiles, reutilizados despues por la via rapida.
- Comprension de imagenes mediante el procesador de imagenes incluido en el bundle.
- Generacion de texto dentro del flujo de planificacion.
- Control de bajo nivel sobre la ejecucion: el servidor propone una accion y el cliente decide si la ejecuta y aporta la siguiente captura.
- No se documenta soporte de tool calling generico, function calling ni capacidades de audio.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Automatizacion de escritorio en entornos aislados: el modelo recibe una captura y devuelve la accion propuesta (por ejemplo `python examples/predict.py screen.png "Open the formatting menu"`), y el cliente la ejecuta y reinicia el bucle con la nueva captura. Es el flujo documentado por el autor.
- Orquestacion rapida de tareas repetitivas: al predecir las acciones rutinarias en un unico forward pass, reduce el numero de llamadas de inferencia por paso frente a pipelines que siempre razonan antes de actuar.
- Agentes de navegador o aplicaciones de oficina sobre Linux en contenedores: el runtime se distribuye para Linux con Python 3.12, uv y CUDA, lo que encaja con entornos desechables donde el agente puede equivocarse sin consecuencias.
- Asistentes de soporte en escritorios virtuales: con el servidor `skycua-serve` expuesto en `http://127.0.0.1:8000`, un cliente puede consultar acciones y decidir que pasos requieren confirmacion humana antes de alterar estado externo.
- Investigacion en planificacion de trayectorias GUI: la separacion entre politica rapida y planificacion explicita permite comparar coste de latencia y tasa de exito en una misma arquitectura.
- Evaluacion de seguridad de agentes: la advertencia del autor sobre ejecutar tareas desconocidas en entornos aislados y confirmar acciones que cambien estado externo convierte al modelo en una base para estudios de riesgo.
- Validacion de pipelines de agente: el script `tools/verify_model.py` permite comprobar la integridad del bundle antes de desplegar, util para pipelines de CI que verifican artefactos de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El bundle ocupa 57,0 GB en disco y suma al backbone de 27B los pesos de la politica; el espacio en VRAM depende de la precision de carga, que la model card no especifica.
- GPU recomendadas: no disponibles. El runtime se instala con backend vLLM y toolchain CUDA, lo que implica GPU NVIDIA; la tarjeta concreta no se indica.
- Cabe en GPU de consumo: no disponible. Por tamano del bundle, 57 GB exceden la memoria de tarjetas de consumo habituales salvo cuantizacion, que no se documenta.
- Opciones de despliegue: runtime propio SkyCUA (`skycua-serve --backend vllm`) sobre Python 3.12 en Linux. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La propuesta de un solo forward pass para acciones rutinarias apunta a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyCUA-27B | 27B (backbone) | no disponible | Agente GUI sobre Qwen3.8-27B, politica rapida + plan | Apache 2.0 | Hugging Face (Accio-Lab/SkyCUA-27B) |
| Alternativas de computer-use | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria o tamano con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinacion y de acciones incorrectas sobre la interfaz: el propio autor recomienda ejecutar tareas desconocidas en entornos aislados y confirmar acciones que cambien estado externo.
- El modelo requiere el runtime SkyCUA; no es un checkpoint estandar de transformers y no se garantiza compatibilidad con servidores vLLM genericos sin la capa `skycua-serve`.
- No se documentan idiomas soportados, por lo que el rendimiento fuera del ingles o del castellano no esta garantizado.
- No se documenta la longitud de contexto; no es posible planificar tareas que requieran historiales largos de capturas.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de tasa de exito en tareas GUI.
- La licencia del modelo es Apache 2.0, pero el autor remite a `backbone/LICENSE`; conviene revisar las condiciones del backbone antes de uso comercial.
- El numero de descargas y likes es 0 y la model card no incluye datos de entrenamiento ni de evaluacion, lo que aumenta el riesgo de adopcion en produccion sin validacion previa.
- El repositorio enlaza a `hf download Accio-Lab/SkyCUA` mientras que el ID del modelo es `Accio-Lab/SkyCUA-27B`; verificar el identificador correcto al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Accio-Lab/SkyCUA-27B
- Paper: https://arxiv.org/abs/2612.48821
- Codigo y runtime: https://github.com/Accio-org/SkyCUA
- Guia de inicio rapido con el motor vLLM: https://github.com/Accio-org/SkyCUA#quick-start-with-the-skycua-vllm-engine
