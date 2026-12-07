# capyctl/gpt-oss-20b-MXFP4-FP8

## Resumen

gpt-oss-20b-MXFP4-FP8 es una conversión cuantizada del modelo openai/gpt-oss-20b, publicada por el usuario capyctl. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint derivado en el que se preservan los expertos originales en MXFP4 (grupo 32, escalas E8M0) del modelo de OpenAI y se convierten las 96 matrices de atención Q/K/V/O a FP8 E4M3 con escalas multiplicativas FP32 por canal de salida. La cabeza de salida, el embedding de entrada, los routers, las normas y los sesgos se mantienen en BF16 original, byte a byte.

El checkpoint está pensado para servirse con vLLM (validado sobre vLLM 0.32.0 en una única NVIDIA GB10) y emplea el formato de serialización Quark para los pesos de los expertos. El objetivo declarado es reducir el tráfico de pesos por token en decodificación batch-uno, pasando de 3,708 GB/token en el checkpoint de OpenAI a 3,072 GB/token, una reducción aritmética del 17,2 % del payload.

La relevancia de esta ficha es doble: por un lado documenta una receta concreta de cuantización mixta (MXFP4 + FP8 + BF16) sobre un MoE ya cuantizado nativamente, y por otro aporta mediciones de velocidad, precisión y recuperación en contexto largo frente al checkpoint original y a otras builds públicas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia gpt-oss), expertos MXFP4 originales, atención FP8 E4M3, cabeza y routers BF16 |
| Parametros totales | 11.359.608.384 (dato real de safetensors); el nombre comercial "20b" no coincide con el conteo del repo |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 131.072 tokens (contexto de servicio medido) |
| Tipos de cuantizacion | MXFP4 (expertos, grupo 32, escalas E8M0), FP8 E4M3 (atención Q/K/V/O, escalas FP32 por canal de salida), BF16 (cabeza de salida, embedding, routers, normas, sesgos); KV cache FP8 E4M3 en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout Quark para vLLM); 13,2 GB de repo, payload de tensores de 13.125.022.848 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia gpt-oss de OpenAI. Esta conversión no reentrena ni hace fine-tuning: parte del commit `6cee5e81ee83917806bbde320786a8fb61efebee` de openai/gpt-oss-20b y aplica una transformación de layout y precisión. Los pesos de los expertos conservan el MXFP4 original con grupo de 32 y escalas E8M0, serializados de forma reversible por experto en formato Quark; los sesgos de experto permanecen en BF16 idénticos byte a byte. Las 96 matrices de atención Q/K/V/O se convierten a FP8 E4M3 con escalas multiplicativas FP32 por canal de salida y cuantización dinámica por token en tiempo de ejecución. La cabeza de salida y el embedding de entrada siguen sin atar (untied) y en BF16 original, igual que routers, normas, attention sinks y demás sesgos.

La model card documenta una auditoría de conversión sobre 459 tensores de origen y 5.019 candidatos: los 144 tensores empaquetados de pesos, escalas y sesgos de experto se reconstruyen de forma byte-idéntica, los 96 pares peso/escala de atención cumplen la regla de conversión y el resto queda sin cambios. La innovación técnica destacable no es algorítmica sino de empaquetado: mantener los expertos en MXFP4 nativo evita recuantizar el componente de mayor peso, mientras que mover solo la atención a FP8 reduce lecturas sin tocar la cabeza, que en la implementación instalada de GPT-OSS en vLLM no propaga configuración de cuantización a su head. No se especifican en la información disponible datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) más allá de los heredados del modelo base de OpenAI.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline text-generation y tags conversational.
- Razonamiento con esfuerzo configurable (las mediciones usan reasoning effort low) y un tope de tokens de finalización que incluye el razonamiento.
- Resolución de problemas matemáticos de tipo GSM8K: 237/250 en la evaluación reportada.
- Uso de herramientas (tool calling / function calling): 30/30 en el conjunto de pruebas de herramientas del autor.
- Recuperación en contexto largo: 48/48 observaciones correctas con documentos de 32k, 64k, 96k y 111k tokens de entrada exactos.
- Servicio con KV cache en FP8 E4M3 y contexto de 131.072 tokens en vLLM.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada (la model card no los documenta para este checkpoint).

## Casos de uso

