# InfRec-Cardinal/RedBird-2B

## Resumen

RedB-v0.1-2B (publicado en el repositorio de Hugging Face como InfRec-Cardinal/RedBird-2B) es un modelo de enrutamiento (model routing) desarrollado por InfRec · Cardinal AI Lab. Su funcion no es generar contenido final, sino evaluar una peticion —descripcion de la tarea, imagen, fotogramas de video, audio y requisitos de salida— y asignar una puntuacion de calidad estimada a cada backend candidato, devolviendo el modelo recomendado y el ranking completo. El caso de uso canonico es el enrutado hacia backends de generacion 3D a partir de imagen o de modelado mecanico, aunque su vocabulario fijo de 32 identificadores de backend cubre varias familias de tareas.

Se construye como un fine-tune supervisado de Qwen3.5-2B (2B parametros, multimodal con codificador de vision) con un adaptador LoRA de rango 16 y cabezas de enrutado especificas (una cabeza de calidad y una proyeccion de audio) almacenadas en `router_heads.safetensors`. La inferencia usa BF16 en GPU CUDA compatible y FP32 en CPU, y el release completo ocupa aproximadamente 8,95 GB (tres shards del backbone, directorio `adapter/` y las cabezas).

Su relevancia actual es metodologica: propone sustituir heuristicas o enrutado manual entre backends por un clasificador-regresor ligero que estima calidad por candidato sin requerir credenciales ni ejecutar los backends. Los resultados publicados, no obstante, son muy ajustados frente a una linea base fija (78,054 frente a 77,933 de media macro en 31 grupos de benchmark), por lo que su valor practico debe validarse en cada despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B con codificador de vision) + adaptador LoRA rango 16 + cabezas de enrutado |
| Parametros totales | 2B (modelo base); parametros del adaptador LoRA y cabezas no disponibles por separado |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la model card indica BF16 en CUDA y FP32 en CPU |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | RedBird Community License 1.0 (`redbird-community-1.0`); backbone derivado de Qwen3.5-2B bajo Apache 2.0 |
| Formato de pesos | Safetensors (backbone en 3 shards, adaptador PEFT y `router_heads.safetensors`) |
| Tamano del repositorio | 8,9 GB (release completo ~8,95 GB) |
| Libreria | PEFT |
| Modelo base | Qwen/Qwen3.5-2B (relacion: finetune) |
| Descargas / likes | 0 descargas, 1 like en el momento de la consulta |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal de 2B parametros que incluye codificador de vision, procesador y tokenizador. Sobre ese backbone se aplica un fine-tune supervisado (SFT) almacenado en `backbone/`, y encima se entrena un adaptador LoRA de rango 16, concretamente el checkpoint de la epoca 1, paso 2.497, seleccionado por perdida de desarrollo. Las cabezas de enrutado (`router_heads.safetensors`) comprenden una cabeza de calidad y una proyeccion de audio. Para entradas largas, el enrutador promedia los logits por ventana ponderando por el numero de tokens de contenido original antes de ordenar los modelos elegibles.

El pipeline de inferencia (`redbird.py`, `redbird_inputs.py`) procesa texto, imagenes, fotogramas de video con marcas temporales en segundos y rutas de audio. El audio se codifica con LAION CLAP (`laion/clap-htsat-unfused`), que se descarga en la primera peticion de audio salvo que se indique una copia local; texto e imagen usan unicamente los ficheros del repositorio. La salida es un `selected_model` y un mapeo `scores` descendente con puntuaciones normalizadas 0-1, independientes entre si (no suman uno). El enrutado usa un vocabulario fijo de 32 identificadores de backend definidos en `router_config.json`, y `candidates.json` documenta los subconjuntos usados en cada benchmark. No se dispone de datos publicos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Enrutado de peticiones: estima una puntuacion de calidad normalizada (0-1) por cada backend elegible y devuelve el ranking ordenado.
- Evaluacion multimodal de la peticion: acepta texto de tarea, imagenes, fotogramas de video con timestamps y audio como contexto de decision.
- Respeto de contratos de salida: considera requisitos declarados como modalidad, tipo de tarea y formatos obligatorios (por ejemplo, `glb`) para filtrar candidatos.
- Enrutado especifico para 3D: preset `--3d` con siete backends de evaluacion (cinco generadores 3D y dos agentes de codigo con Blender).
- Gestion de entradas largas: promediado de logits por ventana ponderado por tokens de contenido original.
- Capacidades heredadas del backbone Qwen3.5-2B (comprension de texto e imagen en ingles y chino); las capacidades generativas del backbone no se exponen como funcion principal del modelo.
- Ejecucion sin dependencias externas: no requiere credenciales, endpoints ni servicios de ejecucion de los backends para calcular el ranking.
- Funcionamiento offline para texto e imagen; el audio requiere LAION CLAP local o descarga previa.

## Casos de uso

- Enrutado imagen a 3D en pipelines de contenido: dada una foto de producto, el modelo puntua backends como hunyuan3d-3.1, rodin-gen-2.5 o tripo-3.0-20250812 y selecciona el de mayor calidad esperada para generar la malla texturizada en formato glb; la aplicacion envia despues la peticion al backend elegido.
- Orquestacion de modelado mecanico: con el preset de MechBench-36, el modelo recomienda entre generadores 3D y agentes de codigo con Blender para tareas de modelado mecanico descritas en texto.
- Ahorro de coste en APIs de generacion: al resolver el ranking localmente sin invocar los backends, se evita gastar cuota en candidatos con baja puntuacion esperada y solo se llama al seleccionado.
- Enrutado con restricciones de formato: si el contrato de salida exige un formato concreto (por ejemplo, glb) o una modalidad especifica, el modelo ordena unicamente los backends capaces de cumplirlo.
- Investigacion en model routing: el checkpoint sirve como referencia reproducible para estudiar enrutado multimodal con un vocabulario fijo de 32 backends y comparar frente a lineas base fijas.
- Seleccion de backend para tareas con video o audio: el modelo incorpora fotogramas de video con marcas temporales y rutas de audio, lo que permite enrutar peticiones que dependen de contenido audiovisual en lugar de solo texto o imagen.
- Despliegue interno con coste cero de licencia: uso puramente interno exento segun las secciones 3 y 4 de la licencia, util para equipos que enrutan trafico propio entre backends.

