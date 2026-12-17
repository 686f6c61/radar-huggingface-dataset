# loom-draft/HauhauCS-Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un paquete de despliegue en formato Loom (`.loom`) generado a partir del checkpoint GGUF `Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP` de Q4_K_M. El paquete lo publica el usuario `loom-draft` y lo produce la herramienta `loom-port`, un generador que traduce el GGUF a programas Loom ejecutables sobre el runtime `hrx-system` de AMD (ROCm), orientado a GPUs integradas tipo Strix Halo (gfx1151).

El modelo subyacente es una variante afinada de Gemma 4 de 26B con arquitectura Mixture-of-Experts (A4B sugiere aproximadamente 4B parámetros activos), cuantizada con QAT (quantization-aware training) y con capacidad multimodal en el modelo original (imagen y audio). El paquete Loom, sin embargo, solo expone chat de texto vía API compatible con OpenAI, con 40.960 tokens de contexto, 4.096 tokens de salida máxima y concurrencia de una sola petición.

Es relevante ahora porque documenta un intento temprano de llevar modelos MoE grandes a hardware AMD consumer (Strix Halo) mediante un runtime alternativo a llama.cpp, aunque el propio autor advierte de que es un "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aún no pueden servirlo y las mediciones de rendimiento y corrección no están re-medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (según el nombre A4B del checkpoint base; no se detalla en la información disponible) |
| Parametros totales | 26B (según el nombre del checkpoint base) |
| Parametros activos | ~4B (inferido de "A4B" en el nombre; no confirmado en la información disponible) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom`, `weights.loom`) generado desde GGUF; incluye `tokenizer.json` y `llm_config.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada multimodal | No soportada por Loom (el modelo original sí tiene imagen y audio) |
| Tool calling | No determinado |
| Modo razonamiento | No determinado |
| Decodificación especulativa | No aplicable |

## Arquitectura y entrenamiento

El modelo base es `Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP`, una variante afinada y "uncensored" de Gemma 4 de 26B con arquitectura Mixture-of-Experts y alrededor de 4B parámetros activos por token. La nomenclatura indica cuantización QAT (quantization-aware training), que entrena el modelo teniendo en cuenta la cuantización posterior para reducir la pérdida de calidad en Q4_K_M, y "MTP" (multi-token prediction), una técnica de predicción de varios tokens por paso que suele usarse para acelerar la decodificación. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

El paquete de este repositorio no entrena ni modifica el modelo: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF original, compilados contra `hrx-system` en la revisión `4804a0259e` con backports del propio loom-port. La ejecución se hace con `loom-serve` sobre AMDGPU (gfx1151) y admite dos opciones de rendimiento: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado. No hay innovaciones de atención (linear attention, sliding window, etc.) documentadas en la información disponible.

## Capacidades

- Generación de texto y chat multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Soporte de tool calling: no determinado en la información disponible.
- Soporte de razonamiento / thinking mode: no determinado.
- Razonamiento multi-paso y agentes: no determinado; el paquete incluye gates `agent` y `agent_think_off` en el plan de verificación, pero sin mediciones registradas.
- Capacidades multilingües: no disponible.
- Visión e imagen: el modelo base sí las tiene, pero Loom no las soporta en este paquete.
- Audio: el modelo base sí lo tiene, pero Loom no lo soporta en este paquete.
- Decodificación especulativa: no aplicable en este paquete.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.

## Casos de uso

