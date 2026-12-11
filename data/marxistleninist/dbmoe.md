# MarxistLeninist/dbmoe

## Resumen

DiffusionBlocks-MoE (DBMoE) es un modelo de lenguaje experimental a nivel de byte (byte-level) desarrollado por el usuario de Hugging Face MarxistLeninist, que implementa la receta de entrenamiento distribuido descrita en el paper DiffusionBlocks (Shing, Koyama y Akiba, ICLR 2026, arXiv:2506.14202). La innovación central es que cada bloque de ruido de un modelo de mezcla de expertos se entrena y se sirve de forma independiente: un bloque no necesita las activaciones ni los gradientes de los demas, de modo que las maquinas participantes nunca tienen que comunicarse entre si durante el entrenamiento. Esto permite entrenamiento distribuido en hardware heterogeneo (CPU, CUDA, ROCm, XPU, MPS).

El modelo se distribuye como un espejo en Hugging Face que contiene el codigo fuente (`dbmoe.py`) y dos checkpoints entrenados: uno de 33,2 millones de parametros (el modelo vivo actual) y otro de 16,7 millones (la version anterior, antes de ensancharse). El repositorio ocupa 0,3 GB y no incluye los datos de entrenamiento. Se trata de un proyecto abierto y comunitario, sin una model card convencional con especificaciones cerradas, y con un pipeline y una licencia no declarados.

La relevancia de DBMoE es metodologica: demuestra un esquema de entrenamiento e inferencia descentralizado en el que cualquier maquina puede unirse con un comando, aportar computo y participar en un modelo compartido, con un sistema de validacion automatica de actualizaciones (test de aprendizaje, test de no-dano y control de deriva por bloque). Es un caso practico de diffusion language modeling combinado con MoE y entrenamiento tolerante a fallos y a participantes no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (diffusion language model) a nivel de byte con mezcla de expertos (MoE) por bloques de ruido |
| Parametros totales | 33,2 M (checkpoint actual); 16,7 M (checkpoint anterior) |
| Parametros activos | no disponible (no se detalla el reparto por experto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo byte-level, sin lista de idiomas declarada) |
| Licencia | no disponible |
| Formato de pesos | checkpoints bajo `checkpoints/` en el repositorio de Hugging Face; formato exacto no especificado |
| Tamano del repositorio | 0,3 GB |
| Hardware de entrenamiento | CPU, NVIDIA CUDA, AMD ROCm, Intel XPU, Apple MPS |
| Fecha de creacion | 2026-11-05 |
| Ultima actualizacion | 2026-11-16 |

## Arquitectura y entrenamiento

DBMoE sigue la receta de DiffusionBlocks: el modelo se divide en bloques asociados a rangos de ruido, y cada bloque se entrena de forma aislada por un worker independiente. Al no requerir las activaciones ni los gradientes de los demas bloques, el entrenamiento es completamente paralelo y no necesita comunicacion entre maquinas, lo que lo hace adecuado para contribuyentes dispersos con hardware heterogeneo (CPU, CUDA, ROCm, XPU, MPS). La modelacion es a nivel de byte y combina difusion con una mezcla de expertos; la inferencia tambien se distribuye, con la cadena de difusion de cada byte avanzando de worker en worker, un salto por bloque.

El sistema de entrenamiento incluye un mecanismo de validacion de actualizaciones antes de fusionarlas: cada update debe reducir la perdida en texto de su propio trabajo (test de aprendizaje), no empeorar texto reservado (test de no-dano) y no acumular deriva (un bloque que se desvia mas de un 5 % de su mejor estado solo acepta mejoras). Los parametros compartidos se incorporan en rondas cada 12 actualizaciones, con su propio test sobre texto reservado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de byte mediante difusion, servida en red a traves del coordinador o de forma estrictamente distribuida.
- Entrenamiento distribuido por bloques de ruido sin comunicacion entre workers.
- Inferencia en red con enrutado seleccionable: `single` (coordinador), `distributed` (estricta, sin sustitucion por el coordinador) y `network` (con fallback al coordinador).
- Calibracion automatica de ruta (`route=auto`) midiendo ambas rutas sobre texto publico fijo, sin usar el prompt del solicitante.
- Participacion abierta: cualquier maquina con Python 3.9+ puede unirse con un comando y aportar computo.
- Identidad multi-maquina mediante token de enrolamiento, con nombres por maquina.
- Sistema de control de calidad de actualizaciones y de verificacion de inferencia (recomputo de primeros saltos y muestreo de un cuarto de los saltos).
- Soporte de multiples backends de hardware: CPU, CUDA, ROCm, XPU y MPS.

## Casos de uso

