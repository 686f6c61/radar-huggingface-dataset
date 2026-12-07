# kabcnd/Kenzan-Inkling2-26B-HexaCore-GGUF

## Resumen

Kenzan-Inkling2-26B-HexaCore es una cuantizacion hibrida quirurgica del modelo base thinkingmachines/Inkling-2-Mini, un MoE de 26.066.005.504 parametros totales con 24 capas fisicas que se despliegan en 48 capas logicas mediante tres pasadas recursivas sobre un nucleo de 12 capas, con 128 expertos por capa y enrutamiento Top-8 sigmoide. El autor, kabcnd, publica el resultado en formato GGUF con una mezcla de precisiones que combina un backbone siempre en alta precision (Q8_0, F32, F16), una "corona ternaria" en Q2_0 con rotaciones FWHT-128 y un "pin grid" Q4_0 en las capas pares del nucleo recursivo (6, 8, 10, 12, 14, 16).

El objetivo declarado es conseguir que un modelo de 26B con arquitectura MoE looped quepa en 16 GB de memoria unificada de Apple Silicon sin recurrir a swap del sistema. El GGUF final ocupa 9,70 GiB, frente a los aproximadamente 52 GB de los pesos originales, y el autor reporta 18,80 t/s en modo estatico de tres pasadas y 24,21 t/s en modo Skip-P2 sobre un Mac mini M6 con 16 GB.

