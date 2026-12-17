# IsumiAI/NVIDIA-Nemotron-3.5-Decision-8B-oQ8e

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-oQ8e es una cuantizacion en formato oQ8e (mixed-precision de 8 bits desarrollada por oMLX) del checkpoint BF16 nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por el usuario IsumiAI. El modelo base pertenece a la familia Nemotron 3.5 de NVIDIA y esta especializado en tareas de decision y clasificacion: en lugar de generar texto de forma causal, asigna probabilidades a un conjunto de opciones suministradas para una pregunta dada mediante un unico paso forward bidireccional.

La relevancia de esta ficha radica en que el checkpoint cuantizado reduce el peso en disco de 16,98 GB (BF16) a 9,02 GB, con una diferencia media absoluta de probabilidad de solo 0,0015 respecto al original y una coincidencia del 100 % en la eleccion entre las 200 muestras evaluadas. El modelo esta orientado a ejecucion local en Apple Silicon mediante MLX y la libreria oMLX, e incluye un runner de Python (`run_decision.py`) para puntuar opciones.

La arquitectura subyacente se etiqueta como `ministral3` en los metadatos de Hugging Face, con codigo personalizado (`custom_code`) y pesos en safetensors. La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `ministral3`, `custom_code`); inferencia bidireccional para decision |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8e (8 bits, mixed-precision oMLX); el modelo base esta en BF16 y existe tambien una variante oQ4e |
| Idiomas soportados | No disponibles (la evaluacion local usa WinoGrande XL y BoolQ, ambos en ingles) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (requiere MLX para los tensores cuantizados) |
| Libreria | mlx |
| Tamano del repo | 9,0 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 |

## Arquitectura y entrenamiento

El checkpoint es una conversion del modelo BF16 de NVIDIA a oQ8e, un esquema de cuantizacion de precision mixta mejorada de oMLX que asigna 8 bits a los tensores con mayor impacto y precision reducida al resto. La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO); solo indica la etiqueta `ministral3` y que el codigo de modelo de Transformers se incluye como referencia, mientras que los tensores cuantizados requieren MLX.

La innovacion tecnica clave de este checkpoint es el modo de inferencia: el modelo puntua opciones mediante un unico paso forward bidireccional por pregunta, usando la plantilla de decision de NVIDIA y codigos de candidato. La model card advierte explicitamente de que la generacion causal estandar cambia el patron de atencion y produce puntuaciones invalidas para esta tarea. El runner incluido lee cada pregunta por separado y devuelve una probabilidad por opcion, con temperatura por defecto de 1,0. No implementa empaquetado de estado compartido, generacion de chat ni servidor HTTP.

## Capacidades

- Clasificacion y decision: asigna probabilidades a opciones nombradas para una pregunta, en un solo paso forward bidireccional.
- Puntuacion de opciones multiples: devuelve una probabilidad por candidato, util para ranking y seleccion.
- Razonamiento de opcion multiple en ingles: evaluado en WinoGrande XL y BoolQ (183/200 aciertos en la muestra local).
- Ejecucion local en Apple Silicon mediante MLX y oMLX.
- No soporta generacion de chat ni generacion causal valida para la tarea de decision (segun la model card).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la evaluacion es solo en ingles.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo incluido en el repositorio enruta un ticket de incidencia a operaciones. El modelo recibe un estado y preguntas con opciones nombradas y devuelve la probabilidad de cada opcion, lo que permite elegir la cola o el equipo con un umbral de confianza configurable.
- Clasificacion de textos cortos en pipelines locales: con 137-851 tokens por lectura y 27,5 lecturas por segundo en M5 Ultra, es adecuado para clasificar correos, formularios o reseñas en lotes sobre un portatil Apple Silicon sin GPU dedicada.
- Filtrado y moderacion de contenido: puntuar categorias predefinidas (permitido, revisar, bloquear) como opciones de una pregunta, aprovechando la salida probabilistica para fijar umbrales de escalado.
- Seleccion de respuesta en sistemas de QA: dado un contexto y varias respuestas candidatas, puntuar cada una y elegir la de mayor probabilidad, como en la evaluacion con BoolQ.
- Desambiguacion de entidades y correferencia: tareas de eleccion binaria o multiple como WinoGrande, donde el modelo decide entre dos interpretaciones de una frase.
- Triage en aplicaciones de salud o seguros: clasificar solicitudes en categorias de prioridad con opciones nombradas, usando la probabilidad como medida de incertidumbre para derivar casos ambiguos a revision humana.
- Evaluacion offline de decisiones en edge: al caber en 9,66 GB de memoria MLX pico, puede ejecutarse en un Mac con 16 GB o mas para prototipos y pruebas de concepto sin depender de la nube.

