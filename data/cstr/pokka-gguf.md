# cstr/pokka-GGUF

## Resumen
Pokka GGUF es la conversion a formato GGUF del modelo de sintesis de voz (TTS) Pokka, un transformer de 421,5 millones de parametros (452.284.143 pesos reportados por el Hub) desarrollado originalmente por el usuario bgub y convertido por cstr para el runtime nativo en C++/ggml de CrispASR (`--backend pokka-tts`). El modelo genera audio a 24 kHz a partir de latentes continuos Mimi de 32 dimensiones a 12,5 Hz, e incluye en el mismo archivo el backbone, la cabeza de flujo LSD de un paso, el vocoder Pokka Vocos (ConvNeXt + iSTFT), el encoder Mimi para clonacion de voz, 40 presets de voz, el tokenizador y el frontend de texto en ingles.

La relevancia practica es que permite ejecutar TTS y clonacion de voz en CPU sin dependencias de PyTorch: en una maquina con 4 vCPU Intel Xeon a 2,20 GHz, la variante Q4_K alcanza 35 ms por frame (RTF 0,52) y la Q8_0 44 ms por frame (RTF 0,64). El modelo base es Apache-2.0 y la conversion conserva esa licencia, lo que facilita el uso comercial sin las restricciones habituales de otros modelos TTS.

