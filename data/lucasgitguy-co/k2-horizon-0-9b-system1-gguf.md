# Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF

## Resumen

K2-Horizon-0.9B-System1 es un ajuste fino de tipo "System 1" (sin modo de razonamiento previo) del modelo base IFM/K2-Horizon-0.9B, distribuido en formato GGUF por el usuario Lucasgitguy-co. El objetivo del ajuste es que el modelo responda de inmediato en lugar de generar primero un bloque largo de razonamiento, lo que reduce la latencia percibida y el consumo de tokens en aplicaciones conversacionales.

El modelo tiene 1.078.285.824 parametros (aproximadamente 1,08 mil millones) y esta pensado para ejecutarse en hardware modesto mediante llama.cpp. La model card indica una arquitectura tipo llama con un pre-tokenizador propio denominado `k2-horizon` y RoPE con escalado YaRN (factor 16, beta 128/4) sobre un contexto original de 8K tokens.

La relevancia de esta publicacion esta en la combinacion de un modelo pequeno, licencia Apache-2.0 y cuantizaciones dinamicas con matriz de importancia (imatrix) generadas por el propio autor, que reducen la divergencia KL frente al modelo en bf16 en comparacion con cuantizaciones planas del mismo tipo. No obstante, la informacion publica disponible es limitada: no hay datos de benchmarks, idiomas declarados ni detalles del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama con pre-tokenizador `k2-horizon` y YaRN RoPE (factor 16, beta 128/4) |
| Parametros totales | 1.078.285.824 (aprox. 1,08B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8K originales; YaRN con factor 16 (contexto extendido no cuantificado en la informacion) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, dyn-Q3_K_M, dyn-Q4_K_M, dyn-Q5_K_M (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/bf16 |
| Tamano del repo | 4,1 GB |
| Token de fin de turno | `<|ifm|im_end|>` |
| Token BOS | `<|begin_of_text|>` (la plantilla lo anade; `add_bos_token` es false) |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo llama con atencion RoPE escalada mediante YaRN (factor 16, parametros beta 128/4) sobre una ventana original de 8K tokens. El modelo incorpora un pre-tokenizador propio (`k2-horizon`) y una plantilla de chat embebida que por defecto opera en modo sin razonamiento (no-think). El ajuste "System 1" parte de IFM/K2-Horizon-0.9B y elimina la generacion de bloques de pensamiento previos a la respuesta, de modo que el modelo contesta directamente.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card remite a la tarjeta del modelo base para metodo y resultados. El autor si documenta el proceso de cuantizacion: las variantes `*-dyn-*` se generan con una matriz de importancia (`imatrix.gguf`) calculada sobre un conjunto de calibracion propio del modelo, asignando mas bits a embeddings, capa de salida, atencion V, FFN down y bloques de borde. El autor indica que el metodo es propio, inspirado en las cuantizaciones dinamicas de Unsloth pero sin afiliacion.

## Capacidades

- Generacion de texto conversacional en modo sin razonamiento (respuesta inmediata, sin bloque de pensamiento previo).
- Conversacion multi-turno mediante plantilla de chat embebida y token de fin de turno dedicado.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio de generacion de texto.
- Inferencia en CPU y GPU mediante llama.cpp (`llama-cli`, `llama-server`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste System 1 esta disenado explicitamente para evitar cadenas de razonamiento largas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional de baja latencia: al no generar bloques de razonamiento previos, el modelo responde de inmediato, lo que lo hace adecuado para chat interactivo en el que el tiempo hasta el primer token es critico.
- Despliegue en hardware de gama baja: con la cuantizacion Q4_K_M (0,67 GB) puede ejecutarse en CPU o en GPU consumer con poca VRAM, lo que permite prototipos locales sin infraestructura dedicada.
- Clasificacion y etiquetado de texto a pequena escala: tareas de extraccion o categorizacion simple donde no se requiere razonamiento profundo y prima el coste por inferencia.
- Generacion de respuestas en pipelines por lotes: el modelo cabe varias instancias en una sola GPU, lo que permite procesar lotes de prompts cortos con alto throughput agregado.
- Base para ajuste fino adicional: al estar bajo Apache-2.0 y con pesos bf16 disponibles en el modelo base, sirve como punto de partida para fine-tunes especificos de dominio con requisitos de computo reducidos.
- Evaluacion y experimentacion con cuantizaciones dinamicas: las variantes `dyn-*` con imatrix permiten comparar la perdida de calidad (KLD) frente a cuantizaciones planas en un caso real de modelo pequeno.
- Educacion e investigacion: modelo pequeno y abierto para estudiar el efecto de eliminar el razonamiento explicito (System 1 frente a System 2) en modelos de menos de 2B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa publicada es la divergencia KL de las cuantizaciones dinamicas frente al modelo en bf16 sobre texto no visto por la imatrix:

| Archivo | Tamano (MiB) | KLD | Cuantizacion plana (MiB) | KLD plana |
|---|---:|---:|---:|---:|
| dyn-Q3_K_M | 574,8 | 0,078759 | 524,5 | 0,213237 |
| dyn-Q4_K_M | 710,7 | 0,016147 | 635,3 | 0,080231 |
| dyn-Q5_K_M | 856,1 | 0,004875 | 737,7 | 0,020740 |

El autor indica ademas que las respuestas greedy a 5 prompts de prueba coinciden con el modelo en bf16 y que la generacion se detiene correctamente en el token de fin de turno.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB para Q4_K_M, 1,2 GB para Q8_0 y 0,6-0,9 GB para las variantes dinamicas Q3-Q5 (los pesos deben sumarse al contexto KV, que crece con la longitud de secuencia).
- Cabe en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4060, RTX 4090) y en CPU con al menos 2-4 GB de RAM libre.
- GPU recomendadas para produccion: no disponible; para despliegue de alto throughput se puede usar vLLM o TGI si existe soporte para la arquitectura, aunque la informacion proporcionada solo documenta llama.cpp.
- Opciones de despliegue documentadas: `llama-cli` y `llama-server` de llama.cpp, con descarga directa desde Hugging Face mediante el flag `-hf`. Ollama y otros runners basados en llama.cpp son compatibles en principio con los GGUF, aunque no se documentan explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| K2-Horizon-0.9B-System1 (este) | 1,08B | 8K (YaRN x16) | Apache-2.0 | GGUF, bf16 | Ajuste sin razonamiento previo; cuantizaciones dinamicas con imatrix |
| Qwen2.5-0.5B / 1.5B | 0,5B / 1,5B | 32K | Apache-2.0 | safetensors, GGUF | Familia ampliamente soportada; benchmarks publicos |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | safetensors, GGUF | Contexto mucho mayor; licencia con restricciones de uso |
| SmolLM2-1.7B | 1,7B | 8K | Apache-2.0 | safetensors, GGUF | Orientado a eficiencia en dispositivo |

La comparacion de rendimiento con estas alternativas no esta disponible, ya que el modelo no publica resultados de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks, por lo que el rendimiento real en tareas estandar (MMLU, HumanEval, GSM8K, etc.) es desconocido.
- El ajuste System 1 elimina el razonamiento explicito, lo que puede degradar el desempeno en tareas que requieren cadenas de pensamiento (matematicas complejas, logica multi-paso).
- La ventana original es de 8K tokens; la extension mediante YaRN (factor 16) no esta cuantificada en calidad en la informacion disponible.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan evaluaciones de fidelidad.
- No se documentan sesgos conocidos ni proceso de alineacion (RLHF/DPO) en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- La cuantizacion Q3_K_M presenta una KLD de 0,079, notablemente superior a Q4_K_M (0,016); para produccion se recomienda Q4_K_M o superior.
- El modelo tiene 0 likes y 264 descargas en el momento de la consulta, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1-GGUF
- Modelo base (bf16): https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1
- Modelo original IFM/K2-Horizon-0.9B: https://huggingface.co/IFM/K2-Horizon-0.9B
- Conjunto de calibracion y resultados: https://huggingface.co/Lucasgitguy-co/K2-Horizon-0.9B-System1/tree/main/calibration
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
