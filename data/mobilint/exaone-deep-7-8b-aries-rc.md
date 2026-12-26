# mobilint/EXAONE-Deep-7.8B-aries-rc

## Resumen

EXAONE-Deep-7.8B-aries-rc es una compilación y cuantización de EXAONE-Deep-7.8B, el modelo de razonamiento de LG AI Research, publicada por Mobilint para ejecutarse sobre su acelerador NPU aries-rc. No se trata de un modelo nuevo: el repositorio conserva la arquitectura, los pesos cuantizados en distintos anchos de bit y los artefactos de runtime necesarios para cargar el modelo en ese hardware. El checkpoint de origen está fijado al commit 8a120673fc7309b55be2175a2e61f9a0839e4f61 de LGAI-EXAONE/EXAONE-Deep-7.8B.

El interés práctico es acotado pero claro: permite desplegar un modelo de 7,8B de parámetros (según la nomenclatura del modelo base) sobre NPU de Mobilint con cuantización heterogénea —4 y 8 bits en pesos, 8 y 16 bits en activaciones según la proyección— y una ventana máxima de secuencia de 1.024 tokens, con caché de hasta 16.384. El repositorio ocupa 5,6 GB e incluye un fichero compilado decoder.mxq de 3,9 GB y un model.safetensors de 1,67 GB, este último con 419.430.400 parámetros según los metadatos del Hub.

La relevancia inmediata es limitada fuera del ecosistema Mobilint: el modelo solo funciona en un NPU aries-rc con el runtime qb y los drivers correspondientes, y requiere transformers-mblt (o vllm-mblt). La licencia heredada de EXAONE AI Model License Agreement 1.1 - NC restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mecanismo de atención y capas FFN tipo gated (proyecciones gate y up); arquitectura heredada de EXAONE-Deep-7.8B, no detallada en la información disponible |
| Parametros totales | 7,8B según la denominación del modelo base; 419.430.400 parámetros en los pesos safetensors del Hub (metadatos) |
| Parametros activos | No procede: no se indica que sea un modelo MoE |
| Longitud de contexto | maxSequenceLength 1.024 tokens; maxCacheLength 16.384; maxCoreDataLength 256 |
| Tipos de cuantizacion | 4 bits en pesos para ffn.down, ffn.gate, ffn.up, head, key, output y query; 8 bits en pesos para router y value. Activaciones: 16 bits en ffn.*, output y (de forma implícita el resto de proyecciones de 4 bits con activación 16); 8 bits en head, key, query, router y value. Sin sobreescritura de bits por capa |
| Idiomas soportados | No disponible (los metadatos del Hub indican "no disponibles"; el modelo base está orientado principalmente a inglés y coreano) |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (etiqueta en el Hub: other / exaone). El repositorio no concede derechos adicionales sobre la licencia upstream |
| Formato de pesos | decoder.mxq (formato compilado para NPU aries-rc, 3,93 GB), model.safetensors (1,68 GB), tokenizer.json, vocab.json, merges.txt, config.json, generation_config.json, HF_RUNTIME_MANIFEST.json y proxy_exaone.py |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre el entrenamiento en la documentación proporcionada. Por los nombres de las proyecciones en la tabla de cuantización se infiere una arquitectura transformer decoder-only convencional con atención multi-cabeza (proyecciones query, key, value y output), un router asociado a la atención, y un bloque FFN con proyecciones gate, up y down, típico de las implementaciones gated (SwiGLU o similar). El modelo procede de LGAI-EXAONE/EXAONE-Deep-7.8B, que es un modelo de razonamiento (la familia "Deep" de LG incluye puntos de control con las etiquetas think); no se aportan aquí detalles sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