## Benchmarks y rendimiento

Evaluacion publicada por el autor: cada decision se valora con la calidad registrada del backend seleccionado, frente a una linea base fija que elige el backend de mayor puntuacion en los ejemplos comunes de entrenamiento. Escala normalizada 0-100.

| Evaluacion | Inputs de test compartidos | RedB-v0.1-2B | Linea base fija |
|---|---:|---:|---:|
| Media macro de 31 grupos benchmark-metrica | 22.373 de 23.270 | 78,054 | 77,933 |
| P3D-Bench, imagen a 3D | 78 de 80 | 76,576 | 76,450 |
| MechBench-36, modelado mecanico | 7 de 7 | 88,836 | 88,836 |

Notas del autor: el panel comun solo incluye inputs con puntuaciones registradas para la linea base y los tres tamanos de enrutador evaluados; los grupos ponderan por igual, por lo que los grupos pequenos mueven apreciablemente la media. Excluyendo los 13 ejemplos de Terminal-Bench, el enrutador de 2B queda 0,303 puntos por debajo de la linea base en los 30 grupos restantes. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el release completo pesa ~8,95 GB, pero la model card especifica ejecucion en BF16 sobre CUDA compatibles y en FP32 sobre CPU, lo que sugiere un perfil de memoria en el entorno de los 4-5 GB en BF16 para un modelo de 2B, cifra no confirmada por el autor.
- GPU recomendadas: no disponibles; el autor solo indica "dispositivos CUDA compatibles" sin enumerar modelos concretos.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano de backbone (2B en BF16) es compatible con GPU de consumo de gama media-alta, pero no hay dato publicado que lo verifique.
- Opciones de despliegue: inferencia mediante Python con `redbird.py` y `redbird_inputs.py`, dependencias en `requirements.txt`, y descarga por Hugging Face (`hf download`) o ModelScope (`ms download`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: ~8,95 GB para el release completo; un snapshot parcial no es ejecutable y el backbone original de Qwen no sustituye a los pesos ajustados.
- Dependencia adicional en audio: LAION CLAP (`laion/clap-htsat-unfused`), descargado en la primera peticion de audio o cargado desde ruta local.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables directamente (enrutadores multimodales con vocabulario fijo de backends) en la informacion proporcionada. Como referencia indirecta, el propio autor compara frente a una linea base fija de seleccion por calidad media en entrenamiento y frente a otros dos tamanos de enrutador evaluados internamente, sin publicar sus especificaciones.

| Modelo | Parametros | Contexto | Resultado en media macro (0-100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedB-v0.1-2B | 2B (+LoRA rango 16) | No disponible | 78,054 | RedBird Community 1.0 | Hugging Face y ModelScope |
| Linea base fija (heuristica del autor) | No aplica | No disponible | 77,933 | No aplica | No aplica |
| Qwen3.5-2B (base) | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Margen de mejora minimo: la ventaja sobre la linea base fija es de 0,121 puntos en la media macro y de 0,126 en P3D-Bench, mientras que en MechBench-36 no hay diferencia (88,836 en ambos). Excluyendo Terminal-Bench, el enrutador queda 0,303 puntos por debajo de la linea base.
- Subconjuntos de evaluacion muy pequenos: P3D-Bench usa 78 de 80 inputs y MechBench-36 solo 7. El autor recomienda probar con peticiones y backends propios antes de desplegar.
- Vocabulario cerrado: solo reconoce los 32 identificadores de backend de `router_config.json`; los IDs son etiquetas de enrutado y pueden no coincidir con los nombres actuales de las APIs.
- Idiomas limitados: solo ingles y chino; el rendimiento fuera de esos idiomas no esta documentado.
- Riesgo de alucinacion en las puntuaciones: las notas de calidad son estimaciones normalizadas, no medidas reales del backend; el pipeline debe tratar `scores` como una prediccion, no como una garantia.
- Licencia con umbrales: el uso comercial gratuito exige mantenerse simultaneamente por debajo de 10.000 usuarios finales activos y 100.000 USD de ingresos relacionados por mes natural UTC, contando afiliados y despliegues derivados; superar cualquiera de los dos requiere acuerdo separado.
- Requisitos de distribucion: es necesario el release completo con los tres shards de `backbone/`, `adapter/` y `router_heads.safetensors`; el backbone original de Qwen no es un sustituto valido.
- Dependencia externa para audio: sin copia local de LAION CLAP, la primera peticion de audio requiere acceso a red para descargarlo.
- Terminos de terceros: los modelos y servicios externos a los que enruta mantienen sus propias condiciones, que deben revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/InfRec-Cardinal/RedBird-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Codificador de audio LAION CLAP: https://huggingface.co/laion/clap-htsat-unfused
- Licencia RedBird Community 1.0: fichero `LICENSE` en el repositorio (no se dispone de URL directa)
- Licencia Apache 2.0 del backbone Qwen: fichero `LICENSE-Qwen` en el repositorio
- Atribucion upstream y cambios: fichero `NOTICE` en el repositorio
- Ejemplos de umbrales y solicitudes de licencia comercial: fichero `COMMERCIAL.md` en el repositorio
- Lista de candidatos por benchmark: fichero `candidates.json` en el repositorio
