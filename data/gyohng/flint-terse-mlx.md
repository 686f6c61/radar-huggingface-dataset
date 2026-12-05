# gyohng/flint-terse-mlx

## Resumen

Flint Terse (MLX) es un ajuste fino del modelo Flint de Recursive, publicado por el usuario gyohng, orientado a reducir drásticamente el numero de tokens de razonamiento que el modelo genera dentro de las etiquetas think sin degradar la calidad de las respuestas finales. El modelo base es RecursiveSI/flint-int4, una arquitectura MoE cuantizada a int4, y este ajuste incorpora un adaptador LoRA fusionado que reescribe las proyecciones de atencion, el experto compartido, las dos MLP densas y las down-projections de los expertos enrutados de las ultimas 16 capas MoE. El resultado es un modelo completo de 30,6 GB listo para ejecutarse en Apple Silicon mediante MLX y LM Studio.

La propuesta de valor es concreta: mantener la precision en codigo dentro del ruido estadistico del modelo base (101,3 frente a 102,3 sobre 110 tareas) mientras se reduce el pensamiento un 72% en codigo, un 84% en matematicas y un 87% en prosa y chat. Esto se traduce en latencia menor, menor consumo de tokens de salida y respuestas mas directas, algo relevante para despliegues interactivos y para entornos con coste por token.

El modelo se distribuye bajo licencia Apache-2.0, la misma que Flint, y esta pensado para usuarios de macOS con chip Apple Silicon que quieran cargarlo directamente en LM Studio o mediante mlx-lm sin dependencias adicionales. Existe una variante GGUF para llama.cpp y una version mas agresiva llamada flint-terse-minimalist.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Flint), ajuste fino LoRA fusionado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (base) con tensores seleccionados en bfloat16; adaptadores LoRA en FP32 durante entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors empaquetados como palabras uint32, embeddings de 8 bits); variante GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo parte de RecursiveSI/flint-int4, un transformer con mezcla de expertos (MoE) que incluye un experto compartido, dos MLP densas y expertos enrutados. El ajuste fino se realizo directamente sobre los coeficientes int4 del modelo base mediante LoRA de rango 32 en FP32 aplicado a la atencion, al experto compartido y a las MLP densas, mas LoRA de rango 8 en las down-projections de los expertos enrutados de las ultimas 16 capas MoE. Los tensores modificados se almacenan sin cuantizar en bfloat16, el dtype nativo del modelo, porque recuantizarlos a 4 bits con mlx_lm.fuse eliminaria la mayor parte del ajuste. El resto de tensores conserva el int4 original del base.

El entrenamiento combino una fase supervisada breve para ensenar pensamiento conciso en prosa y chat, seguida de aprendizaje por refuerzo en el que una respuesta solo obtenia recompensa si superaba sus tests, con penalizacion creciente cuanto mas largo era el razonamiento. En flint-terse la penalizacion solo se aplicaba al superar un cuarto del pensamiento del modelo base en cada tarea, de modo que los problemas dificiles conservan margen para razonar; flint-terse-minimalist, en cambio, se entreno con un presupuesto fijo. Una etapa final sobre chats cortos y conversaciones multi-turno mantiene el pensamiento breve en el uso cotidiano. El template de chat es el de Flint, sin la sustitucion de caracteres nulos que el motor de plantillas de LM Studio no soporta, y omite mensajes de sistema vacios.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito dentro de etiquetas think, pero con una verbosidad de razonamiento muy reducida.
- Generacion de codigo con precision practicamente identica al modelo base (101,3 frente a 102,3 sobre 110 tareas).
- Razonamiento matematico, con mejora observada en la evaluacion (108,7 frente a 103,3 sobre 120 tareas).
- Conversacion multi-turno y chat cotidiano con pensamiento breve.
- Redaccion de prosa y respuestas directas con un 87% menos de tokens de razonamiento.
- Compatibilidad con servidor OpenAI mediante mlx_lm.server.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local sobre Apple Silicon: el modelo puede cargarse en LM Studio o mlx-lm y resolver tareas de codigo con calidad casi identica al base, pero generando un 72% menos de tokens de pensamiento, lo que reduce la latencia percibida en el editor.
- Chat interactivo de baja latencia: al recortar el razonamiento un 87% en conversacion, las respuestas llegan antes y consumen menos tokens de salida, adecuado para interfaces de chat en tiempo real.
- Razonamiento matematico asistido: con una puntuacion de 108,7 sobre 120 tareas y un 84% menos de pensamiento, es util para resolver problemas paso a paso en cuadernos o herramientas de analisis sin largas cadenas de razonamiento.
- Despliegue en portatiles Mac con memoria unificada: al ser un paquete MLX completo de 30,6 GB, se puede ejecutar sin instalar runtimes adicionales, lo que simplifica prototipos y demos en equipos de desarrollo.
- Servidor compatible con OpenAI para integracion en aplicaciones: mlx_lm.server expone una API compatible que permite conectar el modelo a frameworks existentes sin adaptadores propios.
- Generacion de documentacion tecnica y prosa: la reduccion del 87% de pensamiento en prosa y chat permite redactar textos y resumenes con respuestas completas y directas, sin cadenas de razonamiento innecesarias.
- Evaluacion comparativa de estrategias de pensamiento: al existir variantes terse y minimalist, sirve para medir el compromiso entre precision y coste de razonamiento en pipelines de investigacion.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el base int4 con el adaptador en llama.cpp, media de tres semillas con una muestra por tarea (temperatura 1, top-p 0,95, top-k 20). La reduccion de pensamiento es relativa al base en las mismas tareas.

