# bRadfordd/qwen4-35b-a3b-p100

## Resumen

Qwen4-35B-A3B P100 es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario bRadfordd y optimizada especificamente para ejecutarse en GPUs Tesla P100 (arquitectura Pascal, sm_60) con solo 16 GB de VRAM. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para generacion de texto y conversacion. Esta ficha se centra en el artefacto cuantizado y en el registro de mediciones que lo acompanan, no en el modelo original.

La relevancia de este repositorio es doble. Por un lado, demuestra que un MoE de 56B puede servirse en hardware de 2016 con 16 GB de VRAM a velocidades utiles (33-34.5 tok/s de decodificacion) mediante una combinacion de cuantizacion agresiva, offload selectivo de expertos a CPU y un kernel especifico para sm_60. Por otro, documenta con controles experimentales una correccion importante: el autor habia publicado inicialmente una mejora de rendimiento del +11.6% que, tras remedicion pareada, resulto ser solo del +1.6%, y advierte de que un kernel denso (LUT Q4K) penaliza la decodificacion 5.9x si no se desactiva mediante variable de entorno.

El archivo principal pesa 26.28 GB y cabe en un host de 31 GB de RAM, algo que la cuantizacion IQ4_XS original (32.04 GB) no permite. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas, 256 expertos por capa, 8 activos por token |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (32k), una sola ranura |
| Tipos de cuantizacion | GGUF Q2 con requantizacion selectiva de un tensor (PLE a Q2); el modelo base admite IQ4_XS, IQ4_NL |
| Idiomas soportados | Ingles (unico declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 26.5 GB |
| Tamano del archivo principal | 26.28 GB |
| Requisito de runtime | llama.cpp build de noviembre de 2026 o posterior |
| Pre-tokenizer | `qwen4` (requiere mapeo a `LLAMA_VOCAB_PRE_TYPE_QWEN35`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos por capa y 8 expertos activados por token, lo que da lugar a unos 3.000 millones de parametros activos sobre 56.376 millones totales. Esta esparsidad es precisamente lo que permite el despliegue en hardware limitado: el enrutamiento MoE solo toca 8 de 256 expertos por capa, de modo que el autor puede mantener en CPU los pesos de expertos de 12 de las 40 capas (`--n-cpu-moe 12`) sin degradar gravemente el throughput.

La innovacion tecnica clave del artefacto no esta en el entrenamiento (no se documentan datos de preentrenamiento, tokens vistos ni proceso de RLHF/DPO en la informacion disponible), sino en la ingenieria de inferencia. El autor requantiza exactamente un tensor —la tabla `per_layer_token_embd`, de 5.5 GB tras el requant frente a 11.5 GB en IQ4_NL— y la coloca en RAM de host mediante `-ot per_layer_token_embd=CPU`, aprovechando que se lee por busqueda dispersa y su coste por token es casi nulo. Ademas, el repositorio incluye un kernel experto-consciente (`MUL_MAT_ID`) que porta un GEMV con LUT de planos de bits para Q4_K en cc 6.0; es bit-exacto (diferencia maxima absoluta 4.77e-07, cero elementos malos) y aporta un +1.6% en decodificacion a 32k y un +2.4% a 8k. El autor corrige explicitamente una cifra previa de +11.6% que atribuye a contaminacion por cache de paginas y deriva entre sesiones.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a preguntas, con soporte de modo de razonamiento desactivable (`--reasoning off` en el ejemplo de servidor).
- Tool calling / function calling: el autor verifica salida JSON valida a temperatura 0 con la plantilla Jinja (`--jinja`).
- Capacidad de seguir instrucciones y responder a prompts de hechos poco frecuentes (14/15 en la sonda de 15 items del autor).
- Soporte de contexto largo de hasta 32k tokens en una sola ranura.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para integracion como servidor.
- No se documentan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Servicio de chat en hardware legacy: el modelo puede desplegarse como `llama-server` en una Tesla P100 de 16 GB y atender conversaciones multi-turno con 32k de contexto, lo que permite reutilizar servidores de 2016 en lugar de adquirir GPUs modernas.
- Asistente con tool calling en produccion: gracias a la plantilla Jinja y a la verificacion de salida JSON a temperatura 0, puede integrarse en pipelines que requieran llamadas estructuradas a funciones, con la salvedad de validar el esquema en el cliente.
- Procesamiento por lotes de documentos largos: con 32k de contexto y un prefill de 493 tok/s a 2k y 423 tok/s a 5.7k, es viable resumir o extraer informacion de documentos de varios miles de tokens, aunque prompts de 24k implican un TTFT de unos 383 s.
- Laboratorio de investigacion con presupuesto ajustado: sirve para experimentar con modelos MoE de 56B en una unica GPU consumer o de datacenter antigua, midiendo el impacto de la esparsidad y del offload de expertos.
- Evaluacion de cuantizaciones: el repositorio incluye el registro de perplexity (5.1517 frente a 5.0777 del IQ4_XS, +1.5%) y la suite de 4 tareas (4/4 en ambos), util como referencia para estudiar el coste de calidad de la cuantizacion Q2 selectiva.
- Generacion de codigo y texto tecnico en ingles: el modelo base es de proposito general; en este artefacto el rendimiento medido se limita a decodificacion y prefill, sin benchmarks de codigo publicados.
- Despliegue en entornos con RAM de host limitada: al caber en 31 GB de RAM, permite servir el modelo en maquinas con DDR3-1600 y un Xeon E5-1650, como documenta el autor.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia y de calidad del cuantizado, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles.

Rendimiento en una P100-PCIE-16GB, CUDA 12.0, driver 580, Xeon E5-1650, 31 GB DDR3-1600, contexto 32k:

| Metrica | Valor |
|---|---|
| Decodificacion (servido) | 33.0-34.5 tok/s |
| Decodificacion (`llama-bench tg64`) | 34.35-34.50 tok/s |
| Prefill a 2k | 493 tok/s |
| Prefill a 5.7k (primera / repetida) | 423 / 334 tok/s |
| Prefill a 23.9k | 62.3 tok/s (TTFT 383 s) |
| VRAM a 32k, una ranura | 15.5-15.6 GiB |
| Reloj / potencia | 1328/1328 MHz, 60 W de 250 W |

Calidad del archivo de 26.28 GB frente al IQ4_XS de 32.04 GB:

| Prueba | UD-IQ4_XS (32.04 GB) | Este archivo (26.28 GB) |
|---|---|---|
| Perplexity | 5.0777 | 5.1517 (+1.5%) |
| Suite de 4 tareas | 4/4 | 4/4 |
| Tool call, temp 0 | JSON | JSON |
| Sonda de 15 hechos raros | 12/15 | 14/15 |
| Decodificacion en caliente, ncmoe 12, 32k | 33.0-34.5 tok/s | 34.5 tok/s |

Impacto de ajustes medidos con controles:

| Cambio | Efecto |
|---|---|
| `-ub 1024` frente a `256` | Prefill 12.7 a 493 tok/s a 2k; decodificacion sin cambio |
| Flash attention activado | Prefill 493 a 14.1 tok/s; decodificacion 34.5 a 6.2 (35x / 5.6x mas lento) |
| Decodificacion especulativa MTP | 31.9 a 18.0 tok/s con 56% de aceptacion de borrador (-44%) |
| `--load-mode none` | Arranque de 87 s, luego 33.7 tok/s estable sin rampa de fallos; con mmap, arranque de 9 s pero primera muestra a 5.5 tok/s y TTFT en frio de hasta 247 s |
| Kernel LUT MoE activado | +1.6% a 32k, +2.4% a 8k |
| Kernel LUT denso activado | 5.65 tok/s frente a 33.15 (5.9x mas lento en decodificacion, 19x en prefill) |

## Requisitos de hardware

- VRAM: 15.5-15.6 GiB a 32k con una ranura y los flags del autor; con un `--n-cpu-moe` mayor se requiere menos VRAM.
- RAM de host: minimo 31 GB (26.28 GB de pesos mas KV mas sistema operativo).
- GPU probada: Tesla P100-PCIE-16GB (sm_60, Pascal). No se documentan pruebas en otras GPU.
- GPU recomendadas: la P100 es el objetivo declarado; no se aportan datos para A100, H100 o RTX 4090.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el artefacto esta disenado para sm_60 y 16 GB, por lo que tecnicamente encajaria en GPUs consumer con 16 GB o mas, pero el rendimiento en esas arquitecturas no esta medido.
- Despliegue: llama.cpp (build de noviembre de 2026 o posterior), con `llama-server` y soporte de plantilla Jinja. No se mencionan vLLM, TGI ni Ollama.
- Variable de entorno obligatoria: `GGML_CUDA_NO_SM60_LUT_Q4K=1`; sin ella la decodificacion cae a unos 6 tok/s por el kernel denso.
- Flags de ejemplo: `-c 32768 -b 2048 -ub 1024 -np 1 -ngl 99 --n-cpu-moe 12 -ot per_layer_token_embd=CPU --jinja --reasoning off`.
- Latencia: TTFT de 383 s a 23.9k tokens de prompt; prefill de 493 tok/s a 2k.
- Throughput: 33.0-34.5 tok/s de decodificacion en la P100 probada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada. La unica comparacion interna documentada es entre el archivo de 26.28 GB y el IQ4_XS de 32.04 GB del mismo modelo base:

| Criterio | IQ4_XS (32.04 GB) | Este archivo (26.28 GB) |
|---|---|---|
| Parametros totales | 56.376.690.560 | 56.376.690.560 |
| Contexto | 32k | 32k |
| Perplexity | 5.0777 | 5.1517 |
| Suite de 4 tareas | 4/4 | 4/4 |
| Decodificacion en P100 | 33.0-34.5 tok/s | 34.5 tok/s |
| Cabe en host de 31 GB | No | Si |
| Licencia | Apache 2.0 | Apache 2.0 |

Comparativa con modelos alternativos de la misma categoria: no disponible.

## Limitaciones y advertencias

- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta medido y probablemente sea inferior.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de veracidad.
- La sonda de hechos raros del autor (14/15) es interna y de muestra pequena; no sustituye a una evaluacion estandar.
- Requiere una build de llama.cpp muy reciente (noviembre de 2026 o posterior); con arboles anteriores falla con `unknown pre-tokenizer type: 'qwen4'`.
- La variable `GGML_CUDA_NO_SM60_LUT_Q4K=1` es obligatoria: sin ella el rendimiento cae a unos 6 tok/s y el modelo parece inutilizable.
- Flash attention debe dejarse en `auto`; activarlo explicitamente degrada el prefill 35x y la decodificacion 5.6x en sm_60, y `-fa off` explicito a 32k falla la creacion de contexto.
- La decodificacion especulativa MTP reduce el throughput un 44% en esta configuracion; no debe activarse.
- El contexto esta limitado a 32k y una sola ranura; no hay datos sobre concurrencia multi-usuario.
- El rendimiento solo esta verificado en Tesla P100; extrapolar a otras GPU no esta respaldado por mediciones.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y verificar las obligaciones del modelo base Qwen4-35B-A3B.
- El autor corrige publicamente una cifra previa erronea (+11.6% frente al +1.6% real), lo que aconseja tratar con cautela cualquier numero no remedido de forma pareada.
- El repositorio tiene muy poca traccion (845 descargas, 1 like) y un unico mantenedor; no hay garantia de soporte continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bRadfordd/qwen4-35b-a3b-p100
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo, parches de kernel y registro completo: https://github.com/doteyeso-ops/qwen4-p100
- Documento de hallazgos (referenciado como `docs/FINDINGS.md` seccion 18 en el repositorio de GitHub): https://github.com/doteyeso-ops/qwen4-p100