- Servicio de chat en producción con vLLM: el checkpoint está validado sobre vLLM 0.32.0 en una GB10 con 131k de contexto y KV en FP8; encaja en despliegues donde se quiere reducir el tráfico de pesos por token (3,072 GB/token frente a 3,708 GB/token del original) sin cambiar de motor.
- Razonamiento matemático asistido: con 237/250 en GSM8K bajo un tope de 8.192 tokens totales, es adecuado para pipelines de resolución de problemas con verificación posterior, no para cálculo crítico sin revisión.
- Agentes con tool calling: 30/30 en las pruebas de herramientas del autor permiten integrarlo en flujos de llamada a APIs, consulta de datos y orquestación multi-paso, con la cautela de que el conjunto de pruebas es reducido.
- Análisis de documentos largos y recuperación: con contexto de 131k y 48/48 aciertos de recuperación entre 32k y 111k tokens, sirve para resumir contratos, extraer datos de informes extensos o responder preguntas sobre corpus de decenas de miles de tokens.
- Generación de código en asistentes IDE: el conjunto de pruebas incluye prompts de chat y código; el rendimiento de 57,77 tokens/s en un stream y 196,71 tokens/s agregados con ocho streams permite autocompletado y generación de funciones en entornos con una sola GPU.
- Evaluación comparativa de cuantizaciones: al publicar auditoría de tensores y mediciones frente a OpenAI, LMSYS BF16, NVFP4 de shanjiaz y mmangkad, RedHatAI y llama.cpp, es útil como referencia para decidir qué build desplegar en vLLM.
- Despliegue en hardware de una sola GPU con memoria limitada: el payload de 13,2 GB y la reducción de lecturas lo hacen candidato para nodos con una GB10 u otras GPU de capacidad similar, siempre que se acepte la dependencia del layout Quark.

## Benchmarks y rendimiento

Mediciones del autor sobre una NVIDIA GB10, TP1, contexto 131.072, KV FP8 E4M3, LMCache off, temperatura cero y reasoning effort low. Ocho prompts fijos de chat/código, un calentamiento y tres rondas medidas, tope de 512 tokens de finalización incluyendo razonamiento.

| Checkpoint y setup | 1 stream (tok/s) | 8 streams agregado (tok/s) | TTFT 24k, 1/4 streams (s) | GSM8K | Tools |
|---|---:|---:|---|---:|---:|
| Este checkpoint, vLLM 0.32.0, sin drafter | 57,77 | 196,71 | 3,543 / 9,601 | 237/250 | 30/30 |
| OpenAI, mismo vLLM 0.32.0 | 45,81 | 184,07 | 3,760 / 10,141 | 236/250 | 30/30 |
| OpenAI en SGLang 0.5.22, 131k, sin drafter | 44,85 | 178,67 | 3,180 / 12,236 | 232/250 | 30/30 |
| LMSYS gpt-oss-20b-bf16, mismo vLLM, MoE BF16 | 28,22 | 70,14 | no medido | 237/250 | 30/30 |
| ggml-org MXFP4/Q8_0, llama.cpp b12242, sin drafter | 76,16 | 145,87 | 6,092 / 18,688 | 237/250, un cap hit | 30/30 |

Decodificación en contexto largo (un stream, tres rondas por documento, tope 512 tokens, sin prefix caching):

| Tokens de entrada exactos | Este checkpoint (tok/s) | OpenAI, mismo vLLM | Referencia |
|---:|---:|---:|---:|
| 8.000 | 56,35 | 44,85 | 43,67 |
| 32.000 | 52,23 | 42,18 | 40,32 |
| 64.000 | 47,57 | 39,17 | 36,71 |
| 110.000 | 42,54 | 35,50 | 32,48 |

El autor reporta un 26,1 % más de velocidad a un stream y un 6,9 % a ocho streams frente al checkpoint de OpenAI en el mismo vLLM. La comparación con SGLang y llama.cpp mezcla motor y checkpoint, por lo que no aísla el efecto de la cuantización. La diferencia de un acierto en GSM8K no se presenta como ventaja de precisión.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 13,2 GB y el payload de tensores es de 13.125.022.848 bytes; a ello hay que sumar KV cache (FP8 E4M3 en las pruebas), activaciones y scratch. Con contexto de 131k la KV cache crece de forma significativa y no se cuantifica en la información disponible.
- GPU validadas: una NVIDIA GB10 con vLLM 0.32.0, TP1, sin drafter.
- GPU recomendadas: no se documentan otras; por tamaño de pesos cabría esperar GPUs con 24 GB o más, pero no hay medición publicada en la información disponible.
- Cabe en GPU de consumo: no confirmado; el peso en sí (13,2 GB) es compatible con GPUs de 24 GB, pero la KV cache a 131k y el soporte del layout Quark en vLLM deben validarse.
- Opciones de despliegue: vLLM 0.32.0 es el motor validado; el layout Quark es específico de este checkpoint. No se documenta soporte en llama.cpp, Ollama o TGI para esta conversión concreta.
- Latencia y throughput: 57,77 tok/s a un stream y 196,71 tok/s agregados a ocho streams en GB10; TTFT de 3,543 s a 24k con un stream y 9,601 s con cuatro; decodificación de 56,35 tok/s a 8k de entrada y 42,54 tok/s a 110k.

