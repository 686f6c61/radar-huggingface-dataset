# kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 40B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por RecursiveSI, con 39.785.299.488 parámetros totales y aproximadamente 2.500 millones activos por token. Está orientado a tareas de programación, uso de herramientas (tool calling) y flujos de agentes, y se distribuye en este repositorio como cuantizaciones GGUF de 4 bits en formato ROCmFP4, optimizadas para el acelerador integrado AMD Ryzen AI Max+ 395 («Strix Halo», gfx1151) bajo ROCm 7.2.4.

El repositorio lo mantiene el usuario kingjones777 y publica dos variantes: Flint 40B-A2.5B y Flint 1.1 (misma arquitectura y base preentrenada, con un post-entrenamiento distinto). El interés actual radica en que demuestra que un MoE de casi 40.000 millones de parámetros puede servirse íntegramente en memoria unificada de un único SoC AMD, con velocidades medidas de hasta 2.567 tok/s en procesamiento de prompt y 70,6 tok/s en generación, lo que abre la inferencia de modelos de gran tamaño sin GPU dedicada.

La cuantización ROCmFP4 y el runtime Super ROC (a partir de la versión 0.22.7) son específicos de este ecosistema, por lo que el modelo no es directamente portable a otros backends como llama.cpp o vLLM sin reconversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), arquitectura `flint` |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | ~2,5B |
| Longitud de contexto | 65.536 tokens (configurado con `--context 65536`; el receta por defecto usa 40.960) |
| Tipos de cuantizacion | ROCmFP4 (4 bits, tipos de tensor ROCmFP4), GGUF BF16 sin pérdida (conversión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes ROCmFP4 4-bit y BF16) |

## Arquitectura y entrenamiento

Flint es un transformer de tipo MoE con 39,8B parámetros totales y ~2,5B activos por token, lo que reduce drásticamente el coste de cómputo por token respecto a un modelo denso del mismo tamaño. El repositorio incluye cuantizaciones ROCmFP4 de 4 bits (con sufijo `COHERENT-PAS`) y una conversión GGUF BF16 sin pérdida. El modelo base es RecursiveSI/flint y su variante post-entrenada RecursiveSI/flint-v1.1; los detalles de composición del dataset, número de tokens de entrenamiento y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica destacable es el soporte de decodificación especulativa mediante el drafter Flint-DFlash2-Q8_0 (publicado en incoai/Flint-DFlash2-GGUF, 433.467.072 bytes), integrado en el runtime Super ROC con `--speculative dflash2 --draft-policy fixed -d 3 --prompt-lookup`. Cada token redactado se verifica contra la predicción del propio modelo, de modo que las respuestas greedy son idénticas a las del servicio sin drafter (12 de 12 peticiones por archivo). El repositorio documenta además la corrección en la versión 0.22.7 de un fallo que afectaba a repeticiones de prompts de más de 2.048 tokens, y advierte de que una continuación desde prefijo en caché no es bit-idéntica a un servicio en frío.

## Capacidades

- Generación de texto conversacional con pipeline `text-generation`.
- Programación: el modelo está etiquetado como `coding` y orientado a tareas de desarrollo de software.
- Uso de herramientas y function calling (`tool-calling`).
- Flujos de agentes y razonamiento multi-paso (`agent`).
- Decodificación especulativa compatible con el drafter DFlash2 para acelerar la generación.
- Capacidad de contexto largo: hasta 65.536 tokens con `--context 65536`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en un IDE o CLI para autocompletado y generación de código, aprovechando su naturaleza MoE (~2,5B activos) para mantener latencias bajas en un único Ryzen AI Max+ 395 con decodificación especulativa DFlash2.
- Agentes autónomos con tool calling: los tags `agent` y `tool-calling` y su ventana de 65.536 tokens permiten mantener conversaciones multi-paso con historial de herramientas y contexto de repositorio.
- Atención al cliente automatizada: la ventana de contexto larga y el formato conversacional permiten gestionar diálogos multi-turno con documentación de referencia extensa.
- Automatización de pipelines de CI/CD: el modelo puede revisar diffs, proponer parches y ejecutar llamadas a herramientas de compilación o test dentro de un flujo de integración continua.
- Prototipado de aplicaciones de IA sin GPU dedicada: al ejecutarse en memoria unificada de un SoC AMD, permite experimentar con un modelo de 40B en un único equipo sin tarjeta gráfica.
- Investigación sobre cuantización de bajo bit: el repositorio sirve como referencia medible de cómo afecta ROCmFP4 a la velocidad y a la fidelidad de las respuestas frente a BF16.
- Generación de documentación técnica y resúmenes de código con prompts de hasta 32K tokens, donde el repositorio reporta 51,5 tok/s de generación sin drafter y 60,0 tok/s con DFlash2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El repositorio sí publica mediciones de velocidad de inferencia en un Ryzen AI Max+ 395 (ROCm 7.2.4, 128 GiB de memoria unificada), con temperatura 0, caché de prompt en frío y 256 tokens generados, versión 0.22.7:

| Tokens de prompt | Flint 1.1: prompt sin drafter (tok/s) | Flint 1.1: prompt con DFlash2 | Flint 1.1: generación sin drafter | Flint 1.1: generación con DFlash2 | Flint: prompt sin drafter | Flint: prompt con DFlash2 | Flint: generación sin drafter | Flint: generación con DFlash2 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 832 a 857 | 2.549 | 2.480 | 70,5 | 83,3 | 2.470 | 2.474 | 69,8 | 79,8 |
| 1.859 a 1.884 | 2.825 | 2.723 | 69,9 | 81,3 | 2.753 | 2.763 | 69,2 | 75,1 |
| 8.213 a 8.238 | 2.661 | 2.444 | 64,4 | 63,5 | 2.600 | 2.567 | 63,9 | 67,3 |
| 32.601 a 32.626 | 1.570 | 1.470 | 51,5 | 60,0 | 1.540 | 1.399 | 51,0 | 55,9 |

Con la receta por defecto (sin `--recipe tuned`, `--context 40960`), la generación cae a 35,5 tok/s en Flint 1.1 y 35,1 tok/s en Flint con prompts de ~32K, y el drafter resulta más lento que el servicio sin él a partir de 32K (30,4 tok/s en ambos).

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio completo ocupa 126,5 GB, repartidos entre las distintas cuantizaciones; el archivo ROCmFP4 Q4_0 de 4 bits es el que permite servirlo en 128 GiB de memoria unificada de un Ryzen AI Max+ 395.
- GPU recomendadas: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151, ROCm 7.2.4) es el hardware de referencia medido. No se documentan otras GPU en la información disponible.
- GPU de consumo: no hay datos de ejecución en RTX 4090 u otras GPU de consumo; el formato ROCmFP4 y el runtime Super ROC son específicos de AMD.
- Opciones de despliegue: runtime Super ROC (versión 0.22.7 o posterior) con `superroc serve llm`; el repositorio no documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 2.549 tok/s de prompt y 70,5 tok/s de generación en Flint 1.1 con prompt de ~832 tokens; 1.570 tok/s de prompt y 51,5 tok/s de generación con ~32K tokens (sin drafter). Con DFlash2 la generación sube hasta 83,3 tok/s en prompts cortos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio repositorio menciona únicamente las dos variantes del mismo modelo (Flint 40B-A2.5B y Flint 1.1), que comparten arquitectura y base preentrenada pero difieren en el post-entrenamiento. No hay tablas comparativas con otros MoE de tamaño similar ni con modelos densos de 40B.

## Limitaciones y advertencias

- Dependencia de un runtime propietario del ecosistema: los archivos ROCmFP4 solo se ejecutan en Super ROC 0.22.7 o posterior; versiones anteriores a 0.22.6 podían calcular mal parte de un prompt con `--recipe tuned` si otro programa usaba la GPU a la vez.
- Reproducibilidad: una continuación desde un prefijo en caché no es bit-idéntica a un servicio en frío del mismo historial, porque el punto de corte del pase de prompt cambia y el redondeo difiere; una repetición del mismo prompt sí es idéntica.
- Decodificación especulativa: el drafter DFlash2 es más lento que el servicio sin él a partir de prompts de 32K si no se usa `--recipe tuned`.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta evaluación de fidelidad; el modelo está orientado a código y agentes, donde los errores pueden propagarse a acciones reales.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue práctico está condicionado por la disponibilidad de hardware AMD Strix Halo y del runtime Super ROC.
- Calidad de la cuantización: el repositorio no publica métricas de degradación de calidad de ROCmFP4 frente a BF16, solo mediciones de velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Página de Flint 1.1: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Modelo base post-entrenado: https://huggingface.co/RecursiveSI/flint-v1.1
- Drafter DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Runtime Super ROC: https://github.com/kingjones30/superroc
- Releases de Super ROC: https://github.com/kingjones30/superroc/releases