Lo específico de este repositorio es la compilación para el NPU aries-rc: variante aries-rc-all-nopair-rk, transformers-mblt 0.8.0, esquema de inferencia "all", tamaño de lote de runtime igual a 1 y tres modos de núcleo (single, global4, global8) compilados simultáneamente y seleccionables mediante el campo core_mode de config.json (por defecto global8). El tamaño de chunk de prefill depende del modo: 128 para single, 256 para global4 y 512 para global8. La cuantización usa una configuración heterogénea definida a nivel de proyección, no de capa, con 8 bits en router y value y 4 bits en el resto de pesos.

## Capacidades

- Generación de texto conversacional en un único turno o en varios, con el formato conversacional del modelo base.
- Razonamiento intermedio mediante las etiquetas think del modelo base EXAONE-Deep (la model card no detalla cómo se activa ni si el runtime conserva ese comportamiento tras la compilación).
- Generación de código y matemáticas, capacidades heredadas del modelo base no verificadas en esta compilación.
- Inferencia en entregas de un solo ejemplo (batch size 1) con hasta 1.024 tokens de entrada por secuencia y caché de 16.384.
- Selección de modo de cómputo por configuración (single, global4, global8) para ajustar el paralelismo del NPU.
- No se documentan capacidades de visión, audio, tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Inferencia local en hardware Mobilint aries-rc: el caso de uso principal y prácticamente exclusivo. El modelo se carga con transformers-mblt o vllm-mblt y ejecuta en el NPU con el driver qb compatible con aries-rc; es la vía para disponer de un LLM de la familia EXAONE sobre ese acelerador sin GPU.
- Asistente conversacional acotado: con 1.024 tokens de secuencia máxima, es adecuado para asistentes de respuesta corta o preguntas puntuales, no para conversaciones largas ni para instrucciones extensas.
- Generación de contenido de longitud corta en entornos empotrados: respuestas de hasta unos cientos de tokens donde priman la baja latencia y la ausencia de GPU dedicada.
- Evaluación de cuantización: el repositorio permite comparar el comportamiento de la cuantización heterogénea (4/8 bits en pesos, 8/16 en activaciones) frente al modelo original de LG AI Research, como referencia en estudios de compresión.
- Pruebas de integración de runtime: como banco de pruebas para desarrolladores que integran transformers-mblt o vllm-mblt en aplicaciones de inferencia sobre aries-rc.
- Despliegue en dispositivos de borde con restricciones de consumo: el runtime de lote 1 y los modos de núcleo configurable permiten adaptar el despliegue a un único NPU o a un grupo de núcleos, según el presupuesto de cómputo.
- Investigación sobre pipelines de cuantización: los registros de cuantización y compilación incluidos en la model card sirven como referencia reproducible de un flujo de exportación de un transformer a NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Tampoco se aportan medidas de latencia ni de throughput. Los únicos datos operativos publicados son los de compilación: batch size de runtime 1, maxSequenceLength 1.024 y tamaños de chunk de prefill de 128 (single), 256 (global4) y 512 (global8).

## Requisitos de hardware

