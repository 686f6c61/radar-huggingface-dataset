# gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF

## Resumen

MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF es una cuantizacion GGUF de precision mixta, de caracter experimental, del modelo MiniCPM5-15B-A2.5B de OpenBMB. La publica el usuario gerlanss y su rasgo distintivo es la reorganizacion de los tensores de expertos al principio del archivo ("ExpertsFirst"), pensada para favorecer el cacheado de expertos en implementaciones MoE. Se distribuye en dos shards que suman 4.977.162.752 bytes (4,64 GiB) y se carga desde el primer shard.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 15.002.556.640 parametros totales segun los metadatos del Hub y aproximadamente 2,5B de parametros activos por token, segun indica el propio nombre del checkpoint. Soporta ingles y chino, se publica bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional con soporte de tool calling. Su relevancia practica es que comprime un MoE de 15B hasta unos 2,65 bits por peso, lo que permite ejecutarlo en una GPU de consumo de 12 GiB con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); orden de tensores de expertos primero ("ExpertsFirst") |
| Parametros totales | 15.002.556.640 (segun metadatos del Hub) |
| Parametros activos | ~2,5B (indicado en el nombre del checkpoint; no confirmado en la model card) |
| Longitud de contexto | Hasta 122.880 tokens asignados en la configuracion de ejemplo de RustingStrata; el modelo base anuncia un contexto nativo mayor, no validado en esta release. En llama.cpp el ejemplo usa 65.536 |
| Tipos de cuantizacion | GGUF de precision mixta: IQ2_XS en tensores gate/up de expertos, IQ2_S en tensores down de expertos, Q5_K en embeddings de tokens y salida; 2,6513 bits por peso segun el cuantizador |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (se mantienen los terminos del modelo original) |
| Formato de pesos | GGUF en dos shards (00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con 15B de parametros totales y aproximadamente 2,5B activos, segun la nomenclatura del checkpoint. Esta release no reentrena ni modifica la arquitectura: solo cuantiza el GGUF oficial en BF16 de OpenBMB (SHA-256 `46fafffe4cfa5349e07837399509bcf513628f97df231a13f6815ed9ffceb018`) partiendo de una receta Q4_K_M y aplicando precision mixta agresiva a los expertos.

La matriz de importancia (imatrix) empleada proviene de la cuantizacion de bartowski (`bartowski/MiniCPM5-15B-A2.5B-GGUF`, SHA-256 `2028773b15ab6750ecae6d08be7c8ec1cf7d714b833db027c99093b2b41387b5`); el autor de esta release no realizo la calibracion. El perfil exacto de cuantizacion se incluye en el repositorio. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Soporte de tool calling / function calling, verificado en streaming y sin streaming tanto sobre el Q4_K_M oficial como sobre esta cuantizacion ExpertsFirst.
- Compatibilidad con servidores de API compatible con OpenAI (RustingStrata expone `/v1`; llama-server con `--jinja`).
- Ejecucion con contexto largo: la configuracion de ejemplo asigna 122.880 tokens de contexto con cache KV Q8.
- Capacidad de paralelismo de peticiones: en la validacion del PR #285 de RustingStrata se probaron seis peticiones concurrentes sobre el Q4_K_M oficial.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni agentes multi-paso mas alla del tool calling.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en ingles y chino con contexto de hasta 122.880 tokens en la configuracion recomendada, lo que permite incluir historial extenso y documentacion de producto en la misma ventana.
- Asistentes con acceso a herramientas: el soporte de tool calling en streaming y sin streaming permite integrarlo en agentes que consultan APIs externas, bases de datos o sistemas de tickets.
- Despliegue en estaciones de trabajo con GPU de consumo: con 4,64 GiB de pesos en dos shards, cabe en una RTX 3060 de 12 GiB junto con cache KV Q8 y contexto largo, segun la medicion local del autor.
- Generacion de codigo asistida en entornos con recursos limitados: el modelo acepta prompts largos (32.768 tokens procesados a 1.372,5 tokens/s en la medicion local), adecuado para incluir varios archivos como contexto.
- Procesamiento por lotes de documentos en chino e ingles: el throughput de generacion medido (71,7 a 125,6 tokens/s segun la longitud del prompt) permite tareas de resumen o extraccion en servidores modestos.
- Servidores locales compatibles con OpenAI: RustingStrata y llama.cpp exponen APIs compatibles, lo que facilita sustituir un endpoint en desarrollo o prototipado sin cambiar el codigo cliente.
- Experimentacion con caching de expertos: el orden ExpertsFirst esta disenado para evaluar el rendimiento de estrategias de cacheo de expertos en implementaciones MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que no se ha completado ninguna comparacion formal de calidad frente al BF16.

Si se documentan mediciones locales de velocidad en Windows con i7-9700F, 32 GiB de RAM y RTX 3060 de 12 GiB, con RustingStrata CUDA (base 1.7.0), 4 hilos, limite del 60% de CPU, contexto de 122.880 tokens, cache KV Q8, chunk de 4.096, un slot y MTP desactivado, generando 128 tokens:

| Tokens de prompt sintetico | Procesamiento medio del prompt | Generacion media |
|---:|---:|---:|
| 512 | 2.125,2 tokens/s | 125,6 tokens/s |
| 8.192 | 2.297,1 tokens/s | 108,1 tokens/s |
| 32.768 | 1.372,5 tokens/s | 71,7 tokens/s |

En esa ejecucion los 4.320 expertos residian en GPU; no se ejercieron el host-share ni el intercambio de expertos. El autor advierte que son mediciones locales pequenas y no una garantia general de velocidad.

## Requisitos de hardware

- VRAM estimada para los pesos: 4,64 GiB (4.977.162.752 bytes) en dos shards; hay que mantener ambos juntos y cargar el primero.
- VRAM adicional para cache KV: con contexto de 122.880 tokens y cache Q8, la medicion de referencia se realizo en una GPU de 12 GiB con todos los expertos en GPU.
- GPU recomendadas: el autor valida en RTX 3060 de 12 GiB; GPUs con 12 GiB o mas deberian ser suficientes para pesos y cache KV Q8. No hay datos publicados para A100, H100 u otras.
- Cabe en GPU de consumo: si, validado en RTX 3060 12 GiB; no hay datos para GPUs de 8 GiB.
- Opciones de despliegue: RustingStrata 1.8.3 o superior (soporte MiniCPM5 MoE anadido en el PR #285; release oficial 1.8.4) y llama.cpp con soporte MiniCPM5 desde b12847 (probado localmente con b12973).
- Latencia y throughput: segun la tabla de mediciones locales anterior (71,7 a 125,6 tokens/s de generacion; 1.372,5 a 2.297,1 tokens/s de procesamiento de prompt).
- CPU y RAM: la medicion de referencia uso 32 GiB de RAM y un i7-9700F con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF | 15B totales, ~2,5B activos | Hasta 122.880 asignados en ejemplo; nativo mayor no validado | GGUF mixto IQ2_XS/IQ2_S/Q5_K, 2,6513 bpw | Apache 2.0 | Orden ExpertsFirst para cacheo de expertos; cuantizacion experimental |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales, ~2,5B activos | Contexto nativo anunciado por el modelo base | BF16 (pesos originales) | Apache 2.0 | Modelo base oficial; mayor calidad esperada, mayor huella de memoria |
| openbmb/MiniCPM5-15B-A2.5B-GGUF | 15B totales, ~2,5B activos | Igual que el modelo base | GGUF oficial (incluye Q4_K_M) | Apache 2.0 | Referencia oficial en GGUF; validado con seis peticiones concurrentes en RustingStrata |
| bartowski/MiniCPM5-15B-A2.5B-GGUF | 15B totales, ~2,5B activos | Igual que el modelo base | GGUF (varias cuantizaciones) | Apache 2.0 | Fuente de la imatrix usada en esta release |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva y experimental: 2,6513 bits por peso con IQ2_XS e IQ2_S en los expertos; no se ha completado ninguna comparacion formal de calidad frente al BF16, por lo que la degradacion es desconocida.
- La imatrix proviene de una cuantizacion de terceros (bartowski) y su calibracion no fue realizada por el autor de esta release.
- El orden ExpertsFirst no cambia la arquitectura original; solo reordena tensores de expertos, por lo que el rendimiento depende del soporte de cacheo de expertos del motor de inferencia.
- Las mediciones de velocidad son locales y limitadas (RTX 3060 12 GiB, 128 tokens generados, dos repeticiones por longitud); no constituyen una garantia general.
- El contexto de 122.880 tokens fue capacidad asignada, no validada: el prompt sintetico mas largo probado fue de 32.768 tokens.
- Solo se declaran ingles y chino; no hay garantia de calidad en otros idiomas.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card; deben asumirse los riesgos habituales de un modelo de 15B cuantizado a baja precision.
- Licencia Apache 2.0 con los terminos de uso del modelo original de OpenBMB, que siguen aplicandose.
- Hay que mantener los dos shards juntos y cargar el primero; verificar la integridad con `SHA256SUMS`.
- El soporte en llama.cpp requiere una build compatible con MiniCPM5 (desde b12847).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/MiniCPM5-15B-A2.5B-ExpertsFirst-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficial BF16 de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF/tree/9f0e57b2c67d789c4d746ea10090653fa37886c9
- Cuantizacion de bartowski (fuente de la imatrix): https://huggingface.co/bartowski/MiniCPM5-15B-A2.5B-GGUF/tree/8af4eab0f09d09d81cfcaaa5b6e6b85be3ee128a
- RustingStrata 1.8.3 (soporte MiniCPM5 MoE): https://github.com/RustingStudio/RustingStrata/releases/tag/v1.8.3
- RustingStrata PR #285: https://github.com/RustingStudio/RustingStrata/pull/285
- RustingStrata 1.8.4: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.8.4
- Instrucciones de compilacion y CUDA de RustingStrata: https://github.com/RustingStudio/RustingStrata/blob/v1.8.4/README.md#install
- Notas del modelo MiniCPM5 en RustingStrata: https://github.com/RustingStudio/RustingStrata/blob/v1.8.4/docs/MODELS.md#minicpm5-15b-a25b
- Guia oficial de despliegue con llama.cpp: https://github.com/OpenBMB/MiniCPM/blob/main/docs/deployment/minicpm5-15b-a2.5b/llama_cpp.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/otimitare
