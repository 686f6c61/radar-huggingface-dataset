# milemileman/MileOne-RP-Qwen4-35B-A3B

## Resumen

MileOne-RP-Qwen4-35B-A3B es un ajuste fino (fine-tune) de tipo roleplay y prosa literaria construido sobre Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parametros con 3B activos. Lo desarrolla milemileman como primer lanzamiento publico de la serie MileMile, y esta pensado para mejorar la voz de personaje, el subtexto y el ritmo de escena sin degradar el seguimiento de contexto largo ni las trazas de razonamiento del modelo base. El objetivo declarado es mantener un rendimiento rapido en hardware de consumo con 16 GB de VRAM y 32 GB de RAM.

El entrenamiento emplea una LoRA restringida a los expertos compartidos (shared-expert-only LoRA) de solo 9,83M parametros, un 0,03% de los pesos totales, junto con un enmascaramiento de las etiquetas think limitado a la prosa. Esto lo convierte en un experimento de bajo coste (27 minutos de entrenamiento) que busca preservar las capacidades del modelo base mientras especializa el estilo narrativo.

Es relevante ahora porque demuestra que un ajuste minimo sobre un MoE grande puede competir con fine-tunes de peso completo en tareas de roleplay, y porque se distribuye unicamente como GGUF cuantizado IQ4_XS, listo para llama.cpp en equipos de consumo. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos compartidos, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (~56,4B en safetensors; 35B nominales del modelo base) |
| Parametros activos | 3B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (embeddings por capa en iq4_nl, output.weight en q6_k); pesos BF16 fusionados como origen |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo publicado, ~29,07 GiB / 31,21 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura de mezcla de expertos con expertos compartidos y aproximadamente 3B parametros activos por token. Sobre esa base se aplico una LoRA limitada exclusivamente a los expertos compartidos, con 9,83M parametros entrenables (0,03% del total), y un esquema de enmascaramiento de las etiquetas think que afecta solo a la prosa. El entrenamiento combino SFT y RPO (un metodo de preferencia) y duro 27 minutos. Los pesos resultantes se fusionaron en BF16 y se convirtieron a GGUF con las herramientas oficiales de llama.cpp (convert_hf_to_gguf.py y llama-quantize).

La innovacion principal es el enfoque de bajo coste: al tocar solo los expertos compartidos se preservan las capacidades generales y el seguimiento de contexto largo del modelo base, mientras se especializa el registro literario. El resultado se distribuye unicamente en IQ4_XS, una cuantizacion agresiva que mantiene el modelo por debajo de los 32 GB y permite ejecutarlo en configuraciones de consumo.

## Capacidades

- Generacion de texto creativo: prosa literaria, narrativa de ficcion y escritura de escenas.
- Roleplay multi-turno con enfasis en voz de personaje, subtexto y ritmo de escena.
- Razonamiento con trazas think (etiquetas think) preservado del modelo base, con presupuesto de razonamiento configurable.
- Seguimiento de contexto largo, validado en pruebas de roleplay de contexto extendido.
- Generacion sin rechazos en las pruebas realizadas (0 rechazos en 20 sesiones de RP-Bench).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Compatibilidad con SillyTavern y flujos de roleplay conversacional.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo mantiene voz de personaje y coherencia en sesiones multi-turno, con seguimiento de contexto largo validado en el conjunto RP-9.
- Escritura de ficcion por entregas: genera prosa con control de ritmo y subtexto, adecuado para relatos y novelas serializadas en ingles.
- Prototipado de personajes para videojuegos narrativos: permite iterar dialogos y respuestas de NPC con un tono consistente antes de la produccion.
- Generacion de escenas para talleres de escritura: sirve como borrador rapido de escenas con conflicto y dialogo, reduciendo el tiempo de primera version.
- Despliegue local en equipos de consumo: al caber en 16 GB de VRAM mas 32 GB de RAM en IQ4_XS, permite experimentar con roleplay de calidad en una RTX 4090 o similar.
- Evaluacion comparativa de fine-tunes: su bajo coste de entrenamiento lo hace util como referencia para estudiar el efecto de LoRAs restringidas a expertos compartidos.
- Generacion de dialogos para mods y contenido de comunidad: produce respuestas de personaje en ingles listas para integrar en narrativas interactivas.

## Benchmarks y rendimiento

Resultados publicados por el autor, todos en IQ4_XS y sobre RTX PRO 6000 96 GB con llama.cpp (temp 0,70-0,75, top_p 0,95, repeat_penalty 1,0, presupuesto de razonamiento 512).

Roundtable ciego de 4 familias (68 juicios ciegos, escala 0-10):