- Dispositivo obligatorio: NPU Mobilint aries-rc, con runtime qb y driver compatible con aries-rc. El modelo no está pensado para ejecutarse en GPU o CPU genéricas.
- Dependencias de software: transformers-mblt 0.8.0 (inferencia con transformers) o vllm-mblt (inferencia con vLLM); ambos requieren trust_remote_code.
- Tamaño en disco: repositorio de 5,6 GB, de los cuales 3,93 GB corresponden a decoder.mxq y 1,68 GB a model.safetensors.
- Memoria: no disponible. No se especifica la memoria del NPU necesaria ni si el modelo ocupa memoria compartida con el host; la suma de artefactos (unos 5,6 GB) da una referencia del almacenamiento, no de la memoria en tiempo de ejecución.
- Configuración de cómputo: selección de modo de núcleo en config.json (default global8); modos global4 y single disponibles para presupuestos menores.
- VRAM en GPU consumer: no aplicable; el repositorio no publica pesos GGUF ni safetensors listos para llama.cpp, Ollama o TGI, por lo que no hay una ruta documentada de ejecución en GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | EXAONE-Deep-7.8B-aries-rc | LGAI-EXAONE/EXAONE-Deep-7.8B (upstream) | EXAONE 3.5/3.0 (familia previa) | Otros 7-8B cuantizados (p. ej. packs GGUF) |
|---|---|---|---|---|
| Tamaño / parámetros | 7,8B nominales; 419,4 M en los pesos safetensors del Hub | 7,8B | no disponible | 7-8B típicos |
| Contexto | 1.024 (maxSequenceLength); caché 16.384 | el del modelo base, no indicado aquí | no disponible | varía por familia |
| Cuantización | Propietaria, 4/8 bits en pesos, 8/16 en activaciones, compilada para NPU | Pesos originales (bfloat16, típicamente) | no disponible | GGUF Q4/Q8 y similares |
| Hardware | Solo NPU Mobilint aries-rc | GPU/CPU mediante transformers o vLLM estándar | no disponible | GPU consumer vía llama.cpp/Ollama |
| Licencia | EXAONE AI Model License 1.1 - NC (no comercial); sin derechos adicionales | EXAONE AI Model License 1.1 - NC | no disponible | según upstream |
| Estado en el Hub | 0 descargas, 0 likes, creado y actualizado el mismo día | modelo de referencia | no disponible | — |

La comparación no se ha realizado con números de benchmarks porque ninguno está disponible en la información proporcionada. La diferencia clave respecto al upstream no es de calidad de modelo, sino de portabilidad: el upstream se despliega en GPU convencional, mientras que este paquete queda atado al NPU aries-rc y a una longitud máxima de secuencia mucho menor (1.024) que la que suele ofrecer el modelo base.

## Limitaciones y advertencias

- Dependencia de hardware propietario: el modelo solo se ejecuta en un NPU Mobilint aries-rc con el runtime qb y los drivers compatibles. No hay ruta documentada para GPU, CPU, Ollama, llama.cpp ni TGI.
- Licencia no comercial: EXAONE AI Model License Agreement 1.1 - NC restringe el uso comercial. El repositorio mantiene la licencia upstream y no añade permisos; cualquier uso en producción comercial exige revisar y, en su caso, negociar los términos con LG AI Research.
- Ventana de contexto efectiva reducida: maxSequenceLength de 1.024 tokens limita instrucciones largas, documentos extensos y conversaciones multi-turno prolongadas, pese a que la caché admita hasta 16.384.
- Lote fijo de 1: el runtime está configurado con batch size 1, lo que descarta el procesamiento por lotes en servidor y complica el escalado en escenarios de alta concurrencia.
- Riesgo de alucinación y sesgos: Son los del modelo base EXAONE-Deep-7.8B. No se han publicado evaluaciones de seguridad, sesgos ni tasas de alucinación para esta versión cuantizada, y la cuantización a 4 bits puede ampliar la degradación en tareas sensibles a precisión.
- Idiomas: no se han declarado idiomas soportados en este repositorio. La documentación del modelo base orienta su uso a inglés y coreano; la calidad en castellano no está verificada.
- Compatibilidad de versiones: requiere transformers-mblt 0.8.0; versiones distintas del runtime o del driver pueden no cargar los binarios decoder.mxq.
- Ejecución con código remoto: la carga exige trust_remote_code=True, lo que implica revisar proxy_exaone.py antes de ejecutar en entornos no confiables.
- Madurez: el repositorio se publicó el 2026-12-26 con 0 descargas y 0 likes; no hay evidencia pública de uso en producción.

## Enlaces

- Hugeting Face (modelo): https://huggingface.co/mobilint/EXAONE-Deep-7.8B-aries-rc
- Upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Checkpoint de referencia: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B/tree/8a120673fc7309b55be2175a2e61f9a0839e4f61
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B/blob/8a120673fc7309b55be2175a2e61f9a0839e4f61/LICENSE
- Autor (organización): https://huggingface.co/mobilint
