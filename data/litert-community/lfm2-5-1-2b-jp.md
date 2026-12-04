# litert-community/LFM2.5-1.2B-JP

## Resumen

LFM2.5-1.2B-JP es la variante de chat optimizada para japones del modelo insignia hibrido conv-attention de Liquid AI, un modelo de 1.200 millones de parametros disenado para ejecutarse integramente en dispositivo (on-device). Este repositorio concreto, publicado por la comunidad litert-community, no contiene los pesos originales en formato PyTorch, sino conversiones al formato `.litertlm` para el runtime LiteRT-LM de Google (el nuevo nombre de TensorFlow Lite), lo que permite inferencia en CPU y GPU de moviles, Raspberry Pi y portatiles sin conexion a red.

El modelo combina capas convolucionales y de atencion en una arquitectura hibrida propia de la familia LFM2.5, con una ventana de contexto de 4096 tokens limitada por la cache KV en esta conversion. Su interes practico radica en que ofrece conversacion natural en japones (y en menor medida en ingles) con un consumo de memoria muy contenido: 736 MB en cuantizacion int4 y 1,24 GB en int8, con velocidades medidas de hasta 41,3 tok/s en decodificacion sobre la CPU de un Galaxy S26 y 9,2 tok/s en una Raspberry Pi 5.

