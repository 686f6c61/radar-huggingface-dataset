# Alex-CT/Qwen4-35B-A3B-Pascal-GGUF

## Resumen

Qwen4-35B-A3B-Pascal-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B de Qwen, publicada por Alex-CT. La intencion del autor es que el modelo funcione en tarjetas NVIDIA de arquitectura Pascal (Quadro P-series, GTX 10-series y Tesla P-series), aprovechando la unidad DP4A de 8 bits de estas GPU, que no disponen de nucleos tensor para BF16/FP16 acelerado.

El modelo es un MoE de 35 000 millones de parametros totales con 3 000 millones activos por token, y admite entrada de texto e imagen (pipeline image-text-to-text). El archivo principal integra la cabeza de borrador (draft head) para decodificacion especulativa via MTP, y se distribuye con un proyector multimodelo separado de 0,5 GB. Su relevancia actual reside en ofrecer una via practica de ejecucion de un MoE de 35B con vision sobre hardware Pascal de segunda mano, hardware con limites estrictos de memoria (16-24 GB por tarjeta).

La cuantizacion esta pensada para maximizar la fidelidad respecto al BF16 original con cuantizacion mixta (expertos en IQ4_XS, tensores densos y cabeza de salida en Q8_0, router en F32) y requiere un fork especifico de llama.cpp, no la version oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con soporte multimodal (texto e imagen) y cabeza de borrador MTP |
| Parametros totales | 35B segun model card (56.510.908.288 segun metadatos del Hub para los pesos completos del modelo base) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | No especificada en la informacion disponible; la evaluacion de KLD se realizo con contexto de 8192 tokens |
| Tipos de cuantizacion | IQ4_XS para expertos, Q8_0 para tensores densos y cabeza de salida, F32 para el router; K/V cache en IQ4_NL; proyector de imagen en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); archivos: `Qwen4-35B-A3B-Pascal-IQ4_XS.gguf` (42,5 GB) y `mmproj-Qwen4-35B-A3B-Pascal-Q8_0.gguf` (0,5 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo Qwen4 en configuracion Mixture of Experts: 35B de parametros totales con 3B activos por token. La cuantizacion del autor aplica GPTQ a los pesos de expertos en formato IQ4_XS, mantiene los tensores densos y la cabeza de output en Q8_0 y el router en F32 para evitar deriva en la seleccion de expertos. Un dato relevante es que aproximadamente 22 GB del archivo corresponden a la tabla de palabras por capa (embedding), que permanece en memoria principal.

La distribucion incluye dos piezas funcionales: una cabeza de borrador (draft head) MTP embebida en el archivo principal, que habilita decodificacion especulativa, y un proyector multimodal `mmproj` de 0,5 GB que permite la entrada de imagenes. El autor reporta una mejora de KLD frente al modelo BF16 sin cuantizar respecto a una version anterior del archivo: 0,0321 de media en chats reales (-14 %), 0,0254 en codigo (-6 %) y 0,0427 en Wikipedia (-12 %), con tasas de coincidencia en la primera eleccion de token del 94,3 %, 96,0 % y 92,4 % respectivamente. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y codigo, segun los dominios evaluados en la tabla de KLD (chats reales, codigo, Wikipedia).
- Comprension de imagenes: pipeline `image-text-to-text` con proyector dedicado.
- Decodificacion especulativa mediante cabeza de borrador MTP integrada en el archivo principal.
- Ejecucion sobre hardware Pascal via DP4A (unidades de enteros de 8 bits).
- Servidor compatible con API de OpenAI a traves de `llama-server` (tag `endpoints_compatible`), con soporte de multiples slots (`-np 4`).
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling, function calling y agentes: no disponibles explicitamente en la informacion.

## Casos de uso

- Servicio de chat con vision en laboratorios con GPU Pascal: desplegar `llama-server` con el proyector y servir conversaciones con imagenes sobre Quadro P5000/P6000 o GTX 10-series, aprovechando la cuantizacion DP4A para mantener el modelo en dos tarjetas de 16-24 GB.
- Asistente local con contexto de 8192 tokens sobre corpus tecnico: el autor valido calidad en chats reales y codigo a esa longitud; util para entornos sin acceso a la nube.
- Procesamiento de imagenes documentales y capturas con preguntas en texto: el proyector multimodal permite clasificar o describir imagenes combinadas con instrucciones en el mismo prompt.
- Inferencia de bajo coste con decodificacion especulativa: la cabeza MTP integrada permite obtener 91-109 tokens/s de escritura en dos GPU overclockeadas, adecuado para prototipos interactivos.
- Evaluacion de modelos Qwen4 en hardware antiguo: como referencia para investigadores que necesitan medir el impacto de la cuantizacion mixta IQ4_XS/Q8_0/F32 frente al BF16.
- Despliegue de varios slots concurrentes (`-np 4`) para pequenos grupos de usuarios internos, ajustando la memoria principal (~22 GB para la tabla de palabras) y las tarjetas disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros estandar). El autor solo aporta metricas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| KLD medio en chats reales (24570 tokens) | 0,0321 (vs. 0,0373 en la version anterior; -14 %) |
| KLD medio en codigo (24570 tokens) | 0,0254 (vs. 0,0272; -6 %) |
| KLD medio en Wikipedia (8190 tokens) | 0,0427 (vs. 0,0485; -12 %) |
| Mediana KLD en chats reales | 0,0034 |
| Mediana KLD en codigo | 0,0008 |
| Mediana KLD en Wikipedia | 0,0130 |
| Coincidencia primera eleccion (chats / codigo / Wikipedia) | 94,3 % / 96,0 % / 92,4 % |
| Velocidad de lectura, 2 x Quadro P6000 OC (24 GB) | 2.060 tokens/s |
| Velocidad de escritura, 2 x Quadro P6000 OC (24 GB) | 109,3 tokens/s |
| Velocidad de lectura, 2 x Quadro P5000 OC (16 GB) | 1.717 tokens/s |
| Velocidad de escritura, 2 x Quadro P5000 OC (16 GB) | 91,2 tokens/s |

