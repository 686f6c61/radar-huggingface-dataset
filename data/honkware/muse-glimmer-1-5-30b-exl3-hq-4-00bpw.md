# Honkware/Muse-Glimmer-1.5-30B-exl3-HQ-4.00bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-HQ-4.00bpw es una cuantizacion en formato EXL3 de 4,00 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por meta-models y cuantizado por Honkware mediante su metodo HonkQuant. El modelo base es un transformer multimodal de tipo image-text-to-text con una ventana de contexto de 1M tokens, orientado a conversacion y comprension de imagenes junto con texto.

El objetivo de esta publicacion es reducir la huella de memoria del modelo original en BF16 (50,5 GiB) hasta aproximadamente 12,7 GiB de VRAM, manteniendo una fidelidad alta respecto al modelo de referencia: un KL medio de 0,0152 y un 97,9 % de coincidencia top-1 en la evaluacion de cuantizacion. Esto permite ejecutar un modelo de 30B con vision y contexto largo en GPUs de consumo de gama alta, algo inviable con los pesos en precision completa.

La relevancia actual radica en que combina tres factores poco habituales en un mismo artefacto: cuantizacion de 4 bits agresiva pero verificada con metricas de fidelidad publicadas, soporte multimodal con vision cuantizada a 6,00 bpw y una ventana de contexto de 1M tokens. La licencia es Apache 2.0, heredada del modelo base, sin restricciones adicionales por la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 8.876.366.208 segun metadatos del Hub (el nombre del repo indica 30B; discrepancia no aclarada en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | EXL3 a 4,00 bpw (media 4,01 bpw en capas, 6,00 bpw en lm_head y en vision, embeddings en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (segun el modelo base; la cuantizacion no anade restricciones) |
| Formato de pesos | safetensors en formato EXL3 (codebook mul1, exllamav3 stock) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de su naturaleza multimodal image-text-to-text y su ventana de contexto de 1M tokens. Los metadatos de cuantizacion revelan una estructura con atencion completa (260 tensores, 4,25 bpw de media), MLP denso (156 tensores, 3,95 bpw de media) y un lm_head unico a 6,00 bpw, lo que confirma un transformer denso con componentes de atencion y MLP diferenciados, sin indicios de mezcla de expertos.

El proceso de cuantizacion emplea el metodo HonkQuant (honkquant_v1) con calibracion de 128 muestras de 4.096 tokens en multiples dominios y equilibrado de gauge en FP16. La evaluacion de fidelidad se realizo con el script oficial exllamav3/eval/qbench.py sobre wikitext-2-raw-v1 (32 x 2.048 tokens), ademas de conjuntos eval2k (98.256 tokens) y eval16k (98.298 tokens). No se dispone de informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con la torre de vision cuantizada a 6,00 bpw.
- Contexto de hasta 1M tokens, adecuado para documentos extensos o conversaciones de muchos turnos.
- Razonamiento y generacion de codigo: en HumanEval en modo greedy alcanza un 77,5 %, frente al 78,8 % del modelo BF16.
- Soporte de decodificacion especulativa DFlash-2 a traves de TabbyAPI.
- Cuantizacion de KV cache compatible: Q6_6 (KL medio 0,0048) y Q4_4 (KL medio 0,0062).
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de producto o documentos escaneados junto con texto en conversaciones multi-turno, aprovechando la ventana de 1M tokens para mantener historial largo.
- Analisis de documentos extensos con imagenes: informes con tablas, graficos y texto que superan los 100.000 tokens pueden procesarse en una sola pasada gracias al contexto de 1M tokens, con la torre de vision a 6,00 bpw para preservar calidad de lectura.
- Generacion de codigo asistida en local: con un 77,5 % en HumanEval y un consumo de 12,7 GiB de VRAM, es viable integrarlo en estaciones de trabajo con una RTX 4090 para autocompletado y revision de codigo sin salida a la nube.
- Despliegue en servidor compatible con OpenAI: mediante TabbyAPI se expone una API HTTP compatible con OpenAI con decodificacion especulativa DFlash-2, util para sustituir endpoints externos en entornos con requisitos de privacidad.
- Evaluacion de imagenes medicas o tecnicas en entornos aislados: al caber en una GPU de consumo, permite prototipar clasificacion y descripcion de imagenes en equipos sin acceso a internet ni a clusters.
- Chat local con interfaz web: con text-generation-webui y el loader ExLlamaV3 se puede montar una interfaz conversacional multimodal en un PC con GPU de 16 GB o mas.
- Procesamiento por lotes de alto rendimiento: la combinacion de cuantizacion de KV cache (Q6_6 o Q4_4) y contexto largo permite servir muchas peticiones concurrentes con memoria contenida.

## Benchmarks y rendimiento

| Metrica | BF16 (referencia) | HonkQuant 4.00 (este repo) | Official NVFP4 |
|---|---:|---:|---:|
| VRAM | 50,5 GiB | 12,7 GiB | 16,2 GiB |
| Mean KL (↓) | - | 0,0152 | 0,0321 |
| p99 KL (↓) | - | 0,2040 | 0,3578 |
| PPL (↓) | 6,56 | 6,61 | 6,69 |
| Top-1 (↑) | 100,0 % | 97,9 % | 96,6 % |
| qbench Median KLD wiki2 | - | 0,0045 | 0,0126 |
| qbench p90 KLD wiki2 | - | 0,0295 | 0,0681 |
| qbench PPL delta wiki2 | - | +0,73 % | +1,86 % |
| 16K Context Mean KL | - | 0,0139 | 0,0303 |
| 16K Context Top-1 | 100,0 % | 95,4 % | 93,3 % |
| KV Q6_6 Mean KL | - | 0,0048 | 0,0135 |
| KV Q4_4 Mean KL | - | 0,0062 | 0,0148 |
| HumanEval (greedy) | 78,8 % | 77,5 % | 76,3 % |

Los datos provienen de la model card del repositorio. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,7 GiB segun la model card, con KV cache adicional en funcion del contexto y de la cuantizacion elegida (Q6_6 o Q4_4).
- GPU recomendadas: RTX 4090 (24 GB) o superior para contexto largo; A100 o H100 para despliegues de produccion con muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM para contexto moderado; con 1M tokens de contexto sera necesario mas margen de memoria para la KV cache.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI con decodificacion especulativa DFlash-2), text-generation-webui con el loader ExLlamaV3, o la API Python directa de ExLlamaV3 (version >= 1.6.8). No es compatible con llama.cpp, Ollama ni vLLM, que no soportan EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| HonkQuant 4.00 (este repo) | 30B (nombre) / 8,88B (metadatos) | 1M tokens | 12,7 GiB | Mean KL 0,0152; Top-1 97,9 % | Apache 2.0 | Hugging Face, formato EXL3 |
| Official NVFP4 | 30B (nombre) | 1M tokens | 16,2 GiB | Mean KL 0,0321; Top-1 96,6 % | Apache 2.0 | Hugging Face, formato NVFP4 |
| Muse-Glimmer-1.5-30B BF16 | 30B (nombre) | 1M tokens | 50,5 GiB | Referencia | Apache 2.0 | Hugging Face, safetensors BF16 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- La model card no documenta sesgos conocidos ni tasas de alucinacion; no hay datos al respecto.
- Discrepancia entre el nombre del repositorio (30B) y los parametros de los metadatos del Hub (8.876.366.208): conviene verificar el modelo base antes de planificar recursos.
- La cuantizacion a 4,00 bpw introduce una perdida medible de fidelidad: Top-1 del 97,9 % frente al 100 % del BF16 y un incremento de perplejidad del 0,76 % (de 6,56 a 6,61). En tareas sensibles a errores de un token, como generacion de codigo, HumanEval baja 1,3 puntos.
- El contexto de 16K muestra un Top-1 del 95,4 %, inferior al 97,9 % global; en ventanas muy largas la deriva puede ser mayor.
- Requiere ExLlamaV3 >= 1.6.8 y hardware NVIDIA; no hay soporte para llama.cpp, Ollama ni vLLM.
- El modelo base es de tipo image-text-to-text, pero la model card no detalla limitaciones de la torre de vision ni su comportamiento con imagenes de alta resolucion.
- Uso comercial permitido bajo Apache 2.0, siempre que se respeten las condiciones del modelo base; la cuantizacion no anade restricciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-HQ-4.00bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version oficial NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion HonkQuant: https://huggingface.co/collections/Honkware/honkquant-6b27a76180608db659ac8d97
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- HonkQuant: https://github.com/Honkware/honkquant
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