La relevancia actual del repositorio es doble: por un lado demuestra el estado del ecosistema LiteRT-LM para desplegar LLMs en el borde, y por otro documenta con mediciones reales el impacto de la cuantizacion (int8 iguala o supera ligeramente al bf16 de referencia en GSM8K, mientras int4 pierde unos 10 puntos). Es, por tanto, una ficha util tanto para quien quiera integrar un asistente japones offline como para quien estudie la fidelidad de las recetas de cuantizacion en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida conv-attention (familia LFM2.5 de Liquid AI) |
| Parametros totales | 1,2 mil millones (1.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (maximo de cache KV en esta conversion) |
| Tipos de cuantizacion | int8 dinamica (lineales + embedding, convoluciones en float); int4 blockwise-32 + OCTAV en lineales, embedding int8, convoluciones en float |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | LFM Open License v1.0 (etiquetada como "other") |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base original en LiquidAI/LFM2.5-1.2B-JP |
| Tamano del repositorio | 21,3 GB (incluye seis variantes de fichero) |
| Tamano por fichero | int8: 1,24 GB; int4: 736 MB; variantes `_v0200`: 1,25 GB (int8) y 737 MB (int4) |
| Backend | CPU en todos los ficheros; GPU con LiteRT-LM 0.20.0 en los ficheros `_v0200`, `_int4_gpu` e `_int8_gpu` |
| Plantilla de chat | incluida en el fichero, con soporte de tool calling |
| Libreria | litert-lm |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2.5 de Liquid AI, que emplea una arquitectura hibrida en la que se alternan o combinan bloques convolucionales (ShortConv) con bloques de atencion, en lugar de un transformer puro. Esta eleccion reduce el coste de memoria y computo en secuencias largas, lo que explica que un modelo de 1,2B parametros pueda sostener decodificacion interactiva en CPU de movil. La variante JP ha sido ajustada especificamente para conversacion natural en japones, manteniendo competencia en ingles.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio se centra en el proceso de conversion y cuantizacion, no en el entrenamiento del modelo original. La innovacion tecnica documentada aqui es la cadena de conversion: `litert-torch` (el antiguo ai-edge-torch) convierte el modelo PyTorch sin modificar y, segun la model card, la salida coincidio con el original hasta 4e-7 en un Galaxy S26 con LiteRT 2.2.0. Las recetas de cuantizacion incluyen int8 dinamica para lineales y embedding, e int4 blockwise de tamano 32 con la tecnica OCTAV para las lineales, dejando las convoluciones en float para preservar calidad.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con especial enfasis en la naturalidad del japones.
- Razonamiento matematico basico: 65% en GSM8K (n=100, 0-shot CoT, greedy) con la version int8.
- Tool calling y function calling, gracias a la plantilla de chat incluida en el fichero.
- Extraccion de informacion estructurada de texto libre (por ejemplo, fechas de una frase), verificado en la model card con LiteRT-LM 0.20.0.
- Ejecucion totalmente offline en dispositivo, sin dependencia de red.
- Soporte de conversaciones multi-turno dentro de la ventana de 4096 tokens.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional japones offline en movil: integrado mediante AI Edge Gallery o el runtime LiteRT-LM, el modelo permite chat natural sin conexion en un telefono Android, con 41,3 tok/s de decodificacion en CPU de un Galaxy S26 (fichero int8).
- Atencion al cliente en japones en dispositivos de bajo consumo: con 736 MB en int4, cabe en terminales modestos y permite desplegar respuestas automatizadas en tiendas o kioscos sin enviar datos a la nube, lo que simplifica el cumplimiento de privacidad.
- Extraccion de datos estructurados de documentos: la plantilla de chat y el tool calling permiten pedirle que devuelva fechas, nombres o importes en formato de lista, como se demuestra en el ejemplo de la model card.
- Prototipado en Raspberry Pi 5: con 9,2 tok/s (int4) o 7,0 tok/s (int8) en CPU de 4 hilos, sirve para bots locales, domotica con voz o pruebas de concepto de asistentes embebidos.
- Investigacion sobre cuantizacion en el borde: las seis variantes publicadas (int4, int8, versiones GPU y `_v0200`) permiten comparar fidelidad y rendimiento de recetas concretas sobre el mismo modelo base.
- Educacion y demostraciones de IA on-device: al ejecutarse en un portatil Mac con `uvx --from litert-lm==0.20.0`, es adecuado para talleres y demos sin infraestructura de servidor.
- Filtrado o clasificacion de texto japones en pipelines locales: su tamano reducido permite procesar lotes de textos en el propio dispositivo antes de enviar solo lo relevante a un modelo mayor.

## Benchmarks y rendimiento

Resultados de GSM8K en ingles (greedy, 0-shot CoT, max-tokens 1024, n=100, mismo script de evaluacion para todas las filas):

| Version | GSM8K (n=100) | Tamano |
|---|---|---|
| PyTorch bf16 (referencia) | 63% | no disponible |
| LiteRT int8 | 65% | 1,24 GB |
| LiteRT int4 | 55% | 736 MB |
| LiteRT int8_gpu | 65% (medido cara a cara) | 1,24 GB |
| LiteRT int4_gpu | igual que int4 | 736 MB |
| LiteRT int8_v0200 | no medido | 1,25 GB |
| LiteRT int4_v0200 | no medido | 737 MB |

Rendimiento en dispositivo medido por la comunidad edge-compat:

| Dispositivo | Fichero | Backend | Decodificacion | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 (LiteRT-LM 0.16.0) | int8 | CPU | 41,3 tok/s | 485 tok/s | 450 ms |
| Galaxy S26 (LiteRT-LM 0.16.0) | int4 | GPU | fallo: engine_create_failed | - | - |
| Raspberry Pi 5 (LiteRT-LM 0.16.1, 4 hilos) | int4 | CPU | 9,2 tok/s | 54 tok/s | 4,83 s |
| Raspberry Pi 5 (LiteRT-LM 0.16.1, 4 hilos) | int8 | CPU | 7,0 tok/s | 75 tok/s | 3,56 s |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 736 MB (int4) o 1,24 GB (int8) para los pesos; anadir la cache KV para 4096 tokens, cuyo tamano exacto no se detalla.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En moviles, la GPU integrada via LiteRT-LM 0.20.0 (ficheros `_v0200`, `_int4_gpu`, `_int8_gpu`); en Mac, `--backend gpu` usa WebGPU.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.), aunque el objetivo del modelo es el borde; tambien en Raspberry Pi 5 y telefonos de gama media.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm`, versiones 0.16.x a 0.20.0; Python 3.10 o superior), AI Edge Gallery en Android, integracion nativa Android via `com.google.ai.edge.litert:litert`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks (de 7 a 41,3 tok/s en decodificacion segun dispositivo y cuantizacion).
- En iOS, fijar `maxNumTokens` a 1024, ya que un valor distinto rompe la creacion del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-JP (este repo) | 1,2B | 4096 | `.litertlm` / LiteRT-LM | LFM Open License v1.0 | Optimizado para japones, on-device |
| LFM2.5-1.2B-Instruct (litert-community) | 1,2B | no disponible | `.litertlm` / LiteRT-LM | LFM Open License v1.0 | Misma familia, sin ajuste especifico a japones |
| LiquidAI/LFM2.5-1.2B-JP (modelo base) | 1,2B | no disponible | safetensors (PyTorch) | LFM Open License v1.0 | Pesos originales, requiere conversion para LiteRT |

No se dispone de datos de benchmarks comparativos con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4096 tokens en esta conversion, insuficiente para documentos largos o conversaciones muy extensas.
- Enfoque bilingue restringido a japones e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- Riesgo de alucinacion propio de un modelo de 1,2B: el 55% en GSM8K con int4 indica que los errores aritmeticos son frecuentes.
- La licencia LFM Open License v1.0 impone condiciones especificas para uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en produccion.
- Los ficheros `_v0200` solo se han verificado en macOS con LiteRT-LM 0.20.0; no se han probado en telefono con esa version ni en iOS.
- Con LiteRT-LM 0.19.2 en GPU, los ficheros `_v0200` producen texto corrupto sin error ni codigo de salida distinto de cero.
- El CLI de litert-lm puede conservar descargas incompletas en `~/.litert-lm/cache/huggingface/` y reutilizarlas sin comprobar el tamano, provocando fallos (bus error, exit 138, o error "too large for file size"); hay que borrar el fichero y reintentar.
- En iOS, un valor de `maxNumTokens` distinto de 1024 rompe la creacion del motor.
- El repositorio ocupa 21,3 GB por incluir seis variantes; conviene descargar solo el fichero necesario.
- No se documentan sesgos especificos, pero al ser un ajuste conversacional en japones puede reflejar sesgos culturales y linguisticos del corpus de ajuste, no detallado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-JP
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-JP
- Variante Instruct en LiteRT: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de medicion edge-compat (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int4/CARD.md
- Ficha de medicion edge-compat (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-jp-int8/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
