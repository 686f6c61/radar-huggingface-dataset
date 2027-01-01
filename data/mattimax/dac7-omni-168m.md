# Mattimax/DAC7-Omni-168M

## Resumen
DAC7-Omni-168M es un modelo multimodal compacto de tipo Looped Transformer desarrollado por Mattimax y entrenado desde cero sobre aproximadamente 1.0B de tokens reales con una mezcla del 60% italiano, 20% ingles y 20% Python. El modelo combina un backbone de lenguaje de 168.1M de parametros con encoders congelados de CLIP-ViT-B/32 para imagen y video y de Whisper-tiny para audio, lo que da un total de 268.8M de parametros en la variante Omni. Su nombre comercial indica 168M, pero los metadatos del Hub reportan 213.156.864 parametros de pesos completos; la cifra de 168.1M corresponde al backbone de lenguaje segun la model card.

Su relevancia actual radica en que combina dos tendencias: arquitecturas de transformer con pesos compartidos entre capas (looped) para reducir el coste de parametros, y multimodalidad ligera mediante encoders congelados acoplados a un LM pequeno. Con un contexto de 32.768 tokens, tool calling funcional y soporte multilingue italiano/ingles, apunta a despliegues en dispositivos o entornos con presupuesto de VRAM muy limitado.

La publicacion incluye tanto el formato estandar de Hugging Face `transformers` (backbone desenrollado en 16 capas Llama) como el release original completo no cuantizado en PyTorch, ademas de un repositorio GGUF companero.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (`4 stem + 4 core x 2 loops + 4 tail`, 16 capas efectivas); GQA con `n_heads=16` y `n_kv_heads=4`; SwiGLU; RMSNorm (eps=1e-6) |
| Parametros totales | 168.1M en el LM backbone; 268.8M en la variante Omni completa; 213.156.864 segun metadatos del Hub |
| Parametros activos | No aplica (no es un modelo Mixture of Experts) |
| Longitud de contexto | 32.768 tokens (YaRN RoPE scaling, `rope_scale=16.0`, `original_max_pos=2048`) |
| Tipos de cuantizacion | BF16, FP16, INT8 dinamico (repo original); GGUF BF16, F16 y Q8_0 en el repo companero |
| Idiomas soportados | Italiano e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`float16`, ~426 MB) y PyTorch `.pt`; GGUF en repositorio companero |

## Arquitectura y entrenamiento
El backbone de lenguaje es un Looped Transformer con `dim=1024` y `ffn_dim=2816`, estructurado en 4 capas de entrada (stem), 4 capas core que se aplican dos veces y 4 capas de salida (tail), lo que da 16 capas efectivas. La atencion usa Grouped Query Attention con 16 cabezas de query y 4 de key/value. El tokenizer es un `MINC-BPE-32k` propio con `vocab_size=32000` y 41 tokens especiales. Para el contexto extendido de 32.768 tokens se emplea escalado YaRN RoPE con factor 16 sobre una longitud maxima original de 2048.

El modelo fue entrenado desde cero sobre ~1.0B de tokens reales con composicion 60% italiano, 20% ingles y 20% Python. La multimodalidad se anade mediante encoders congelados: CLIP-ViT-B/32 para imagen y video (`vision_proj`, `video_temporal_emb`) y el encoder de Whisper-tiny para audio (`audio_conv`, `audio_proj`). La model card menciona fases de SFT (`sft_v3_final` y `sft_v4_final`), sin detalles sobre RLHF o DPO. No se publican datos sobre hiperparametros de entrenamiento, regimen de decodificacion especulativa ni tecnicas adicionales.

## Capacidades
- Generacion de texto y conversacion multi-turno fluida en italiano, con algunas repeticiones ocasionales.
- Tool calling / function calling: la version v3 logra 3/3 JSON valido con argumentos exactos sobre 3 herramientas no vistas; en v4 mantiene 3/3 JSON_OK con un error menor (clave duplicada en `send_email`).
- Razonamiento y evaluacion de codigo Python: en pruebas unitarias no vistas obtiene 1/5 TEST=True en v3 y 0/5 en v4.
- Capacidades multimodales (solo en la variante Omni original con `infer_dac7.py`): procesamiento de imagen via CLIP-ViT-B/32, audio via Whisper-tiny encoder y video con 4 frames muestreados mas pista de audio.
- Modo de chat interactivo multi-turno (`--chat` con temperatura, `top_p` y penalizacion de repeticion configurables).
- Capacidades multilingues limitadas a italiano e ingles.
- Modo de esfuerzo (`--effort`) en la CLI original.

