# abooka8/Qwen3-8B-BitSurgeon-GGUF

## Resumen

Qwen3-8B-BitSurgeon-GGUF es una cuantizacion GGUF de precision mixta generada por el usuario abooka8 a partir del modelo denso Qwen/Qwen3-8B de Alibaba. No es un modelo nuevo entrenado desde cero, sino una optimizacion de pesos en formato llama.cpp que busca reducir el tamano del fichero por debajo de 4 bits por parametro manteniendo una calidad cercana a la cuantizacion estandar IQ3_S del mismo modelo base, usando una matriz de importancia (imatrix) identica y un presupuesto de bytes equivalente o menor.

El resultado verificado ocupa 3.788.584.064 bytes (unos 3,8 GB), es decir, 1.081.344 bytes menos que la referencia IQ3_S con la misma imatrix, con una divergencia KL media de 0,094604 frente a 0,098711 de la version stock en una muestra pequena de Wikitext-2. La relevancia practica es que ofrece una opcion sub-4-bit ligeramente mas compacta y con metricas de fidelidad comparables o mejores, manteniendo el rendimiento en generacion de texto y en la decision de invocar herramientas (BFCL) con razonamiento desactivado.

El modelo conserva la arquitectura y los 8.190.735.360 parametros de Qwen3-8B, con soporte conversacional y de generacion de texto en llama.cpp, licencia Apache 2.0 y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) cuantizado en GGUF con precision mixta BitSurgeon |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | GGUF de precision mixta sub-4-bit con imatrix; candidato `bs-2opt-equal-ffn.gguf` comparado frente a `IQ3_S` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF de fichero unico (llama.cpp, `ggml >= 1.0.0`) |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Tamano del repositorio | 3,8 GB |
| Bytes del fichero candidato | 3.788.584.064 |
| Bytes de payload tensorial | 3.782.627.328 |
| SHA-256 del candidato | `21178938b35779806a4931f4a9a624cbf7b63e9486b278c7dffcfa7a85ae839e` |
| SHA-256 de la imatrix | `aa352a6166d4534574d8d1fbaba6d66ccb8523dc67d87fe04bdadd35e1411f35` |
| Modelo base | Qwen/Qwen3-8B |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de Qwen3-8B: un transformer decoder de 8.190.735.360 parametros. La intervencion de abooka8 no modifica la arquitectura ni realiza entrenamiento adicional, sino que aplica una asignacion de precision por tensor (precision mixta) documentada en `recipe.yaml`, con un presupuesto de bytes equivalente al de la cuantizacion de referencia y una imatrix fija (SHA-256 indicado arriba) para guiar la cuantizacion.

La metodologia BitSurgeon busca un candidato sub-4-bit "equal-byte": el fichero resultante es 1.081.344 bytes mas pequeno que el baseline `IQ3_S` con la misma imatrix. La verificacion de fidelidad se hizo con el protocolo KLD sobre ventanas retenidas de Wikitext-2 (`llama-perplexity -c 512 --chunks 8`, logits de referencia en FP16). La propia model card advierte de que la muestra es pequena (8 fragmentos de 512 tokens) y no incluye intervalo de confianza, por lo que la diferencia debe considerarse indicativa. El control de calidad de la decision de invocar herramientas (whether-to-call) se certifica con una prueba TOST de ±2 puntos porcentuales sobre BFCL v4.

## Capacidades

