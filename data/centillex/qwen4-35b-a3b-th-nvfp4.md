# centillex/Qwen4-35B-A3B-TH-NVFP4

## Resumen

Qwen4-35B-A3B-TH-NVFP4 es un fine-tune de la familia Qwen4 (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun el identificador del modelo) publicado por el usuario centillex sobre el checkpoint cuantizado RedHatAI/Qwen4-35B-A3B-NVFP4. El modelo mantiene intacta la cuantizacion NVFP4 de los expertos enrutados, las capas lineales dinamicas en FP8, el codificador visual y las capas MTP (multi-token prediction) del checkpoint base, y aplica un parche quirurgico unicamente sobre `lm_head.weight` en BF16 mediante la herramienta propietaria Wisp v3.5 (detector Ridge de rango 3 en forma cerrada).

El objetivo declarado es corregir la fuga de escritura china y de otros alfabetos no deseados, los tokens BPE pegados entre latin y tailandes y la fuga de razonamiento no etiquetado tras la etiqueta think, preservando al mismo tiempo las copias intencionales de entidades en chino y los bloques de codigo. Es relevante porque demuestra un patron de edicion de pesos en modelos cuantizados de forma nativa (NVFP4/FP8) sin re-cuantizar, algo poco habitual y tecnicamente delicado.

