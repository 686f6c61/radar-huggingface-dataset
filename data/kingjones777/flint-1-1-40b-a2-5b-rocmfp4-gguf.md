# kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint-1.1-40B-A2.5B-ROCmFP4-GGUF es una cuantizacion de 4 bits del modelo RecursiveSI/flint-v1.1, un modelo MoE disenado para generacion de codigo y uso en agentes. El autor de la cuantizacion es kingjones777, que aplica su receta COHERENT-PAS para adaptar los pesos al formato ROCmFP4, especifico para GPU AMD. El modelo base cuenta con 39.785.299.488 parametros totales (unos 39,8B) y aproximadamente 2,5B activos, lo que permite una generacion rapida en hardware con memoria unificada.

La relevancia actual del modelo radica en que ofrece un rendimiento de 106,1 tok/s de generacion y 3.318 tok/s de procesado de prompt en una AMD Ryzen AI Max+ 395 (gfx1151, 128 GiB de memoria unificada) con Super ROC 0.26.6. Esto supone una opcion viable para ejecutar modelos MoE de gran tamano en hardware de consumo con GPU AMD integrada, algo poco habitual dado que la mayoria de cuantizaciones estan orientadas a CUDA.

La arquitectura emplea atencion hibrida (14 capas de atencion completa sin codificacion posicional y 35 capas de ventana deslizante con RoPE), con 256 expertos y un experto compartido sin compuerta. La cuantizacion resultante ocupa 23,42 GB y requiere el motor de inferencia Super ROC desde la version 0.22.7, ya que llama.cpp estandar no reconoce ni la arquitectura `flint` ni los tipos de tensor ROCmFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrida (49 capas: 14 de atencion completa sin codificacion posicional, 35 de ventana deslizante de 513 tokens con RoPE, RoPE en todas las capas, attention sinks aprendidos, 256 expertos con enrutamiento sigmoide y un experto compartido sin compuerta) |
| Parametros totales | 39.785.299.488 (~39,8B) |
| Parametros activos | ~2,5B |
| Longitud de contexto | 65.536 tokens (en la configuracion de servicio recomendada); la ventana deslizante por capa es de 513 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso, doble escala por 32 pesos) para expertos; Q8_0 (8,5 bits/peso) para atencion, cabecera de salida, embeddings, expertos compartidos y capas feed-forward; FP32 para enrutadores. Media: 4,71 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tensor types ROCmFP4, identificador >= 100) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 49 capas: 14 capas de atencion completa sin codificacion posicional y 35 capas de ventana deslizante de 513 tokens con RoPE. Cada capa incorpora attention sinks aprendidos. El bloque MoE tiene 256 expertos con enrutamiento sigmoide y un experto compartido sin compuerta. El identificador de arquitectura en el GGUF es `flint`, no reconocido por llama.cpp estandar.

No se dispone de informacion detallada sobre el corpus de entrenamiento, el numero de tokens procesados ni el proceso de post-entrenamiento (RLHF, DPO u otros) del modelo base RecursiveSI/flint-v1.1. La model card indica que Flint 1.1 comparte arquitectura y base preentrenada con Flint 1.0, y que ha sido post-entrenado de nuevo. La model card tambien senala que en una capa los productos de expertos enrutados alcanzan 1,2 millones, fuera del rango F16 del camino de prompt optimizado, por lo que Super ROC 0.22.0 detecta esas llamadas y las reintenta con un desplazamiento de escala mayor.

## Capacidades

- Generacion de texto orientada a codigo y tareas de programacion (etiquetado como `coding` en el repositorio).
- Soporte de tool calling y function calling (etiquetado como `tool-calling`).
- Uso en agentes y razonamiento multi-paso (etiquetado como `agent`).
- Conversacion multi-turno con modo conversacional (`conversational` en los tags).
- Decodificacion especulativa mediante el drafter Flint DFlash2 (Q8_0, 433.467.072 bytes), con verificacion token a token; en modo greedy las respuestas son identicas al servicio sin drafter.
- Capacidad de contexto extendida: hasta 65.536 tokens configurados en el ejemplo de servicio, con prompts medidos de hasta 19.600 tokens.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en local para desarrolladores con GPU AMD: el modelo genera codigo con 106,1 tok/s en Ryzen AI Max+ 395 y un procesado de prompt de 3.318 tok/s, lo que permite iteraciones interactivas sin depender de la nube.
- Agente autonomo con tool calling: los 65.536 tokens de contexto y el soporte de llamadas a funciones permiten mantener el historial de herramientas y razonamiento multi-paso en tareas de automatizacion dentro de un pipeline de desarrollo.
- Automatizacion de revision de codigo en CI/CD: con un prompt processing de 2.767 tok/s en prompts de 13.600 a 19.600 tokens, el modelo puede analizar diffs y ficheros completos en pocos segundos.
- Servicio de chat multi-turno con contexto largo: el modelo soporta conversaciones largas con cache de prefijo; aunque una continuacion desde prefijo cacheado no es bit-igual a un servicio en frio, las respuestas repetidas del mismo prompt son identicas desde Super ROC 0.22.7.
- Prototipado de agentes en memoria unificada: 23,42 GB de pesos permiten cargar el modelo completo en los 128 GiB de memoria unificada de la Ryzen AI Max+ 395, compartiendo recursos entre CPU y GPU.
- Experimentacion con cuantizacion ROCmFP4: el repositorio sirve como referencia para la receta COHERENT-PAS y para medir rendimiento en gfx1151 sin necesidad de GPU CUDA.
- Despliegue en otras GPU AMD RDNA 3, RDNA 3.5 y RDNA 4 mediante la compilacion preview de Super ROC, aunque sin velocidades publicadas por ahora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye unicamente mediciones de velocidad en hardware concreto:

| Metrica | Valor | Contexto |
|---|---|---|
| Procesado de prompt | 3.318 tok/s | Prompt de 2.020 tokens, mediana de 3, Super ROC 0.26.6, drafter DFlash2 y `--recipe tuned` |
| Generacion | 106,1 tok/s | Lemonade, mediana de 3 peticiones en frio sin cache de prompt |
| Procesado de prompt en Lemonade | 2.767 tok/s | Prompts de 13.600 a 19.600 tokens |
| Procesado de prompt (anterior) | 2.567 tok/s | Super ROC 0.22.5, ROCm 7.2.4 |
| Generacion (anterior) | 70,6 tok/s | Super ROC 0.22.5, ROCm 7.2.4 |

## Requisitos de hardware

- VRAM estimada: 23,42 GB de pesos en ROCmFP4; requiere al menos esa cantidad de memoria en GPU o memoria unificada. En GPU con menos memoria, Super ROC puede mantener capas en memoria del sistema a menor velocidad.
- Hardware recomendado: AMD Ryzen AI Max+ 395 (gfx1151, 128 GiB de memoria unificada), unica plataforma con velocidades publicadas.
- Otras GPU AMD compatibles en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estas chips.
- GPU NVIDIA: no compatible, ya que los tipos de tensor ROCmFP4 y la arquitectura `flint` no son reconocidos por llama.cpp estandar ni por motores orientados a CUDA.
- Despliegue: requiere Super ROC 0.22.7 o superior desde el repositorio https://github.com/kingjones30/superroc. Ejemplo de servicio con `--context 65536 --recipe tuned --speculative dflash2 --dflash-model Flint-DFlash2-Q8_0.gguf --draft-policy fixed -d 3 --prompt-lookup`.
- Decodificacion especulativa: usa Flint-DFlash2-Q8_0.gguf (433.467.072 bytes) de incoai/Flint-DFlash2-GGUF. Sin `--recipe tuned` el drafter es mas lento que el servicio plano tras un prompt de 32K.
- Latencia y throughput: 106,1 tok/s de generacion y 3.318 tok/s de procesado de prompt en Ryzen AI Max+ 395 con Super ROC 0.26.6.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Velocidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Flint-1.1-40B-A2.5B-ROCmFP4-GGUF | 39,8B | ~2,5B | 65.536 | 106,1 tok/s gen / 3.318 tok/s prompt (Ryzen AI Max+ 395) | Apache 2.0 | Hugging Face, requiere Super ROC |
| Flint-1.0 40B-A2.5B-ROCmFP4-GGUF | 39,8B (misma arquitectura) | ~2,5B | no disponible | no disponible | Apache 2.0 | Hugging Face, kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF |
| RecursiveSI/flint-v1.1 (modelo base) | 39,8B | ~2,5B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de modelos comparables de otros autores con datos detallados en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estandar: la arquitectura `flint` y los tipos de tensor ROCmFP4 (>= 100) no estan soportados; es obligatorio usar Super ROC 0.22.7 o superior.
- Requiere hardware AMD gfx1151 para las velocidades publicadas; otras GPU AMD RDNA 3, RDNA 3.5 y RDNA 4 estan en estado preview y sin mediciones.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; el modelo es de generacion de texto y codigo, por lo que las respuestas deben verificarse en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas: la model card no especifica idiomas soportados; la ficha de Hugging Face no incluye el campo de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base RecursiveSI/flint-v1.1 no tiene licencia indicada en la informacion disponible, lo que conviene verificar antes de un uso comercial.
- Repeticion determinista: una continuacion desde prefijo cacheado no es bit-igual a un servicio en frio del mismo historial, aunque la misma peticion repetida si devuelve respuesta identica desde Super ROC 0.22.7.
- Versiones antiguas de Super ROC (anteriores a 0.22.6) podian calcular mal parte de un prompt con `--recipe tuned` si otro programa usaba la GPU; versiones anteriores a 0.22.0 devolvian logits no finitos en algunos prompts largos con `--recipe tuned`.
- La cuantizacion en 4 bits puede degradar la precision respecto al modelo base; la model card no publica comparaciones de calidad entre el modelo base y la version ROCmFP4.
- El drafter especulativo es mas lento que el servicio plano tras un prompt de 32K si no se usa `--recipe tuned`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Flint 1.0 ROCmFP4 GGUF: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Drafter Flint DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Super ROC (repositorio): https://github.com/kingjones30/superroc
- Super ROC (releases): https://github.com/kingjones30/superroc/releases
- Super ROC AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Video de velocidad: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF/resolve/main/media/flint-1.1-40b-a2.5b.mp4
