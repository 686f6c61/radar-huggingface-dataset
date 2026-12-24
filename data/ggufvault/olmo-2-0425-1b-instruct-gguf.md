# ggufvault/OLMo-2-0425-1B-Instruct-GGUF

## Resumen

OLMo-2-0425-1B-Instruct-GGUF es la distribucion cuantizada en formato GGUF del modelo allenai/OLMo-2-0425-1B-Instruct, publicada por el usuario ggufvault. Se trata de una conversion estatica mediante llama.cpp que ofrece cuatro niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo instructivo de 1,48 mil millones de parametros desarrollado por el Allen Institute for AI (Ai2). El repositorio esta pensado para despliegue local en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU dedicada de gama alta.

El modelo base es un transformer denso de la familia OLMo 2, ajustado con tecnicas de aprendizaje por refuerzo verificable (RLVR) sobre el dataset allenai/RLVR-MATH. Su relevancia radica en que combina un tamano muy reducido (apto para portatiles y equipos sin GPU) con licencia Apache 2.0 permisiva y pesos abiertos, lo que permite uso comercial y reproduccion completa del pipeline de entrenamiento. Esta ficha documenta la version GGUF, cuyos archivos van desde 1,11 GB (Q4_K_M) hasta 1,58 GB (Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia OLMo 2) |
| Parametros totales | 1.484.916.736 (1,48 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base allenai) |

## Arquitectura y entrenamiento

La version GGUF es una conversion directa mediante llama.cpp de allenai/OLMo-2-0425-1B-Instruct, cuyo linaje upstream incluye allenai/OLMo-2-0425-1B-RLVR1. El modelo base pertenece a la familia OLMo 2 de Ai2, con arquitectura transformer densa de 1,48 B de parametros. El modelo card solo documenta la etapa de RLVR sobre el dataset allenai/RLVR-MATH y la cadena SFT/DPO/RLVR reflejada en la tabla de benchmarks. La cuantizacion empleada es K-Quant estatica, sin imatrix, calibrada sobre un corpus hibrido denominado GGUFVault v6 (chat, tool calling, codigo y chain-of-thought) compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

El tokenizador y la plantilla de chat provienen del modelo original: plantilla de tipo Phi con tokens de parada `<|end|>` y `<|endoftext|>`, y roles delimitados por `<|system|>`, `<|user|>` y `<|assistant|>`. La plantilla Jinja2 va embebida en los metadatos GGUF y es compatible con `--jinja` en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Phi.
- Razonamiento matematico reforzado mediante RLVR sobre allenai/RLVR-MATH (GSM8K 68,3 en la version final segun la tabla del modelo base).
- Seguimiento de instrucciones: IFEval 70,1 en el modelo base final.
- Comprension lectora y razonamiento de sentido comun: BBH 35,0, DROP 34,6, MMLU 40,0, PopQA 12,9, TruthQA 48,7.
- Evaluacion de seguridad: puntuacion de 87,6 en la metrica Safety del informe de Ai2.
- Capacidad conversacional (AlpacaEval 2 LC 9,1).
- Soporte de tool calling / function calling segun los tags del repositorio y el corpus de calibracion, aunque no se documenta un formato especifico de herramientas en el modelo card.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Asistente conversacional local en portatiles: con la cuantizacion Q4_K_M (1,11 GB) el modelo cabe en equipos con 4 GB de RAM y puede ejecutarse en Ollama o LM Studio sin GPU dedicada para tareas de chat general en ingles.
- Prototipado de agentes con tool calling: los tags del repositorio y el corpus de calibracion orientado a function calling permiten integrarlo en flujos sencillos de llamadas a funciones con llama.cpp u Ollama en entornos de desarrollo.
- Educacion y practica de matematicas basicas: el ajuste RLVR sobre allenai/RLVR-MATH lo hace adecuado para resolver problemas aritmeticos y de razonamiento de nivel escolar (GSM8K 68,3), util en aplicaciones de tutoria en ingles.
- Clasificacion y extraccion de informacion en pipelines offline: su tamano reducido y soporte de inferencia en CPU permiten ejecutar tareas de etiquetado, resumen corto o generacion estructurada en lotes sobre grandes volumenes de texto sin coste de API.
- Evaluacion y benchmarking de infraestructura de inferencia: al ser un GGUF pequeno con varias cuantizaciones, sirve como modelo de referencia para medir throughput y latencia en distintos runtimes (llama.cpp, Ollama, Open WebUI, Jan).
- Investigacion sobre cuantizacion: la disponibilidad de Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo checkpoint permite medir la degradacion de calidad por cuantizacion en tareas de razonamiento e instrucciones.
- Base para fine-tuning ligero: la licencia Apache 2.0 y el formato GGUF permiten usar el modelo como punto de partida o como referencia para experimentos de destilacion y RLVR en entornos con recursos limitados.

## Benchmarks y rendimiento

Datos copiados del modelo card (corresponden al modelo base allenai/OLMo-2-0425-1B-RLVR1, antes de la cuantizacion; no se han publicado resultados del GGUF cuantizado en la informacion disponible):