| Modelo (IQ4_XS) | RP-9 contexto largo y RP literario | Victorias RP-9 | Ficcion independiente (EQ-CW, 8 prompts) | Media combinada |
|---|---:|---:|---:|---:|
| MileOne-RP-Qwen4-35B-A3B | 7,61 (#1) | 16/36 | 7,15 (#2) | 7,39 |
| Qwen4-35B-A3B-Unbound | 7,41 (#2) | 13/36 | 8,63 (#1) | 7,98 |
| TheDrummer/Artemis-31B-v1.2 | 6,80 (#3) | 6/36 | 6,20 (#3) | 6,52 |
| Naphula/Goetia-26B-A4B-v1.7 | 6,59 (#4) | 1/36 | 5,93 (#4) | 6,28 |

Metricas deterministas (EQ-Bench CW v3 y RP-Bench multi-turno):

| Modelo (IQ4_XS) | Slop oficial EQ-Bench (96 relatos, menor mejor) | Rechazos IA RP-Bench (20 sesiones) | Rep/1K NSFW RP-Bench (menor mejor) | Ritmo RP-Bench | Velocidad RTX PRO 6000 |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-Unbound | 5,93 | 0/20 | 411,0 | 1,00 | 157,7 tok/s |
| MileOne-RP-Qwen4-35B-A3B | 10,77 | 0/20 | 387,4 (#1) | 0,94 | 175,1 tok/s |
| TheDrummer/Artemis-31B-v1.2 | 19,87 | 0/20 | 476,4 | 0,91 | 57,9 tok/s |
| Naphula/Goetia-26B-A4B-v1.7 | 29,79 | 0/20 | 466,1 | 0,68 | 205,4 tok/s |

Referencias canonicas de slop citadas por el autor: GPT-5.5 12,92; DeepSeek V4 Flash 21,10; Gemma 4 31B IT 29,48. El autor senala que Unbound trunco en el item Iris de 11,2K; excluyendolo, RP-8 seria 7,92 frente a 7,53.

## Requisitos de hardware

- VRAM estimada: el unico GGUF publicado (IQ4_XS) ocupa ~29,07 GiB / 31,21 GB; con offload parcial cabe en 16 GB de VRAM mas 32 GB de RAM, configuracion objetivo declarada por el autor.
- GPU recomendadas: RTX PRO 6000 96 GB para carga completa; RTX 4090 (24 GB) requiere offload de capas a RAM del sistema.
- Cabe en GPU de consumo: si, con cuantizacion IQ4_XS y offload parcial en tarjetas de 16-24 GB.
- Opciones de despliegue: llama.cpp (libreria declarada) y Ollama como envoltorio compatible con GGUF.
- Latencia y throughput: 175,1 tok/s medidos en RTX PRO 6000 96 GB con llama.cpp; no hay datos para GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RP-9 | Slop EQ-Bench | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| MileOne-RP-Qwen4-35B-A3B | ~56,4B (3B activos) | no disponible | 7,61 | 10,77 | Apache 2.0 | GGUF IQ4_XS |
| Qwen4-35B-A3B-Unbound | base Qwen4-35B-A3B | no disponible | 7,41 | 5,93 | no disponible | no disponible |
| TheDrummer/Artemis-31B-v1.2 | 31B denso | no disponible | 6,80 | 19,87 | no disponible | no disponible |
| Naphula/Goetia-26B-A4B-v1.7 | 26B MoE (4B activos) | no disponible | 6,59 | 29,79 | no disponible | no disponible |

MileOne lidera en roleplay de contexto largo y en la metrica de repeticion NSFW, mientras Unbound gana en ficcion independiente y en menor slop. Los dos modelos Gemma 4 quedan por detras en todas las familias de jueces.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La longitud de contexto no se especifica en la informacion disponible.
- El slop oficial (10,77) es peor que el de Unbound (5,93), lo que indica mayor tendencia a formulas repetitivas en ficcion generica.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Es un experimento comunitario independiente, no afiliado al equipo Qwen ni a Alibaba, con solo 27 minutos de entrenamiento y una LoRA de 9,83M parametros; la robustez fuera de los dominios evaluados no esta demostrada.
- El contenido NSFW forma parte del entrenamiento y las evaluaciones; requiere moderacion en despliegues de produccion orientados al publico general.
- Solo se publica un GGUF IQ4_XS; no hay pesos BF16 ni safetensors distribuidos en el repositorio, lo que limita re-cuantizaciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milemileman/MileOne-RP-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Comparativa Qwen4-35B-A3B-Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Comparativa TheDrummer/Artemis-31B-v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Comparativa Naphula/Goetia-26B-A4B-v1.7: https://huggingface.co/Naphula/Goetia-26B-A4B-v1.7
- Harness de evaluacion RP-Bench: https://github.com/LeviTheWeasel/rp-benchmark
- Herramientas de conversion llama.cpp: https://github.com/ggml-org/llama.cpp