## Casos de uso
- Asistente conversacional en italiano sobre dispositivos con poca VRAM: el modelo cabe en cuantizacion INT8 o Q8_0 por debajo de 1 GB y mantiene conversacion multi-turno con 32.768 tokens de contexto, adecuado para atencion al cliente ligera o bots embebidos.
- Agentes y automatizacion con tool calling: la funcionalidad de function calling validada (3/3 JSON_OK sobre herramientas no vistas) permite integrar el modelo en flujos donde debe emitir invocaciones estructuradas a APIs como conversion de divisas, alarmas o envio de correos.
- Generacion asistida de codigo Python en entornos educativos o de prototipado: entrenado con 20% Python, puede ofrecer autocompletado y explicaciones para ejercicios basicos, aunque con baja fiabilidad en pruebas unitarias complejas.
- Analisis multimodal en local: la variante Omni permite describir imagenes con CLIP y transcribir audio con Whisper-tiny en un solo pipeline de menos de 1 GB en BF16, util para prototipos de accesibilidad o etiquetado rapido.
- Procesamiento de video corto: con muestreo de 4 frames y pista de audio, sirve para resumenes exploratorios o clasificacion ligera en pipelines offline.
- Investigacion academica sobre arquitecturas looped: el release publica codigo fuente (`modeling_dac7.py`), pesos originales en BF16 y reportes de benchmarks, lo que facilita experimentos reproducibles sobre comparticion de pesos y entrenamiento desde cero con presupuesto reducido.
- Chat multi-turno en italiano para interfaz de linea de comandos: la CLI `infer_dac7.py --chat` permite desplegar un asistente de terminal sin servidor.

## Benchmarks y rendimiento
Los datos disponibles provienen de los informes `ab_benchmark.json` y `benchmark_report.json` reportados en la model card, con evaluacion sin fuga de datos sobre pruebas no vistas:

| Capacidad | v3 (`sft_v3_final`) | v4 (`sft_v4_final`, release actual) |
|---|---|---|
| Tool calling (3 herramientas no vistas) | 3/3 JSON_OK, 100% argumentos exactos | 3/3 JSON_OK (`convert_currency` y `set_alarm` exactos; clave duplicada menor en `send_email`) |
| Python (5 unit tests no vistos) | 1/5 TEST=True (`fattoriale`) | 0/5 TEST=True (sobreajuste leve tras pasos extra de SFT) |
| Multi-turno italiano | Cero rechazos; alucinaciones factuales | Cero rechazos; IT fluido, repeticiones ocasionales |
| Vision zero-shot | Fuera de tema en imagenes no vistas | Fuera de tema en imagenes no vistas |

Muestra en vivo (`"Ciao, presentati brevemente."`): `Ciao! Come posso aiutarti oggi?`. No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia del backbone de lenguaje: ~340 MB en FP16/BF16 (168.1M parametros), ~85-110 MB en INT8, y aproximadamente 170-180 MB en Q8_0 GGUF. La variante Omni completa (268.8M) requiere ~540 MB en BF16.
- GPU recomendadas: cualquier GPU consumer con >=1 GB de VRAM (GTX 1650, RTX 3050, RTX 4090) es suficiente; en servidores, A100/H100 no aportan ventaja significativa por el reducido numero de parametros.
- Cabe holgadamente en GPUs consumer; incluso inferencia en CPU es viable con GGUF Q8_0.
- Opciones de despliegue: `transformers` (safetensors + `LlamaForCausalLM`), script propio `infer_dac7.py` para la variante Omni, llama.cpp/Ollama mediante el repo companero GGUF (solo texto), text-generation-inference por compatibilidad de tags, y despliegue en endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAC7-Omni-168M | 168.1M LM / 268.8M Omni | 32.768 | Imagen, audio, video (encoders congelados) | Apache 2.0 | Hugging Face, GGUF companero |
| SmolLM2-135M | 135M | 8.192 | No | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-0.5B | 494M | 32.768 | No | Apache 2.0 | Hugging Face, GGUF |
| Llama 3.2 1B | 1.24B | 128.000 | No (variantes 11B y 90B si) | Llama 3.2 Community | Hugging Face |

No se dispone de resultados de benchmarks estandar para DAC7-Omni-168M que permitan comparaciones cuantitativas directas con estos modelos; la comparativa se limita a especificaciones publicas.

## Limitaciones y advertencias
- Alucinacion factual en conversacion multi-turno documentada por el propio autor en v3 y v4.
- Bajo rendimiento en generacion de codigo Python: 1/5 y 0/5 en pruebas unitarias no vistas en v3 y v4, respectivamente, con sobreajuste leve tras pasos extra de SFT.
- Rendimiento off-topic en vision zero-shot sobre imagenes no vistas.
- Repeticiones ocasionales en generacion de italiano.
- Capacidad multilinguistica limitada a italiano e ingles; no hay soporte entrenado para espanol.
- La multimodalidad solo esta disponible usando los pesos originales PyTorch (`dac7_omni_bf16.pt` o `dac7_int8.pt`) y `modeling_dac7.py`; el formato `transformers` y las GGUF son solo de texto.
- La cuantizacion INT8 se aplica unicamente al LM, no a los encoders de vision y audio.
- El modelo se distribuye bajo Apache 2.0, sin restricciones de uso comercial, pero el autor recomienda evaluar el rendimiento en la tarea concreta antes de produccion dada la escasa cobertura de benchmarks publicos.
- El repositorio tiene un numero muy bajo de descargas (237) y likes (1), lo que reduce la validacion por parte de la comunidad.

## Enlaces
- Modelo principal en Hugging Face: https://huggingface.co/Mattimax/DAC7-Omni-168M
- Repositorio GGUF companero: https://huggingface.co/Mattimax/DAC7-168M-GGUF
