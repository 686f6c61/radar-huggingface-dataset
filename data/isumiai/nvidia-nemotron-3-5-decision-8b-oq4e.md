# IsumiAI/NVIDIA-Nemotron-3.5-Decision-8B-oQ4e

## Resumen

IsumiAI/NVIDIA-Nemotron-3.5-Decision-8B-oQ4e es una cuantizacion en formato oQ4e (4 bits, precision mixta) del checkpoint BF16 NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por IsumiAI en diciembre de 2026. El modelo base es un modelo de decision de NVIDIA de 8.000 millones de parametros basado en la arquitectura Ministral 3, disenado especificamente para asignar probabilidades a opciones candidatas en una unica pasada bidireccional hacia adelante por pregunta, en lugar de generar texto de forma autoregresiva.

La relevancia de esta publicacion radica en que permite ejecutar el modelo de decision en Apple Silicon mediante MLX, reduciendo el peso de 16,98 GB (BF16) a 5,09 GB (oQ4e) con una perdida media de probabilidad de solo 0,0081 y una coincidencia del 99,5 % en la eleccion respecto al BF16. El repositorio incluye un runner de Python (`run_decision.py`) que implementa la plantilla de decision de NVIDIA, lee cada pregunta por separado y devuelve una probabilidad por opcion.

El modelo esta orientado a tareas de clasificacion y enrutamiento (por ejemplo, asignar tickets de incidencia a operaciones), no a generacion de chat ni a servidores HTTP. La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 (transformer bidireccional para decision), segun tags `ministral3` |
| Parametros totales | 8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (las lecturas de validacion usaron entre 137 y 851 tokens) |
| Tipos de cuantizacion | oQ4e (4 bits, precision mixta oMLX); el repo base ofrece BF16 y oQ8e como referencia |
| Idiomas soportados | no disponible (la evaluacion local uso muestras en ingles: WinoGrande XL y BoolQ) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (libreria `mlx`), tamano del repo 5,1 GB |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-3.5-Decision-8B-BF16, un modelo de decision de 8B construido sobre la arquitectura Ministral 3 (tag `ministral3`). A diferencia de un modelo causal estandar, el modelo asigna probabilidades a opciones candidatas en una unica pasada bidireccional hacia adelante por pregunta. La model card advierte explicitamente que la generacion causal estandar cambia el patron de atencion y produce puntuaciones invalidas para esta tarea, por lo que debe usarse el runner incluido.

Esta version concreta es una cuantizacion realizada por IsumiAI con oMLX (precision mixta mejorada) a partir del checkpoint BF16 de NVIDIA. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada. La model card indica que se conservan los avisos originales y la licencia en los ficheros NOTICE y LICENSE, y que el codigo de modelo de Transformers incluido es solo de referencia: los tensores cuantizados requieren MLX.

## Capacidades

- Clasificacion y decision: asigna probabilidades a opciones candidatas nombradas en una unica pasada bidireccional por pregunta.
- Enrutamiento de tickets o incidencias: el ejemplo incluido en el repositorio enruta un ticket de caida a operaciones.
- Evaluacion de opciones binarias y de eleccion multiple: validado sobre WinoGrande XL y BoolQ (primeras 100 filas de cada uno).
- Soporte de plantilla de decision de NVIDIA con codigos de candidato y temperaturas por defecto de 1,0.
- No implementa generacion de chat, empaquetado de estado compartido ni servidor HTTP.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo esta disenado para una decision por pregunta).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe un estado (texto del ticket) y preguntas con opciones nombradas, y devuelve una probabilidad por opcion; es adecuado porque el runner incluido ya trae un ejemplo de enrutamiento de una incidencia a operaciones y porque la evaluacion bidireccional evita los sesgos de la generacion causal.
- Clasificacion de correos o solicitudes entrantes: se define una pregunta con las categorias candidatas y se elige la de mayor probabilidad; el formato de decision permite anadir o quitar opciones sin reentrenar.
- Moderacion de contenido con etiquetas discretas: se plantea una pregunta con opciones (permitir, revisar, bloquear) y se usa la probabilidad como puntuacion de confianza para umbrales configurables.
- Evaluacion de opciones en tareas de sentido comun o comprension lectora: el modelo se valido sobre WinoGrande XL y BoolQ, por lo que es adecuado para benchmarks de eleccion binaria o multiple en ingles.
- Despliegue local en Apple Silicon para prototipos: con 5,09 GB de pesos y 5,74 GB de pico en MLX, cabe en un Mac con M5 Ultra y permite iterar sin GPU dedicada; el runner funciona con Python 3.12.
- Seleccion de respuesta en pipelines de anotacion: dado un estado y varias preguntas, el runner lee cada pregunta por separado y devuelve probabilidades que pueden agregarse para revision humana.
- Comparacion de cuantizaciones en produccion: el repositorio incluye datos de BF16, oQ4e y oQ8e (tamano, pico de memoria, latencia, aciertos y diferencia media de probabilidad) utiles para decidir el compromiso memoria/precision.

