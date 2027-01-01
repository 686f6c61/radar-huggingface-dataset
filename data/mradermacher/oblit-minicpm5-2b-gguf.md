# mradermacher/Oblit-MiniCPM5-2B-GGUF

## Resumen

Oblit-MiniCPM5-2B-GGUF es una colección de cuantizaciones en formato GGUF del modelo oblitai/Oblit-MiniCPM5-2B, una variante "abliterated" (sin mecanismos de rechazo) del MiniCPM5-2B de OpenBMB. El repositorio lo mantiene mradermacher, un cuantizador conocido en el ecosistema Hugging Face, y ofrece 12 variantes de cuantización que van desde Q2_K (1,1 GB) hasta f16 (5,1 GB), pensadas para ejecución local con llama.cpp y derivados.

El modelo base tiene 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) y está etiquetado como modelo conversacional en inglés, con licencia Apache 2.0. La relevancia de esta publicación radica en que permite desplegar un modelo pequeño y sin censura en hardware de consumo, algo útil para investigación sobre alineación, generación creativa sin filtros o entornos aislados donde no se desea un modelo que rechace peticiones.

Al tratarse de una cuantización derivada de un modelo "abliterated", las consideraciones de seguridad son más relevantes que en el modelo original de OpenBMB: el proceso de abliteración elimina la dirección de rechazo del espacio de activaciones, lo que reduce drásticamente la probabilidad de que el modelo decline peticiones sensibles, pero también puede degradar la coherencia y la calidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según etiquetas del repositorio y herencia de MiniCPM5) |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |
| Tamano del repo | 22,8 GB |
| Libreria | transformers |
| Etiquetas destacadas | abliterated, uncensored, decensored, heretic, small, conversational |

## Arquitectura y entrenamiento

El modelo subyacente, Oblit-MiniCPM5-2B, deriva de MiniCPM5-2B de OpenBMB. La arquitectura es de tipo transformer denso con 2,5 mil millones de parámetros, tal y como refleja el conteo de pesos completos en los metadatos del Hub. El repositorio GGUF no documenta detalles sobre número de capas, dimensión oculta o cabezas de atención, por lo que esos datos no están disponibles en la información proporcionada.

La peculiaridad técnica de este modelo es el proceso de "abliteration" (también etiquetado como "heretic" o "decensored"): se elimina la dirección de rechazo del espacio de activaciones, técnica habitualmente aplicada sobre modelos alineados con RLHF/DPO. La model card de la cuantización no detalla qué dataset se utilizó para la abliteración, ni si hubo ajuste fino posterior, ni el número de tokens de entrenamiento. Tampoco documenta innovaciones como decodificación especulativa o atención lineal; las etiquetas indican simplemente "llama" y "minicpm", lo que sugiere compatibilidad de plantilla o tokenizer con la familia MiniCPM.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Respuestas sin rechazos por contenido sensible (abliterated), lo que permite experimentación sin filtros.
- Uso como modelo pequeño en pipelines donde el contexto y los requisitos de cómputo son moderados.
- Ejecución local vía llama.cpp y ecosistema GGUF (llama.cpp, Ollama, LM Studio, etc.).
- Compatible con endpoints de tipo transformers/OpenAI según la etiqueta `endpoints_compatible`.
- Soporte de tool calling: no disponible (no se documenta en la model card).
- Modo "thinking": no disponible (no se documenta).
- Capacidades multimodales: no disponibles.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Investigación sobre alineación y abliteración: permite comparar el comportamiento de un modelo pequeño antes y después de eliminar la dirección de rechazo, en entornos controlados y con fines académicos.
- Generación creativa sin filtros en proyectos personales: escritura de ficción, guiones o role-play donde se busca que el modelo no declive ciertas temáticas, aprovechando su tamaño reducido para ejecución local.
- Prototipado rápido de chatbots en inglés: con 2,5 B de parámetros y cuantizações de 1,6 a 1,7 GB, se puede levantar un asistente conversacional en un portátil o en un servidor pequeño sin GPU dedicada.
- Evaluación de seguridad en pipelines de LLM: usar este modelo como un "adversario" interno para probar guardrails, moderación y sistemas de filtrado en aplicaciones en producción.
- Generación de texto en dispositivos con recursos limitados: Raspberry Pi, mini-PCs o contenedores con poca RAM pueden ejecutar Q4_K_S en CPU con llama.cpp, útil para demos offline.
- Base para ajuste fino (fine-tuning) experimental: con 2,5 B de parámetros, es viable hacer LoRA/QLoRA en una sola GPU de consumo, lo que facilita iterar sobre tareas concretas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de perplejidad comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según tamaño del archivo GGUF y overhead de contexto):
  - Q2_K: ~1,5-2 GB
  - Q3_K_S/M/L: ~1,8-2,5 GB
  - Q4_K_S/M: ~2,5-3 GB
  - Q5_K_S/M: ~3-3,5 GB
  - Q6_K: ~3,5-4 GB
  - Q8_0: ~4-4,5 GB
  - f16: ~6-7 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4090 (cualquiera con 8 GB o más es sobrada); también funciona en iGPU y CPU.
