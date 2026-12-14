# erythropygia/Qwen4-35B-A3B-DFlash2-llamacpp

## Resumen

Qwen4-35B-A3B-DFlash2-llamacpp es un modelo borrador (draft model) para decodificación especulativa de tipo DFlash2, diseñado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B en llama.cpp. Lo publica el usuario erythropygia y parte del draft original de RadixArk (también distribuido como sagittarius-a), al que reentrena sobre características capturadas del propio llama.cpp, con datos en turco e inglés y en modos de razonamiento activado y desactivado. Su relevancia es práctica: el draft original degrada el rendimiento en turco (aceptación de tokens del 7-23 % y generación más lenta que sin draft en muchas mediciones), mientras que esta versión recupera aceleraciones de entre el 12 % y el 90 % según tarea e idioma.

El modelo no es un generador autónomo: es un componente auxiliar que propone tokens que el modelo objetivo verifica, de modo que la calidad final la determina Qwen4-35B-A3B. Se publica en formato GGUF BF16 para llama.cpp y en el formato de exportación SGLang de SpecForge. La arquitectura del draft es `dflash` y conserva el diseño del modelo de RadixArk, con una ventana deslizante de 2.048 tokens que el autor señala como posible causa de la menor ganancia en contextos largos.

El repositorio ocupa 3,2 GB y los metadatos del Hub indican 395.158.784 parámetros en los pesos completos. La licencia es Apache 2.0 y los idiomas medidos son turco e inglés (incluido código); otros idiomas no se probaron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dflash (draft model para decodificacion especulativa DFlash2 sobre Qwen4-35B-A3B) |
| Parametros totales | 395.158.784 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE; el objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | ventana deslizante de 2.048 tokens en el draft; contexto medido hasta 30k tokens en el objetivo |
| Tipos de cuantizacion | BF16 (GGUF publicado); el objetivo se ejecuta en Q4_K_M en las pruebas |
| Idiomas soportados | turco (tr) e ingles (en), incluido codigo; otros idiomas no probados |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16) y safetensors (export SGLang de SpecForge) |

## Arquitectura y entrenamiento

El modelo es un draft de decodificación especulativa DFlash2 que lee las entradas de capa del modelo objetivo en los índices `[20, 24, 28, 32, 36]` de llama.cpp (equivalentes a `target_layer_ids` `[19, 23, 27, 31, 35]` en SpecForge). Propone tokens que Qwen4-35B-A3B verifica por lotes, de forma que la salida final la produce el objetivo. La arquitectura interna se mantiene sin cambios respecto a `RadixArk/Qwen4-35B-A3B-Dflash2` y el GGUF comparte diseño y metadatos con sagittarius-a.

El reentrenamiento se hizo sobre características capturadas del propio llama.cpp, con datos en turco e inglés y en modos de razonamiento activado y desactivado. Los conjuntos de datos citados son `erythropygia/Qwen4-35B-A3B-Uncensored-Turkish-SelfDistill` y `Quardo/Turkish-Chat_GPT-4O`. El autor indica que el draft se ajustó contra el GGUF abliterado `Qwen4-35B-A3B-Uncensored` en Q4_K_M. No se detallan el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone tokens para que Qwen4-35B-A3B los verifique, con aceptación del 34-40 % (razonamiento desactivado) y del 39-42 % (razonamiento activado) en todas las longitudes medidas.
- Aceleración en código: hasta +90 % de tokens/s en Rust y Python con razonamiento desactivado frente a ejecutar sin draft.
- Aceleración en prosa inglesa: +30 % con razonamiento desactivado y +13 % con razonamiento activado.
- Aceleración en turco: +24 % en ambos modos, frente al draft original, que ralentizaba la generación en turco.
- Compatibilidad con modos de razonamiento: entrenado tanto con razonamiento activado como desactivado.
- Contexto largo: mantiene ganancias del 12-24 % hasta 30k tokens de contexto en el objetivo.
- No soporta tool calling, agentes ni visión por sí mismo; estas capacidades dependen del modelo objetivo Qwen4-35B-A3B.
- Integración con llama.cpp (`--spec-type draft-dflash2`) y con SGLang (`--speculative-algorithm DFLASH`).

## Casos de uso

- Servicio de chat en turco con llama.cpp: desplegar Qwen4-35B-A3B con este draft reduce la latencia de generación un 24 % respecto a no usar draft, lo que mejora la experiencia en conversaciones multi-turno sin cambiar el modelo que produce las respuestas.
- Asistencia de código en producción: con razonamiento desactivado, la generación de Rust y Python pasa de unos 92-100 tokens/s a 181-186 tokens/s en una RTX 3090, adecuado para autocompletado e integración en pipelines de CI/CD.
- Procesamiento de documentos largos en turco: con contextos de hasta 30k tokens, mantiene 111-121 tokens/s, útil para resumir conversaciones o reescribir funciones de un módulo compartido.
- Investigación sobre decodificación especulativa: el repositorio incluye el export SGLang de SpecForge, que sirve como punto de partida para reentrenar drafts sobre otros idiomas o dominios.
- Despliegue en hardware de consumo: el draft en BF16 y el objetivo en Q4_K_M caben en una GPU de 24 GB como la RTX 3090, lo que permite montar un servidor de inferencia local acelerado.
- Evaluación comparativa de drafts: sus tablas de aceptación y throughput por longitud de contexto permiten medir el impacto de distintos `--spec-draft-n-max` en cargas turcas o de código.
- Sustitución del draft original en instalaciones existentes: al compartir arquitectura y metadatos con sagittarius-a, se puede cambiar el fichero `-md` sin modificar el resto de la configuración de llama-server.

## Benchmarks y rendimiento

