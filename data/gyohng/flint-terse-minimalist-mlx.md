# gyohng/flint-terse-minimalist-mlx

## Resumen

Flint Terse Minimalist (MLX) es un ajuste fino del modelo Flint de Recursive, publicado por el usuario gyohng, orientado a reducir de forma drástica la longitud del razonamiento interno del modelo sin sacrificar en exceso la calidad de las respuestas finales. Se distribuye como un modelo MLX completo para Apple Silicon, listo para cargar en LM Studio o con mlx-lm, y deriva del checkpoint cuantizado a int4 `RecursiveSI/flint-int4`, sobre el que se ha fusionado un adaptador LoRA entrenado mediante aprendizaje por refuerzo.

La propuesta central es el "pensamiento taquigráfico": el modelo sigue emitiendo etiquetas think y razonando antes de responder, pero lo hace con una verbosidad mucho menor. Según la model card, reduce el pensamiento un 83 % en tareas de código, un 85 % en matemáticas y un 93 % en prosa y conversación respecto al modelo base, a costa de perder unas 10 tareas de código sobre 110 (92,3 frente a 102,3 del base). Es relevante para despliegues en local donde el coste por token de razonamiento y la latencia importan, especialmente en hardware Apple.

El repositorio ocupa 30,6 GB y combina tensores int4 originales del base con los tensores reescritos por el LoRA almacenados en bfloat16 sin recuantizar, para no perder la señal del ajuste. La licencia es Apache-2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con experto compartido y MLPs densas; pesos empaquetados en formato MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (base) con tensores del ajuste en bfloat16; embeddings a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (uint32 empaquetado, safetensors); adaptadores LoRA separados en GGUF y MLX |

## Arquitectura y entrenamiento

El modelo parte de `RecursiveSI/flint-int4`, un transformer de tipo mezcla de expertos que incluye un experto compartido, dos MLPs densas y capas MoE enrutadas. El ajuste se aplicó directamente sobre los coeficientes int4 del base mediante LoRA de rango 32 en FP32 sobre atención, experto compartido y MLPs densas, más LoRA de rango 8 sobre las proyecciones down de los expertos enrutados en las últimas 16 capas MoE. Tras la fusión, esos tensores se guardan en bfloat16 sin recuantizar, porque recuantizar a 4 bits (como hace `mlx_lm.fuse`) eliminaría la mayor parte del ajuste.

El entrenamiento combina una fase supervisada breve para enseñar pensamiento taquigráfico en prosa y chat, y una fase de aprendizaje por refuerzo en la que una respuesta solo obtiene recompensa si supera sus tests, con penalización creciente según la longitud del razonamiento. En flint-terse la penalización solo se aplicaba por encima de un cuarto del pensamiento del base en cada tarea; en flint-terse-minimalist se impuso un presupuesto fijo, lo que explica su mayor reducción y su mayor pérdida en código. Una pasada final sobre chats cortos y conversaciones multi-turno mantiene el pensamiento breve en el uso cotidiano.

## Capacidades

- Generación de texto conversacional y multi-turno con razonamiento interno previo a la respuesta final.
- Razonamiento matemático, con resultados cercanos al base (107,7 frente a 103,3 en el conjunto de 120 tareas).
- Generación de código, con una ligera merma respecto al base (92,3 frente a 102,3 sobre 110 tareas).
- Modo de pensamiento taquigráfico: emite etiquetas think con contenido abreviado antes de la respuesta.
- Respuestas finales completas pese a la brevedad del razonamiento.
- Compatibilidad con LM Studio y servidor compatible con OpenAI vía `mlx_lm.server`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente de código en local sobre Mac: el modelo puede generar y revisar funciones con un razonamiento interno mucho más corto, lo que reduce la latencia en flujos de autocompletado o revisión dentro de editores y terminales en Apple Silicon.
- Chat de soporte y atención al cliente: la reducción del 93 % en pensamiento para prosa y conversación lo hace adecuado para respuestas rápidas en conversaciones multi-turno, siempre que el contexto disponible sea suficiente para el histórico.
- Prototipado de agentes con mlx-lm: al exponer un servidor compatible con OpenAI, se puede integrar en pipelines de agentes que necesiten varias llamadas encadenadas con bajo coste de razonamiento por paso.
- Razonamiento matemático asistido: útil en herramientas de resolución de problemas paso a paso donde se prioriza la respuesta final y se tolera un razonamiento abreviado.
- Despliegue en estaciones de trabajo Apple: al ser un modelo MLX completo, permite inferencia local sin GPU dedicada, útil en entornos con requisitos de privacidad de datos.
- Evaluación comparativa de técnicas de reducción de razonamiento: sirve como referencia para estudiar el equilibrio entre longitud de pensamiento y precisión en código y matemáticas.
- Generación de documentación técnica y resúmenes: la brevedad del razonamiento y las respuestas completas encajan en tareas de redacción donde el coste por token importa.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre el base int4 con el adaptador en llama.cpp, media de tres semillas, una muestra por tarea, temperatura 1, top-p 0,95 y top-k 20.

