# Lx39/qwen4-35b-a3b-enterprise-json-lora

## Resumen

El modelo `Lx39/qwen4-35b-a3b-enterprise-json-lora` es un adaptador LoRA (PEFT) publicado por el usuario Lx39 sobre el modelo base `Qwen/Qwen4-35B-A3B`. Su proposito declarado es forzar la generacion de JSON estricto en entornos empresariales, actuando exclusivamente sobre las capas de atencion del transformer. El repositorio ocupa 0,1 GB y esta liberado bajo licencia Apache 2.0.

El adaptador se presenta como una prueba de concepto (PoC) de "Dual-Track LoRA" con una tarjeta de evaluacion ciega que compara cuatro brazos: el modelo base Qwen3-14B, dos variantes LoRA sobre Qwen3-14B y una variante LoRA sobre Qwen4-35B-A3B (el adaptador que nos ocupa). Segun esos datos, el adaptador eleva el Exact Match en generacion de JSON del 3,0 % del base Qwen4-35B-A3B al 84,3 %, con un Field F1 del 95,4 % y un 100 % de cumplimiento de esquema y de rechazo ante peticiones invalidas.

La relevancia del artefacto es acotada: se trata de un adaptador pequeno y experimental, sin descargas ni validacion externa en el momento de redactar esta ficha, y cuya model card mezcla metricas de modelos distintos (Qwen3-14B y Qwen4-35B-A3B). Resulta util como referencia metodologica para tecnicas de LoRA restringido a atencion y para evaluacion de precision en JSON estructurado, mas que como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido con MoE; adaptador limitado a capas de atencion (10 QSA + 30 Gated DeltaNet) |
| Parametros totales | No disponible para el adaptador (el modelo base Qwen4-35B-A3B declara 35B en su denominacion) |
| Parametros activos | No disponible (el base es MoE con 256 expertos, segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se publica en safetensors; la evaluacion menciona GGUF UD-Q4_K_XL, Q4_K_M, AWQ-INT4 y un LoRA GGUF F16 de 42,4 MB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); existe una version GGUF F16 del LoRA para despliegue |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado exclusivamente a las capas de atencion del modelo base Qwen4-35B-A3B. Segun la model card, el base combina 10 capas de atencion QSA y 30 capas Gated DeltaNet, ademas de 256 expertos MoE y un modulo denominado "20B Engram", que permanecen congelados durante el entrenamiento del adaptador. Esta restriccion a atencion reduce el numero de parametros entrenables y el tamano del artefacto (0,1 GB), a costa de no ajustar los caminos de mezcla de expertos ni las proyecciones MLP.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o preferencias. La model card menciona una configuracion "Core1024", presumiblemente el tamano del conjunto de datos o del lote de entrenamiento, pero no se explicita. Tampoco se describe el proceso de construccion del corpus de JSON estricto ni los criterios de rechazo utilizados para alcanzar el 100 % de refusal reportado.

## Capacidades

- Generacion de JSON estricto conforme a esquema, con un 99,3 % de cumplimiento reportado en la evaluacion ciega del autor.
- Extraccion de campos estructurados a partir de texto libre, con Field F1 del 95,4 %.
- Rechazo controlado de peticiones que no pueden satisfacerse con el esquema dado (100 % de refusal en el brazo evaluado).
- Ausencia de fuga de etiquetas think en las respuestas (0,0 % de think leak).
- Razonamiento y generacion de texto heredados del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no confirmado de forma explicita para el adaptador; depende de las capacidades del base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking: el base puede soportarlo, pero el adaptador se evalua especificamente por ausencia de fuga de etiquetas think.

## Casos de uso

- Extraccion de entidades en pipelines ETL: el adaptador convierte texto no estructurado (correos, contratos, tickets) en JSON validable contra un esquema, lo que permite insertar los datos directamente en bases de datos relacionales sin post-procesado manual.
- Integracion con APIs y function calling: al generar JSON estricto, el modelo puede alimentar orquestadores de agentes que esperan argumentos de herramientas con formato fijo, reduciendo errores de parseo en produccion.
- Enriquecimiento de registros CRM: dado un texto de interaccion con el cliente, el adaptador devuelve un objeto JSON con campos como nombre, empresa, motivo y proxima accion, listo para su validacion con Pydantic o JSON Schema.
- Clasificacion y etiquetado a escala: el modelo puede asignar categorias y subcampos a grandes volumenes de documentos, con la ventaja de que el formato de salida es determinista y auditable.
- Validacion de formularios y respuestas de usuario: el adaptador puede transformar entradas libres en estructuras conformes a un esquema y rechazar explicitamente las que no encajan, lo que simplifica la logica de validacion en el backend.
- Generacion de payloads para integraciones B2B: en escenarios de intercambio de datos entre sistemas, el adaptador produce objetos JSON conformes a contratos predefinidos, reduciendo la necesidad de adaptadores intermedios.
- Prototipado de asistentes con salida estructurada: util para equipos que necesitan un modelo que devuelva siempre JSON valido en demos y pruebas de concepto, sin depender de prompts extensos.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion ciega publicada por el autor en la model card. Se comparan cuatro brazos; el adaptador de esta ficha corresponde al brazo Arm-4.

