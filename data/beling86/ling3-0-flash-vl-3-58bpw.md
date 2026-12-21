# Beling86/Ling3.0-Flash-VL-3.58BPW

## Resumen

Ling3.0-Flash-VL-3.58BPW es una cuantizacion de precision mixta generada con AutoRound (SignRound, version 0.16.1) sobre el modelo multimodal inclusionAI/Ling-3.0-flash-VL, publicada por el usuario Beling86. El resultado es un checkpoint solo-texto: se han eliminado la torre de vision, el proyector y la capa MTP del modelo original, de modo que el artefacto conserva unicamente el modelo de lenguaje. El checkpoint ocupa 51,9 GiB y promedia 3,58 bits por peso contando pesos empaquetados, escalas, puntos cero y las partes que permanecen en BF16.

La relevancia de esta ficha radica en que permite ejecutar en una unica GPU de 64 GB o mas un modelo MoE de 15.068.570.336 parametros totales con arquitectura hibrida `bailing_hybrid` (atencion KDA mas MLA) y ventana de contexto de 131.072 tokens, a costa de una perdida de fidelidad medida y documentada frente al BF16 de referencia. El autor publica metricas de divergencia KL por dominio (chat, codigo, matematicas y prosa), lo que permite evaluar el compromiso entre ahorro de memoria y calidad antes de desplegar.

No se trata de un modelo nuevo ni de un entrenamiento propio: es un artefacto de cuantizacion derivado de un modelo base de inclusionAI. Su interes practico esta en el diseno de la mezcla de precision (expertos enrutados en W3A16/W4A16, atencion y MLP denso en W8A16, routers y embeddings en BF16) y en las dos correcciones necesarias para servir el checkpoint con vLLM 0.32.0/0.33.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida `bailing_hybrid` (atencion KDA + MLA), derivada de inclusionAI/Ling-3.0-flash-VL |
| Parametros totales | 15.068.570.336 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de despliegue con `--max-model-len`) |
| Tipos de cuantizacion | Precision mixta AutoRound: W3A16 grupo 64 y grupo 128, W4A16 grupo 128, W8A16 grupo 128, componentes en BF16; media de 3,58 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato de cuantizacion `auto_round:auto_gptq` |
| Tamano del checkpoint | 51,9 GiB (el repositorio en el Hub ocupa 112,5 GB) |
| Libreria | transformers (requiere `trust-remote-code`) |
| Pipeline | text-generation |
| Modelo base | inclusionAI/Ling-3.0-flash-VL |
| Herramienta de cuantizacion | AutoRound 0.16.1 (SignRound) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida denominada `bailing_hybrid`, que combina proyecciones de atencion KDA (con un `f_proj` que se mantiene en BF16) y MLA. La cuantizacion reparte la precision por tipo de componente: los expertos enrutados de las capas 3, 5, 6, 9, 14, 17, 20 y 24 se almacenan en W4A16 con grupo 128 simetrico; los expertos enrutados de cuatro capas MoE (18, 27, 28 y 40) en W3A16 con grupo 64 simetrico; y los expertos de las 28 capas MoE restantes (2, 4, 7, 8, 10, 11, 12, 13, 15, 16, 19, 21, 22, 23, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39 y 41) en W3A16 con grupo 128 simetrico. Las proyecciones de atencion (KDA y MLA), el MLP denso de las capas 0 y 1 y los expertos compartidos se mantienen en W8A16 con grupo 128 simetrico, mientras que routers, embeddings, LM head y normas permanecen en BF16.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion tecnica documentada de este artefacto es el esquema de precision mixta con AutoRound: el autor reporta una evaluacion de fidelidad teacher-forced de vocabulario completo frente al BF16 sobre un conjunto reservado de 24 x 1.024 tokens, con fuentes y particiones disjuntas del calibrado. En el agregado de 24.552 posiciones se obtiene una KL media de 0,342, mediana de 0,0043, P99 de 6,52 y una concordancia top-1 del 88,7 %, con perplejidad 3,81 en BF16 frente a 3,80 en cuantizado. Por dominio: chat (10.230 posiciones) KL media 0,189 y top-1 88,1 %; codigo (5.115 posiciones) KL media 0,604 y top-1 89,6 %; matematicas (5.115 posiciones) KL media 0,491 y top-1 87,5 %; prosa (4.092 posiciones) KL media 0,212 y top-1 90,5 %. La cola de la distribucion llega a P99.9 KL de 18,03 y maximo de 31,3. Frente al decodificador de referencia en las mismas ventanas, vLLM alcanza un 93,5 % de concordancia top-1 y un 78,8 % de solapamiento top-20.