## Benchmarks y rendimiento

La model card incluye una comparativa local de cuantizaciones sobre las primeras 100 filas de validacion de WinoGrande XL y BoolQ (200 preguntas en total), en M5 Ultra, batch size 1, con lecturas de 137 a 851 tokens:

| Pesos | Tamano (GB) | Pico MLX (GB) | Mediana ms | Lecturas/s | Aciertos | Misma eleccion que BF16 | Diferencia media abs. de probabilidad |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 16,98 | 17,55 | 47,7 | 19,1 | 183/200 | 200/200 | 0 |
| oQ4e | 5,09 | 5,74 | 30,5 | 27,6 | 184/200 | 199/200 | 0,0081 |
| oQ8e | 9,02 | 9,66 | 30,4 | 27,5 | 183/200 | 200/200 | 0,0015 |

Notas de la model card: los tiempos son medianas de tres ejecuciones en caliente, excluyendo carga del modelo y tokenizacion; el pico de memoria cuenta solo asignaciones de MLX; el BF16 se evaluo con la misma ruta MLX. Una comprobacion puntual de 20 preguntas contra la implementacion PyTorch BF16 upstream coincidio en las 20 elecciones. La propia model card advierte que esta muestra pequena de eleccion binaria en ingles no permite establecer una mejora de precision ni predecir rendimiento en contexto largo. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/pico de memoria en MLX: 5,74 GB para oQ4e; 9,66 GB para oQ8e; 17,55 GB para BF16 (medidos en M5 Ultra, solo asignaciones MLX).
- GPU recomendadas: Apple Silicon (probado en M5 Ultra); no hay datos de GPU NVIDIA o AMD en la informacion disponible.
- Cabe en consumer GPU: no disponible para GPU de consumo; en Apple Silicon cabe en equipos con al menos ~6 GB de memoria unificada disponible para MLX.
- Opciones de despliegue: MLX con el runner incluido (`run_decision.py`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y los tensores cuantizados requieren MLX.
- Latencia y throughput: mediana de 30,5 ms por lectura y 27,6 lecturas/s para oQ4e en M5 Ultra, batch size 1 (excluyendo carga y tokenizacion).
- Requisitos de software: Python 3.12, `huggingface_hub`, y las dependencias de `requirements.txt` del repositorio.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con las otras cuantizaciones del mismo modelo base:

| Modelo | Parametros | Contexto | Rendimiento (200 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8B | no disponible | 183/200 aciertos, 47,7 ms/lectura | openmdw-1.1 | checkpoint upstream en HF |
| NVIDIA-Nemotron-3.5-Decision-8B-oQ8e | 8B | no disponible | 183/200 aciertos, 30,4 ms/lectura | openmdw-1.1 | incluido como referencia en la comparativa |
| NVIDIA-Nemotron-3.5-Decision-8B-oQ4e (este) | 8B | no disponible | 184/200 aciertos, 30,5 ms/lectura | openmdw-1.1 | este repositorio |

No se dispone de datos de modelos alternativos de la misma categoria (otros modelos de decision de 8B) en la informacion proporcionada.

## Limitaciones y advertencias

- La generacion causal estandar produce puntuaciones invalidas para esta tarea; es obligatorio usar el runner incluido con la plantilla de decision de NVIDIA.
- La evaluacion local se limita a 200 preguntas de eleccion binaria en ingles (WinoGrande XL y BoolQ); no permite predecir precision en otros dominios ni en contexto largo.
- No se implementa generacion de chat, empaquetado de estado compartido ni servidor HTTP.
- Los tensores cuantizados requieren MLX; no son utilizables con runtimes que no soporten este formato.
- El recuento de parametros (8B) procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Idiomas soportados no disponibles; el modelo puede tener sesgos propios del modelo base, no documentados en la informacion disponible.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de puntuacion de opciones, pero no hay datos sobre calibracion fuera de la muestra evaluada.
- Licencia OpenMDW 1.1: deben revisarse las condiciones para uso comercial y los avisos conservados en NOTICE y LICENSE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (diciembre de 2026) sin validacion externa conocida.
- La model card recomienda revisar los ficheros Python incluidos antes de ejecutarlos en un entorno virtual nuevo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsumiAI/NVIDIA-Nemotron-3.5-Decision-8B-oQ4e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Revision concreta del checkpoint base citada en la model card: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/23d5cfcfa6df559b92b1d4be81c7d980055f829e
- Dataset WinoGrande XL: https://huggingface.co/datasets/allenai/winogrande
- Dataset BoolQ: https://huggingface.co/datasets/google/boolq