## Benchmarks y rendimiento

La model card incluye una comparativa local de las tres variantes de pesos sobre las primeras 100 filas de validacion de WinoGrande XL y BoolQ (200 preguntas en total, 137-851 tokens por lectura, batch size 1, M5 Ultra, medianas de tres ejecuciones en caliente, excluyendo carga y tokenizacion):

| Pesos | Tamano (GB) | Pico MLX (GB) | Mediana (ms) | Lecturas/s | Aciertos | Misma eleccion que BF16 | Diferencia media absoluta de probabilidad |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 16,98 | 17,55 | 47,7 | 19,1 | 183/200 | 200/200 | 0 |
| oQ4e | 5,09 | 5,74 | 30,5 | 27,6 | 184/200 | 199/200 | 0,0081 |
| oQ8e | 9,02 | 9,66 | 30,4 | 27,5 | 183/200 | 200/200 | 0,0015 |

Ademas, una comprobacion puntual de 20 preguntas contra la implementacion PyTorch BF16 original coincidio en las 20 elecciones. La propia model card advierte de que esta muestra pequena en ingles no permite establecer una mejora de precision ni predecir el rendimiento en contexto largo.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 9,66 GB de pico en MLX para oQ8e (9,02 GB de pesos); 5,74 GB para oQ4e; 17,55 GB para BF16.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M5 Ultra es la plataforma de prueba); no se documentan GPUs NVIDIA.
- Cabe en consumer GPU: no hay datos para GPUs NVIDIA; en Apple Silicon cabe en equipos con 16 GB o mas de memoria unificada para oQ8e, y en 8-12 GB para oQ4e.
- Opciones de despliegue: MLX y oMLX con el runner incluido (`run_decision.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y los tensores cuantizados requieren MLX.
- Latencia y throughput: mediana de 30,4 ms y 27,5 lecturas/s con oQ8e en M5 Ultra, batch size 1, excluyendo carga y tokenizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en muestra local | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-oQ8e (este) | No disponible | No disponible | 183/200; 30,4 ms; 9,66 GB pico | openmdw-1.1 | Hugging Face, MLX |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | No disponible | No disponible | 183/200; 47,7 ms; 17,55 GB pico | openmdw-1.1 | Hugging Face, PyTorch/Transformers |
| NVIDIA-Nemotron-3.5-Decision-8B-oQ4e | No disponible | No disponible | 184/200; 30,5 ms; 5,74 GB pico | openmdw-1.1 | Hugging Face, MLX |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria (decision/clasificacion con puntuacion de opciones).

## Limitaciones y advertencias

- La generacion causal estandar produce puntuaciones invalidas para la tarea de decision: es obligatorio usar el runner MLX incluido o replicar el paso forward bidireccional.
- Los tensores cuantizados requieren MLX; no son utilizables directamente con PyTorch/Transformers.
- El runner no implementa empaquetado de estado compartido, generacion de chat ni servidor HTTP.
- La evaluacion se limita a 200 preguntas en ingles (WinoGrande XL y BoolQ); no hay evidencia de rendimiento en contexto largo ni en otros idiomas.
- La model card no documenta sesgos, riesgo de alucinacion ni datos de entrenamiento; se remite a la model card del modelo base de NVIDIA.
- Licencia OpenMDW 1.1: deben revisarse los terminos concretos para uso comercial y redistribucion; los avisos y la licencia originales se conservan en NOTICE y LICENSE.
- El recuento de parametros del Hub no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face (checkpoint oQ8e): https://huggingface.co/IsumiAI/NVIDIA-Nemotron-3.5-Decision-8B-oQ8e
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Revision concreta del checkpoint base citada en la model card: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/23d5cfcfa6df559b92b1d4be81c7d980055f829e
- Dataset WinoGrande XL: https://huggingface.co/datasets/allenai/winogrande
- Dataset BoolQ: https://huggingface.co/datasets/google/boolq
