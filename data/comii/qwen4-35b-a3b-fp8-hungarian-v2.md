# comii/Qwen4-35B-A3B-FP8-Hungarian-V2

## Resumen

Qwen4-35B-A3B-FP8-Hungarian-V2 es un checkpoint comunitario derivado de Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario comii en Hugging Face. Se trata de un ajuste por continuación de preentrenamiento (continued pretraining) orientado al húngaro, que fusiona en un único conjunto de pesos tres piezas: los pesos base de Qwen4 en FP8, una corrección multilingüe publicada por LPFchan sobre la cabeza LM y un adaptador LoRA de CPT en húngaro (V2). El objetivo declarado es mejorar el modelado del idioma húngaro sin necesidad de cargar adaptadores en tiempo de inferencia.

El modelo conserva la arquitectura MoE del Qwen4 original, con pesos almacenados en FP8 y una fusión realizada en FP32 y almacenada en BF16 para las partes modificadas. El repositorio ocupa unos 60,2 GB y el recuento real de parámetros en safetensors es de 56.823.261.843, aunque el nombre comercial haga referencia a "35B-A3B" (parámetros totales y activos del modelo base). La ventana de contexto nativa del tokenizer se declara en 1.048.576 tokens, si bien el ejemplo de despliegue limita a 8.192 tokens por motivos de memoria inicial.

Su relevancia es acotada pero clara: es un ejemplo de especialización lingüística sobre un MoE grande con cuantización FP8, con métricas internas de perplejidad que muestran mejoras medibles frente a la versión V1 tanto en húngaro web como en húngaro jurídico. No obstante, no hay benchmarks de razonamiento, código o instrucciones, ni validación independiente, por lo que debe tratarse como un artefacto de investigación lingüística más que como un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForConditionalGeneration), pesos en FP8 |
| Parametros totales | 56.823.261.843 (recuento real en safetensors) |
| Parametros activos | no disponible (el nombre indica "A3B", sin cifra verificada en la informacion) |
| Longitud de contexto | 1.048.576 tokens declarados por el tokenizer; el ejemplo de despliegue limita a 8.192 |
| Tipos de cuantizacion | FP8 en los pesos base; fusión en FP32 almacenada en BF16 para tensores modificados |
| Idiomas soportados | húngaro (hu); herencia multilingüe del base no verificada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura MoE de Qwen4 con pesos en FP8. Sobre esa base se aplicaron dos actualizaciones secuenciales. Primero, la corrección multilingüe de LPFchan actualizó `lm_head.weight` en el shard 32 a escala 1.0, con aritmética FP32 y almacenamiento en BF16. Después, el adaptador Hungarian CPT V2 modificó 250 tensores distribuidos en los shards 19, 20, 27, 28, 31, 32 y 33, preservando los dtypes existentes, los tensores FP8 y la cabeza LM ya corregida. El resto, 64.111 tensores, quedó sin cambios.

El entrenamiento del adaptador húngaro V2 consistió en continuación de preentrenamiento con LoRA sobre 1 × NVIDIA H200, con 20.026.368 tokens, 2.445 pasos de optimizador, rango y alpha de LoRA de 64/64, 76.677.120 parámetros entrenables y una pérdida media de entrenamiento de 1,90219. No se publica la composición exacta del corpus ni la mezcla de muestreo. La fusión se realizó en FP32 y se almacenó en BF16, manteniendo el resto de pesos en FP8. El SHA256 del adaptador húngaro es `bd2951c5ae06ada6ffa29bc640d71d5f7422ee0131076359a7a12962714c0318`.

## Capacidades

- Generación de texto en húngaro, orientada a continuación de texto y modelado lingüístico.
- Reescritura y reformulación de frases en húngaro, según el ejemplo de la model card (reformulación de un plazo administrativo de ocho días).
- Evaluación de dominio sobre textos jurídicos en húngaro, con perplejidad medida específicamente en ese registro.
- Herencia potencial de las capacidades del Qwen4 base (razonamiento, código, matemáticas, tool calling), no verificadas en este checkpoint.
- Soporte de chat mediante plantilla `chat_template.jinja` incluida en `tokenizer-compat/`.
- No se documentan capacidades de visión, audio, agentes multi-paso ni modo de razonamiento explícito (etiquetas think) para este checkpoint.

## Casos de uso

