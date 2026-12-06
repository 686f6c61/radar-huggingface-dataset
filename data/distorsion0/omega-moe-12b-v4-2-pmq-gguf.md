# Distorsion0/OMEGA-MoE-12B-v4.2-PMQ-GGUF

## Resumen

OMEGA-MoE-12B-v4.2-PMQ-GGUF es un modelo de lenguaje en formato GGUF publicado por Distorsion0 (proyecto LIA, atribuido a Dilan Arcos) y derivado de los modelos Qwen3-4B-Instruct-2507 y Qwen3-4B-Thinking-2507 de Alibaba Qwen. A pesar de la denominación "12B" en el nombre del repositorio, la model card describe una arquitectura `qwen3moe` con 36 capas, dimensión de embedding de 2560 y 4 expertos con 2 activos, empaquetada en un binario de 5,33 GiB, lo que sugiere un modelo mucho más pequeño que las 12 000 millones de parámetros indicadas en el título. Es, por tanto, un fine-tune de tipo MoE sobre una base de 4B, con capas de adaptadores LoRA y un router entrenados en varias etapas.

El modelo se distribuye principalmente como un artefacto GGUF cuantizado de forma mixta (IQ3_S + Q6_K) con una matriz de importancia (`imatrix`) propia, pensado para inferencia local en `llama.cpp` con backend Vulkan sobre una GPU de portátil con 7,93 GiB de VRAM. El autor documenta un pipeline de entrenamiento por etapas (SFT, DPO, GKD y GRPO) con verificación forense de los tensores del adaptador, así como una batería de pruebas de producción y comparativas de perplejidad frente a versiones anteriores (v3.1 y v4.1).

