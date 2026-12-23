# capyctl/clef-flash-NVFP4-FP8

## Resumen

Clef-Flash mixed NVFP4/FP8 (Keystone r1) es una conversión cuantizada del modelo Cloudflare/clef-flash, un modelo de decisión basado en Qwen3.5-9B que devuelve probabilidades tipadas sobre respuestas en lugar de generar texto libre. Lo publica el usuario capyctl en Hugging Face y aplica una receta mixta de cuantización: 31 familias de capas transformer en NVFP4 y 33 en FP8, con las capas sensibles a NVFP4 restauradas a FP8.

El checkpoint se exporta en formato compressed-tensors safetensors para SGLang, con calibración mediante ModelOpt 0.47.0 sobre 18 peticiones sintéticas de decisión. Su objetivo declarado es reducir el tamaño del paquete (10,6 GB) manteniendo la fidelidad respecto al modelo BF16 original en tareas de decisión con opciones tipadas.

Es relevante porque documenta de forma explícita los compromisos de la cuantización mixta: no alcanza el objetivo del 99 % de acuerdo con BF16 (se queda en 98,224 % sobre 5.294 preguntas), pero mejora el acuerdo y la deriva del checkpoint NVFP4 publicado que sustituye. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-9B (con estado Mamba en BF16 según la configuración de SGLang) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (token pool configurado en SGLang 0.5.22) |
| Tipos de cuantizacion | Mixta NVFP4 (31 familias de capas) y FP8 (33 familias); KV cache FP8 E4M3; estado Mamba en BF16; cabezas joint_head y lm_head en BF16 byte-idéntico |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors), librería sglang |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef-flash, descrito en la model card como un modelo de decisión Qwen3.5-9B que devuelve probabilidades de respuesta tipadas en lugar de texto generado. La conversión cuantizada mantiene la arquitectura del original: 64 familias de capas transformer en total, de las cuales 31 usan NVFP4 y 33 usan FP8. Las familias observadas como sensibles a NVFP4 en la simulación diagnóstica se restauran a FP8. Los pares de proyecciones fusionadas en NVFP4 comparten su activación y sus escalas globales de peso.

La calibración emplea ModelOpt 0.47.0 con 18 peticiones sintéticas de decisión generadas de forma independiente. El ajuste de escalas y la selección de layout usan un conjunto diagnóstico separado de 41 peticiones / 104 preguntas, y el conjunto de evaluación held-out de 2.192 peticiones / 5.294 preguntas queda excluido de calibración y selección. La exportación a compressed-tensors safetensors se hace con un exportador propio porque el cargador FP8 aprobado de ModelOpt acepta escalas por tensor, no por canal. Las cabezas `joint_head.safetensors` y `lm_head.weight` permanecen en BF16 byte-idéntico; el SHA-256 de la joint-head es `19cdcec8c81dc9212be320fff47462ab342fbc1278be4368fb3da71241cf5ba0`.

## Capacidades

- Decisión con respuestas tipadas: devuelve probabilidades sobre opciones en lugar de texto libre.
- Evaluación de preguntas de opción múltiple o conjuntos finitos de respuestas.
- Procesamiento de entradas de hasta 16.384 tokens (token pool configurado).
- Inferencia con SGLang 0.5.22 y el cargador estándar sin hooks.
- Estado Mamba en BF16 y KV cache en FP8 E4M3 para reducir memoria.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Idiomas soportados: no disponible.

## Casos de uso

- Clasificación de intenciones en pipelines de decisión: el modelo devuelve distribuciones de probabilidad sobre un conjunto finito de etiquetas, adecuado para enrutado de consultas o triaje automatizado con umbrales de confianza.
- Evaluación de preguntas de opción múltiple a escala: el conjunto held-out de 5.294 preguntas y la latencia medida (p50 de 49,35 ms a ~200 tokens y 3.934,74 ms cerca de 16k tokens) permiten procesar lotes de preguntas en una sola GB10.
- Sistemas de recomendación con respuestas tipadas: al emitir probabilidades por opción, se puede integrar en lógica de ranking o selección con calibración de umbrales.
- Servicio de decisión de baja latencia en una GB10: la configuración de SGLang con un solo request en ejecución y memoria estática al 50 % encaja en despliegues de un único acelerador con 128 GB de memoria unificada.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible para medir el impacto de NVFP4/FP8 mixto frente a FP8 y NVFP4 publicados sobre el mismo conjunto de peticiones.
- Investigación sobre fidelidad de cuantización: los informes de auditoría, comparación held-out y registros de sensibilidad permiten reproducir el análisis de deriva (KL y TV) frente a BF16.
- Filtrado y moderación con categorías finitas: la salida probabilística tipada facilita aplicar umbrales por categoría sin depender de generación de texto.

## Benchmarks y rendimiento