La relevancia actual del artefacto es doble: por un lado demuestra tecnicas de cuantizacion no uniforme con rotaciones Hadamard (FWHT-128) para estabilizar la fase en arquitecturas con pasadas recursivas; por otro, requiere un runtime llama.cpp parcheado con soporte para la arquitectura `inkling2`, lo que limita su uso a entornos controlados. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE looped (arquitectura `inkling2`), 24 capas fisicas desplegadas en 48 capas logicas mediante 3 pasadas recursivas sobre un nucleo de 12 capas |
| Parametros totales | 26.066.005.504 |
| Parametros activos | no disponible (128 expertos por capa, enrutamiento Top-8 sigmoide) |
| Longitud de contexto | no disponible en la model card; el ejemplo de lanzamiento usa `-c 2048` |
| Tipos de cuantizacion | Hibrida: Q8_0 / F32 / F16 en backbone, Q2_0 ternario (1.58 bits) con FWHT-128 en capas prelude, impares del nucleo y coda, Q4_0 con FWHT-128 en capas pares del nucleo (6, 8, 10, 12, 14, 16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Kenzan-Inkling-2-mini-26B-HexaCore-Q4_0-M6-16G.gguf`, 9,70 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas fisicas y 128 expertos por capa con enrutamiento Top-8 sigmoide. La innovacion estructural es el bucle recursivo: un nucleo de 12 capas se recorre tres veces (Pass 1 de descomposicion de hipotesis, Pass 2 de refinamiento iterativo, Pass 3 de proyeccion ortogonal hacia la coda), lo que da 48 capas logicas efectivas. El modelo incorpora convoluciones cortas recurrentes (`sconv`), sesgos de posicion relativa, attention sinks y compuertas de mensaje entre pasadas.

La cuantizacion del autor no es uniforme. El backbone (embeddings, RMSNorms, proyecciones de atencion wq/wk/wv/wo/wqkv_gate, sconv, sesgos de posicion relativa, attention sinks y compuertas cross-pass) se mantiene en Q8_0, F32 o F16. Los expertos de las capas prelude (0-5), las capas impares del nucleo (7, 9, 11, 13, 15, 17) y la coda (18-23) se cuantizan a ternario Q2_0 (1.58 bits) con FWHT-128 y AWQ `inv_s_gu`, destilados con alineamiento KL de Stage 2B y un esqueleto LoRA de rango 16 fusionado. Las capas pares del nucleo (6, 8, 10, 12, 14, 16) se anclan en Q4_0 con FWHT-128 partiendo de los pesos NVFP4 originales con de-interleaving `Interleave(dim=1)`, para evitar deriva de fase a lo largo de las tres pasadas.

El runtime parcheado de llama.cpp anade un controlador de fase adaptativo que decide por token entre el esquema completo `[0, 1, 2]` y el esquema `[0, 2]` (Skip-P2) en funcion del margen de logits del token anterior, con proteccion de los tres primeros tokens generados (`INKLING2_GUARD_TOKENS=3`). Tambien existe un modo de estiramiento conformal `[0, 1, 1, 2]` para tokens dificiles. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso gracias a las tres pasadas recursivas del nucleo.
- Razonamiento evaluado en el benchmark interno `BENCH_12` del autor (9/12 aciertos en el build HexaCore, 11/12 en la variante de nucleo completo en 4 bits).
- Generacion de codigo y prosa, medida mediante perplejidad en el conjunto Code+Prose del autor (5,2664 en HexaCore).
- Enrutamiento adaptativo por token entre dos esquemas de pasadas, lo que permite intercambiar latencia por calidad.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni de vision o audio.
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.

## Casos de uso

- Inferencia local en Apple Silicon de 16 GB: el modelo cabe en 9,70 GiB y el autor verifica ausencia de swap en un Mac mini M6 con 16 GB, por lo que sirve para prototipado y demos en portatiles y mini-PC con memoria unificada.
- Razonamiento en el borde sin conexion: el binario GGUF y el runtime parcheado permiten desplegar un modelo de 26B en un equipo de escritorio sin GPU dedicada, util para entornos con requisitos de privacidad.
- Evaluacion de tecnicas de cuantizacion: el artefacto documenta una receta reproducible (backbone en alta precision, ternario en capas perifericas, Q4_0 en capas pares del nucleo) que sirve como referencia para experimentos con otros MoE looped.
- Servicio HTTP local con `llama-server`: el ejemplo de lanzamiento expone el modelo en `127.0.0.1:11435` con alias `kenzan-inkling-2-mini:26b-hexacore`, util para integrarlo en herramientas de desarrollo que consuman una API compatible con OpenAI.
- Ajuste de latencia por carga: el modo Skip-P2 (24,21 t/s) y el modo estatico de tres pasadas (18,80 t/s) permiten elegir el compromiso entre velocidad y calidad segun la tarea, por ejemplo Skip-P2 para chat interactivo y tres pasadas para generacion de codigo.
- Investigacion sobre deriva de fase en modelos recursivos: la combinacion de FWHT-128 y pins Q4_0 en capas pares ofrece un caso de estudio para quienes trabajan con rotaciones Hadamard y cuantizacion ternaria.

## Benchmarks y rendimiento

Datos reportados por el autor sobre un Mac mini M6 con 16 GB de memoria unificada:

| Variante | Tamano GGUF | BENCH_12 | PPL Code+Prose (256 tok) | llama-bench `[0,1,2]` (pp128 / tg64) | llama-bench Skip-P2 `[0,2]` (pp128 / tg64) | Swap en 16 GB |
|---|---|---|---|---|---|---|
| Q2_0-Q8_0 (todo 1.58 bits) | 8,09 GiB | 8/12 (66,7%) | 5,3718 | 300,44 / 19,68 t/s | 406,51 / 26,57 t/s | Ninguno |
| HexaCore (pins Q4_0 en 6, 8, 10, 12, 14, 16) | 9,70 GiB | 9/12 (75,0%) | 5,2664 | 286,06 / 18,80 t/s | 384,35 / 24,21 t/s | Ninguno |
| Core 6-17 Q4_0 (nucleo completo en 4 bits) | 11,31 GiB | 11/12 (91,7%) | 5,0233 | 278,17 / 8,18 t/s | 375,13 / 13,07 t/s | Si |

En modo adaptativo (`INKLING2_ADAPTIVE=1`, margen 1,1, guard de 3 tokens), el autor reporta que `BENCH_12` se completa en 18,75 s, equivalentes a 15,36 t/s de extremo a extremo por HTTP incluyendo el prefill. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 9,70 GiB para el fichero GGUF HexaCore; el autor verifica funcionamiento sin swap en 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con Metal (el autor valida en Mac mini M6 de 16 GB). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB o mas; no se documenta compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente llama.cpp parcheado con soporte `LLM_ARCH_INKLING2` (el llama.cpp upstream no puede cargar estos GGUF). El autor usa `llama-server` con `-ngl 99 -c 2048 -np 1`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 18,80 t/s en generacion con tres pasadas estaticas, 24,21 t/s en Skip-P2 y 15,36 t/s de extremo a extremo por HTTP en modo adaptativo; prefill de 286,06 t/s (`pp128`) en tres pasadas y 384,35 t/s en Skip-P2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Inkling2-26B-HexaCore | 26,07B totales | no disponible | GGUF hibrido Q2_0/Q4_0/Q8_0 | Apache 2.0 | Hugging Face, requiere llama.cpp parcheado |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B totales | no disponible | pesos originales (NVFP4 en el nucleo segun la model card) | no disponible en la informacion proporcionada | Hugging Face |
| Variante Q2_0-Q8_0 del mismo autor | 26,07B totales | no disponible | GGUF todo ternario 1.58 bits | Apache 2.0 | Hugging Face, 8,09 GiB |
| Variante Core 6-17 Q4_0 del mismo autor | 26,07B totales | no disponible | GGUF con nucleo completo en 4 bits | Apache 2.0 | Hugging Face, 11,31 GiB, usa swap en 16 GB |

No se dispone de datos de benchmarks estandar para comparar con modelos de otras familias de tamano similar; la comparacion se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- Requiere un runtime llama.cpp parcheado con soporte `LLM_ARCH_INKLING2`; el llama.cpp upstream no carga estos ficheros, lo que bloquea su uso en la mayoria de stacks estandar.
- Solo soporta ingles segun el campo `language` de la model card; no se documenta capacidad multilingue.
- No se documenta la longitud de contexto maxima del modelo base; el ejemplo de lanzamiento limita a 2048 tokens, insuficiente para tareas de contexto largo.
- Los benchmarks reportados son internos del autor (`BENCH_12`, perplejidad Code+Prose) y no equivalentes a MMLU, HumanEval o GSM8K, por lo que no son comparables con resultados publicados de otros modelos.
- La cuantizacion ternaria en capas perifericas reduce la calidad: 9/12 en `BENCH_12` frente a 11/12 de la variante con nucleo completo en 4 bits, que a su vez requiere swap en 16 GB.
- El modo adaptativo y el Skip-P2 modifican el grafo de computo por token; el autor advierte que el esquema Skip-P2 debe preservar la alineacion de KV y `conv_state`, lo que implica riesgo de comportamiento anomalo si se combinan variables de entorno de forma incorrecta.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser una cuantizacion agresiva de un modelo base, es previsible que la alucinacion aumente respecto al original, aunque no hay medicion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un runtime parcheado y no publicado como paquete estable supone un coste de mantenimiento en produccion.
- La model card incluye una peticion de donaciones y enlaces externos; no forman parte de la funcionalidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabcnd/Kenzan-Inkling2-26B-HexaCore-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de Prism ML (inspiracion en cuantizacion ternaria): https://huggingface.co/prism-ml
- Pagina de donaciones del autor: https://ko-fi.com/kabcpc
