# Jackrong/Qwopus3.5-9B-Coder-Flash-v2

## Resumen

Qwopus3.5-9B-Coder-Flash-v2 es un modelo multimodal (texto e imagen a texto) desarrollado por Jackrong como un post-entrenamiento renovado sobre Qwopus3.5-9B-Coder-Flash (v1), que a su vez parte de Qwen3.5-9B (preparado desde unsloth/Qwen3.5-9B). Su objetivo es ofrecer razonamiento enfocado y generación de código práctico para flujos de trabajo agénticos, comprimiendo la cadena de razonamiento sin sacrificar capacidad.

La aportación principal de la versión 2 es una pasada de aprendizaje por refuerzo posterior al SFT que suprime el "sobrepensamiento" (overthinking) y el razonamiento defensivo o vacilante, reduciendo la redundancia de tokens en bucles de código multi-turno del tipo leer, razonar, llamar a herramientas, editar y probar. El repositorio publica los pesos densos fusionados en BF16, conservando la plantilla de chat original, los componentes de visión y los pesos MTP (multi-token prediction).

Es relevante ahora porque aborda un problema real en agentes de código: la latencia acumulada por razonamiento excesivo en cada paso de un bucle iterativo. Con unos 9.650 millones de parámetros, licencia Apache 2.0 y soporte de inferencia local (llama.cpp, GGUF), es un candidato práctico para despliegues de agentes de código en hardware propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), multimodal imagen-texto a texto; detalles exactos no disponibles |
| Parametros totales | 9.653.104.368 (según safetensors) |
| Parametros activos | No aplicable (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha; en el benchmark se usó contexto de 64K por slot con llama.cpp |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF MTP-Q8_0 usado en el benchmark; otras variantes no disponibles |
| Idiomas soportados | Ingles, chino, coreano, japones, ruso, espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16); GGUF mencionado para inferencia local |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer denso multimodal con pesos MTP (prediccion multi-token) que se conservan en este release. El linaje de entrenamiento tiene dos etapas. La etapa 1, heredada de v1, es un SFT de calidad con datos curados y filtrados por relevancia del problema, dificultad, claridad de la cadena de razonamiento y consistencia de la respuesta, incluyendo datos de codigo, depuracion y trayectorias de agentes.

La etapa 2, propia de la v2, aplica una pasada renovada de aprendizaje por refuerzo post-entrenamiento cuyo modelado de recompensa favorece explicitamente la compresion de la cadena de razonamiento: refuerza trayectorias concisas y de alta senal y penaliza el sobrepensamiento, las verificaciones circulares y las desviaciones improductivas. La formulacion exacta de la recompensa y los hiperparametros no se han publicado. El resultado es una politica de ejecucion mas ajustada que mantiene la precision en codigo y STEM reduciendo la sobrecarga de tokens.

## Capacidades

- Generacion de codigo y resolucion de problemas STEM, heredada del SFT de v1 con datos de programacion, depuracion y trayectorias agenticas.
- Razonamiento con modo de pensamiento activable (thinking), optimizado para ser conciso.
- Uso de herramientas (tool use) y operacion como agente en bucles multi-paso de edicion y prueba de codigo.
- Entrada multimodal: procesa imagenes junto con texto (pipeline image-text-to-text).
- Multilingue: ingles, chino, coreano, japones, ruso y espanol.
- Prediccion multi-token (MTP) para decodificacion mas rapida, con pesos incluidos en el repositorio.
- Inferencia local compatible con llama.cpp y cuantizacion GGUF.

## Casos de uso