La relevancia del artefacto es fundamentalmente práctica: demuestra un flujo de cuantización agresiva con `imatrix` para llevar un modelo MoE a un portátil de gama media, e incluye un entorno de agente con herramientas (búsqueda web, shell, Z3, Lean 4) y mecanismos de seguridad como *spotlighting* y poda dinámica de esquemas de herramientas. No obstante, la información disponible procede casi exclusivamente de la model card del autor y no incluye resultados de benchmarks estándar ni validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3moe`), 36 capas, `n_embd=2560`, 4 expertos con 2 activos |
| Parametros totales | No disponible de forma fiable; el nombre indica 12B, pero el binario GGUF es de 5,33 GiB y la base es Qwen3-4B |
| Parametros activos | No disponible (MoE con 2 de 4 expertos activos) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card menciona `n_ctx` de 8192 en el entorno de inferencia |
| Tipos de cuantizacion | Mixta IQ3_S + Q6_K con `imatrix` propia (`omega_moe_12b_v4.imatrix`) |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3); los adaptadores de entrenamiento se distribuyen como `adapter_model.safetensors` |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (`qwen3moe`) de 36 capas y dimensión de embedding 2560, con 4 expertos por capa y 2 activos, según los metadatos GGUF de la model card. El modelo parte de Qwen3-4B-Instruct-2507 y Qwen3-4B-Thinking-2507, sobre los que se aplica un fine-tune con adaptadores LoRA (900 tensores de adaptador y router) en varias etapas: SFT (stage2), una revisión intermedia (stage2b), DPO (stage3a), GKD con DPO (stage3) y GRPO (stage4). La model card aporta una verificación forense de las diferencias L2 entre etapas para demostrar que todas ellas modificaron los 900 tensores, incluida la etapa GKD de 250 pasos que en la versión v4.1 no se había aplicado.

El empaquetado final emplea cuantización mixta IQ3_S + Q6_K guiada por una matriz de importancia, orientada a reducir el peso a 5,33 GiB para caber en una RTX 5050 Laptop con 7,93 GiB de VRAM. La model card también describe mejoras de inferencia en el entorno del autor: recorte de contexto basado en tokenización real, penalizaciones calibradas para Qwen3 (`repeat_penalty=1.09`, `presence_penalty=0.35`, `frequency_penalty=0.08`), detección de bucles por n-gramas y modo JSON con decodificación restringida. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto en español e inglés, con especial énfasis declarado en razonamiento en español.
- Razonamiento matemático y resolución de problemas, con soporte de verificación simbólica mediante Z3 y verificación formal con Lean 4 en el entorno de agente del autor.
- Generación y razonamiento sobre código, con la mejor perplejidad declarada en el dominio `code` (3,0831 en v4.2).
- Modo de razonamiento tipo thinking, heredado de Qwen3-4B-Thinking-2507; la model card menciona el manejo de etiquetas think sin cerrar.
- Tool calling y function calling, con poda dinámica de esquemas de herramientas (de 23 a entre 0 y 10 herramientas según la consulta) y abstención limpia cuando no procede usar herramientas.
- Comportamiento de agente multi-paso: búsqueda web en vivo, ejecución de shell y Python, memoria persistente VSA + SQLite FTS5 y planificación con Titans.
- Capacidades de seguridad: *spotlighting* e jerarquía de instrucciones frente a payloads no confiables, saneamiento de HTML oculto y rechazo de acciones destructivas ambiguas.
- No se documentan capacidades de visión, audio ni multimodalidad más allá de una herramienta `inspect_vision('screen')` mencionada en el entorno, cuyo alcance no se detalla.

## Casos de uso

- Asistente de razonamiento en español: el modelo está ajustado específicamente para `spanish_reasoning` (perplejidad de 3,7520 en v4.2), por lo que encaja en tareas de explicación, análisis y resolución de problemas redactados en castellano.
- Verificación matemática asistida: combinado con Z3 y Lean 4 en el pipeline del autor, puede resolver restricciones, comprobar teoremas sencillos y validar resultados aritméticos antes de responder.
- Agente local con herramientas: su soporte de tool calling y poda de esquemas permite desplegar un agente que decida cuándo buscar en web, ejecutar código o consultar memoria, con abstención cuando la consulta es conversacional.
- Generación de código en entornos con recursos limitados: la cuantización IQ3_S + Q6_K y el backend Vulkan permiten ejecutarlo en una GPU de portátil de 8 GiB para autocompletado, revisión o generación de scripts.
- Automatización de tareas de sistema: con acceso a shell y Python auditado por AST, puede ejecutar pipelines de exportación de archivos, consultas a APIs públicas y comprobaciones de versiones de dependencias.
- Memoria persistente para asistentes personales: la integración con VSA y SQLite FTS5 permite recordar hechos declarativos entre sesiones y recuperarlos en consultas explícitas.
- Prototipado de agentes con requisitos de seguridad: los mecanismos de *spotlighting*, saneamiento de texto no confiables y rechazo de acciones destructivas lo hacen adecuado para experimentar con agentes que procesan contenido externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card sí aporta métricas internas de perplejidad y de rendimiento de inferencia:

| Metrica | v3.1 | v4.1 (sin etapa 3B) | v4.2 (etapa 3B completa) |
|---|---:|---:|---:|
| Perplejidad `code` | 3,3240 | 3,3359 | 3,0831 |
| Perplejidad `math` | 4,8064 | 3,7111 | 3,6443 |
| Perplejidad `spanish_reasoning` | 5,0583 | 3,8865 | 3,7520 |
| Perplejidad `identity` | 9,9689 | 5,4527 | 5,4975 |
| Perplejidad `hard_reasoning` | no disponible | 5,2132 | 5,5353 |

| Metrica de inferencia (RTX 5050 Laptop, Vulkan) | Valor |
|---|---|
| `llama-bench` pp128 | 970,32 ± 31,60 tok/s |
| `llama-bench` tg64 | 40,14 ± 0,29 tok/s |
| Decodificacion en `validate_production.py` | 34,97 tok/s |
| Pruebas de produccion | 6/6 PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,33 GiB de pesos más overhead de contexto; la model card lo valida en una GPU con 7,93 GiB de VRAM.
- GPU recomendadas: NVIDIA RTX 5050 Laptop (Blackwell `sm_120`) con backend Vulkan; por tamaño, debería caber en GPUs consumer con 8 GiB o más, como RTX 3060 Ti, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU consumer: sí, según la validación del autor en una RTX 5050 Laptop; también podría ejecutarse en CPU con RAM suficiente (15,19 GiB en el equipo de referencia).
- Opciones de despliegue: `llama.cpp` con backend Vulkan (configuración validada por el autor); otros runners compatibles con GGUF como Ollama o `llama-cpp-python` no están confirmados en la información disponible.
- Latencia y throughput: `pp128` de 970,32 tok/s y `tg64` de 40,14 tok/s en la RTX 5050 Laptop con Vulkan; decodificación en vivo de 34,97 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OMEGA-MoE-12B-v4.2-PMQ | No disponible (MoE 4 expertos, 2 activos; base Qwen3-4B) | No disponible (entorno con `n_ctx` 8192) | Apache 2.0 | GGUF en Hugging Face | Fine-tune por etapas con cuantización mixta e `imatrix` |
| Qwen3-4B-Instruct-2507 | 4B | No disponible en la informacion proporcionada | Apache 2.0 | Pesos originales en Hugging Face | Modelo base instructivo de Alibaba Qwen |
| Qwen3-4B-Thinking-2507 | 4B | No disponible en la informacion proporcionada | Apache 2.0 | Pesos originales en Hugging Face | Modelo base con modo de razonamiento |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la informacion proporcionada.

## Limitaciones y advertencias

- La denominación "12B" del repositorio no concuerda con el tamaño del binario (5,33 GiB) ni con la base Qwen3-4B; conviene tratar el número de parámetros como no verificado.
- No hay resultados de benchmarks estándar ni evaluación independiente; las métricas de perplejidad son internas y no comparables directamente con otras publicaciones.
- El modelo está ajustado principalmente para español e inglés; el rendimiento en otros idiomas no está documentado.
- La model card describe un entorno de agente muy específico (Z3, Lean 4, VSA, SQLite FTS5) que no forma parte del modelo en sí; las capacidades de herramientas dependen del código de integración del autor.
- Riesgo de alucinación y de bucles de repetición: la propia model card documenta problemas de repetición y la necesidad de penalizaciones y cortacircuitos, lo que indica que el modelo puede entrar en bucles sin esas salvaguardas.
- La cuantización IQ3_S es agresiva y puede degradar la calidad frente a los pesos originales; no se aportan comparativas de perplejidad entre el GGUF y el modelo sin cuantizar.
- Licencia Apache 2.0, que permite uso comercial, pero el autor menciona una comprobación `commercial_clean=True` sin detallar su alcance; conviene revisar los términos de los modelos base de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Distorsion0/OMEGA-MoE-12B-v4.2-PMQ-GGUF
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de `llama.cpp` (backend Vulkan): https://github.com/ggml-org/llama.cpp