| Modelo | Codigo (110 tareas) | Matematicas (120 tareas) | Menos pensamiento: codigo | matematicas | prosa y chat |
|---|---:|---:|---:|---:|---:|
| Flint int4 (base) | 102,3 | 103,3 | — | — | — |
| flint-terse | 101,3 | 108,7 | 72% | 84% | 87% |
| flint-terse-minimalist | 92,3 | 107,7 | 83% | 85% | 93% |

Ademas, el autor indica que frente a llama.cpp ejecutando el adaptador GGUF sobre el GGUF int4, el modelo elige el mismo token superior en el 97% de 256 posiciones (media de |Δlogp| de 0,06).

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 30,6 GB, por lo que se necesita al menos esa cantidad de memoria disponible para cargar los pesos completos; en Apple Silicon se emplea memoria unificada.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el modelo esta empaquetado para MLX y no para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 32 GB o mas de memoria unificada; en GPUs NVIDIA no es el formato objetivo, aunque existe la variante GGUF para llama.cpp.
- Opciones de despliegue: LM Studio (motor MLX), mlx-lm (generate y server compatible con OpenAI), y la variante GGUF mediante llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la reduccion de tokens de pensamiento (72-87%) implica menor tiempo de generacion, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint-terse (este) | no disponible | no disponible | Codigo 101,3/110; matematicas 108,7/120; 72-87% menos pensamiento | Apache-2.0 | MLX y GGUF |
| Flint int4 (base) | no disponible | no disponible | Codigo 102,3/110; matematicas 103,3/120 | Apache-2.0 | MLX y GGUF |
| flint-terse-minimalist | no disponible | no disponible | Codigo 92,3/110; matematicas 107,7/120; 83-93% menos pensamiento | Apache-2.0 | MLX y GGUF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- En conversaciones, aproximadamente el 3% de las respuestas de flint-terse incluyen una etiqueta de cierre de pensamiento suelta, lo que puede requerir post-procesado.
- El modelo esta empaquetado especificamente para MLX; no es directamente utilizable en GPUs NVIDIA sin recurrir a la variante GGUF.
- Los pesos modificados se guardan en bfloat16 sin cuantizar; recuantizarlos a 4 bits con mlx_lm.fuse degradaria el ajuste fino.
- El template de chat omite la sustitucion de caracteres nulos y los mensajes de sistema vacios, lo que puede afectar a integraciones que dependan de ese comportamiento.
- No se publican datos sobre sesgos, idiomas soportados ni riesgo de alucinacion; se recomienda evaluacion propia antes de uso en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias adicionales sobre el ajuste fino.
- La informacion sobre parametros totales, contexto y capacidades de tool calling o agentes no esta disponible, lo que limita la planificacion de despliegues avanzados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyohng/flint-terse-mlx
- Modelo base: https://huggingface.co/RecursiveSI/flint-int4
- Modelo Flint original: https://huggingface.co/RecursiveSI/flint
- Variante GGUF: https://huggingface.co/gyohng/flint-terse
- Variante minimalist MLX: https://huggingface.co/gyohng/flint-terse-minimalist-mlx
- Adaptadores LoRA sin fusionar: https://huggingface.co/gyohng/flint-terse-lora
- Repositorio de codigo y reproduccion: https://github.com/gyohng/flint-terse
