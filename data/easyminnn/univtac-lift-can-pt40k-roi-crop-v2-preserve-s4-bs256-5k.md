# easyminnn/univtac-lift-can-pt40k-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

El repositorio `easyminnn/univtac-lift-can-pt40k-roi-crop-v2-preserve-s4-bs256-5k` contiene los pesos finales de una política de aprendizaje por refuerzo (RL) entrenada con el framework Cosmos, según se deduce del nombre del checkpoint y de la información de la model card. No se trata de un modelo de lenguaje generativo, sino de un checkpoint de política (policy weights) para una tarea de manipulación robótica, concretamente una tarea de "lift can" (levantar una lata) con entrada táctil, a juzgar por los identificadores `univtac` y `tactile-wam` presentes en las rutas y el nombre del run.

El artefacto publicado son únicamente los pesos EMA finales de la política en formato bf16 y torch DCP (Distributed Checkpoint), correspondientes a la iteración 5000 (`iter_000005000`). No incluye estado del optimizador ni código de inferencia empaquetado, y el autor referencia el repositorio `github.com/jiminlx/cosmos-framework` (rama `alin-dev`, commit `b903e790...`) como código necesario para ejecutarlo.

La relevancia de este repositorio es limitada para el público general: es un checkpoint de investigación de 32 GB, sin descargas ni likes, sin licencia declarada ni idiomas especificados, y sin model card descriptiva más allá de metadatos de entrenamiento. No debe confundirse con un LLM ni usarse como tal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con Cosmos framework; no se detalla la topología) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), precisión bf16 |
| Tamaño del repositorio | 32,0 GB |
| Iteración del checkpoint | iter_000005000 |
| Estado incluido | solo pesos EMA finales de la política (sin estado del optimizador) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Los metadatos indican que se trata de una política entrenada dentro del framework Cosmos (repositorio `jiminlx/cosmos-framework`, rama `alin-dev`), en un workspace denominado `cosmos-framework-univtac-bs256-20261211`. El identificador del run (`univtac_lift_can_pt40k_roi_crop_v2_preserve_s4_bs256_5k`) sugiere: entrenamiento táctil unificado (`univtac`), tarea de levantar una lata (`lift_can`), preentrenamiento con 40k pasos (`pt40k`), recorte ROI versión 2 (`roi_crop_v2`), preservación de algo con factor 4 (`preserve_s4`), batch size 256 (`bs256`) y 5000 iteraciones de la fase final (`5k`).

El checkpoint corresponde a los pesos EMA finales escritos por el componente `FinalEMAWeights`, lo que implica que durante el entrenamiento se mantuvo una media móvil exponencial de los parámetros y se publicó esa versión promediada, práctica habitual para estabilizar políticas de RL. No se especifican el número de tokens, la composición del dataset, ni si hubo RLHF o DPO; en el contexto de robótica y RL, esos términos no aplican directamente. La configuración exacta de entrenamiento está en `config.yaml` y el comando de lanzamiento en `launch_info.yaml`, ambos referenciados pero no incluidos en la información proporcionada.

## Capacidades

- Ejecución de una política de control para la tarea específica de levantar una lata (`lift_can`), presumiblemente en un entorno simulado o real con señal táctil.
- Procesamiento de observaciones táctiles y posiblemente visuales (el identificador `roi_crop` sugiere recorte de región de interés en imágenes).
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no hace código ni matemáticas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplicable.
- No se documentan modos especiales (thinking, visión general, audio) más allá del posible uso de visión para el recorte ROI.

## Casos de uso

- Investigación en robótica de manipulación: reproducir el entrenamiento y evaluar la política `lift_can` en un simulador compatible con el framework Cosmos, usando los pesos EMA como punto de partida o referencia.
- Comparación de políticas táctiles: servir como baseline entrenado con 5000 iteraciones para contrastar con nuevas variantes (por ejemplo, sin recorte ROI o con distinto batch size).
- Estudio de EMA en RL: analizar el efecto de publicar pesos EMA frente a pesos crudos en tareas de manipulación, dado que el checkpoint documenta explícitamente que son pesos EMA finales.
- Fine-tuning sobre la política: reutilizar los pesos bf16 como inicialización para tareas relacionadas de levantamiento de objetos, siempre que se disponga del código del framework y de la configuración.
- Reproducibilidad de experimentos: el commit exacto del framework y las rutas del run permiten a un equipo reconstruir el pipeline de entrenamiento y verificar resultados.
- Docencia o demostración de pipelines de RL robótico: ilustrar el flujo completo desde `config.yaml` y `launch_info.yaml` hasta un checkpoint DCP consumible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 32 GB en bf16, por lo que cargar los pesos completos requiere al menos ~32 GB de memoria, presumiblemente en GPU para inferencia práctica.
- GPU recomendadas: no disponible; por el tamaño del checkpoint, una GPU de 40 GB o más (A100 40GB, A100 80GB, H100) sería el mínimo razonable para cargar los pesos completos en bf16.
- ¿Cabe en GPU de consumo? No de forma directa con los pesos completos en bf16 en tarjetas de 24 GB o menos; requeriría conversión o particionado no documentado.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de checkpoint). El código necesario es el repositorio `cosmos-framework` en el commit indicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros checkpoints comparables de la misma tarea, tamaño o framework con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: cualquier uso como LLM, chatbot o generador de texto es inadecuado y fallará.
- Licencia no declarada: no se puede asumir permiso para uso comercial; contactar con el autor antes de cualquier explotación.
- Sin model card descriptiva: faltan arquitectura, datos de entrenamiento, métricas y limitaciones, lo que impide evaluar su calidad de forma independiente.
- Checkpoint de investigación sin descargas ni validación comunitaria: riesgo alto de que no sea reproducible fuera del entorno original (rutas absolutas a NAVER DDN, workspace concreto).
- Solo contiene pesos EMA finales: no hay estado del optimizador, por lo que no se puede reanudar el entrenamiento tal cual.
- Dependencia estricta del código en un commit concreto de una rama de desarrollo (`alin-dev`), lo que puede romper la compatibilidad con versiones posteriores del framework.
- Posibles sesgos y alucinaciones no aplican en el sentido de LLM, pero la política puede fallar fuera de la distribución de entrenamiento (objetos, iluminación, sensores distintos).
- Tamaño de 32 GB: coste de almacenamiento y de transferencia considerable para un artefacto sin documentación de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-lift-can-pt40k-roi-crop-v2-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
