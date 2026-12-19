# nazish12/Null-Ai

## Resumen

NullAI (Null-Ai) es un modelo de lenguaje conversacional experimental desarrollado por el usuario nazish12, obtenido mediante ajuste fino con QLoRA sobre el modelo base Qwen/Qwen3-4B. El modelo se distribuye exclusivamente en formato GGUF, concretamente en cuantizacion Q4_K_M, con un archivo principal denominado `nullai-q4_k_m.gguf` y un tamano de repositorio de 2,5 GB.

El ajuste se realizo sobre aproximadamente 4.500 muestras de instrucciones, tomadas o muestreadas con referencia al dataset HuggingFaceH4/ultrachat_200k. El objetivo declarado es ofrecer un modelo conversacional ligero para inferencia local, con una plantilla de chat estilo Qwen3/ChatML y valores por defecto recomendados de temperatura 0,7, top_p 0,9 y repeat_penalty 1,1.

Su relevancia es limitada y de caracter experimental: el propio autor lo etiqueta como "Experimental", no se han publicado benchmarks formales y el repositorio no incluye pesos en safetensors fusionados, por lo que las herramientas que esperan transformers o vLLM requieren conversion previa. Es util como ejemplo de pipeline de ajuste fino QLoRA y empaquetado GGUF, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B); detalles internos no disponibles |
| Parametros totales | ~4B (segun model card; recuento de parametros no verificado por Hugging Face) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`nullai-q4_k_m.gguf`); no se incluyen safetensors fusionados |

## Arquitectura y entrenamiento

NullAI parte de Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El ajuste se realizo mediante QLoRA, una tecnica de ajuste fino con cuantizacion de los pesos base y adaptadores de bajo rango entrenables, lo que reduce el consumo de memoria durante el entrenamiento. No se especifican en la informacion disponible el rango de los adaptadores, la tasa de aprendizaje, el numero de pasos ni la configuracion de cuantizacion usada durante el entrenamiento.

El conjunto de entrenamiento consta de aproximadamente 4.500 muestras de instrucciones, muestreadas o referenciadas a partir de HuggingFaceH4/ultrachat_200k. No se indica si hubo etapas de RLHF, DPO u otro alineamiento posterior, ni se documenta la composicion exacta del dataset. El resultado se empaqueto directamente como GGUF en cuantizacion Q4_K_M, sin publicar los adaptadores LoRA ni los pesos fusionados en safetensors.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat Qwen3/ChatML (`<|im_start|>system`, `<|im_start|>user`, `<|im_start|>assistant`, `<|im_end|>`).
- Razonamiento y respuesta a instrucciones genericas, heredados del modelo base Qwen3-4B, aunque no hay evaluacion publicada que lo verifique en este checkpoint.
- Generacion de codigo y matematicas: capacidad esperable por el modelo base, pero no documentada ni evaluada en este ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en local: el modelo puede ejecutarse con Ollama mediante `ollama run hf.co/nazish12/Null-Ai:Q4_K_M` para probar flujos de chat multi-turno en ingles sin depender de servicios en la nube, gracias a su empaquetado GGUF Q4_K_M de bajo peso.
- Experimentacion educativa con QLoRA: sirve como referencia practica de un pipeline completo de ajuste fino con QLoRA sobre un modelo de 4B y posterior conversion a GGUF, util para aprender el flujo de trabajo.
- Evaluacion comparativa de cuantizaciones: al estar disponible en Q4_K_M, permite medir degradacion de calidad frente al modelo base Qwen/Qwen3-4B en tareas de conversacion, siempre que se ejecuten evaluaciones propias.
- Generacion de texto en entornos con recursos limitados: su tamano de 2,5 GB en disco y su cuantizacion de 4 bits facilitan su despliegue en equipos de consumo, aunque la calidad no esta verificada.
- Base para ajustes adicionales: al derivar de Qwen3-4B con licencia Apache 2.0, puede usarse como punto de partida para nuevos ajustes finos en ingles con datasets propios.
- Demostracion de plantillas ChatML: util para validar la integracion de la plantilla Qwen3/ChatML en servidores de inferencia compatibles con GGUF (por ejemplo, llama.cpp u Ollama) antes de adoptar el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han ejecutado evaluaciones formales (MMLU, GSM8K, HumanEval) sobre este checkpoint y que las tablas de salidas cualitativas son marcadores de posicion sin rellenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~4B en cuantizacion Q4_K_M, el archivo pesa aproximadamente 2,5 GB, por lo que se necesita espacio de VRAM o memoria RAM del orden de 3 a 4 GB para cargar los pesos, mas el overhead de contexto y del runtime (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, el modelo es ejecutable en GPU de consumo con al menos 4-6 GB de VRAM, si bien el autor no publica requisitos.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060), aunque no hay datos oficiales.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp y cualquier runtime compatible con GGUF. vLLM y transformers no funcionan directamente porque el repositorio solo incluye GGUF y no safetensors fusionados; requeririan conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| NullAI (este modelo) | ~4B | no disponible | GGUF Q4_K_M | Apache 2.0 | Experimental, sin benchmarks |
| Qwen/Qwen3-4B (base) | ~4B | no disponible en esta ficha | safetensors y GGUF | Apache 2.0 | Modelo oficial con evaluaciones publicadas |
| Otros ajustes QLoRA de 4B sobre ultrachat_200k | ~4B | variable | variable | variable | No disponible como referencia concreta |

La comparativa mas directa es con su modelo base Qwen/Qwen3-4B: NullAI anade un ajuste conversacional ligero sobre ~4.500 muestras, pero no publica evaluaciones que demuestren mejora frente al base, y su distribucion en un unico GGUF Q4_K_M limita su integracion en stacks que requieren safetensors. Frente a otros modelos de ~4B de la familia Qwen3 u otros ajustes comunitarios, no hay datos de rendimiento comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como "Experimental" y no ha ejecutado benchmarks formales, por lo que no hay evidencia cuantitativa de calidad.
- Riesgo de alucinacion: al ser un ajuste fino sobre un dataset conversacional de ~4.500 muestras, es esperable un riesgo de alucinacion similar o superior al del modelo base, sin mitigaciones documentadas.
- Idioma: solo se declara soporte de ingles (`language: en`); el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: la longitud de contexto no se documenta en la informacion disponible, por lo que no debe asumirse la del modelo base sin verificacion.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen/Qwen3-4B conviene revisar tambien las condiciones del modelo base.
- Compatibilidad de despliegue: al publicarse solo GGUF, vLLM y transformers no funcionan directamente; requiere conversion a safetensors o uso de runtimes GGUF.
- Datos incompletos: no se publican adaptadores LoRA, configuracion de entrenamiento ni evaluaciones cualitativas reales (las tablas de la model card son marcadores de posicion).
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/nazish12/Null-Ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de referencia: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Ejecucion con Ollama: `ollama run hf.co/nazish12/Null-Ai:Q4_K_M`