- Generacion de texto conversacional en formato GGUF compatible con llama.cpp (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y decision de invocacion de herramientas evaluados con BFCL v4 en modo de razonamiento desactivado ("reasoning off"), con certificacion TOST ±2 p.p. frente a la version stock.
- Ejecucion con cuantizacion de cache KV (`-ctk q8_0 -ctv q8_0`) y atencion flash (`-fa on`) en llama-server.
- Soporte de cuantizacion mixta de pesos con imatrix, orientado a despliegue con presupuesto de memoria ajustado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el modelo es de texto.
- Modo de razonamiento (thinking): la model card menciona etiquetas think propias de Qwen3, pero la evaluacion BFCL se realizo con razonamiento desactivado.

## Casos de uso

- Despliegue en servidor con VRAM limitada: al ocupar 3,8 GB en fichero unico GGUF sub-4-bit, permite servir un modelo de 8B en GPUs de 8-12 GB con cache KV cuantizada a q8_0 y contexto de 8192 tokens, segun el comando de ejemplo de la model card.
- Inferencia en estacion de trabajo o GPU de consumo: el formato GGUF de llama.cpp facilita ejecucion local con `llama-server` o `llama.cpp` sin infraestructura de servidor dedicada.
- Aplicaciones conversacionales con invocacion de herramientas: la certificacion BFCL v4 en la decision de invocar herramientas respalda su uso en asistentes que deciden cuando llamar a una funcion, siempre que se opere con razonamiento desactivado.
- Punto de partida para experimentos de cuantizacion: los ficheros `recipe.yaml`, `release_manifest.json` y `passport/*.json` permiten reproducir y auditar el proceso de cuantizacion de precision mixta sobre Qwen3-8B.
- Evaluacion comparativa de cuantizaciones: util como candidato de referencia sub-4-bit frente a IQ3_S para medir KLD y throughput en pipelines internos de seleccion de cuantizaciones.
- Prototipado de agentes multi-paso ligeros: con contexto configurable (el ejemplo usa 8192) y tool calling, sirve para prototipos de agentes en entornos con memoria restringida, aunque sin garantias de calidad en tareas de razonamiento complejo al estar la evaluacion hecha con razonamiento desactivado.

## Benchmarks y rendimiento

Metricas de fidelidad (KLD sobre Wikitext-2, 8 fragmentos de 512 tokens, referencia FP16):

| Metrica | Candidato BitSurgeon | Stock IQ3_S + misma imatrix | Delta de fichero |
|---|---:|---:|---:|
| KLD media | 0,094604 | 0,098711 | -1.081.344 bytes |
| KLD p99.9 | 1,847103 | 1,943436 | -1.081.344 bytes |

Rendimiento en Tesla V100:

| Prueba | Candidato (tok/s) | Stock (tok/s) | Diferencia |
|---|---:|---:|---:|
| Procesamiento de prompt (pp512) | 1690,2 | 1688,6 | +0,1% |
| Generacion (tg128) | 66,0 | 65,8 | +0,3% |

Certificacion BFCL v4: la decision de invocar herramientas (whether-to-call) supera la prueba TOST con margen de ±2 puntos porcentuales; el resumen detallado esta en `passport/bfcl_summary.json` y `passport/certification.json`, pero los valores numericos concretos no se incluyen en la informacion proporcionada.

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 3,8 GB; con cache KV en q8_0 y contexto de 8192 tokens, el consumo total queda por encima de 4 GB, manejable en GPUs de 8 GB o superiores.
- GPU recomendadas: la model card solo reporta mediciones en Tesla V100 (66 tok/s de generacion, 1690 tok/s de procesamiento de prompt); no se aportan datos para A100, H100 ni RTX 4090.
- GPU de consumo: cabe en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB o superiores), dado el tamano de 3,8 GB del GGUF y el contexto de ejemplo de 8192.
- Opciones de despliegue: llama.cpp con `ggml >= 1.0.0` y fichero GGUF unico; el ejemplo oficial es `llama-server -m bs-2opt-equal-ffn.gguf -ngl 99 -fa on -fit off -ctk q8_0 -ctv q8_0 -lm mmap -c 8192`. No se declara soporte para `ik_llama`, GGUF fragmentado ni otros motores.
- Latencia y throughput: 1690,2 tok/s en pp512 y 66,0 tok/s en tg128 sobre Tesla V100, practicamente identicos a la version stock IQ3_S.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Fidelidad frente a stock | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| abooka8/Qwen3-8B-BitSurgeon-GGUF | 8,19 B | GGUF sub-4-bit de precision mixta, 3,8 GB | No disponible (ejemplo con 8192) | KLD 0,094604 vs 0,098711; -1,08 MB de fichero | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen/Qwen3-8B | 8,19 B | Pesos completos (BF16) | No disponible en esta ficha | Referencia | Apache 2.0 | Hugging Face |
| Qwen3-8B GGUF IQ3_S con misma imatrix | 8,19 B | GGUF IQ3_S | No disponible en esta ficha | Baseline de la comparativa | Apache 2.0 (derivada) | Disponible como baseline interno del autor |

No se dispone de datos comparativos frente a cuantizaciones Q4_K_M, Q5_K_M u otras variantes comunitarias de Qwen3-8B en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion KLD se basa en una muestra pequena (8 fragmentos de 512 tokens de Wikitext-2) sin intervalo de confianza; la model card pide tratar la mejora como indicativa.
- La certificacion BFCL v4 cubre solo la decision de invocar herramientas y con el razonamiento desactivado; el comportamiento con razonamiento activo no esta verificado por el autor.
- El autor declara fuera de alcance v1.0: MoE no fusionado, eliminacion de SSM/MTP, GGUF fragmentado, `ik_llama`, AutoRound y calibracion con trazas de dominio real de 2000 o mas.
- Compatibilidad restringida a llama.cpp con `ggml >= 1.0.0`; no hay garantia de soporte en otros motores de inferencia.
- No hay datos publicados de idiomas soportados ni de sesgos; como derivado de Qwen3-8B hereda el comportamiento del modelo base, y puede presentar sesgos y alucinaciones propias de un modelo de 8B cuantizado.
- Al ser una cuantizacion sub-4-bit, puede degradar tareas de precision (matematicas, codigo o razonamiento encadenado) respecto a los pesos originales en BF16.
- Licencia Apache 2.0 permisiva para uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3-8B.
- El repositorio tiene un uso muy bajo (789 descargas, 0 likes), por lo que no hay validacion comunitaria independiente disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/Qwen3-8B-BitSurgeon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
