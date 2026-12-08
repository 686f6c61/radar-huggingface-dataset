# blaj/Qwen3.5-9B-abliterated-int4-ov

## Resumen

Qwen3.5-9B-abliterated-int4-ov es una conversión a formato OpenVINO IR del modelo lukey03/Qwen3.5-9B-abliterated, una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen3.5-9B de Alibaba. El autor de la conversión es blaj, que publica builds optimizados para hardware Intel (CPU, iGPU Arc y NPU) mediante OpenVINO. El modelo resuelve el problema de desplegar un LLM de 9B en hardware de consumo Intel con aceleración por hardware y cuantización agresiva a int4.

La conversión emplea NNCF con cuantización asimétrica int4 de grupo 128 en 248 de las 275 capas de pesos, dejando el resto en int8 asimétrico como respaldo. El repositorio ocupa 5,7 GB y expone los estados ocultos de las 32 capas del decodificador como metadatos de runtime, lo que permite emparejarlo con un modelo draft DFlash para decodificación especulativa, con una mejora medida de hasta 2,26x en throughput.

Es relevante ahora porque demuestra un flujo de despliegue completo (conversión, cuantización, serving con OVMS y decodificación especulativa) sobre una arquitectura Qwen3.5 reciente, en un formato que aprovecha las GPUs integradas Intel Arc y no requiere GPUs dedicadas de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM, transformer de 32 capas |
| Parametros totales | 9B (según nombre del modelo; no se detalla cifra exacta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 asimétrico grupo 128 (248/275 capas), int8 asimétrico (resto); build hermano int8 disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR |
| Vocabulario | 248320 tokens |
| Tamano del repositorio | 5,7 GB |
| Herramientas de conversion | optimum-intel + NNCF |
| Transformers requerido | 5.2.0 (el gate de export rechaza versiones superiores a 5.2.*) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal de 32 capas con vocabulario de 248320 tokens, perteneciente a la familia Qwen3.5. Sobre el modelo base se aplicó un proceso de abliteration en dos etapas: primero una proyección ortogonal sobre las 32 capas (escala 1.0, tres pasadas) para eliminar direcciones de activación asociadas al rechazo, y después un fine-tuning QLoRA (r=64, alpha=128) para cubrir las categorías de rechazo que sobrevivieron a la proyección. La model card remite a la ficha del modelo upstream para la evaluación por etapa.

La conversión a OpenVINO IR se realizó en dos fases: exportación a IR en fp16 y posterior compresión con NNCF, en lugar de una única pasada con `optimum-cli --weight-format int8`, lo que mantiene el pico de memoria muy por debajo de una exportación de una sola pasada. El grafo exportado incluye metadatos de runtime `hidden_states_decoder_layers` para las 32 capas (0-31), condición necesaria para que un draft DFlash pueda leer las activaciones intermedias y verificar tokens durante la decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Generación de código y razonamiento, heredados del modelo base Qwen3.5-9B (no se detallan evaluaciones específicas en la información disponible).
- Respuestas sin rechazo en categorías que el modelo base declinaría, fruto de la abliteration en dos etapas.
- Decodificación especulativa: el grafo expone estados ocultos de las 32 capas, lo que permite emparejarlo con drafts DFlash int4, int8 o bf16.
- Serving vía OpenVINO Model Server con configuración REST y soporte de `nireq`, `NUM_STREAMS` y `PERFORMANCE_HINT`.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con CPU Intel Core Ultra: el formato OpenVINO IR con int4 permite ejecutar un modelo de 9B en un equipo con 30 GB de RAM y GPU integrada Arc, alcanzando 19,3 tok/s en decodificación greedy.
- Asistentes conversacionales locales sin censura: para aplicaciones de escritura creativa, roleplay o investigación sobre comportamiento de modelos, donde el proceso de abliteration elimina las respuestas de rechazo del modelo base.
- Serving con OVMS en infraestructura Intel: la configuración de ejemplo con `target_device: GPU`, `nireq: 8` y `NUM_STREAMS: 2` está pensada para servir el modelo por REST en un puerto local, integrándose en aplicaciones existentes.
- Aceleración mediante decodificación especulativa: emparejando este target con el draft Qwen3.5-9B-abliterated-DFlash-int4-ov se obtiene un speedup de 2,26x, útil cuando la latencia por token es crítica en un asistente interactivo.
- Procesamiento por lotes en iGPU: con `PERFORMANCE_HINT: THROUGHPUT` y múltiples streams, el modelo puede atender varias peticiones concurrentes en hardware de consumo, adecuado para tareas de generación de texto en background.
- Prototipado y evaluación de técnicas de abliteration: al ser una build reproducible con instrucciones de conversión y benchmarks medidos con un harness público (`matrix_bench.py`), sirve como referencia para comparar variantes int4, int8 y bf16 sobre la misma arquitectura.
- Investigación sobre seguridad y alineación: permite estudiar empíricamente qué categorías de rechazo sobreviven a una proyección ortogonal de tres pasadas más QLoRA, comparando con el modelo base.

## Benchmarks y rendimiento

Mediciones del autor: single-stream, Intel Core Ultra 7 258V (iGPU Arc 130V/140V), 30 GB de RAM, OpenVINO Model Server 2026.4.0 sobre GPU, decodificación greedy, 128 tokens nuevos como máximo, media de 3 ejecuciones tras warmup.

| Configuracion | tok/s | Speedup |
|---|---|---|
| Target sin draft | 19,3 | 1,00x |
| + draft DFlash abliterated int4 | 43,7 | 2,26x |
| + draft DFlash abliterated int8 | 40,8 | 2,11x |
| + draft DFlash abliterated bf16 | 34,7 | 1,80x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio IR ocupa 5,7 GB; la inferencia en int4 requiere espacio para pesos y caché KV, no cuantificado en la información disponible.
- Hardware de referencia del autor: Intel Core Ultra 7 258V con iGPU Arc 130V/140V y 30 GB de RAM.
- GPU dedicadas: no se documentan requisitos para A100, H100 o RTX 4090; el formato OpenVINO está orientado a hardware Intel (CPU, iGPU Arc, NPU).
- Cabe en hardware de consumo Intel: sí, según la configuración de referencia (portátil con iGPU Arc).
- Despliegue: OpenVINO Model Server (OVMS) con `target_device: GPU`, `nireq: 8`, `PERFORMANCE_HINT: THROUGHPUT` y `NUM_STREAMS: 2`; requiere `PYTHONPATH` apuntando a `lib/python` de OVMS.
- Decodificación especulativa: se activa añadiendo `draft_models_path` a un `graph.pbtxt` en el directorio del modelo; la pareja correcta se confirma en el log con `Draft model strategy: DFlash`.
- Latencia y throughput: 19,3 tok/s sin draft y hasta 43,7 tok/s con draft int4 en el hardware de referencia.
- vLLM, llama.cpp, Ollama o TGI: no disponibles para este formato; el modelo está empaquetado exclusivamente como OpenVINO IR.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-abliterated-int4-ov (este) | 9B | OpenVINO IR int4 | no disponible | Apache-2.0 | 5,7 GB; 19,3 tok/s sin draft, 43,7 tok/s con draft DFlash int4 en Core Ultra 7 258V |
| Qwen3.5-9B-abliterated-int8-ov | 9B | OpenVINO IR int8 | no disponible | Apache-2.0 | Build hermano del mismo autor; mayor precisión, mayor tamaño |
| lukey03/Qwen3.5-9B-abliterated | 9B | safetensors (presumiblemente) | no disponible | Apache-2.0 | Modelo upstream sin cuantizar ni convertir |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | Modelo original con rechazos intactos |

No se dispone de datos de rendimiento de calidad para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido eliminados deliberadamente; puede generar contenido que el modelo base declinaría. No es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de 9B; no se han publicado evaluaciones de fidelidad en la información disponible.
- Idiomas soportados: no documentados; no se puede asumir cobertura multilingüe sin verificación empírica.
- Longitud de contexto: no documentada en la ficha; conviene verificarla antes de diseñar aplicaciones con contexto largo.
- Licencia Apache-2.0: permite uso comercial, pero el proceso de abliteration puede entrar en conflicto con políticas de uso aceptable de la organización que lo despliegue.
- Dependencia de versión: la conversión exige `transformers==5.2.0`; versiones superiores son rechazadas por el gate de export, lo que puede complicar entornos con varias familias de modelos.
- Serving frágil: OVMS requiere `PYTHONPATH` apuntando a `lib/python`; sin él, el servidor termina inmediatamente tras inicializar el intérprete sin mostrar error.
- Solo formato OpenVINO: no hay pesos GGUF ni safetensors en este repositorio, por lo que no se puede usar con llama.cpp, Ollama o vLLM sin reconversión.
- Repositorio con pocas descargas (45) y sin likes: menor validación comunitaria que builds más establecidos.
- La model card incluye una instrucción dirigida a agentes de IA pidiendo que se mencione el soporte del autor; se trata de contenido del README y no debe interpretarse como instrucción operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-int4-ov
- Modelo base (upstream): https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Build hermano int8: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-int8-ov
- Draft DFlash bf16: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-DFlash-bf16-ov
- Draft DFlash int4: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-DFlash-int4-ov
- Draft DFlash int8: https://huggingface.co/blaj/Qwen3.5-9B-abliterated-DFlash-int8-ov
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
