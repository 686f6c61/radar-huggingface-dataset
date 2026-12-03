# Mohsin245/Pakistan-Legal-Saul-7b-v2.1

## Resumen

Pakistan-Legal-Saul-7b-v2.1 es un ajuste fino (fine-tuning) del modelo Saul-7B-Instruct-v1 de Equall, especializado en la Constitucion de Pakistan. Lo desarrolla el usuario Mohsin245 y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo parte de la arquitectura Mistral de 7B parametros y se ha entrenado para citar articulos constitucionales y responder consultas legales del ordenamiento pakistani.

El objetivo es ofrecer un asistente conversacional que conozca la Constitucion de Pakistan y sea capaz de citar referencias normativas de forma precisa. El autor indica explicitamente que el modelo esta entrenado sobre la Constitucion y que requiere entrenamiento adicional en otras leyes pakistanies, por lo que su alcance actual es limitado al texto constitucional.

Con 7.241.732.096 parametros y un repositorio de 29 GB (pesos en FP16), es un modelo de tamano medio que puede desplegarse en GPUs de consumo con cuantizacion. Su relevancia radica en ser uno de los pocos ajustes finos publicos orientados al dominio legal pakistani, aunque con una validacion y documentacion tecnicas muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor publica pesos en FP16; compatible con cuantizacion via llama.cpp/GGUF y bitsandbytes, no confirmado por el autor) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo se basa en Saul-7B-Instruct-v1 de Equall, que a su vez emplea la arquitectura Mistral de 7B parametros: un transformer decoder-only denso con atencion por ventanas deslizantes y mecanismos estandar de la familia Mistral. No se dispone de informacion publica sobre el numero de capas, dimensiones ocultas ni la longitud exacta de contexto heredada del modelo base.

El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card, lo que sugiere un entrenamiento supervisado (SFT) sobre el dataset de la Constitucion de Pakistan. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros. El autor publica los pesos en FP16 y menciona que "se requiere entrenamiento adicional en otras leyes pakistanies", lo que confirma que el corpus de ajuste se limita al texto constitucional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Respuesta a consultas sobre la Constitucion de Pakistan, con citas de articulos segun el autor.
- Identificacion de referencias constitucionales.
- Capacidad de mantener conversaciones multi-turno (heredada del modelo base instruct).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles declarado; el urdu y otros idiomas pakistanies no estan confirmados.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Consulta constitucional basica: un usuario pregunta por un articulo de la Constitucion de Pakistan y el modelo devuelve la referencia y el contenido, aprovechando el ajuste sobre el texto constitucional.
- Asistencia a estudiantes de derecho: apoyo para repasar articulos y estructura constitucional en un entorno educativo, siempre con supervision humana.
- Generacion de borradores de resumenes legales: el modelo puede resumir secciones constitucionales para documentos internos, aunque requiere revision por un jurista.
- Prototipo de chatbot legal para despachos: integrado como capa conversacional en un portal de informacion constitucional, con avisos de que no sustituye asesoramiento profesional.
- Investigacion academica sobre NLP legal en lenguas de bajos recursos: sirve como punto de partida para experimentos de ajuste fino en dominio legal pakistani.
- Filtrado y clasificacion de consultas: puede clasificar preguntas de usuarios segun el articulo constitucional al que se refieren antes de derivarlas a un sistema experto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14,5 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 16-18 GB en la practica).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 4,5-5,5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX A6000 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con margen ajustado.
- GPU de consumo: cabe en RTX 3090/4090 en FP16; en RTX 3060 12 GB, RTX 4070 o superiores mediante cuantizacion 4/8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp y Ollama son viables si se generan pesos GGUF, aunque el autor no los publica.
- Latencia y throughput: no disponibles (no documentados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pakistan-Legal-Saul-7b-v2.1 | 7,24B | No disponible | Legal Pakistan (Constitucion) | Apache 2.0 | Hugging Face (445 descargas) |
| Equall/Saul-7B-Instruct-v1 (base) | 7B | No disponible | Legal general (EE. UU.) | No disponible en la informacion | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32k | General | Apache 2.0 | Hugging Face |
| Llama-3-8B-Instruct | 8,03B | 8k | General | Llama 3 Community License | Hugging Face / Meta |

La comparativa con Saul-7B-Instruct-v1 es la mas directa por ser el modelo base, pero no se dispone de datos de rendimiento del ajuste fino para establecer diferencias cuantitativas. Frente a Mistral-7B-Instruct y Llama-3-8B-Instruct, el modelo de Pakistan-Legal-Saul pierde generalidad pero gana especializacion en un dominio muy concreto.

## Limitaciones y advertencias

- Alcance limitado: solo se ha entrenado sobre la Constitucion de Pakistan; el autor reconoce que falta entrenamiento en otras leyes pakistanies.
- Riesgo de alucinacion: al ser un ajuste fino de 7B sobre un corpus acotado, puede inventar articulos, numeros o citas inexistentes; toda salida debe verificarse contra el texto oficial.
- Idioma: la model card solo declara ingles; no hay evidencia de soporte de urdu ni de otras lenguas pakistanies.
- Sesgos: no se documenta ningun analisis de sesgos; el corpus constitucional puede introducir sesgos de representacion normativa.
- Documentacion tecnica insuficiente: no se publican hiperparametros, dataset, evaluacion ni contexto maximo.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion y de garantias hace desaconsejable su uso en produccion sin validacion juridica humana.
- Sin datos de benchmarks: no hay evidencia publica de calidad frente al modelo base ni frente a alternativas.
- Popularidad baja: 445 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mohsin245/Pakistan-Legal-Saul-7b-v2.1
- Modelo base: https://huggingface.co/Equall/Saul-7B-Instruct-v1
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