- Investigacion en modelos de difusion para lenguaje: DBMoE sirve como implementacion de referencia de la receta DiffusionBlocks, permitiendo reproducir y experimentar con diffusion language modeling a nivel de byte usando los checkpoints de 16,7 M y 33,2 M.
- Estudio de entrenamiento descentralizado tolerante a fallos: el codigo `dbmoe.py` y el sistema de validacion de updates permiten analizar como se agregan contribuciones de participantes no confiables sin comunicacion entre workers.
- Docencia y experimentacion en hardware modesto: al entrenar en CPU, MPS o XPU, el modelo es accesible para estudiantes sin GPU dedicada, con opciones `--threads` y `--hours` para acotar el consumo.
- Pruebas de inferencia distribuida en red: los endpoints `sample` con `route=distributed` permiten evaluar el comportamiento de una cadena de difusion repartida entre workers frente a la inferencia centralizada.
- Benchmarking de esquemas de agregacion de modelos: los tests de aprendizaje, no-dano y deriva por bloque ofrecen un banco de pruebas para estudiar tecnicas de fusion de actualizaciones en modelos MoE.
- Analisis de modelos byte-level: al operar sobre bytes en lugar de tokens, el modelo es util para estudiar tokenizacion libre y generacion de texto sin vocabulario fijo.
- Participacion en computo comunitario: usuarios con maquinas propias pueden unirse al entrenamiento y a la inferencia con un solo comando, contribuyendo a un modelo colectivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 33,2 M de parametros el modelo es muy pequeno y previsiblemente cabe en cualquier GPU consumer, pero no se publican cifras exactas.
- GPU recomendadas: no disponible. El proyecto declara soporte para NVIDIA CUDA, AMD ROCm, Intel XPU y Apple MPS, ademas de CPU.
- Cabe en GPU consumer: si, por el tamano del modelo (33,2 M de parametros), aunque no se detalla el consumo concreto.
- Opciones de despliegue: worker propio de DBMoE (`dbmoe.py worker`) con `--device cuda|rocm|xpu|mps|auto`; inferencia en red via los endpoints del coordinador (`/dbmoe/sample`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ruta `route=auto` mide ambas rutas y reporta los tiempos de sondeo en el stream, pero no se publican cifras agregadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DBMoE (este modelo) | 33,2 M (actual); 16,7 M (anterior) | no disponible | Difusion byte-level + MoE, entrenamiento distribuido | no disponible | Hugging Face + coordinador en linea |
| DiffusionBlocks (receta original) | no disponible | no disponible | Difusion por bloques, paper ICLR 2026 | no disponible | Paper arXiv:2506.14202 |
| Modelos de difusion de lenguaje convencionales | no disponible | no disponible | Difusion de texto | no disponible | no disponible |

No se dispone de datos de rendimiento de DBMoE ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo califica como experimental, sin garantias de calidad de generacion.
- Licencia no declarada: no se especifica licencia, por lo que el uso comercial queda sin autorizacion explicita y requiere consultar al autor.
- Idiomas no declarados: al ser byte-level no hay lista de idiomas soportados ni evaluacion multilingue publicada.
- Contexto no documentado: se desconoce la longitud de contexto efectiva.
- Riesgo de alucinacion: no evaluado ni documentado; al ser un modelo pequeno y experimental, la calidad y fidelidad del texto generado no estan garantizadas.
- Privacidad en inferencia en red: los workers que sirven inferencia ven los bytes de los prompts de otras personas; la model card advierte explicitamente de no enviar informacion privada por la red publica.
- Consumo de recursos: unirse como worker usa computo, energia y ancho de banda de la maquina, y solo debe hacerse en equipos propios o autorizados.
- Integridad del modelo: las actualizaciones se validan automaticamente, pero el esquema depende de participantes y de la infraestructura del coordinador; un update rechazado no se fusiona y los participantes que fallan repetidamente pueden ser suspendidos 6 horas.
- Datos de entrenamiento no incluidos: el repositorio no contiene el dataset, lo que limita la reproducibilidad completa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarxistLeninist/dbmoe
- Paper DiffusionBlocks (arXiv:2506.14202): https://arxiv.org/abs/2506.14202
- Pagina de progreso en vivo: https://codex.opentransformers.online/dbmoe/progress
- Coordinador: https://codex.opentransformers.online/dbmoe
- Estado en JSON: https://codex.opentransformers.online/dbmoe/status
- Codigo servido por el coordinador: https://codex.opentransformers.online/dbmoe/code
- Script de union: https://codex.opentransformers.online/dbmoe/join.sh
- Script de salida: https://codex.opentransformers.online/dbmoe/leave.sh