Esta ficha corresponde a una conversion cuantizada de bajo uso (0 descargas y 0 likes en el momento de la consulta), publicada el 23 de diciembre de 2026, por lo que la validacion disponible procede unicamente de la model card del autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Prefix-LM sobre latentes continuos Mimi de 32 dimensiones a 12,5 Hz, con cabeza de flujo LSD de un paso y vocoder Pokka Vocos (ConvNeXt + iSTFT) a 24 kHz |
| Parametros totales | 421,5 M (452.284.143 pesos segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (dimension del modelo d=1024, 28 capas, 16/4 cabezas) |
| Tipos de cuantizacion | Q8_0 (526 MiB), Q4_K (342 MiB), F16 (855 MiB) |
| Idiomas soportados | Ingles (en-US, en-GB); presets de otros idiomas presentes pero sin frontend de texto portado |
| Licencia | Apache-2.0 (pesos y codigo); presets de voz derivados de grabaciones CC0-1.0 y CC-BY-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El backbone es un transformer de tipo Prefix-LM con dimension de modelo 1024, 28 capas y 16 cabezas de atencion con 4 cabezas KV (GQA), operando sobre latentes continuos generados por el codec Mimi a 12,5 Hz. Sobre esos latentes actua una cabeza de flujo LSD (flow matching) de un solo paso, seguida de un vocoder Pokka Vocos de arquitectura ConvNeXt con iSTFT que reconstruye la senal a 24 kHz. El modelo base procede de la revision `b446ce46` de bgub/pokka y comparte familia arquitectonica con Pokka Mini, con mayor tamano.

No se proporcionan datos sobre el volumen de entrenamiento, composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La conversion se realizo con el script `models/convert-pokka-to-gguf.py --variant flagship` y la cuantizacion con `crispasr-quantize` (job `tools/ci-heavy/pokka_flagship_job.py`). Cada archivo GGUF empaqueta el backbone, la cabeza de flujo, el vocoder, el encoder Mimi para clonacion de voz, 40 presets de voz, el tokenizador y el frontend de ingles, de forma que la inferencia es autocontenida en un unico archivo.

## Capacidades
- Generacion de voz en ingles (en-US y en-GB) a partir de texto, con salida a 24 kHz.
- 40 presets de voz integrados en el propio archivo GGUF.
- Clonacion de voz: utiliza los primeros 5 segundos de un audio de referencia mediante el encoder Mimi incluido; requiere el flag `--i-have-rights` y consentimiento explicito.
- Control de acento y voz de ejemplo con `-l en-GB --voice en-gb-m`.
- Frontend de texto en ingles incluido (normalizacion de numeros y horas verificada en la validacion del autor).
- Ejecucion nativa en C++/ggml mediante CrispASR (`--backend pokka-tts`), sin dependencias de PyTorch.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada transcriptivo ni razonamiento multi-paso, al tratarse de un modelo estrictamente TTS.

## Casos de uso
- Sintesis de narracion para contenido en ingles (audiolibros, boletines): el modelo genera voz a 24 kHz con RTF inferior a 1 en CPU con 4 hilos, lo que permite renderizar frases de varios segundos en tiempo real sin GPU.
- Clonacion de voz con consentimiento para accesibilidad: un usuario graba 5 segundos de su voz y el encoder Mimi incluido permite generar nuevas frases con esa timbre; el flag `--i-have-rights` obliga a declarar la titularidad.
- Integracion en pipelines de CI/CD de TTS: al ser GGUF autocontenido y sin PyTorch, se puede ejecutar en contenedores ligeros y validar la salida con roundtrip TTS a ASR (el autor verifico transcripcion correcta con parakeet-tdt-0.6b-v2 en F16, Q8_0 y Q4_K).
- Sistemas embebidos y de bajo consumo: la variante Q4_K ocupa 342 MiB y corre en 4 vCPU a 35 ms por frame, adecuada para dispositivos sin GPU dedicada.
- Investigacion comparativa de TTS cuantizado: el repositorio incluye validacion de paridad por etapas frente a la referencia PyTorch y metricas de coseno por capa, util para estudiar el impacto de Q4_K frente a Q8_0 en modelos de audio.
- Generacion de avisos en ingles britanico y estadounidense: la seleccion de locale con `-l en-GB` y los presets `en-gb-*` permiten adaptar la salida al mercado objetivo.
- Evaluacion de modelos locales en Hugging Face: al ser una conversion de referencia de bajo numero de descargas, sirve como caso de prueba de conversiones GGUF para runtimes ggml fuera del ecosistema habitual (llama.cpp/Ollama).

## Benchmarks y rendimiento
La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo es de sintesis de voz. Si se documentan metricas de validacion de la conversion:

| Prueba | F16 | Q8_0 | Q4_K |
|---|---|---|---|
| Paridad por etapas frente a PyTorch (`crispasr-diff pokka`) | 68/68 por frase, 71/71 con encoder Mimi | no reportado | no reportado |
| Coseno del backbone | no reportado | >= 0,999 por frame | peor capa 0,976 |
| Coseno de latentes | no reportado | >= 0,999 | >= 0,990 |
| Logit EOS | no reportado | no reportado | dentro de 1,7 |
| Diferencia media log-mel del vocoder | referencia | ~0,18 dB (valor con el vocoder que distribuye el upstream) | no reportado |
| Roundtrip TTS a ASR (parakeet-tdt-0.6b-v2) | transcripcion correcta | transcripcion correcta | transcripcion correcta |
| Velocidad, 4 hilos, 116 frames / 9,3 s | 56 ms/frame (RTF 0,78) | 44 ms/frame (RTF 0,64) | 35 ms/frame (RTF 0,52) |

Para contexto, Pokka Mini en la misma maquina (Intel Xeon 2,20 GHz, 4 vCPU, Kaggle CPU) alcanza ~10 ms/frame (RTF ~0,21).

## Requisitos de hardware
- VRAM/RAM: la conversion Q4_K ocupa 342 MiB en disco y Q8_0 526 MiB; no se especifica el consumo en ejecucion, pero al correr sobre ggml en CPU no requiere VRAM.
- Validado en CPU: 4 vCPU Intel Xeon a 2,20 GHz (Kaggle CPU).
- GPU recomendadas: no disponible; el autor no documenta pruebas en GPU (A100, H100, RTX 4090 u otras).
- Cabe en hardware de consumo: si, con las variantes Q4_K y Q8_0, tanto en CPU como en cualquier GPU con al menos ~1 GiB de memoria libre (no verificado por el autor).
- Despliegue: runtime CrispASR (`--backend pokka-tts`), con CLI `crispasr` y herramienta `crispasr-diff` para validacion; Q8_0 es la variante recomendada por el autor.
- Latencia y throughput: Q4_K 35 ms/frame (RTF 0,52), Q8_0 44 ms/frame (RTF 0,64), F16 56 ms/frame (RTF 0,78) con 4 hilos para una locucion de 9,3 s (116 frames), incluyendo generacion y vocoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cstr/pokka-GGUF (este) | 421,5 M | no disponible | RTF 0,52-0,78 en 4 vCPU; roundtrip ASR correcto | Apache-2.0 | GGUF en Hugging Face, runtime CrispASR |
| bgub/pokka (modelo base) | 421,5 M (revision b446ce46) | no disponible | referencia PyTorch; paridad verificada por la conversion | Apache-2.0 | pesos originales en Hugging Face |
| cstr/pokka-mini-GGUF | no disponible | no disponible | ~10 ms/frame (RTF ~0,21) en la misma maquina | Apache-2.0 | GGUF en Hugging Face |
| Otros TTS cuantizados en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Cobertura linguistica limitada: la etapa actual solo funciona en ingles (en-US, en-GB). Los presets de otros idiomas existen en el archivo, pero sus frontends de texto no estan portados.
- Clonacion de voz: usa los primeros 5 segundos de referencia y exige el flag `--i-have-rights`; el uso indebido puede implicar problemas legales y eticos.
- Cuantizacion Q4_K: la peor capa del backbone baja a coseno 0,976 (frente a >= 0,999 en Q8_0) y el logit EOS puede desviarse hasta 1,7, con parada dentro de +-2 frames de la referencia; el autor recomienda Q8_0.
- El vocoder Q8_0 introduce ~0,18 dB de diferencia media en log-mel respecto al upstream; no hay medicion equivalente publicada para Q4_K.
- No hay datos de sesgos ni de comportamiento fuera del dominio ingles; no se han publicado evaluaciones de robustez ante texto adversario o ruido.
- Riesgo de alucinacion: no se documenta; al ser un modelo generativo de audio, el principal riesgo es una pronunciacion incorrecta o una parada prematura, mitigada parcialmente por la verificacion de frames EOS.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; la validacion proviene unicamente de la model card del conversor, sin revision independiente.
- Restricciones de licencia: pesos y codigo Apache-2.0, pero los presets de voz derivan de grabaciones CC0-1.0 y CC-BY-4.0 cuyas atribuciones figuran en `VOICES_ATTRIBUTION.md`; el frontend de texto tiene sus propias licencias en `FRONTEND_LICENSES.md`.
- No hay soporte documentado en vLLM, Ollama, llama.cpp o TGI; el unico runtime verificado es CrispASR.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/cstr/pokka-GGUF
- Modelo base: https://huggingface.co/bgub/pokka
- Variante Mini en GGUF: https://huggingface.co/cstr/pokka-mini-GGUF
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