| Modelo | Media | AlpacaEval 2 LC | BBH | DROP | GSM8K | IFEval | MATH | MMLU | Safety | PopQA | TruthQA |
|---|---|---|---|---|---|---|---|---|---|---|---|
| OLMo 1B 0724 | 24,4 | 2,4 | 29,9 | 27,9 | 10,8 | 25,3 | 2,2 | 36,6 | 52,0 | 12,1 | 44,3 |
| SmolLM2 1.7B | 34,2 | 5,8 | 39,8 | 30,9 | 45,3 | 51,6 | 20,3 | 34,3 | 52,4 | 16,4 | 45,3 |
| Gemma 3 1B | 38,3 | 20,4 | 39,4 | 25,1 | 35,0 | 60,6 | 40,3 | 38,9 | 70,2 | 9,6 | 43,8 |
| Llama 3.1 1B | 39,3 | 10,1 | 40,2 | 32,2 | 45,4 | 54,0 | 21,6 | 46,7 | 87,2 | 13,8 | 41,5 |
| Qwen 2.5 1.5B | 41,7 | 7,4 | 45,8 | 13,4 | 66,2 | 44,2 | 40,6 | 59,7 | 77,6 | 15,5 | 46,5 |
| OLMo 2 1B SFT | 36,9 | 2,4 | 32,8 | 33,8 | 52,1 | 50,5 | 13,2 | 36,4 | 93,2 | 12,7 | 42,1 |
| OLMo 2 1B DPO | 40,6 | 9,5 | 33,0 | 34,5 | 59,0 | 67,1 | 14,1 | 39,9 | 89,9 | 12,3 | 46,4 |
| OLMo 2 1B (final) | 42,7 | 9,1 | 35,0 | 34,6 | 68,3 | 70,1 | 20,7 | 40,0 | 87,6 | 12,9 | 48,7 |

## Requisitos de hardware

- VRAM/RAM estimada segun el repositorio: Q8_0 ~2,2 GB, Q6_K ~1,9 GB, Q5_K_M ~1,6 GB y Q4_K_M ~1,25 GB (tamano de archivo 1,58 GB, 1,34 GB, ~1,2 GB y 1,11 GB respectivamente).
- Cabe en cualquier GPU de consumo actual, incluidas GTX 1060 6 GB, RTX 3050, RTX 4060, RTX 4090 y GPUs integradas con memoria compartida; tambien es viable unicamente en CPU.
- Opciones de despliegue documentadas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el tag endpoints_compatible indica compatibilidad con endpoints tipo OpenAI.
- Para calidad maxima se recomienda Q8_0 o Q6_K; Q4_K_M es la opcion recomendada por el autor del repositorio para equilibrio entre precision, velocidad y memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) disponibles en repositorio separado para quienes necesiten tamano aun menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media informe Ai2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo 2 1B Instruct (este) | 1,48 B | no disponible | 42,7 | Apache 2.0 | Hugging Face, GGUF comunitario |
| Qwen 2.5 1.5B | 1,5 B | no disponible | 41,7 | Apache 2.0 | Hugging Face, amplio ecosistema GGUF |
| Gemma 3 1B | ~1 B | no disponible | 38,3 | Gemma Terms (uso comercial con condiciones) | Hugging Face |
| Llama 3.1 1B (nomenclatura del informe) | ~1 B | no disponible | 39,3 | Llama Community License | Hugging Face |
| SmolLM2 1.7B | 1,7 B | no disponible | 34,2 | Apache 2.0 | Hugging Face |

En la tabla del informe de Ai2, OLMo 2 1B final supera a SmolLM2 1.7B, Gemma 3 1B y Llama 3.1 1B en media, con GSM8K 68,3 muy competitivo frente a Qwen 2.5 1.5B (66,2) y MATH 20,7 frente a 40,6 de Qwen. La longitud de contexto de los modelos comparados no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion ni declaracion de otros idiomas.
- Las puntuaciones en conocimiento factual (PopQA 12,9, TruthQA 48,7, MATH 20,7) son bajas en terminos absolutos, con riesgo de alucinacion en preguntas factuales y matematicas avanzadas.
- La cuantizacion Q4_K_M y Q5_K_M puede degradar ligeramente tareas sensibles; el autor recomienda Q8_0 o Q6_K para mejor fidelidad.
- El soporte de tool calling no esta especificado con formato exacto en el modelo card; conviene validar el prompt en produccion.
- La tabla de benchmarks corresponde al modelo base sin cuantizar, no al GGUF; el rendimiento real tras la cuantizacion no esta medido en la informacion disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base OLMo 2 de Ai2 puede tener condiciones adicionales documentadas en su model card original; conviene revisarlas.
- No se documenta longitud de contexto, datos de sesgos ni evaluaciones de toxicidad especificas, por lo que en produccion se recomienda anadir filtros y evaluacion propia.
- La model card menciona la existencia de plantilla chat Jinja2 embebida; sin `--jinja` en llama.cpp el formato puede no aplicarse correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Linaje RLVR: https://huggingface.co/allenai/OLMo-2-0425-1B-RLVR1
- Variantes iMatrix: https://huggingface.co/ggufvault/OLMo-2-0425-1B-Instruct-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset RLVR-MATH: https://huggingface.co/datasets/allenai/RLVR-MATH