## Comparativa con modelos similares

| Modelo | Parametros (repo) | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| capyctl/gpt-oss-20b-MXFP4-FP8 | 11.359.608.384 | 131.072 | 57,77 tok/s 1 stream; 237/250 GSM8K; 30/30 tools | apache-2.0 | Hugging Face, vLLM 0.32.0 |
| openai/gpt-oss-20b | no disponible en la informacion | 131.072 en las pruebas | 45,81 tok/s 1 stream; 236/250 GSM8K; 30/30 tools | apache-2.0 (heredada) | Hugging Face, vLLM y SGLang |
| lmsys/gpt-oss-20b-bf16 | no disponible en la informacion | no medido | 28,22 tok/s 1 stream; 237/250 GSM8K; 30/30 tools | no disponible | Hugging Face |
| shanjiaz/gpt-oss-20b-nvfp4-modelopt | no disponible en la informacion | no disponible | falla al cargar en vLLM 0.32.0 (KeyError en w2_bias) | no disponible | Hugging Face |
| mmangkad/gpt-oss-20b-nvfp4 | no disponible en la informacion | no disponible | mismo fallo de loader; sin métricas | no disponible | Hugging Face |
| RedHatAI/gpt-oss-20b | no disponible en la informacion | no disponible | shards idénticos byte a byte a OpenAI; sin benchmark duplicado | no disponible | Hugging Face |
| ggml-org MXFP4/Q8_0 (llama.cpp) | no disponible en la informacion | no disponible | 76,16 tok/s 1 stream; 145,87 agregado; 237/250 GSM8K con un cap hit | no disponible | llama.cpp b12242 |

## Limitaciones y advertencias

- El checkpoint depende del layout Quark y de vLLM 0.32.0; fuera de ese entorno no hay garantía de carga. Las builds NVFP4 comparadas fallan en el mismo vLLM por el sesgo de experto, lo que ilustra la fragilidad de estos layouts.
- La comparación de velocidad frente a SGLang y llama.cpp mezcla motor y checkpoint; no debe atribuirse toda la diferencia a la cuantización.
- La ventaja de GSM8K es de un solo acierto (237 frente a 236); no constituye evidencia de mayor precisión.
- El resultado de llama.cpp en GSM8K incluye un cap hit por espacios Unicode, por lo que no es una pasada limpia de revisión de salida.
- La cabeza de salida permanece en BF16 porque la implementación instalada de GPT-OSS en vLLM no propaga la configuración de cuantización a su head; no se puede habilitar una cabeza FP8 solo con la declaración del checkpoint.
- El nombre "20b" no coincide con los 11.359.608.384 parámetros del repo; conviene usar el conteo real para planificar memoria.
- No hay datos publicados de sesgos, idiomas soportados ni evaluación de alucinación en la información disponible.
- El conjunto de pruebas de herramientas es de 30 casos y el de GSM8K de 250; son muestras pequeñas para conclusiones de producción.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base de OpenAI; conviene revisar la model card original.
- El autor no reporta mediciones de VRAM con contexto largo ni de throughput con prefix caching activado, lo que limita la planificación de capacidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/capyctl/gpt-oss-20b-MXFP4-FP8
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio CapyCTL: https://github.com/edurdias/capyctl
- Recetas de conversión CapyCTL: https://github.com/edurdias/capyctl-recipes/blob/main/vllm/gpt-oss-20b-capyctl-gb10/convert/checkpoint-audit.json
- LMSYS gpt-oss-20b-bf16: https://huggingface.co/lmsys/gpt-oss-20b-bf16
- shanjiaz gpt-oss-20b-nvfp4-modelopt: https://huggingface.co/shanjiaz/gpt-oss-20b-nvfp4-modelopt
- mmangkad gpt-oss-20b-nvfp4: https://huggingface.co/mmangkad/gpt-oss-20b-nvfp4
- RedHatAI gpt-oss-20b: https://huggingface.co/RedHatAI/gpt-oss-20b
