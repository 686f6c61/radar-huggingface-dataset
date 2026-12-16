# 8BitStudio/Sekai-1

## Resumen

Sekai-1 es un modelo de lenguaje pequeno (SLM) de 95,6 millones de parametros desarrollado por 8BitStudio y entrenado desde cero en una unica GPU RTX 5060 Ti. Emplea una arquitectura decoder-only al estilo Qwen3, con Grouped-Query Attention (9 cabezas de consulta y 3 de clave-valor), MLP SwiGLU, RMSNorm, RoPE y embeddings compartidos, junto con un tokenizador BPE propio de 24.576 tokens que divide los numeros en digitos individuales.

El modelo se preentreno con 58,5B tokens procedentes de datos web, educativos, matematicos, de codigo y de conversacion, y posteriormente se ajusto mediante SFT con unos 400M tokens de instrucciones, chat, resumen, reescritura y codigo. Su relevancia radica en que demuestra que es posible entrenar un modelo competitivo por debajo de los 100M de parametros con recursos de consumo, situandose en segunda posicion del ranking Open SLM Leaderboard en su categoria.

La ventana de contexto es de 2.048 tokens, la licencia es Apache 2.0 y el unico idioma soportado es el ingles. El modelo esta pensado para ejecucion en CPU y GPU de gama de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (GQA, SwiGLU, RMSNorm, RoPE, embeddings compartidos) |
| Parametros totales | 95.581.504 (95,6M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no documentadas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos tecnicos: 23 capas, hidden size de 576, 9 cabezas de consulta y 3 de clave-valor, tokenizador BPE propio de 24.576 tokens, formato de chat ChatML.

## Arquitectura y entrenamiento

Sekai-1 es un transformer decoder-only denso con 23 capas y un tamano oculto de 576. Utiliza Grouped-Query Attention con 9 cabezas de consulta y 3 de clave-valor, lo que reduce el coste de atencion respecto a la atencion multi-cabeza completa. El bloque MLP es SwiGLU, la normalizacion es RMSNorm, se aplica RoPE para la codificacion posicional y los embeddings de entrada y salida estan compartidos (tied embeddings). El tokenizador es un BPE propio de 24.576 tokens entrenado sobre la mezcla de datos del proyecto, con la particularidad de separar los numeros en digitos individuales.

El preentrenamiento consumio 58,5B tokens de datos web, educativos, matematicos, de codigo y de conversacion, usando los optimizadores Muon y AdamW con un esquema de learning rate warmup-stable-decay. Los ultimos aproximadamente 12B tokens correspondieron a una fase de decay sobre una mezcla de mayor calidad. Las fuentes de datos incluyen, entre otras, karpathy/climbmix-400b-shuffle, HuggingFaceTB/smollm-corpus, HuggingFaceTB/finemath, HuggingFaceTB/cosmopedia, openbmb/UltraX-Preview, allenai/dolma3_dolmino_mix-100B-1025, allenai/dolma3.5_pool, allenai/dolmino-mix-1124, IFM/TxT360-v2, nvidia/OpenMathInstruct-2, nvidia/Nemotron-MIND, openbmb/UltraData-Math, microsoft/orca-math-word-problems-200k, meta-math/MetaMathQA, OpenCoder-LLM/opc-annealing-corpus, HuggingFaceTB/smoltalk, HuggingFaceTB/smoltalk2, HuggingFaceH4/ultrachat_200k, allenai/tulu-3-sft-mixture y bigcode/commitpackft.

El ajuste supervisado (SFT) se realizo con unos 400M tokens de datos de seguimiento de instrucciones, chat cotidiano, respuestas cortas y largas, resumen, reescritura, escritura y correccion de codigo, ademas de un pequeno conjunto de ejemplos de identidad para que el modelo se reconozca como Sekai-1. No se empleo cadena de pensamiento (chain-of-thought) en el SFT, y los rechazos fueron filtrados del conjunto de datos.

## Capacidades

- Generacion de texto en ingles con formato conversacional ChatML.
- Seguimiento de instrucciones basicas: respuestas cortas y largas, resumen y reescritura.
- Escritura y correccion de codigo, con datos de commitpackft y del corpus de OpenCoder en el entrenamiento.
- Aritmetica simple y problemas matematicos basicos, favorecidos por el tokenizador que separa digitos.
- Conversacion multiturno dentro de la ventana de 2.048 tokens.
- Identidad propia: el modelo reconoce ser Sekai-1 gracias a los ejemplos de identidad del SFT.
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision ni audio segun la informacion disponible.
- No dispone de capacidades multilingues: solo entiende ingles.
- No tiene comportamiento de rechazo ni ajuste de seguridad.

## Casos de uso

- Prototipado educativo y experimentacion en investigacion: por su tamano (95,6M parametros) y su licencia Apache 2.0, es adecuado para ensenar y experimentar con entrenamiento e inferencia de LLM en hardware de consumo, incluida una RTX 5060 Ti o incluso CPU.
- Generacion de texto ligera en entornos con recursos limitados: el modelo puede ejecutarse en CPU, lo que permite integrarlo en aplicaciones de escritorio, dispositivos embebidos o entornos sin GPU para tareas de autocompletado o generacion de texto breve.
- Resumen y reescritura de textos cortos: el SFT incluye tareas de resumen y reescritura, por lo que puede emplearse en pipelines de procesamiento de documentos breves (notas, parrafos, mensajes) siempre que el texto quepa en 2.048 tokens.
- Asistencia basica de programacion: con datos de codigo en preentrenamiento y SFT de escritura y correccion de codigo, puede utilizarse como autocompletado o corrector de fragmentos pequenos en editores o scripts, sin esperar razonamiento complejo.
- Chat de proposito general de baja exigencia: el formato ChatML y el ajuste conversacional permiten usarlo como chatbot simple en ingles para preguntas directas, sin requisitos de seguridad ni de precision factual alta.
- Generacion de datos sinteticos y aumento de corpus: al ser pequeno y rapido, puede generar grandes volumenes de texto en ingles para tareas auxiliares (parafraseo, variaciones, ejemplos de entrenamiento) en las que no se requiera alta calidad.
- Evaluacion comparativa de SLM: sirve como referencia reproducible en benchmarks de modelos por debajo de 100M de parametros, dado que su entrenamiento y arquitectura estan documentados.

## Benchmarks y rendimiento

La model card indica que Sekai-1 ocupa la segunda posicion en la categoria de menos de 100M de parametros en el Open SLM Leaderboard, solo por detras de KLM-1.5 de MinimaLabs. Las puntuaciones son zero-shot y se midieron localmente sobre las mismas tareas del leaderboard; las de los demas modelos se tomaron del leaderboard a fecha de 7 de noviembre de 2026. No se han publicado en la informacion disponible los valores numericos concretos de cada benchmark (MMLU, HumanEval, GSM8K u otros), solo la imagen del leaderboard y la posicion relativa.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 95,6M de parametros, los pesos en fp32 ocupan aproximadamente 0,38 GB; en fp16/bf16 unos 0,19 GB; en cuantizacion de 8 bits unos 0,1 GB. El repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna es mas que suficiente (RTX 4090, RTX 3090, RTX 4060, RTX 5060 Ti, etc.). El propio autor lo entreno en una unica RTX 5060 Ti.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (libreria principal), text-generation-inference (tag presente en el Hub) y endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo es lo bastante pequeno para ejecutarse en CPU, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sekai-1 (8BitStudio) | 95,6M | 2.048 | 2.º en Open SLM Leaderboard (<100M) | Apache 2.0 | Hugging Face |
| KLM-1.5 (MinimaLabs) | No disponible | No disponible | 1.º en Open SLM Leaderboard (<100M) | No disponible | Hugging Face |
| Otros SLM <100M del leaderboard | <100M | No disponible | Por debajo de Sekai-1 segun el leaderboard | Variable | Hugging Face |

La comparativa se limita a los datos del Open SLM Leaderboard citados en la model card; no se dispone de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (95,6M de parametros): comete errores factuales con frecuencia y pierde el hilo en conversaciones largas.
- Razonamiento debil: flojo en razonamiento multi-paso y en matematicas mas alla de aritmetica simple; el autor indica que no se uso cadena de pensamiento porque un modelo de este tamano no se beneficia de ella.
- Sin ajuste de seguridad ni comportamiento de rechazo: los rechazos se filtraron del SFT, por lo que no debe usarse en aplicaciones que requieran moderacion o negativa a responder.
- Solo ingles: no comprende otros idiomas.
- Contexto limitado a 2.048 tokens: no apto para documentos largos ni conversaciones extensas.
- Riesgo de alucinacion alto por su escala; conviene verificar las respuestas en usos relevantes.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de seguridad y la baja fiabilidad factual limitan su idoneidad en produccion sin supervision.
- No se documentan cuantizaciones (GGUF, etc.) ni integraciones con servidores de inferencia de alto rendimiento, lo que puede requerir trabajo adicional para despliegues optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8BitStudio/Sekai-1
- KLM-1.5 (modelo comparable): https://huggingface.co/MinimaLabs/KLM-1.5
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
