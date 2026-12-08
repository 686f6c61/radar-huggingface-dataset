# ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw

## Resumen

Esta ficha describe una cuantizacion post-entrenamiento del modelo `google/gemma-3-27b-it`, publicada por el usuario ahrazzle bajo el proyecto siliquant de Moissanite Labs. No se trata de un modelo nuevo, sino de un artefacto GGUF derivado del Gemma 3 de 27 mil millones de parametros de Google, orientado a reducir el coste de inferencia manteniendo la fidelidad respecto a la referencia de 8 bits. La variante emplea el brazo hibrido `hA16BG128:b560s16`, con matrices de atencion en 16 bits y empaquetado de bloques BG128, lo que arroja 4,5018 bits por peso activo.

El modelo base Gemma 3 27B-it es un transformer decoder-only de 62 capas, ajustado para instrucciones y conversacion, con capacidades multilingues y soporte de contexto largo. La relevancia de esta publicacion radica en su metodologia de evaluacion: se compara la divergencia KL frente a la referencia Q8_0 sobre WikiText y codigo Python, con 40 fragmentos y 10.200 posiciones puntuadas, y se reporta una mejora medible frente al baseline stock Q4_K_M-imat.

El repositorio tiene un tamano de 0,0 GB y cero descargas en el momento de la consulta, lo que sugiere una publicacion muy reciente (fechada el 8 de diciembre de 2026). El peso principal declarado ocupa 52.706.436.192 bytes, es decir, unos 49,1 GiB, y requiere un fork especifico de llama.cpp para interpretar el formato de bloque BG128.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), 62 capas |
| Parametros totales | 27B (modelo base); 25,6B en pesos de bloque cuantizados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | GGUF hA16BG128:b560s16, 4,5018 bpw; referencia Q8_0 para evaluacion |
| Idiomas soportados | no disponible (los tags mencionan `en` y `multilingual`) |
| Licencia | other (Gemma Terms of Use) |
| Formato de pesos | GGUF (`gemma-3-27b-it-hA16BG128-b560s16.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 27B-it, un transformer decoder-only de 62 capas. La cuantizacion no reentrena pesos: parte del fichero `gemma-3-27b-it-Q8_0.gguf` de `unsloth/gemma-3-27b-it-GGUF` (rev `7cd0121f...`) y aplica un esquema hibrido de cuantizacion por bloques. Las matrices de atencion se mantienen en 16 bits, mientras que el resto de pesos de bloque se empaquetan con el formato BG128 en la variante b560/s16, alcanzando 4,5018 bits por peso activo.

La calibracion utiliza una I-matrix generada sobre WikiText (SHA-256 `c8c8bdfa...`). El proceso se ejecuta con el runner siliquant (commit `7868b979`, rama `exp/gemma-ball-results-ccf045d`), con un escritor de flujo byte-identico al escritor en memoria segun `test_run.py`. El experimento esta preregistrado (`PREREG-1E-2026-11-24.md`, enmiendas 1 a 6) y documentado en el pull request 143 del repositorio siliquant, con 26 filas de resultados y cero fallbacks de imatrix. No se detalla la composicion del dataset de calibracion mas alla de WikiText, ni si hubo etapas de RLHF o DPO posteriores (el modelo base ya es `-it`, por lo que se asume el ajuste de instrucciones original de Google, no reproducible desde esta ficha).

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Gemma 3 27B-it.
- Razonamiento y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Generacion de codigo: el autor evalua la divergencia KL tambien sobre un corpus de Python, lo que indica que el artefacto preserva comportamiento en ese dominio.
- Capacidades multilingues: los tags incluyen `multilingual`, aunque no se especifican idiomas concretos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada; el modelo base es de texto segun la model card.

## Casos de uso

- Despliegue en estaciones de trabajo con Apple Silicon: el autor documenta ejecucion en un host de 64 GB con `-ngl 8` o inferior para tareas de scoring, lo que permite usar el modelo en un Mac Studio o MacBook Pro de gama alta sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan esquemas de cuantizacion pueden reproducir el experimento (preregistro, I-matrix, resultados en `results.jsonl`) y contrastar la divergencia KL frente a Q8_0.
- Generacion de codigo en local: la evaluacion sobre Python sugiere que el artefacto mantiene comportamiento razonable en ese dominio, adecuado para asistentes de programacion en entornos sin conexion.
- Prototipado de asistentes conversacionales: al ser una cuantizacion de un modelo `-it`, sirve para validar flujos conversacionales antes de migrar a pesos completos.
- Investigacion sobre fidelidad de cuantizacion: el artefacto incluye metricas de error medio de bloque (-23,45 dB) y comparativas entre 13 brazos, util para estudiar el compromiso bits/fidelidad.
- Inferencia con VRAM limitada: con 4,5 bpw y ~49 GiB de fichero, permite ejecutar un 27B en GPUs de 24-48 GB con offload parcial, segun la configuracion de `-ngl`.
- Reproducibilidad y auditoria: la publicacion incluye `SHA256SUMS`, hashes de pesos, I-matrix y resultados, lo que facilita la verificacion en pipelines de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados son de divergencia KL frente a la referencia Q8_0, sobre 40 fragmentos (10.200 posiciones puntuadas), media ± error estandar:

| Brazo | bpw | KL WikiText | KL Python |
|---|---|---|---|
| Q4_K_M-imat (baseline stock) | 4,8060 | 0,034581 ± 0,001272 | 0,015967 ± 0,001205 |
| hZBG128:b560s16 | 4,5018 | 0,021905 ± 0,000939 | 0,012212 ± 0,001193 |
| hEBG128:b560s16 | 4,5019 | 0,019999 ± 0,000748 | 0,011089 ± 0,001023 |
| hA16BG128:b560s16 (esta release) | 4,5018 | 0,017873 ± 0,000603 | 0,012369 ± 0,001602 |

El autor indica que este brazo esta 11,87 errores estandar combinados por debajo del baseline stock en WikiText, con menor bits por peso, y que es el mejor de los 13 brazos probados. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 52.706.436.192 bytes (~49,1 GiB); con overhead de contexto y buffers, se recomienda al menos 56-64 GB de memoria total (VRAM + RAM) para carga completa.
- GPU recomendadas: A100 80 GB, H100 80 GB para carga completa en GPU; RTX 4090 (24 GB) o RTX 6000 Ada (48 GB) solo con offload parcial de capas.
- Consumer GPU: cabe en GPUs de 24 GB unicamente con `-ngl` reducido y offload a RAM del sistema; el autor reporta `-ngl 8` o inferior en un host Apple Silicon de 64 GB para scoring.
- Opciones de despliegue: `llama-cli` del fork siliquant (build 11146, commit `7fe450e19`), que interpreta el formato BG128. No se garantiza compatibilidad con llama.cpp upstream, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no publica medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Gemma-3-27B-it Siliquant) | 27B | no disponible | GGUF 4,5 bpw (BG128) | Gemma Terms of Use | Hugging Face, requiere fork siliquant |
| google/gemma-3-27b-it (original) | 27B | no disponible | safetensors (bf16) | Gemma Terms of Use | Hugging Face |
| unsloth/gemma-3-27b-it-GGUF (Q8_0) | 27B | no disponible | GGUF Q8_0 | Gemma Terms of Use | Hugging Face |
| Q4_K_M-imat (baseline stock) | 27B | no disponible | GGUF 4,8 bpw | Gemma Terms of Use | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento en tareas que permitan contrastar con otras familias. El artefacto ofrece menor bpw que el baseline Q4_K_M-imat con menor divergencia KL en WikiText, a costa de requerir un runtime especifico.

## Limitaciones y advertencias

- Licencia: se distribuye bajo Gemma Terms of Use, que impone atribucion y restricciones de uso; no es una licencia de codigo abierto permisiva y debe revisarse antes de uso comercial.
- Compatibilidad: el formato BG128 requiere el fork siliquant de llama.cpp (build 11146); no se garantiza funcionamiento con llama.cpp upstream, Ollama, vLLM ni otras herramientas estandar.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; los sesgos del modelo base Gemma 3 27B-it son aplicables.
- Alucinacion: no se han publicado evaluaciones especificas de tasa de alucinacion para esta cuantizacion; la perdida de fidelidad frente a Q8_0 es medible (KL ~0,018 en WikiText) pero acotada.
- Contexto e idiomas: la longitud de contexto efectiva tras la cuantizacion no se documenta; los idiomas soportados no se detallan mas alla del tag `multilingual`.
- Madurez: repositorio con 0 descargas y 0 likes, publicado el 8 de diciembre de 2026; no hay evidencia de uso en produccion ni validacion externa.
- Reproducibilidad: el autor proporciona hashes y `SHA256SUMS`, pero la verificacion requiere descargar el repositorio completo y el fork del runtime.
- Rendimiento en tareas: no hay benchmarks de MMLU, HumanEval o GSM8K para esta cuantizacion; la evaluacion se limita a divergencia KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Repositorio fuente de cuantizacion (Q8_0): https://huggingface.co/unsloth/gemma-3-27b-it-GGUF
- Repositorio del proyecto siliquant: https://github.com/Moissanite-Labs/siliquant
- Registro del experimento (pull request 143): https://github.com/Moissanite-Labs/siliquant/pull/143
- Licencia Gemma 3: https://ai.google.dev/gemma/docs/gemma_3_license