- Cabe en GPUs de consumo: sí, incluso en tarjetas integradas o en Apple Silicon (M1/M2/M3) con 8 GB de RAM unificada, usando Q4_K_M o inferior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llamafile, text-generation-webui, y servidores OpenAI-compatibles basados en llama.cpp (llama-server). vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles. Como referencia cualitativa, los modelos de ~2,5 B en Q4_K_M suelen generar decenas de tokens por segundo en GPUs de consumo modernas, pero no hay datos publicados en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-MiniCPM5-2B-GGUF (este) | 2,5 B | no disponible | Apache 2.0 | GGUF | Hugging Face (mradermacher) |
| MiniCPM5-2B (OpenBMB, base original) | ~2,5 B | no disponible | Apache 2.0 | safetensors / GGUF | Hugging Face (openbmb) |
| Qwen2.5-3B-Instruct (abliterated, ejemplos comunitarios) | ~3,1 B | 32 768 (según ficha de Qwen2.5-3B) | Apache 2.0 | GGUF | Hugging Face, community quants |
| Llama-3.2-1B-Instruct (abliterated) | 1,2 B | 128 000 (según ficha de Llama 3.2) | Licencia Llama 3.2 | GGUF | Hugging Face, community quants |

La comparativa exacta de rendimiento frente a estas alternativas no está disponible, ya que el repositorio no publica benchmarks. En cuanto a licencia, este modelo comparte Apache 2.0 con Qwen, mientras Llama-3.2-1B añade restricciones de uso comercial adicionales propias de Meta. En tamaño, es similar a MiniCPM5-2B (del que deriva) y algo menor que Qwen2.5-3B.

## Limitaciones y advertencias

- El proceso de abliteración degrada la calidad general: se eliminan mecanismos de rechazo, pero también puede afectar a la coherencia, el razonamiento y la precisión factual.
- Riesgo de alucinación elevado dado el tamaño (2,5 B) y el tipo de ajuste.
- Sin mecanismos de seguridad: el modelo responderá a peticiones sensibles; el operador debe añadir moderación externa si el uso es público o en producción.
- Idioma: solo inglés según el campo `language`; no apto para producción en castellano u otros idiomas.
- No se especifica la longitud de contexto en la model card: no se puede planificar uso con ventanas largas sin verificar en el modelo base de OpenBMB.
- No se documenta tool calling, thinking mode ni vision: no asumir esas capacidades sin validar en el modelo base.
- Licencia Apache 2.0 del repositorio de cuantización, pero se recomienda verificar la licencia y las condiciones del modelo base (openbmb/MiniCPM5-2B) y del modelo abliterated intermedio (oblitai/Oblit-MiniCPM5-2B) antes de uso comercial.
- El repositorio es una cuantización comunitaria (mradermacher), no el modelo oficial de OpenBMB: para uso crítico conviene validar contra el modelo base y considerar reproducibilidad de las cuantizaciones.
- Descargas y likes a cero en el momento de la consulta: ecosistema e integración aún por validar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Oblit-MiniCPM5-2B-GGUF
- Modelo abliterated base: https://huggingface.co/oblitai/Oblit-MiniCPM5-2B
- Modelo original de OpenBMB (referenciado en license_link): https://huggingface.co/openbmb/MiniCPM5-2B
- Cuantizaciones con imatrix (pesos ponderados): https://huggingface.co/mradermacher/Oblit-MiniCPM5-2B-i1-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Oblit-MiniCPM5-2B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía comunitaria sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