## Capacidades

- Generacion de texto conversacional en un unico turno y en multi-turno, con el modelo base orientado a dialogos.
- Razonamiento, generacion de codigo y resolucion de problemas matematicos, dominios evaluados explicitamente en las metricas de fidelidad.
- Capacidades de vision: no disponibles en este artefacto, porque la torre de vision, el proyector y la capa MTP se han eliminado; el checkpoint es solo texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas soportados.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Entrada y salida de audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 131.072 tokens, lo que permite mantener el historial completo de una sesion y documentacion de producto en el mismo prompt. El dominio chat es el que menor divergencia KL presenta (0,189 de media), lo que lo hace el escenario mas seguro para esta cuantizacion.
- Asistente de codigo en produccion: la concordancia top-1 del 89,6 % en el dominio de codigo permite integrarlo en pipelines de revision de parches o generacion de tests, siempre que se valide la salida con compilacion y ejecucion antes de aplicarla. No hay datos que confirmen soporte de tool calling para integrarlo en CI/CD mediante llamadas a herramientas.
- Generacion y resumen de documentacion tecnica: el dominio de prosa obtiene la mejor concordancia top-1 (90,5 %) y una KL media de 0,212, por lo que es adecuado para redaccion asistida y resumenes de documentos largos que quepan en la ventana de contexto.
- Tutorizacion y resolucion de problemas matematicos: el modelo mantiene una KL media de 0,491 en matematicas con perplejidad practicamente identica a BF16 (4,24 frente a 4,26), lo que permite usarlo en entornos educativos con verificacion posterior de los pasos.
- Despliegue en una unica GPU de 64 GB o superior: el checkpoint de 51,9 GiB con vLLM 0.32.0/0.33.0 y `--dtype bfloat16` permite servir el modelo con contexto de 131.072 tokens en una sola tarjeta, evitando la infraestructura multi-GPU que exigiria el BF16 completo.
- Evaluacion comparativa de tecnicas de cuantizacion: las metricas KL por dominio y la concordancia top-1 frente al decodificador de referencia convierten este checkpoint en un caso de estudio reproducible para investigadores que comparan esquemas de precision mixta en modelos MoE.
- Servicio de chat de bajo coste en entornos con restricciones de memoria: al reducir el peso medio a 3,58 bits, el modelo cabe en GPUs de gama profesional de 64 GB, lo que abarata el coste por token frente al modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son las metricas de fidelidad frente al BF16 descritas en la seccion de arquitectura y entrenamiento:

| Dominio | Posiciones | KL media | KL mediana | KL P99 | Concordancia top-1 | PPL BF16 -> cuantizado |
|---|---:|---:|---:|---:|---:|---:|
| all | 24.552 | 0,342 | 0,0043 | 6,52 | 88,7 % | 3,81 -> 3,80 |
| chat | 10.230 | 0,189 | 0,0143 | 2,61 | 88,1 % | 4,95 -> 4,98 |
| code | 5.115 | 0,604 | 0,0001 | 12,87 | 89,6 % | 3,54 -> 3,42 |
| math | 5.115 | 0,491 | 0,0031 | 8,25 | 87,5 % | 4,26 -> 4,24 |
| prose | 4.092 | 0,212 | 0,0048 | 2,78 | 90,5 % | 1,88 -> 1,94 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 51,9 GiB, por lo que se necesita una GPU de 64 GB o mas para cargarlo con vLLM y `--dtype bfloat16`; el autor indica explicitamente "single 64+ GB GPU".
- GPU recomendadas: no se nombran modelos concretos en la informacion proporcionada; por capacidad de memoria encajan tarjetas de 64 GB o superiores (por ejemplo, gama profesional de 64 GB o A100/H100 de 80 GB), pero esto no esta confirmado por el autor.
- Cabe en GPU de consumo: no disponible; las tarjetas de consumo actuales de 24 GB no pueden alojar un checkpoint de 51,9 GiB. No se documentan variantes adicionales mas agresivas en este repositorio.
- Opciones de despliegue: vLLM 0.32.0 o 0.33.0 con `--trust-remote-code --dtype bfloat16 --max-model-len 131072`. El autor proporciona `vllm-patch.py` (idempotente, con `--check` y `--revert`) para corregir dos fallos de stock vLLM: (1) en `quantization/inc/config_parser.py`, el ancho de bits por capa de una capa MoE fusionada solo se lee si el nombre de clase contiene `fusedmoe`, pero la clase ahora es `RoutedExperts`, de modo que todas las capas MoE caen silenciosamente al `bits: 4` global y los expertos W3 reciben contenedores de 4 bits, provocando CUDA OOM en la construccion del modelo; (2) en `models/bailing_moe_v3.py`, `bailing_v3_kda_attention` (actualizacion de estado KDA con sincronizacion de host) no se registra mediante `eager_break_during_capture` y se ejecuta dentro de la captura de CUDA graph, produciendo `cudaErrorStreamCaptureUnsupported` en `state_indices[~has_initial_state]`. Sin el segundo parche puede ejecutarse con `--compilation-config '{"cudagraph_mode":"FULL_DECODE_ONLY"}'` o con `--enforce-eager`.
- Latencia y throughput estimados: no disponibles. La unica cifra de rendimiento de decodificacion es la concordancia top-1 del 93,5 % y el solapamiento top-20 del 78,8 % entre vLLM y el decodificador de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling3.0-Flash-VL-3.58BPW | 15.068.570.336 totales (activos no disponibles) | 131.072 | Precision mixta AutoRound, 3,58 bits por peso, 51,9 GiB | no disponible | Hugging Face, 184 descargas |
| inclusionAI/Ling-3.0-flash-VL (BF16) | mismos parametros totales | no disponible en la informacion proporcionada | BF16 (sin cuantizar) | no disponible | Hugging Face, modelo base |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada, por lo que no se pueden contrastar parametros activos, contexto ni rendimiento frente a terceros.

## Limitaciones y advertencias

- Es un artefacto de cuantizacion derivado del modelo base, no un modelo entrenado de forma independiente; hereda los sesgos y limitaciones del modelo inclusionAI/Ling-3.0-flash-VL, que no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion. La fidelidad medida es respecto al BF16 de referencia, no respecto a la verdad de los hechos, de modo que la cuantizacion preserva en gran medida los errores del modelo base.
- La cola de la divergencia es apreciable: P99 de KL de 6,52 y P99.9 de 18,03, con un maximo de 31,3, lo que indica que una pequena fraccion de posiciones se desvia de forma notable del BF16.
- El dominio de codigo es el mas afectado (KL media 0,604 y P99 de 12,87), por lo que conviene validar las salidas de codigo antes de usarlas en produccion.
- El checkpoint es solo texto: no conserva la torre de vision, el proyector ni la capa MTP del modelo base, por lo que no puede procesar imagenes ni realizar decodificacion especulativa con la capa MTP.
- Licencia no disponible: no puede confirmarse si se permite el uso comercial. Antes de un despliegue en produccion hay que verificar la licencia del modelo base inclusionAI/Ling-3.0-flash-VL.
- Idiomas soportados no disponibles: no se documenta cobertura multilingue, por lo que no debe asumirse un rendimiento homogeneo fuera del ingles.
- Requiere `trust-remote-code` y codigo personalizado (`bailing_hybrid`), lo que implica ejecutar codigo del repositorio en el entorno de inferencia.
- Con vLLM 0.32.0/0.33.0 de stock el modelo no arranca correctamente: sin el primer parche se produce CUDA OOM en la construccion y sin el segundo falla la captura de CUDA graph. Es obligatorio aplicar `vllm-patch.py` o usar `--enforce-eager`.
- El repositorio del Hub ocupa 112,5 GB frente a los 51,9 GiB del checkpoint, por lo que la descarga y el almacenamiento requieren planificar espacio adicional.
- El modelo tiene 184 descargas y 0 likes en el momento de la consulta, sin historial de validacion por parte de terceros.

## Enlaces

- https://huggingface.co/Beling86/Ling3.0-Flash-VL-3.58BPW
- https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
