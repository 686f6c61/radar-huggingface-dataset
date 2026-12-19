# altslate/hinglish-translator-0.6b

## Resumen

`hinglish-translator-0.6b` es un modelo de traduccion bidireccional entre ingles y hinglish (hindi escrito en alfabeto latino y mezclado con ingles) desarrollado por altslate. Se trata de un full fine-tune del modelo base Qwen/Qwen3-0.6B, con 596.049.920 parametros, publicado bajo licencia Apache 2.0 y orientado a un caso de uso muy concreto: normalizar y traducir el lenguaje coloquial que millones de usuarios en India emplean en chats, publicaciones y resenas.

El problema que aborda es el code-mixing: textos como "mera order abhi tak deliver nahi hua, refund kab milega?" no son hindi estandar ni ingles, y los traductores genericos rinden mal con ellos. El modelo acepta una instruccion explicita (`Translate to English:` o `Translate to Hinglish:`) seguida del texto y devuelve la traduccion en la direccion solicitada, sin system prompt y con el modo de razonamiento desactivado (`enable_thinking=False`).

Su relevancia actual es practica: es un modelo pequeno (0.6B) que cabe en GPU de consumo, con versiones GGUF para llama.cpp, Ollama y LM Studio, y con resultados publicados frente a alternativas de mayor tamano en los conjuntos de test PHINC y COMI-LINGUA. No obstante, el propio autor advierte de que en la direccion Hinglish a ingles su modelo hermano `indic-chat-mt-small` (418M) obtiene mejores puntuaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3) |
| Parametros totales | 596.049.920 (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con textos de menos de ~350 tokens) |
| Tipos de cuantizacion | no disponible en la model card; existen versiones GGUF en `altslate/hinglish-translator-0.6b-GGUF` |
| Idiomas soportados | en, hi (hinglish como variante romanizada del hindi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1.2 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de Qwen/Qwen3-0.6B, un transformer decoder-only de 0.6B parametros. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO o SFT con preferencias; la model card solo indica que es un ajuste completo sobre el modelo base y que se empleo decodificacion greedy en todos los resultados reportados (la configuracion de generacion del modelo usa greedy por defecto).

Los datos de entrenamiento provienen de tres conjuntos: LingoIITGN/PHINC (publicaciones de redes sociales con traducciones humanas), LingoIITGN/COMI-LINGUA (corpus de code-mixing) y allenai/nllb. Los conjuntos de test de PHINC (3.000 filas) y COMI-LINGUA (muestra fija de 2.000 filas) se mantuvieron fuera del entrenamiento. El autor indica que el umbral de aceptacion se fijo antes del entrenamiento y que el test se ejecuto una sola vez sobre el modelo seleccionado con los conjuntos de desarrollo. El entrenamiento se limito a textos cortos, por debajo de aproximadamente 350 tokens.

## Capacidades

- Traduccion bidireccional ingles a hinglish y hinglish a ingles mediante instruccion explicita en el prompt.
- Manejo de texto code-mixed con slang y abreviaturas propias de redes sociales y chats.
- Generacion de texto autoregresiva estandar de un modelo causal (Qwen3-0.6B).
- Modo de razonamiento desactivable mediante `enable_thinking=False`; la model card recomienda mantenerlo apagado.
- Soporte de chat template de Qwen3 con mensajes de rol `user`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla de en/hi.

## Casos de uso

- Moderacion y analisis de resenas en plataformas de e-commerce indias: el modelo traduce resenas en hinglish a ingles para que los sistemas de analisis de sentimiento y clasificacion, entrenados en ingles, puedan procesarlas sin reentrenamiento.
- Atencion al cliente automatizada: conversion de mensajes de usuarios en hinglish a ingles antes de pasarlos a un bot o a un agente humano que opera en ingles, y generacion de respuestas en hinglish a partir de borradores en ingles.
- Normalizacion de datasets para investigacion en NLP: limpieza de corpus de redes sociales con code-mixing para construir conjuntos paralelos ingles-hinglish utilizables en tareas posteriores.
- Traduccion de contenido generado por usuarios (UGC) en foros y redes: conversion de publicaciones a ingles para indexacion, busqueda semantica o cumplimiento de politicas de contenido.
- Localizacion inversa de comunicaciones corporativas: adaptacion de avisos, notificaciones push y mensajes de soporte en ingles a un registro hinglish coloquial dirigido al publico indio.
- Preprocesamiento en pipelines de traduccion automatica mas grandes: uso del modelo como etapa de normalizacion previa a un traductor NMT de mayor tamano, aprovechando su bajo coste de inferencia (0.6B) y su disponibilidad en GGUF para despliegue en CPU.
- Prototipado rapido en entornos con recursos limitados: al caber en GPU de consumo y en CPU via llama.cpp/Ollama, sirve para validar flujos de traduccion en hinglish antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Metrica: chrF++ (0-100, mayor es mejor), en minusculas; BLEU entre parentesis. Decodificacion greedy con el prompt documentado por cada modelo.

| Hinglish a ingles | Tamano | PHINC test | COMI-LINGUA test |
|---|---|---|---|
| Este modelo | 0.6B | 51.2 (31.2) | 61.4 (41.1) |
| adityamangal98/hinglish2english-qwen2.5-1.5b | 1.5B | 49.4 (31.7) | 49.3 (26.6) |
| altslate/indic-chat-mt-small (solo Hinglish a ingles) | 418M | 57.0 (36.1) | 72.5 (54.7) |

| Ingles a hinglish | Tamano | PHINC test | COMI-LINGUA test |
|---|---|---|---|
| Este modelo | 0.6B | 43.8 (23.6) | 57.6 (33.6) |
| MihaiPopa-1/Qwen3-0.6B-English-Hinglish | 0.6B | 36.2 (19.4) | 38.3 (16.0) |
| Qwen/Qwen3-0.6B (base, sin fine-tune) | 0.6B | 37.4 (22.7) | 33.7 (12.6) |
| Hinglish-Project/llama-3-8b-English-to-Hinglish | 8B | 45.4 (27.1) | 47.2 (24.8) |

Evaluacion de fidelidad semantica por un modelo juez (Qwen3.8-27B en GGUF 4-bit), escala 1-5, sobre 300 filas del test de PHINC:

| Direccion y modelo | Media (1-5) | Valoradas 4 o 5 |
|---|---|---|
| Hinglish a ingles: este modelo | 2.81 | 34% |
| Hinglish a ingles: hinglish2english-qwen2.5-1.5b | 2.73 | 33% |
| Hinglish a ingles: indic-chat-mt-small | 3.37 | 48% |
| Ingles a hinglish: este modelo | 2.97 | 35% |
| Ingles a hinglish: llama-3-8b-English-to-Hinglish | 3.65 | 55% |
| Ingles a hinglish: MihaiPopa Qwen3-0.6B | 2.12 | 8% |
| Ingles a hinglish: Qwen3-0.6B base | 2.36 | 18% |

El autor advierte de que el juez es un modelo de la familia Qwen, lo que puede favorecer las salidas de modelos tambien basados en Qwen.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,2-1,5 GB para los pesos, mas overhead de activaciones y cache KV; el repo ocupa 1,2 GB.
- En cuantizacion GGUF (Q4/Q5/Q8), el modelo cabe holgadamente en menos de 1 GB de memoria, aunque no se publican tamanos exactos de cada fichero en la informacion disponible.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. Cabe en GPU de consumo de gama baja.
- Despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y llama.cpp, Ollama y LM Studio mediante el repo GGUF `altslate/hinglish-translator-0.6b-GGUF`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PHINC (Hinglish a ingles) | PHINC (Ingles a hinglish) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hinglish-translator-0.6b | 0.6B | no disponible | 51.2 chrF++ | 43.8 chrF++ | apache-2.0 | HF + GGUF |
| indic-chat-mt-small | 418M | no disponible | 57.0 chrF++ | no soportado | no disponible | HF, sin GGUF |
| hinglish2english-qwen2.5-1.5b | 1.5B | no disponible | 49.4 chrF++ | no soportado | no disponible | HF |
| MihaiPopa-1/Qwen3-0.6B-English-Hinglish | 0.6B | no disponible | no disponible | 36.2 chrF++ | no disponible | HF |
| llama-3-8b-English-to-Hinglish | 8B | no disponible | no disponible | 45.4 chrF++ | no disponible | HF |

## Limitaciones y advertencias

- En la direccion Hinglish a ingles, el modelo hermano `altslate/indic-chat-mt-small` (418M) supera a este en ambos conjuntos de test (57.0 frente a 51.2 en PHINC; 72.5 frente a 61.4 en COMI-LINGUA). El propio autor recomienda usar el modelo pequeno si solo se necesita esa direccion.
- En la direccion Ingles a hinglish, el modelo de 8B `llama-3-8b-English-to-Hinglish` obtiene mejor fidelidad semantica segun el juez (3.65 frente a 2.97 de media), aunque este modelo gana en chrF++ en PHINC y COMI-LINGUA.
- Segun la evaluacion con juez, aproximadamente dos de cada tres salidas de este modelo pierden parte del significado en textos de PHINC (34% valoradas con 4 o 5 en Hinglish a ingles; 35% en Ingles a hinglish).
- Entrenado solo con textos cortos (menos de ~350 tokens): no se debe esperar buen rendimiento en parrafos largos ni en documentos extensos.
- Requiere un formato de prompt estricto (`Translate to English:` o `Translate to Hinglish:` seguido de salto de linea y el texto), sin system prompt y con `enable_thinking=False`. Desviarse del formato puede degradar la calidad.
- Recomendacion de procesar un mensaje o frase cada vez; no se documenta comportamiento en conversaciones multi-turno.
- El juez de la evaluacion semantica es un modelo Qwen, lo que puede sesgar los resultados a favor de salidas generadas por modelos Qwen.
- Riesgo de alucinacion y de traducciones inexactas en slang o abreviaturas no vistas en entrenamiento; PHINC se describe como dificil (textos cortos, mucho slang, sin contexto).
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- Solo se documentan los idiomas en e hi; no hay soporte declarado para otras lenguas indias ni para hindi en escritura devanagari como salida (las referencias en devanagari no pueden coincidir con salidas en alfabeto latino, segun el autor).
- El modelo tiene un numero muy bajo de descargas (45) y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de comunidad amplia que lo valide.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/hinglish-translator-0.6b
- Version GGUF: https://huggingface.co/altslate/hinglish-translator-0.6b-GGUF
- Modelo hermano Hinglish a ingles: https://huggingface.co/altslate/indic-chat-mt-small
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Alternativa Hinglish a ingles: https://huggingface.co/adityamangal98/hinglish2english-qwen2.5-1.5b
- Alternativa Ingles a hinglish (0.6B): https://huggingface.co/MihaiPopa-1/Qwen3-0.6B-English-Hinglish
- Alternativa Ingles a hinglish (8B): https://huggingface.co/Hinglish-Project/llama-3-8b-English-to-Hinglish
- Dataset PHINC: https://huggingface.co/datasets/LingoIITGN/PHINC
- Dataset COMI-LINGUA: https://huggingface.co/datasets/LingoIITGN/COMI-LINGUA
- Dataset NLLB: https://huggingface.co/datasets/allenai/nllb