Condiciones declaradas: prompt de ~7.650 tokens, 400 tokens generados con la cabeza de borrador, mediana de tres respuestas tras arranque limpio; K/V cache en IQ4_NL para la evaluacion de KLD.

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 42,5 GB y el proyector 0,5 GB; el autor indica que "cabe en dos tarjetas de 16 GB", con ~22 GB adicionales de RAM principal para la tabla de palabras.
- GPU recomendadas: Quadro P6000 (24 GB), Quadro P5000 (16 GB), Tesla P-series; el soporte se extiende a GTX 10-series y Quadro P-series en general.
- No cabe en una unica GPU consumer de 8-12 GB; en 24 GB (RTX 4090) no esta garantizado por el reparto declarado por el autor, que asume dos tarjetas de 16 GB minimo.
- Despliegue: exclusivamente via el fork `llama.cpp-pascal` (`llama-server`). No probado con llama.cpp oficial. Ejemplo de arranque: `./bin/llama-server -m Qwen4-35B-A3B-Pascal-IQ4_XS.gguf --mmproj mmproj-Qwen4-35B-A3B-Pascal-Q8_0.gguf -ngl 99 -sm tensor --fit on -c 0 -np 4 --spec-type draft-mtp --port 8080`; con una sola tarjeta se omite `-sm tensor`.
- Latencia y throughput: 2.060 tokens/s de lectura y 109,3 tokens/s de escritura con 2 x P6000 overclockeadas; 1.717 y 91,2 tokens/s con 2 x P5000 overclockeadas (prompt ~7.650 tokens, cabeza MTP activa).
- Opciones no disponibles: vLLM, TGI, Ollama y las cuantizaciones GGUF habituales de llama.cpp oficial no aparecen soportadas en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pascal-GGUF (este) | 35B totales / 3B activos | no especificada (validado a 8192) | Apache-2.0 | GGUF para fork `llama.cpp-pascal` | Vision via proyector; cuantizacion mixta IQ4_XS/Q8_0/F32; decodificacion especulativa MTP |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | pesos originales en Hugging Face | Modelo base en BF16; punto de partida de esta cuantizacion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No hay datos de otros MoE comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere el fork `llama.cpp-pascal` (https://github.com/AlexSkellington/llama.cpp-pascal); el autor no lo ha probado con el llama.cpp oficial y no garantiza su funcionamiento alli.
- Aproximadamente 22 GB del archivo corresponden a la tabla de palabras que se mantiene en RAM principal; equipos con menos de 22 GB de RAM libre no podran cargar el modelo completo.
- La velocidad de escritura depende del texto generado; los valores publicados son medianas en un caso concreto (prompt ~7.650 tokens, salida de 400 tokens) y con overclock.
- La fidelidad respecto al BF16 es imperfecta: KLD medio de 0,0321 en chats reales con un ~5,7 % de casos en que la primera eleccion de token difiere; los errores de cuantizacion pueden acumularse en secuencias largas.
- La evaluacion de KLD se realizo con K/V cache en IQ4_NL y contexto de 8192; el comportamiento a contextos mayores no esta documentado.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion; se recomienda evaluar antes de uso en produccion.
- Riesgo de alucinacion: no documentado por el autor; inherente a los modelos generativos, especialmente en tareas con imagenes.
- La licencia Apache-2.0 del modelo base permite uso comercial; no obstante, no hay declaracion explicita del autor sobre terminos adicionales para el archivo cuantizado mas alla de la licencia heredada.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la idoneidad para tareas especificas no esta demostrada empiricamente.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Alex-CT/Qwen4-35B-A3B-Pascal-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp para Pascal: https://github.com/AlexSkellington/llama.cpp-pascal
