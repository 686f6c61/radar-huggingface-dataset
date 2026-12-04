# deepdeltalab/Augur

## Resumen

Augur es un adaptador de difusion para generacion de video imagen-a-video especializado en colisiones de cuerpos rigidos, desarrollado por Qingran Cai, Huaiyu Wu y Shaobo Cui en el DeepDeltaLab de la Universidad Jiao Tong de Shanghai. El modelo aborda un problema concreto: los generadores de video actuales producen resultados visualmente plausibles pero fisicamente incoherentes cuando hay interacciones entre objetos. Augur separa el problema en dos etapas: un "fisico" que predice un plan de movimiento a nivel de objeto a partir del primer fotograma y el prompt de texto, y un "pintor" que renderiza el video condicionado por ese plan.

Tecnicamente no es un modelo completo, sino un conjunto de LoRAs de rango 64 que adaptan dos modelos base congelados: nvidia/Cosmos3-Edge y Wan-AI/Wan2.2-TI2V-5B. Ambas variantes se entrenaron sobre el dataset ChainReaction-52K, tambien publicado por el mismo laboratorio. La relevancia actual reside en que propone un enfoque modular para inyectar razonamiento fisico en generadores de video existentes sin reentrenarlos desde cero.

El repositorio contiene unicamente los tensores aprendidos (checkpoint en el paso 7.500) junto con un fichero de configuracion del plan de movimiento. La inferencia requiere descargar el modelo base correspondiente y disponer de la arquitectura Augur, cuyo codigo se aloja en un repositorio de GitHub separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre modelos base de difusion imagen-a-video (Cosmos3-Edge y Wan2.2-TI2V-5B) |
| Parametros totales | no disponible (el repo pesa 2,1 GB, correspondiente a los tensores LoRA de ambas variantes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | augur-variant-licenses (terminos propios en LICENSE.md); variante Cosmos3-Edge sujeta ademas a OpenMDW 1.1; variante Wan2.2 sujeta ademas a Apache 2.0 |
| Formato de pesos | safetensors (augur-7500.safetensors) mas config.json con checksum SHA-256 |

## Arquitectura y entrenamiento

Augur es un adaptador de bajo rango (LoRA de rango 64) que se aplica sobre dos modelos base de difusion para generacion de video congelados. La innovacion estructural es la division del proceso generativo en dos modulos: un planificador fisico que, a partir del primer fotograma y el prompt textual, produce un plan de movimiento a nivel de objeto (trayectorias y colisiones esperadas), y un renderizador que genera el video condicionado por ese plan. Este desacoplamiento permite que el modelo base se centre en la calidad visual mientras el plan garantiza la coherencia fisica de las interacciones.

El entrenamiento se realizo sobre ChainReaction-52K, un dataset del mismo laboratorio compuesto por escenas de mecanismos y colisiones (cadenas de bolas, pendulos, rampas, compuertas). El checkpoint publicado corresponde al paso 7.500 de entrenamiento. Los tensores conservan los nombres y valores del state dict `ext` del checkpoint original. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de una imagen inicial y un prompt de texto (image-to-video).
- Razonamiento fisico de colisiones de cuerpos rigidos: prediccion de planes de movimiento a nivel de objeto antes del renderizado.
- Simulacion visual de mecanismos encadenados: pendulos, rampas, compuertas, cadenas de bolas y choques multiples.
- Coherencia temporal de trayectorias derivada del plan de movimiento explicito.
- Dos variantes de adaptacion sobre bases distintas (Cosmos3-Edge y Wan2.2-TI2V-5B), lo que permite elegir segun el modelo base ya desplegado.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking, audio ni vision mas alla del condicionamiento por imagen.

## Casos de uso

- Previsualizacion de simulaciones fisicas en diseno de mecanismos: el modelo genera un video plausible de como interactuarian las piezas a partir de un fotograma inicial, util antes de lanzar una simulacion de elementos finitos o de cuerpo rigido completa.
- Generacion de material didactico de fisica: escenas de colisiones, pendulos y rampas renderizadas de forma fisicamente coherente para explicar conservacion de momento o energia en entornos educativos.
- Prototipado rapido en produccion audiovisual: los estudios pueden evaluar el aspecto de una secuencia de accion fisica (caida de objetos, choques) sin rodar ni simular, gracias a la condicion por plan de movimiento.
- Investigacion en world models: el par fisico-pintor sirve como banco de pruebas para estudiar como inyectar razonamiento fisico en generadores de difusion congelados mediante adaptadores de bajo rango.
- Generacion de datos sinteticos para entrenamiento de modelos de percepcion fisica: los videos producidos pueden aumentar datasets de prediccion de colisiones o de dinamica de objetos.
- Benchmarking de coherencia fisica: el dataset ChainReaction-52K y los pesos publicados permiten reproducir evaluaciones comparativas entre modelos base (Cosmos3-Edge frente a Wan2.2) bajo el mismo adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia ejemplos cualitativos del material suplementario del paper (resultados de Cosmos3-Edge sobre ChainReaction-52K y de Wan2.2-TI2V-5B sobre RigidBench) sin cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende enteramente del modelo base utilizado (Wan2.2-TI2V-5B o Cosmos3-Edge), no de los tensores LoRA, que ocupan 2,1 GB en el repositorio para ambas variantes.
- GPU recomendadas: no especificadas; para la variante Wan2.2-TI2V-5B se requiere capacidad suficiente para un modelo de difusion de video de aproximadamente 5.000 millones de parametros, lo que en la practica implica GPUs de datacenter (A100, H100) o consumer de gama alta con cuantizacion.
- Cabe en GPU consumer: no disponible como dato confirmado; depende del modelo base y de la cuantizacion aplicada.
- Opciones de despliegue: no se documentan en la informacion disponible; el codigo de inferencia se anuncia como pendiente de publicacion en el repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque fisico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Augur (Wan2.2-TI2V-5B) | LoRA sobre difusion video | no disponible (base ~5B) | no disponible | Plan de movimiento explicito | augur-variant-licenses + Apache 2.0 | Pesos publicados, codigo pendiente |
| Augur (Cosmos3-Edge) | LoRA sobre difusion video | no disponible | no disponible | Plan de movimiento explicito | augur-variant-licenses + OpenMDW 1.1 | Pesos publicados, codigo pendiente |
| Wan2.2-TI2V-5B (base) | Difusion video image-to-video | ~5B | no disponible | Sin modulo fisico explicito | Apache 2.0 | Publico en Hugging Face |
| Cosmos3-Edge (base) | Difusion video | no disponible | no disponible | Orientado a world models | OpenMDW 1.1 | Publico en Hugging Face |

No se dispone de datos de rendimiento comparativo entre Augur y alternativas especializadas en coherencia fisica, por lo que la comparativa se limita a caracteristicas estructurales y licencias.

## Limitaciones y advertencias

- El repositorio solo contiene los tensores LoRA y la configuracion; la inferencia exige el modelo base correspondiente y la arquitectura Augur, cuyo codigo ejecutable aun no esta documentado publicamente segun la propia model card.
- Las revisiones exactas de los modelos base no estan fijadas en la documentacion, lo que puede provocar incompatibilidades si los repositorios base se actualizan.
- El alcance esta restringido a colisiones de cuerpos rigidos; no se documenta comportamiento en fluidos, deformables u otras fisicas.
- No hay informacion sobre sesgos, tasas de alucinacion visual ni evaluacion cuantitativa de fidelidad fisica.
- La licencia augur-variant-licenses es propia y distinta de las de los modelos base; el uso comercial requiere revisar LICENSE.md y, ademas, cumplir con OpenMDW 1.1 (variante Cosmos3-Edge) o Apache 2.0 (variante Wan2.2).
- Al ser un adaptador de rango 64 sobre bases congeladas, la calidad final esta acotada por las capacidades y limitaciones del modelo base elegido.
- No se especifican idiomas soportados; el condicionamiento textual depende del codificador de texto del modelo base.
- El checkpoint publicado corresponde a un unico paso de entrenamiento (7.500); no se ofrecen variantes intermedias ni versiones destiladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deepdeltalab/Augur
- Dataset ChainReaction-52K: https://huggingface.co/datasets/deepdeltalab/ChainReaction-52K
- Codigo y documentacion de uso: https://github.com/SJTU-DeepDeltaLab/Augur
- Modelo base Cosmos3-Edge: https://huggingface.co/nvidia/Cosmos3-Edge
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Licencia del adaptador: https://huggingface.co/deepdeltalab/Augur/blob/main/LICENSE.md