| Brazo | Modelo | Precision de evaluacion | Exact Match | Field F1 | Esquema % | Refusal % | Think leak |
|---|---|---|---|---|---|---|---|
| Arm-1 | Base Qwen3-14B | BF16 / GGUF Q4_K_M / AWQ-INT4 | 57,0 % | 61,2 % | 62,3 % | 11,9 % | 0,0 % |
| Arm-2a | LoRA Qwen3-14B Core1024 | BF16 | 83,7 % | 94,6 % | 99,3 % | 100,0 % | 0,0 % |
| Arm-2b | LoRA Qwen3-14B Prod | BF16 + GGUF Q4_K_M / AWQ-INT4 | 92,3 % | 98,0 % | 99,7 % | 100,0 % | 0,0 % |
| Arm-3 | Base Qwen4-35B-A3B | GGUF UD-Q4_K_XL / Q4_K_M | 3,0 % | 26,4 % | 32,3 % | 2,4 % | 0,0 % |
| Arm-4 | LoRA Qwen4-35B-A3B Core1024 (este adaptador) | GGUF UD-Q4_K_XL / Q4_K_M + LoRA GGUF F16 | 84,3 % | 95,4 % | 99,3 % | 100,0 % | 0,0 % |

Pruebas de significacion pareada (McNemar exacto) reportadas por el autor:

| Comparacion | EM izquierda | EM derecha | Delta EM | p-valor | Significativo (p < 0,05) |
|---|---|---|---|---|---|
| Arm-1 vs Arm-2a | 57,0 % | 83,7 % | +26,7 % | 0,000000 | Si |
| Arm-1 vs Arm-2b | 57,0 % | 92,3 % | +35,3 % | 0,000000 | Si |
| Arm-3 vs Arm-4 | 3,0 % | 84,3 % | +81,3 % | 0,000000 | Si |
| Arm-2a vs Arm-4 | 83,7 % | 84,3 % | +0,7 % | 0,838820 | No |
| Arm-2b vs Arm-4 | 92,3 % | 84,3 % | -8,0 % | 0,000019 | Si |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: despreciable frente al base; el LoRA GGUF F16 ocupa 42,4 MB.
- Perfil `qwen4_35b_a3b_vllm_fp8`: 1 GPU de 48-80 GB (L40S, A100-80G, H100, RTX PRO 6000), 39,7 GB de VRAM y 48 GB de RAM de host; sin soporte de Multi-LoRA dinamico; coste relativo 3,0x.
- Perfil `qwen4_35b_a3b_gguf_edge`: 1 GPU de 24 GB (RTX 4090, L4, A10) con offload del modulo Engram a SSD, 22,0 GB de VRAM y 32 GB de RAM; soporta Multi-LoRA dinamico; coste relativo 1,2x; pensado para baja concurrencia y un solo usuario.
- Perfil `qwen3_14b_24gb` (referencia comparativa del autor): 1 GPU de 24 GB, 13,5 GB de VRAM, 32 GB de RAM, soporte Multi-LoRA dinamico.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) solo en el perfil GGUF edge y con limitaciones de concurrencia.
- Opciones de despliegue: vLLM (perfil FP8) y llama.cpp / servidores GGUF (perfil edge con LoRA GGUF). Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact Match JSON | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lx39/qwen4-35b-a3b-enterprise-json-lora (este) | Adaptador sobre base de 35B (MoE) | No disponible | 84,3 % (evaluacion del autor) | Apache 2.0 | Hugging Face, 0 descargas |
| LoRA Qwen3-14B Prod (Arm-2b) | Adaptador sobre base de 14B | No disponible | 92,3 % (evaluacion del autor) | No disponible | Solo referenciado en la model card |
| Base Qwen4-35B-A3B (Arm-3) | 35B (MoE) | No disponible | 3,0 % (evaluacion del autor) | No disponible | Referenciado como modelo base |
| Base Qwen3-14B (Arm-1) | 14B | No disponible | 57,0 % (evaluacion del autor) | No disponible | Referenciado en la model card |

La comparativa se limita a los brazos descritos por el propio autor; no se dispone de datos independientes frente a otros adaptadores JSON de la comunidad.

## Limitaciones y advertencias

- El adaptador es una prueba de concepto con 0 descargas y 0 likes en el momento de redactar la ficha; no ha sido validado por terceros.
- Las metricas reportadas proceden del propio autor y de una unica evaluacion ciega; no se especifica el tamano del conjunto de evaluacion ni su composicion.
- La model card mezcla brazos sobre Qwen3-14B y Qwen4-35B-A3B, lo que dificulta atribuir mejoras al adaptador de esta ficha frente a diferencias de modelo base.
- El adaptador solo ajusta capas de atencion; los 256 expertos MoE y el modulo Engram permanecen congelados, lo que puede limitar la adaptacion a dominios muy alejados del corpus de entrenamiento.
- No se documentan sesgos conocidos, pero al heredar el modelo base es probable que presente los sesgos del corpus original de Qwen, no auditados aqui.
- Riesgo de alucinacion en campos JSON: aunque el esquema se cumpla, los valores pueden ser inventados si el texto de entrada no contiene la informacion; se recomienda validacion posterior.
- No hay informacion sobre idiomas soportados; el comportamiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion disponible.
- El perfil edge requiere offload a SSD del modulo Engram, lo que limita la concurrencia y puede degradar la latencia en produccion.
- No se especifica la longitud de contexto soportada ni el comportamiento del adaptador con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Lx39/qwen4-35b-a3b-enterprise-json-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