- Modelado y evaluación lingüística del húngaro: uso del checkpoint para medir perplejidad en corpus web y jurídicos húngaros, comparando con la versión V1 y con el base, tal como hace la propia model card.
- Reformulación administrativa en húngaro: reescritura de textos legales o burocráticos en lenguaje llano preservando plazos y condiciones, escenario que la model card usa como prueba de humo.
- Investigación sobre CPT con LoRA en modelos MoE grandes: el checkpoint sirve como referencia reproducible de una fusión de adaptador sobre pesos FP8, con SHA256 y recuento de tensores modificados documentados.
- Generación asistida de documentación jurídica en húngaro: borradores y resúmenes de textos legales, siempre con revisión humana dada la advertencia explícita de que la perplejidad baja no implica fiabilidad jurídica.
- Fine-tuning posterior sobre dominios específicos en húngaro: al estar ya adaptado al idioma, sirve como punto de partida para ajustes supervisados en sectores concretos (seguros, administración, educación).
- Despliegue interno de bajo volumen: con vLLM y `--max-num-seqs 1`, adecuado para pruebas aisladas de generación en húngaro en una sola GPU de datacenter, no para servicio concurrente de alta carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta perplejidad interna (PPL), menor es mejor, sin recuentos de muestra ni particiones verificables:

| Texto de evaluacion | Base | V1 | V2 | Reduccion vs V1 |
|---|---:|---:|---:|---:|
| Húngaro web | 11,2437 | 7,1717 | **6,6995** | 6,58% |
| Húngaro jurídico | 4,7298 | 3,2403 | **2,9606** | 8,63% |
| Inglés web | 10,0089 | 9,5369 | **8,8322** | 7,39% |
| Mixto | 10,0873 | 7,0233 | **6,5352** | 6,95% |

Estas cifras provienen del resumen interno del proyecto. No hay comprobaciones de solapamiento, ni línea base aislada del MLFix, ni reproducción independiente desde este snapshot. No miden precisión factual, razonamiento, seguimiento de instrucciones ni uso de herramientas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa unos 60,2 GB (aproximadamente 57 GiB de pesos más sobrecarga). En FP8, la inferencia requiere al menos una GPU con 80 GB para pesos y caché KV con contexto moderado.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), H100 80 GB y A100 80 GB. Una RTX 4090 de 24 GB no puede alojar los pesos completos en FP8 sin offload a CPU o sharding.
- Cabe en GPU de consumo: no, salvo con cuantización adicional a 4 bits y offload parcial, no documentada en esta release.
- Opciones de despliegue: vLLM con soporte de `Qwen4MoeForConditionalGeneration`, FP8 y el tokenizer seleccionado. No se documentan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. El ejemplo de vLLM usa `--max-num-seqs 1` y `--max-model-len 8192`, lo que sugiere un uso de prueba más que de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Hungarian-V2 | 56,8 B (recuento real) | 1.048.576 declarados | Apache 2.0 | CPT húngaro fusionado, FP8 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | no disponible en la informacion | no disponible | Apache 2.0 | Sin adaptación al húngaro; PPL base más alta |
| LPFchan Multilingual Fix (LoRA) | adaptador | no aplica | no disponible | Solo corrige `lm_head`; no es un modelo completo |
| Versión V1 del mismo autor | no disponible | no disponible | Apache 2.0 | Peor PPL que V2 en todas las filas |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks de razonamiento, código, matemáticas ni seguimiento de instrucciones: las únicas métricas son de perplejidad interna.
- La perplejidad baja no implica fiabilidad factual ni jurídica; la propia model card advierte que no se puede inferir fiabilidad legal de la PPL en textos jurídicos.
- No se puede aislar la contribución de cada adaptador (MLFix frente a CPT húngaro) porque falta una línea base solo-MLFix.
- Muestras, particiones exactas de evaluación, comprobaciones de solapamiento y mezcla de datos de entrenamiento no están disponibles.
- El modelo está orientado al húngaro; el rendimiento en castellano u otros idiomas no está verificado y podría degradarse respecto al base.
- El contexto declarado de 1.048.576 tokens no está validado; el ejemplo limita a 8.192 y la model card indica que la capacidad real depende del runtime, la caché KV y el hardware.
- La validación de contexto largo y multimodal quedó incompleta según el texto truncado de la model card.
- Requiere revisar los módulos Python del repositorio antes de habilitar código remoto.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad y sesgo desaconseja su despliegue en producción sin auditoría previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/comii/Qwen4-35B-A3B-FP8-Hungarian-V2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/aeea6b313e3ce2b4df043194bcb0aa3a5a25ec9c
- Corrección multilingüe LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/837e02a1cc57e119f808bac3df839692c0aa8ae8
- Revisión verificada de pesos: `ad36fbd5d02d9ea31697193f92d9f3e14e6d99ce`
- SHA256 del adaptador húngaro: `bd2951c5ae06ada6ffa29bc640d71d5f7422ee0131076359a7a12962714c0318`