- Agentes de codigo multi-turno: en bucles de leer, razonar, llamar herramientas, editar y probar, la compresion de la cadena de razonamiento reduce la latencia y el coste de tokens acumulado en cada paso, que es el escenario para el que fue optimizado.
- Asistentes de programacion locales: con unos 9,7 mil millones de parametros y soporte GGUF, puede ejecutarse en hardware de consumo para autocompletado, refactorizacion y depuracion sin enviar codigo a la nube.
- Pipelines CI/CD con tool calling: puede integrarse en flujos automatizados que invoquen herramientas, corrijan errores y verifiquen resultados en varios pasos encadenados.
- Resolucion de problemas STEM: su rendimiento en MMLU-Pro (matematicas, fisica y quimica) lo hace adecuado para tutores o asistentes tecnicos que requieren razonamiento cuantitativo.
- Analisis de documentos e imagenes con codigo: al ser multimodal, puede interpretar capturas, diagramas o capturas de errores y generar el codigo o la correccion asociados.
- Chatbots tecnicos multilingues: soporte de seis idiomas, incluido el espanol, para asistentes de soporte con capacidad de razonamiento estructurado.
- Fine-tuning derivado: al publicarse con pesos fusionados y plantilla de chat original, sirve de base para ajustes posteriores; el autor documenta guias de destilacion de razonamiento y recompensa.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluacion del 23 de noviembre de 2026): 1.500 preguntas de MMLU-Pro (500 de matematicas, 500 de fisica y 500 de quimica). Configuracion: GGUF MTP-Q8_0 derivado de BF16 sobre NVIDIA GB10 con llama.cpp y CUDA, contexto de 64K por slot, cinco slots concurrentes, modo thinking activado, temperature 1,0, top-p 0,95 y hasta dos draft tokens.

| Benchmark | Resultado |
|---|---|
| MMLU-Pro (subset STEM, 1.500 preguntas) | 89,67 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible, ni resultados de HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 (~19,3 GB el repositorio), se recomiendan del orden de 24 GB de VRAM; con cuantizacion Q8_0 GGUF, alrededor de 10-12 GB. Cifras orientativas, no publicadas oficialmente.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para BF16; el propio autor uso una NVIDIA GB10 con llama.cpp y CUDA para la evaluacion. Para Q8_0 bastarian GPUs de 16 GB como RTX 4080/4060 Ti 16G.
- Cabe en GPU de consumo: si, especialmente cuantizado en GGUF Q8_0; en BF16 requiere tarjetas de 24 GB.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp con GGUF (verificado por el autor), y razonablemente Ollama y vLLM, aunque solo llama.cpp esta documentado en la model card.
- Latencia y throughput: no disponibles de forma explicita; el diseno MTP y la compresion del razonamiento buscan reducir latencia, y el benchmark se ejecuto con cinco slots concurrentes de 64K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwopus3.5-9B-Coder-Flash-v2 | 9,65 B (denso) | 64K verificado en pruebas | Apache 2.0 | Codigo y agentes con razonamiento comprimido, multimodal |
| Qwen3.5-9B (base) | 9 B aprox. | No disponible en la informacion | Licencia Qwen (no disponible aqui) | Modelo base generalista multimodal |
| Qwopus3.5-9B-Coder-Flash (v1) | 9,65 B aprox. | No disponible | No disponible | Codigo y agentes, sin la pasada RL de compresion de v2 |

Comparativas con modelos de otros fabricantes (Qwen2.5-Coder, DeepSeek-Coder, etc.) no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado hiperparametros de RL ni la formulacion de recompensa, lo que dificulta reproducir el entrenamiento.
- Los benchmarks publicados son autoevaluaciones del autor sobre un subset STEM de MMLU-Pro, no una evaluacion independiente ni estandar; conviene verificar con pruebas propias antes de produccion.
- Al comprimir la cadena de razonamiento existe el riesgo de que el razonamiento sea insuficiente en problemas muy complejos, aunque el autor afirma que se preserva la mayoria de la capacidad.
- Como todo LLM, puede alucinar codigo plausible pero incorrecto; en flujos agenticos es imprescindible mantener verificacion mediante pruebas automatizadas.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3.5-9B, no detallados en la ficha.
- El proyecto es un fine-tune comunitario con pocas descargas (190), sin respaldo de una organizacion grande; la calidad a largo plazo y el mantenimiento dependen del autor individual.
- La licencia Apache 2.0 permite uso comercial, pero los componentes de vision heredados de Qwen3.5 pueden estar sujetos a las condiciones de la licencia del modelo base original, que conviene revisar.

## Enlaces

- Model card: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder-Flash-v2
- Version anterior (v1): https://huggingface.co/Jackrong/Qwopus3-5-9B-Coder-Flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pesos base de Unsloth: https://huggingface.co/unsloth/Qwen3.5-9B
- Guia de fine-tuning del autor: https://github.com/R6410418/Jackrong-llm-finetuning-guide
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Autor en X: https://x.com/JackrongAI
- Colaborador en X: https://x.com/KyleHessling1
