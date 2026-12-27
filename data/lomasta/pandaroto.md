# lomasta/PandaRoto

## Resumen
PandaRoto no es un modelo entrenado de cero, sino un repositorio de distribucion que empaqueta los pesos de dos modelos de vision por computador usados por PandaRoto, un asistente de rotoscopia para Nuke. Los ficheros incluidos son copias sin modificar de SAM 2.1 (variantes hiera_large y hiera_base_plus) de Meta y de TAPIR (checkpoint v2) de Google DeepMind, ambos bajo licencia Apache 2.0.

El problema que resuelve es de reproducibilidad: el instalador de PandaRoto descarga estos checkpoints y el autor los mantiene en un unico repositorio para asegurar que la version con la que se probo el plugin siga disponible. La combinacion cubre segmentacion de objetos (SAM 2.1) y seguimiento denso de puntos (TAPIR), dos tareas complementarias para extraer mates y trayectorias en pipelines de composicion VFX.

Su relevancia es practica para estudios y artistas de VFX que quieran automatizar rotoscopia en Nuke sin depender de descargas externas. El repositorio ocupa 1,4 GB y no incluye codigo de inferencia propio ni interfaces de alto nivel: es un almacen de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (Hiera ViT, segmentacion) y TAPIR (red de seguimiento de puntos) |
| Parametros totales | No disponible en la informacion proporcionada (los ficheros son `sam2.1_hiera_large.pt`, `sam2.1_hiera_base_plus.pt` y `bootstapir_checkpoint_v2.pt`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision sobre video) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento
SAM 2.1 es un modelo de segmentacion de imagenes y video con backbone Hiera (ViT jerarquico) que predice mascaras a partir de prompts (puntos, cajas, mascaras) y las propaga temporalmente sobre secuencias de video. Las variantes empaquetadas son `hiera_large` y `hiera_base_plus`, orientadas a calidad y a un equilibrio calidad/coste respectivamente.

TAPIR es una red de seguimiento de puntos de Google DeepMind entrenada para emparejar puntos entre el primer y ultimo fotograma y refinar las trayectorias por etapas. El checkpoint `bootstapir_checkpoint_v2.pt` corresponde a la version del proyecto TapNet usada por PandaRoto.

En este repositorio no se aportan datos sobre tokens de entrenamiento, composicion del dataset, ni tecnicas de alineacion (RLHF/DPO), y el autor no modifica los pesos: son copias literales de los modelos originales de Meta y Google DeepMind. Tampoco se documenta ninguna innovacion tecnica propia de PandaRoto mas alla del empaquetado.

## Capacidades
- Segmentacion de objetos en imagen e instancias temporales en video con SAM 2.1.
- Propagacion de mascaras a lo largo de fotogramas para generar mates de rotoscopia.
- Seguimiento denso de puntos (point tracking) con TAPIR sobre secuencias.
- Generacion de trayectorias puntuales reutilizables como guias en Nuke.
- Soporte de prompts por punto, caja y mascara (SAM 2.1).
- Integracion esperada dentro del plugin PandaRoto para Nuke, que consume estos checkpoints.
- No incluye generacion de texto, codigo, capacidades conversacionales, tool calling ni agentes.

## Casos de uso
- Rotoscopia asistida en Nuke: PandaRoto invoca SAM 2.1 para segmentar un personaje u objeto en el primer fotograma y propagar la mascara, reduciendo horas de trabajo manual.
- Tracking de marcadores para composicion: TAPIR sigue puntos concretos (fisuras, brillos, bordes) a lo largo de la secuencia para alimentar micro-tracks de matchmove.
- Extraccion de mates para integracion de CG: combinar mascaras de SAM 2.1 con trayectorias de TAPIR permite generar un mate estable en planos con oclusion parcial.
- Limpieza de planos (paint/removal prep): generar una mascara precisa del elemento a eliminar antes de aplicar el proceso de limpieza en Nuke.
- Prototipado rapido de pipelines VFX: al fijar checkpoints en un repo controlado por el autor, se garantiza que estudios y artists reproduzcan los mismos resultados tras actualizaciones del plugin.
- Reentrenamiento o ajuste fino interno: los pesos Apache 2.0 permiten partir de ellos para adaptar a dominios concretos (maquillaje, VFX con croma, etc.).
- Auditoria de versiones: al ser copias sin modificar de Meta y Google DeepMind, permite trazar que checkpoint exacto se uso en una produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de segmentacion (J&F, mIoU) ni de tracking (AJ, delta) en el README, y este repositorio no aporta evaluaciones propias.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. A modo orientativo, los checkpoints `hiera_large` suelen necesitar mas VRAM que `hiera_base_plus`; el repo indica solo el tamano total del almacen (1,4 GB), no los pesos individuales.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el README se centra en el instalador de PandaRoto para Nuke; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplica, son modelos de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
El repositorio mezcla dos modelos de categorias distintas, por lo que la comparativa se hace frente a cada uno de ellos segun su funcionalidad.

| Aspecto | PandaRoto (SAM 2.1 L + Base+ y TAPIR v2) | SAM 2.1 (solo, Meta) | TAPIR (solo, DeepMind) |
|---|---|---|---|
| Proposito | Distribucion de pesos para plugin de rotoscopia | Segmentacion de imagen y video | Seguimiento de puntos en video |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Formatos | `.pt` (PyTorch) | `.pt` (PyTorch) | `.pt` (PyTorch) |
| Idiomas | No aplica | No aplica | No aplica |
| Cambios respecto al original | Copia sin modificar | N/A | N/A |
| Documentacion tecnica | Minima, en el README | Completa en repo oficial | Completa en repo oficial |

## Limitaciones y advertencias
- Este repositorio no contiene codigo de inferencia ni scripts: es un almacen de pesos. Sin PandaRoto o los repositorios originales de SAM 2 y TAPIR los checkpoints no son directamente utilizables.
- No hay informacion sobre sesgos, dominios de entrenamiento ni casos fallidos dentro de esta model card.
- La segmentacion y el tracking en video pueden degradarse ante oclusiones severas, cambios bruscos de iluminacion o movimiento rapido; aunque no se documenta en el README, es una limitacion conocida de SAM 2 y TAPIR.
- Licencia Apache 2.0 permite uso comercial con obligaciones de atribucion y aviso de licencia; el repo incluye `LICENSE-sam2.txt` y `LICENSE-tapnet.txt` que deben respetarse.
- El README declara explicitamente que PandaRoto no esta hecho ni respaldado por Meta ni por Google: cualquier soporte debe dirigirse al autor del plugin.
- No se proporcionan versiones de dependencias (PyTorch, CUDA, Nuke) asociadas al commit del repo; si se necesita reproducibilidad exacta conviene fijar versiones externamente.
- No se incluyen guias de cuantizacion ni de despliegue en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/lomasta/PandaRoto
- SAM 2 (Meta): https://github.com/facebookresearch/sam2
- TapNet / TAPIR (Google DeepMind): https://github.com/google-deepmind/tapnet
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