Resultados del autor en RTX 3090 con llama.cpp, objetivo Q4_K_M, decodificación greedy y `--spec-draft-n-max 4`.

Prompts cortos, razonamiento desactivado (600 tokens de salida, tokens/s):

| Draft | Rust | Python | Prosa inglesa | Media turco | Aceptacion TR |
|---|---:|---:|---:|---:|---:|
| ninguno | 100 | 92 | 95 | 98 | – |
| version anterior (v1) | 181 | 180 | 120 | 116 | 38,5 % |
| este modelo | 181 | 186 | 124 | 122 | 39,6 % |

Prompts cortos, razonamiento activado (800 tokens de salida, tokens/s):

| Draft | Rust | Python | Prosa inglesa | Media turco | Aceptacion TR |
|---|---:|---:|---:|---:|---:|
| ninguno | 98 | 99 | 99 | 99 | – |
| original (RadixArk / sagittarius-a) | 126 | 141 | 96 | 101 | 23 % |
| version anterior (v1) | 129 | 144 | 100 | 114 | 35,4 % |
| este modelo | 138 | 147 | 112 | 123 | 37,4 % |

Contexto largo, razonamiento desactivado (tokens/s):

| Draft | 2k | 8k | 16k | 30k |
|---|---:|---:|---:|---:|
| ninguno | 101,6 | 101,0 | 102,0 | 99,3 |
| original (RadixArk) | 84,6 | 76,2 | 74,5 | 73,3 |
| este modelo | 127,4 | 115,0 | 115,8 | 111,0 |

Contexto largo, razonamiento activado (tokens/s):

| Draft | 2k | 8k | 16k | 30k |
|---|---:|---:|---:|---:|
| ninguno | 102,4 | 102,8 | 100,9 | 98,4 |
| original (RadixArk) | 99,9 | 92,1 | 91,7 | 89,1 |
| este modelo | 133,5 | 122,5 | 121,0 | 121,7 |

Datos adicionales: el draft añade un 5 % al procesamiento del prompt (30k tokens: 10,8 s frente a 10,2 s sin draft). La salida no es idéntica bit a bit a la ejecución sin draft: de 48 salidas por modo, coincidieron 0 (razonamiento desactivado) y 6 (razonamiento activado). No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM del draft: BF16 con 395 millones de parámetros, aproximadamente 0,8 GB, más el espacio del modelo objetivo.
- Modelo objetivo: Qwen4-35B-A3B en Q4_K_M; el autor lo ejecuta en una RTX 3090 de 24 GB con `-ngl 99`.
- GPU recomendadas: RTX 3090 (medido), RTX 4090, A100 y H100 para mayor throughput; cualquier GPU con capacidad para el objetivo en Q4_K_M.
- Cabe en GPU de consumo: sí, con el objetivo cuantizado en Q4_K_M en 24 GB.
- Despliegue: llama.cpp (`llama-server` con `--spec-type draft-dflash2`, `-ctkd bf16 -ctvd bf16`) y SGLang (`--speculative-algorithm DFLASH`) mediante el export de SpecForge.
- Throughput medido: 111-186 tokens/s según tarea, idioma y longitud de contexto en RTX 3090.
- Latencia de primer token: penalización de aproximadamente el 5 % en el procesamiento del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DFlash2-llamacpp) | 395 M | ventana deslizante de 2.048 | +12 % a +90 % frente a sin draft; aceptacion TR 34-42 % | Apache 2.0 | Hugging Face, GGUF y safetensors |
| RadixArk/Qwen4-35B-A3B-Dflash2 (sagittarius-a) | no disponible | no disponible | aceptacion TR 14-25 %; ralentiza turco hasta un 40 % con razonamiento desactivado | no disponible | Hugging Face |
| Version anterior (v1, DFlash2-Turkish) | no disponible | no disponible | aceptacion TR 35,4-38,5 %; menor ganancia en codigo y prosa | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo se midieron turco e inglés (incluido código); el comportamiento en otros idiomas no está verificado.
- La ganancia se reduce en contexto largo, sobre todo cuando la respuesta copia texto del inicio del contexto; el autor atribuye como posible causa la ventana deslizante de 2.048 tokens, sin verificarlo.
- La salida no es idéntica bit a bit a la ejecución sin draft: llama.cpp verifica los tokens por lotes y toma rutas numéricas distintas; no se midió el efecto sobre la calidad de las respuestas.
- Con razonamiento activado, la longitud del texto de pensamiento varía entre configuraciones, de modo que cada fila de las tablas mide texto ligeramente distinto.
- El draft se ajustó contra el GGUF abliterado `Qwen4-35B-A3B-Uncensored` en Q4_K_M; su comportamiento con otras cuantizaciones o variantes del objetivo no está documentado.
- No es un modelo autónomo: no genera respuestas finales por sí mismo y requiere siempre Qwen4-35B-A3B como verificador.
- Licencia Apache 2.0, que permite uso comercial, pero las condiciones del modelo objetivo y de los conjuntos de datos de entrenamiento deben comprobarse por separado.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validación independiente de los resultados del autor.

## Enlaces

- Hugging Face: https://huggingface.co/erythropygia/Qwen4-35B-A3B-DFlash2-llamacpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Dataset de autodestilación: https://huggingface.co/datasets/erythropygia/Qwen4-35B-A3B-Uncensored-Turkish-SelfDistill
- Dataset turco de chat: https://huggingface.co/datasets/Quardo/Turkish-Chat_GPT-4O
- llama.cpp: https://github.com/ggml-org/llama.cpp
- SpecForge: https://github.com/sgl-project/SpecForge
- SGLang: https://github.com/sgl-project/sglang