Acuerdo con BF16 sobre 5.294 preguntas (GB10, SGLang 0.5.22):

| Build | Same top / 5.294 | Acuerdo (Wilson 95 %) | KL medio | TV medio |
|---|---:|---|---:|---:|
| FP8 publicado | 5.208 | 98,376 % (97,998–98,683 %) | 0,00164187 | 0,0116312 |
| Keystone FP8 r1 (no publicado) | 5.218 | 98,564 % (98,207–98,851 %) | 0,00172332 | 0,0119396 |
| NVFP4 publicado | 5.172 | 97,696 % (97,255–98,066 %) | 0,00344258 | 0,0179021 |
| Keystone mixed r1 | 5.200 | 98,224 % (97,832–98,547 %) | 0,00242694 | 0,0150904 |

Latencia por petición completa (p50 / p95 en ms, una pregunta):

| Nominal 200 | Nominal 2k | Nominal 8k | Cerca de 16k |
|---|---|---|---|
| 49,35 / 50,75 | 277,21 / 286,74 | 1.794,37 / 1.827,83 | 3.934,74 / 3.985,80 |

Mediciones: tres rondas, cinco calentamientos y 100 peticiones cronometradas por punto y ronda; medianas reales de tokens 204 (200–210), 2.043 (1.938–2.142), 8.186 (7.841–8.496) y 16.188 (15.569–16.377). El pico de memoria GPU no está medido porque NVML no soporta la consulta en esa máquina.

## Requisitos de hardware

- Tamaño exacto del paquete: 10.649.663.746 bytes (no equivale a memoria en tiempo de ejecución).
- Hardware medido: una NVIDIA GB10 con 128 GB de memoria unificada.
- La model card indica explícitamente que esta medición no cualifica una GPU de 16 GB.
- Configuración de SGLang 0.5.22: contexto/token pool de 16.384, un request en ejecución, KV en FP8 E4M3, estado Mamba en BF16 y fracción de memoria estática 0,50.
- Opciones de despliegue: SGLang (librería declarada y cargador estándar usado en las mediciones).
- No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; no se reporta throughput agregado ni concurrencia.

## Comparativa con modelos similares

| Modelo | Relación | Contexto | Acuerdo BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kurcontko/clef-flash-FP8-Dynamic@7b43c2d7 | FP8 publicado | No disponible | 98,376 % | Apache-2.0 (heredada) | Público en HF |
| alpha-x-ai/clef-flash-NVFP4@e676d8e6 | NVFP4 publicado | No disponible | 97,696 % | Apache-2.0 (heredada) | Público en HF |
| shardiolabs/clef-flash-NVFP4-FP8 | Checkpoint del mismo autor | No disponible | No disponible | Apache-2.0 (heredada) | Referenciado, commit pendiente |
| Cloudflare/clef-flash@17f0b0ad | Modelo base BF16 | No disponible | Referencia | Apache-2.0 | Público en HF |

## Limitaciones y advertencias

- No alcanza el objetivo del 99 % de acuerdo con BF16: se queda en 98,224 % (IC 95 % de Wilson 97,832–98,547 %).
- El acuerdo con BF16 no equivale a precisión frente a etiquetas de referencia ni a equivalencia estadística.
- La deriva KL/TV del checkpoint mixto es peor que la del FP8 publicado (KL 0,00242694 frente a 0,00164187).
- El checkpoint FP8 r1 no se publica porque su acuerdo en el mismo portátil (98,357 %) es inferior al del FP8 publicado (98,451 %) y su margen de memoria muestreado es de solo 23,1875 MiB.
- El pico de memoria GPU no está medido; no hay datos de concurrencia ni de otros aceleradores.
- Los resultados se limitan a cohortes finitas de solo texto; no cualifican imágenes, vídeo, otra hardware ni capacidades más amplias.
- La latencia con entradas largas de FP8 r1 empeora frente a BF16 (según la model card).
- Las entradas de las pruebas son aproximadas y no idénticas token a token; los intervalos de Wilson son descriptivos porque las preguntas de una misma petición pueden estar correlacionadas.
- La licencia Apache-2.0 proviene del modelo base; la cuantización no sustituye los términos del original.
- No se redistribuyen los textos de las peticiones de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/capyctl/clef-flash-NVFP4-FP8
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Checkpoint del mismo autor (referenciado): https://huggingface.co/shardiolabs/clef-flash-NVFP4-FP8
- FP8 publicado: kurcontko/clef-flash-FP8-Dynamic@7b43c2d799e7b5e9fef96b6137840088d75af0d6
- NVFP4 publicado: alpha-x-ai/clef-flash-NVFP4@e676d8e6e14f5ee74830d33fa1fad643d8f53acf
- Informes de construcción, auditoría y comparación held-out: referenciados en la model card dentro del repositorio del autor (rutas relativas `comparisons/clef-flash-builds-gb10/`)