El pipeline es image-text-to-text (multimodal) y el modelo declara soporte para tailandes, ingles y chino bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal con capas MTP; segun el identificador, 35B totales y 3B activos |
| Parametros totales | 35B (segun identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun identificador del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y KV cache), FP8 (capas lineales dinamicas e indexer), BF16 (lm_head) |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), shards `model-00001-of-00003.safetensors`, `model-00002-of-00003.safetensors`, `model_mtp.safetensors` y shard 3 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con capacidad multimodal (pipeline image-text-to-text), codificador visual y capas MTP para decodificacion especulativa. El checkpoint base es RedHatAI/Qwen4-35B-A3B-NVFP4, que ya incorpora cuantizacion NVFP4 en los expertos enrutados y FP8 en las capas lineales dinamicas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El fine-tune de centillex no reentrena el modelo: aplica una actualizacion de rango 3 sobre `lm_head.weight` en BF16 mediante Wisp v3.5, con una norma relativa de cambio `||dW|| / ||W|| = 0.2785`. El resto de bytes del checkpoint (expertos NVFP4, capas FP8, codificador visual, capas MTP y todos los tensores distintos de `lm_head`) se declara identico byte a byte al upstream. Esta tecnica evita la perdida de re-cuantizacion porque el tensor modificado ya estaba almacenado en BF16 nativo.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text y codificador visual presente en el checkpoint).
- Soporte de tool calling y function calling, con parser `qwen4` en vLLM (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Parser de razonamiento `qwen4` y modo de razonamiento con etiquetas think.
- Decodificacion especulativa mediante MTP con 3 tokens especulativos (`--speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'`).
- Multilingue en tailandes, ingles y chino, con correccion especifica de la fuga de escritura china y de tokens BPE pegados latin-tailandes.
- Preservacion de copias intencionales de entidades en chino y de bloques de codigo embebidos.

## Casos de uso

- Atencion al cliente en tailandes: el modelo responde en tailandes sin contaminacion de hanzi ni de otros alfabetos, lo que evita respuestas mezcladas en produccion; la ventana de contexto no esta publicada, por lo que habria que validar la longitud efectiva antes de desplegar conversaciones largas.
- Generacion de codigo con tool calling: el soporte de parser `qwen4` y de function calling en vLLM permite integrarlo en pipelines de CI/CD que invocan herramientas externas y ejecutan pasos multi-etapa.
- Agentes con razonamiento multi-paso: el modo de razonamiento con etiquetas think y el parser `qwen4` permiten separar el razonamiento interno de la respuesta final, util para agentes que deben auditar su traza.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y resumir contenido de capturas, formularios o paginas escaneadas en entornos tailandeses.
- Despliegue en GPU Blackwell con requisitos de memoria ajustados: el checkpoint NVFP4 ocupa 22,78 GiB en inferencia segun el autor, lo que permite servir un MoE de 35B en una unica GPU de 96 GB con margen para KV cache y batching.
- Traduccion y localizacion th-en-zh: el modelo cubre los tres idiomas declarados y preserva entidades en chino cuando es intencional, adecuado para flujos de localizacion que mezclan marcas y nombres propios.
- Evaluacion de robustez de escritura: el autor publica un `fuzz_suite.jsonl` de 120 prompts adversariales con metricas de fuga, reutilizable como suite de regresion para otros fine-tunes de la misma familia.

## Benchmarks y rendimiento

El autor publica resultados de una evaluacion propia (`thai-script-guard/v1alpha1`) sobre 120 prompts adversariales, ejecutada en NVIDIA RTX PRO 6000 Blackwell (96 GB) con vLLM 0.36, KV cache NVFP4, indexer FP8 y MTP con 3 tokens especulativos:

| Metrica | Resultado |
|---|---|
| Tasa de aprobado global | 120 / 120 (100,00%), grado A+ |
| Fuga no intencional de hanzi / escritura extranjera | 0,00% (0 / 105) |
| Tokens BPE pegados latin-tailandes | 0,00% (0 / 105) |
| Fuga de razonamiento no etiquetado tras la etiqueta think | 0,00% (0 / 120) |
| Preservacion de copias intencionales de entidades CJK | 100,00% (15 / 15) |
| Throughput agregado (C=16, MTP=3) | 1.401,3 tok/s (42.809 tokens en 30,5 s) |
| Huella de VRAM del modelo | 22,78 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,78 GiB para los pesos segun el autor, medido con vLLM en RTX PRO 6000 Blackwell; el repo ocupa 65,1 GB en disco por incluir el checkpoint en formato safetensors con shards y metadatos.
- GPU recomendadas: NVIDIA Blackwell con soporte NVFP4 (RTX PRO 6000 Blackwell de 96 GB es la plataforma validada por el autor). El formato NVFP4 requiere hardware compatible; no se declara soporte en GPUs anteriores.
- Cabe en consumer GPU: no disponible como dato verificado; el requisito de NVFP4 excluye, en principio, GPUs sin soporte nativo de ese formato.
- Opciones de despliegue: vLLM 0.36 con `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--enable-prefix-caching`, parser de tool calling y razonamiento `qwen4`, y configuracion MTP. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.401,3 tok/s agregados con concurrencia 16 y 3 tokens especulativos MTP en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| centillex/Qwen4-35B-A3B-TH-NVFP4 | 35B totales / 3B activos (segun identificador) | no disponible | 100% en suite propia de 120 prompts; sin benchmarks estandar | Apache 2.0 | Hugging Face, safetensors NVFP4/FP8 |
| RedHatAI/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (segun identificador) | no disponible | no disponible | Apache 2.0 | Hugging Face, checkpoint base |
| Qwen4-35B-A3B (familia base) | 35B totales / 3B activos (segun identificador) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La diferencia principal frente al checkpoint base de RedHatAI es la edicion de `lm_head.weight` en BF16 con Wisp v3.5 para eliminar fugas de escritura y tokens pegados en tailandes, sin tocar el resto de tensores cuantizados.

## Limitaciones y advertencias

- Los resultados de calidad provienen de una suite propia del autor (120 prompts adversariales), no de benchmarks independientes; no hay MMLU, HumanEval ni GSM8K publicados.
- El recuento de parametros del identificador (35B totales / 3B activos) no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones y sesgos del checkpoint base RedHatAI/Qwen4-35B-A3B-NVFP4, cuyos datos de entrenamiento no se detallan.
- El despliegue validado depende de NVFP4 y de vLLM 0.36 con flags especificos (`--disable-flashinfer-autotune`, indexer FP8, MTP); fuera de Blackwell el soporte no esta documentado.
- Riesgo de alucinacion no cuantificado; el modo de razonamiento con etiquetas think puede filtrar traza si el parser no se configura correctamente.
- La correccion se limita a tailandes, ingles y chino; el comportamiento en otros idiomas no esta evaluado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- La herramienta Wisp v3.5 y el certificado de procedencia son del autor; la verificacion byte a byte del resto de tensores no es reproducible sin los archivos de auditoria.

## Enlaces

- Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-NVFP4
- Modelo base: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-NVFP4
- Archivos de auditoria citados en la model card: `certificate.wisp`, `qwen4_thai_fix_v35.wisp`, `fuzz_suite.jsonl`, `assets/certified-sovereign-model.png` (dentro del repositorio del modelo)