- Asistente de chat local en estación de trabajo AMD Strix Halo: el paquete se sirve con `loom-serve` en un Ryzen AI Max+ 395 y expone un endpoint OpenAI, lo que permite integrarlo en clientes tipo Open WebUI o scripts propios sin depender de CUDA.
- Procesamiento de documentos largos: con 40.960 tokens de contexto se pueden analizar contratos, informes o expedientes completos en una sola petición, siempre que el caso no requiera más de 4.096 tokens de respuesta ni concurrencia.
- Evaluación de runtimes alternativos a llama.cpp: el paquete incluye gates de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, entre otros) que permiten comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de asistentes técnicos con modelos MoE: al activar solo ~4B parámetros por token, un MoE de 26B en Q4_K_M ofrece un equilibrio entre calidad y velocidad interesante para pruebas de prompting y ajuste de plantillas en local.
- Investigación sobre cuantización QAT: permite comparar la calidad de un checkpoint QAT Q4_K_M frente a cuantizaciones post-entrenamiento del mismo modelo en tareas de generación y clasificación.
- Integración en pipelines de CI para validación de kernels: los tests `kernel_tests` y `consistency` sirven para verificar que los kernels generados por loom-port reproducen la implementación de referencia antes de desplegar.
- Aplicaciones de generación creativa sin filtros editoriales: al tratarse de una variante "uncensored", encaja en casos donde se necesita menor rechazo de contenido, con las advertencias legales y de seguridad oportunas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han re-medido todavía" y que todos los gates de corrección aparecen como "— not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información; un MoE de 26B en Q4_K_M suele rondar los 14-16 GB de pesos, pero el dato no está confirmado en la ficha.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm/hrx-system.
- Compatibilidad con GPU NVIDIA o consumer CUDA: no disponible; el paquete está generado específicamente para AMDGPU.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull`), aunque el autor advierte de que las versiones publicadas aún no pueden servirlo.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han re-medido.
- Concurrencia: 1 petición simultánea, lo que limita el despliegue en producción con varios usuarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Gemma4-26B-A4B QAT Loom) | 26B totales / ~4B activos | 40.960 | MIT | Paquete Loom para AMD Strix Halo | Draft runtime, sin mediciones re-medidas |
| Checkpoint base `HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP` | 26B / ~4B activos | no disponible | MIT | GGUF en Hugging Face | Referencia de corrección para Loom |
| Gemma 4 26B A4B oficial (no confirmado en la información) | 26B / ~4B activos | no disponible | no disponible | no disponible | No hay datos en la búsqueda web |
| llama.cpp sobre el mismo GGUF | 26B / ~4B activos | no disponible | MIT (del modelo) | Disponible | Runtime de referencia usado en los gates |

No se dispone de comparativas cuantitativas de rendimiento con otros modelos porque no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: el paquete se generó con un commit de loom-port (`c78994a957`) contra `hrx-system` `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía y hay que compilar `loom-serve` desde ese commit.
- Sin mediciones verificadas: todos los gates de corrección y las cifras de rendimiento en Strix Halo aparecen como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, muestreo y agentes están marcados como "not determined".
- Multimodalidad ausente: aunque el modelo base soporta imagen y audio, Loom no los implementa en este paquete.
- Concurrencia limitada a una petición y salida máxima de 4.096 tokens, lo que restringe su uso en producción con múltiples usuarios o respuestas largas.
- Modelo "uncensored": la variante afinada reduce los filtros de contenido, con el riesgo asociado de generar material inapropiado o incorrecto; conviene aplicar filtros propios en producción.
- Riesgo de alucinación: no hay evaluaciones publicadas de fidelidad ni de sesgos; al ser un fine-tune sobre Gemma 4, hereda los sesgos del modelo base, no documentados aquí.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe sin evaluación.
- Licencia MIT declarada, pero el modelo base y sus pesos derivados pueden estar sujetos a los términos de Gemma; conviene revisar la licencia del checkpoint original antes de uso comercial.
- Repositorio con 0 descargas y 0 likes y tamaño de repo de 0,0 GB: los archivos de pesos pueden no estar completos o accesibles en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP-loom
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-26B-A4B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de búsqueda web recuperados corresponden a Loom (herramienta de grabación de vídeo, loom.com) y Loom (marca de ropa, loom.fr), no relacionados con este runtime; se descartan como fuentes.