| Modelo | Código (110 tareas) | Matemáticas (120 tareas) | Menos pensamiento: código | matemáticas | prosa y chat |
|---|---:|---:|---:|---:|---:|
| Flint int4 (base) | 102,3 | 103,3 | — | — | — |
| flint-terse | 101,3 | 108,7 | 72 % | 84 % | 87 % |
| flint-terse-minimalist | 92,3 | 107,7 | 83 % | 85 % | 93 % |

La model card indica además que, frente a llama.cpp ejecutando el adaptador GGUF sobre el GGUF int4, el modelo MLX elige el mismo token superior en el 95,8 % de 256 posiciones, con una diferencia media de log-probabilidad de 0,0506. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 30,6 GB, por lo que se necesita al menos ese espacio libre en disco y una cantidad de memoria unificada comparable para cargarlo completo.
- Diseñado para Apple Silicon; requiere hardware Apple con memoria unificada suficiente (orientativamente 32 GB o más para cargar el modelo completo con margen).
- GPU NVIDIA (A100, H100, RTX 4090): no es el objetivo del formato MLX; para CUDA conviene usar la versión GGUF o los adaptadores LoRA en llama.cpp.
- Cabe en GPU de consumo solo a través de la variante GGUF cuantizada y con llama.cpp, no con el paquete MLX.
- Opciones de despliegue: LM Studio (motor MLX), `mlx_lm.generate`, `mlx_lm.server` (API compatible con OpenAI) y llama.cpp con el adaptador GGUF sobre el GGUF int4.
- Latencia y throughput: no disponibles; la reducción de tokens de pensamiento (83-93 %) implica menor coste de decodificación que el base en las mismas tareas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Código (110) | Matemáticas (120) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flint-terse-minimalist (MLX) | no disponible | no disponible | 92,3 | 107,7 | Apache-2.0 | MLX y GGUF |
| flint-terse | no disponible | no disponible | 101,3 | 108,7 | Apache-2.0 | MLX y GGUF |
| Flint int4 (base) | no disponible | no disponible | 102,3 | 103,3 | Apache-2.0 | Repositorio base de Recursive |

La comparativa se limita a las variantes de la misma familia Flint, ya que la información disponible no incluye datos de modelos de otros autores con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Pérdida de precisión en código: aproximadamente 10 tareas menos que el base sobre 110, por lo que no es la opción recomendada si la exactitud en programación es crítica; para ese caso la model card sugiere flint-terse.
- El razonamiento abreviado puede omitir pasos intermedios útiles en problemas complejos, lo que dificulta la depuración del proceso de respuesta.
- En torno al 3 % de las respuestas de chat de flint-terse contienen una etiqueta think de cierre suelta; la model card no cuantifica este extremo para la variante minimalist.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente con razonamiento reducido.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento adecuado fuera del inglés.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con documentos largos.
- Formato MLX específico de Apple Silicon; el uso en CUDA requiere la variante GGUF o los adaptadores LoRA.
- Licencia Apache-2.0 sin condiciones adicionales, apta para uso comercial, pero conviene verificar las condiciones del modelo base Flint de Recursive.
- El modelo base está pensado para el runtime Rec; la conversión a MLX modifica el empaquetado de pesos, por lo que no debe asumirse compatibilidad directa con otras herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyohng/flint-terse-minimalist-mlx
- Versión GGUF: https://huggingface.co/gyohng/flint-terse-minimalist
- Adaptadores LoRA (GGUF y MLX): https://huggingface.co/gyohng/flint-terse-minimalist-lora
- Variante flint-terse (MLX): https://huggingface.co/gyohng/flint-terse-mlx
- Modelo base int4: https://huggingface.co/RecursiveSI/flint-int4
- Modelo Flint original: https://huggingface.co/RecursiveSI/flint
- Repositorio con código y reproducción: https://github.com/gyohng/flint-terse
