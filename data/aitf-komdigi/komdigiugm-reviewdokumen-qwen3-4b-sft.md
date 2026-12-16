# aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-4B-SFT

## Resumen

KomdigiUGM-ReviewDokumen-Qwen3-4B-SFT es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen/Qwen3-4B-Instruct-2507 mediante ajuste fino supervisado (SFT) con LoRA en precision bf16, posteriormente fusionado en los pesos base. Lo desarrolla el equipo AITF Tim A de la Universidad Gadjah Mada (UGM) en el marco del proyecto Komdigi, y esta especializado en la revision automatizada de documentos TOR (Terminos de Referencia) indonesios frente a una checklist de 13.480 filas de entrenamiento.

El modelo resuelve una tarea muy acotada: evaluar butir de la checklist I.M a I.R (Latar Belakang, Penerima Manfaat, Strategi Pencapaian Keluaran, Kurun Waktu, Biaya yang Diperlukan y Manajemen Risiko) y devolver un JSON con los campos `logis` (booleano), `alasan` y `saran` para cada codigo. Su relevancia es de nicho: es un componente de un pipeline de revision documental en indonesio, no un modelo de proposito general. La arquitectura subyacente es la de Qwen3-4B (transformer denso, contexto nativo de Qwen3), aunque la model card no detalla la configuracion exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA fusionado, repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ajusta mediante LoRA en bf16 durante 2 epocas sobre 13.480 filas de un dataset interno denominado "iq3". Tras el entrenamiento, el adaptador LoRA se fusiona en los pesos base, de modo que el repositorio contiene un checkpoint denso estandar de 4.022 millones de parametros en safetensors.

El entrenamiento es de tipo SFT puro (no se menciona RLHF ni DPO). La innovacion tecnica no esta en la arquitectura sino en el diseno de la tarea: cada grupo de butir recibe un system prompt especifico (`sysprompts_kelompok.json`) y un user prompt de formato fijo que incluye actividad, rincian output, volumen, el fragmento del TOR y, solo para el butir I.Q, el total de coste extraido del RAB. La regla I.Q (criterio 3) exige que exista un TOTAL de coste en el TOR, que el Total Biaya RAB este disponible y que ambos coincidan; la mencion "RAB terlampir" no se considera suficiente y la ausencia de RAB implica no logico. La model card indica que la version `iq4` de `sysprompts_kelompok.json` presente en el repo corresponde a otro modelo juez (Qwen3-8B + LoRA), no a este checkpoint, cuya configuracion de prompt esta en el historial de commits.

## Capacidades

- Clasificacion booleana de conformidad (`logis`) de butir de checklist TOR con justificacion (`alasan`) y recomendacion (`saran`).
- Salida estructurada en JSON con claves por codigo de butir, pensada para consumo programatico.
- Evaluacion de seis grupos de butir: Latar Belakang (I.M.1-I.M.3), Penerima Manfaat (I.N.1), Strategi Pencapaian Keluaran (I.O.1-I.O.3), Kurun Waktu (I.P), Biaya yang Diperlukan (I.Q) y Manajemen Risiko (I.R).
- Razonamiento en indonesio sobre texto administrativo y comparacion numerica TOR frente a RAB en el butir I.Q.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada al indonesio segun el campo `language` del modelo.

## Casos de uso

- Revision preliminar de TOR de contratacion publica en Indonesia: el modelo recibe el fragmento del documento y devuelve por butir si es logico, la justificacion y una sugerencia de mejora, reduciendo el trabajo manual del revisor antes de la validacion humana.
- Control de coherencia presupuestaria TOR-RAB: en el butir I.Q compara el total de coste declarado en el TOR con el Total Biaya RAB extraido y marca como no logico cuando falta el RAB o los importes no coinciden.
- Triaje de documentos en un pipeline de back office: con `temperature=0` y prompt fijo, la salida JSON se puede insertar directamente en un sistema de expedientes para priorizar que TOR requieren correccion.
- Generacion de listas de subsanacion: los campos `alasan` y `saran` sirven para redactar observaciones al area proponente sin partir de cero.
- Auditoria de calidad documental a escala: el modelo permite procesar lotes de TOR y producir un informe de conformidad por codigo de checklist, con trazabilidad por butir.
- Asistencia a revisores humanos en formacion: el modelo actua como segunda opinion sobre cada butir y el revisor contrasta su veredicto, dado que la propia model card exige revision humana.
- Evaluacion comparativa de proveedores de documentacion: al fijar la checklist y el formato de prompt, se obtienen puntuaciones homogeneas entre documentos de distintos origenes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test de 1.682 filas sin solapamiento con el entrenamiento:

| Subconjunto | Precision por butir | Balanced accuracy por documento |
|---|---|---|
| Todos | F1 0,978 | 94,4% |
| TOR asli (documentos reales) | 0,949 | 88,7% (LOLOS correcto 53/68) |

Val loss final de entrenamiento: 0,195. La model card advierte que no se toma como referencia la puntuacion sobre TOR sinteticos porque sus defectos son demasiado faciles de detectar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, mas overhead de KV cache y activaciones; en cuantizacion de 8 bits alrededor de 4,5-5 GB y en 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas para produccion: A100 40 GB, H100 o L40S para servir en bf16 con lotes; una RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y, en cuantizacion 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 12 GB.
- Opciones de despliegue: vLLM o TGI para servicio en bf16; llama.cpp, Ollama o LM Studio con cuantizacion GGUF para entornos locales. La model card menciona un "paquete serving del equipo" con API envolvente que construye el prompt y aplica las reglas del RAB.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card recomienda `temperature=0` para inferencia determinista.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiUGM-ReviewDokumen-Qwen3-4B-SFT | 4,02 B | no disponible | F1 0,978 en test interno; 88,7% balanced acc en TOR asli | Apache 2.0 | Hugging Face (7 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | no disponible | Apache 2.0 | Hugging Face, ampliamente distribuido |
| dwiiittt/qwen3-4b-aitf-tim-a (origen declarado) | 4,02 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de proposito general no es directa: este checkpoint solo es evaluable frente a la tarea de revision TOR en indonesio, y los benchmarks publicados no son comparables con los de modelos generalistas. El modelo base Qwen3-4B-Instruct-2507 es la alternativa natural si se necesita un asistente general en lugar de un clasificador de checklist.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo se entrena sobre un unico dominio (TOR administrativos indonesios) y un unico idioma, por lo que su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: relevante en los campos `alasan` y `saran`, que son texto libre generado; el veredicto booleano `logis` es mas fiable (F1 0,978 en test interno) que la justificacion.
- Limitacion de contexto e idioma: solo indonesio; la longitud de contexto no se detalla en la model card y depende de la configuracion de Qwen3-4B.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, la model card exige revision humana y declara que el modelo "no sustituye al revisor".
- Caveat de prompt: el `sysprompts_kelompok.json` del repositorio corresponde a la version `iq4` de otro modelo juez (Qwen3-8B + LoRA); para reproducir el comportamiento de este checkpoint hay que recuperar la version `iq3` del historial de commits.
- Caveat de evaluacion: las metricas publicadas provienen de un test interno de 1.682 filas; no hay evaluacion independiente ni comparacion con modelos de terceros.
- Caveat de despliegue: el modelo espera un formato de prompt exacto y `temperature=0`; usarlo con prompts libres degrada la salida JSON.
- Repositorio con muy baja adopcion (7 descargas, 0 likes) y creado en diciembre de 2026; no hay garantia de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-4B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de origen declarado: https://huggingface.co/dwiiittt/qwen3-4b-aitf-tim-a
