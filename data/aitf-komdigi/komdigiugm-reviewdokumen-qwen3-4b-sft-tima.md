# aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-4B-SFT-timA

## Resumen

KomdigiUGM-ReviewDokumen-Qwen3-4B-SFT-timA es un modelo de lenguaje especializado en la revision automatica de documentos TOR (Terminos de Referencia) indonesios mediante listas de verificacion (checklist). Lo desarrolla el equipo A de la Universidad Gadjah Mada (UGM) en el marco del proyecto AITF (AI Task Force) de Komdigi, y se obtiene mediante fine-tuning supervisado (SFT) con LoRA en bf16 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, con los pesos ya fusionados (lora-merged) en formato safetensors.

El modelo evalua grupos de butires del checklist I.M a I.R (Latar Belakang, Penerima Manfaat, Strategi Pencapaian Keluaran, Kurun Waktu, Biaya yang Diperlukan y Manajemen Risiko) y devuelve una salida JSON estructurada con un veredicto booleano (`logis`), una justificacion (`alasan`) y una sugerencia (`saran`) por cada butir. Su relevancia practica radica en que automatiza una tarea de revision documental con reglas explicitas (por ejemplo, la regla I.Q sobre la coincidencia entre el coste total del TOR y el total del RAB) y reporta una precision alta sobre TOR reales, aunque el propio autor advierte de que el resultado debe revisarse por humanos.

El modelo tiene 4.022.468.096 parametros, un tamano de repositorio de 8,1 GB, licencia Apache 2.0 y esta orientado exclusivamente al idioma indonesio (`id`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), fine-tuning LoRA fusionado sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el entrenamiento LoRA fue en bf16) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros, y se adapta mediante SFT con LoRA en precision bf16. El entrenamiento se realizo durante 2 epocas sobre un dataset de 13.480 filas (denominado `iq3` en la model card) y posteriormente los adaptadores LoRA se fusionaron en los pesos base, de modo que el repositorio contiene un unico conjunto de pesos safetensors listo para inferencia directa sin necesidad de cargar adaptadores.

La tarea se formula como una clasificacion y generacion estructurada: el prompt de sistema se selecciona por grupo de butires (`sysprompts_kelompok.json`) y el prompt de usuario sigue un formato fijo con los campos Kegiatan, Rincian Output, Volume Rincian Output, el butir evaluado y el contenido de la seccion del TOR. Para el butir I.Q se anade un bloque de datos comparativos extraidos del RAB (por ejemplo, "Total Biaya RAB: Rp3.647.820.000" o la indicacion de que el RAB no se adjunta). La salida esperada es un JSON con claves por codigo de butir. La regla I.Q (criterio 3) establece que el butir es logico solo si existe un valor TOTAL de coste en el TOR, el Total Biaya RAB esta disponible y ambos coinciden; el texto "RAB terlampir" no se considera obligatorio, y si el RAB no se adjunta el resultado es no logico. Se recomienda `temperature=0` para la inferencia.

## Capacidades

- Generacion de texto y evaluacion estructurada de documentos TOR en indonesio.
- Clasificacion booleana (`logis` / no logico) de butires individuales del checklist I.M a I.R.
- Generacion de justificacion (`alasan`) y sugerencia de mejora (`saran`) por butir en formato JSON.
- Razonamiento con reglas explicitas, en particular la regla I.Q de comparacion entre el coste total del TOR y el Total Biaya RAB.
- Salida JSON determinista con `temperature=0`, apta para integracion en pipelines.
- Soporte multilingue limitado al indonesio segun la model card.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Revision automatica de TOR en procesos de contratacion publica: el modelo recibe el contenido de una seccion del TOR y devuelve por cada butir del checklist si es logico, con justificacion y sugerencia, lo que permite prefiltrar documentos antes de la revision humana.
- Validacion de coherencia presupuestaria (butir I.Q): comparando el coste total declarado en el TOR con el Total Biaya RAB extraido, el modelo detecta discrepancias o ausencia de RAB adjunto.
- Generacion de informes de hallazgos: al agregar las salidas JSON de todos los butires de un documento se obtiene un listado estructurado de incidencias y recomendaciones para el equipo revisor.
- Integracion en el paquete de serving del equipo: la model card indica que existe un API envoltorio que construye el prompt y aplica las reglas del RAB, por lo que el modelo se puede desplegar como servicio interno de evaluacion documental.
- Control de calidad en pipelines de documentos: como el formato de entrada y salida es fijo, el modelo encaja en un paso de validacion automatizada previo a la firma o aprobacion de un TOR.
- Formacion y asistencia a revisores: las justificaciones y sugerencias por butir sirven como borrador de retroalimentacion para funcionarios que revisan TOR, siempre con supervision humana.
- Evaluacion comparativa de versiones de documentos: ejecutando el modelo sobre dos versiones de un mismo TOR se pueden identificar que butires pasan de logicos a no logicos tras una edicion.

## Benchmarks y rendimiento

Resultados de la prueba sobre 1.682 filas sin solapamiento con el conjunto de entrenamiento:

| Subconjunto | Precision por butir | Precision balanceada por documento |
|---|---|---|
| Todos | F1 0,978 | 94,4% |
| TOR reales | 0,949 | 88,7% (LOLOS correctos 53/68) |

La perdida de validacion final fue de 0,195. El autor indica que las puntuaciones sobre TOR sinteticos no se tomaron como referencia porque sus defectos eran demasiado faciles de detectar. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano, un modelo denso de 4.000 millones de parametros en bf16 ocupa aproximadamente 8 GB de pesos, y en cuantizacion de 4 bits alrededor de 2,5 a 3 GB, pero estos valores son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible. El modelo no especifica requisitos de GPU.
- Encaje en GPU de consumo: no disponible de forma explicita; por tamano, un modelo de 4B suele caber en GPU de consumo con cuantizacion, pero no hay confirmacion del autor.
- Opciones de despliegue: la model card menciona un "API pembungkus" (API envoltorio) dentro del paquete de serving del equipo que construye el prompt y aplica las reglas del RAB. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiUGM-ReviewDokumen-Qwen3-4B-SFT-timA | 4.022.468.096 | No disponible | Revision de TOR indonesios con checklist | Apache 2.0 | Hugging Face (7 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B (aproximado) | No disponible en la informacion | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| dwiiittt/qwen3-4b-aitf-tim-a (origen declarado) | No disponible | No disponible | Misma tarea, version previa | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- El propio autor indica que los resultados deben ser revisados por humanos y que el modelo no sustituye al revisor.
- El modelo esta entrenado y evaluado solo en indonesio; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La precision sobre TOR reales (0,949 por butir, 88,7% balanceada por documento) es inferior a la obtenida sobre el conjunto completo, lo que sugiere degradacion en documentos reales frente a los sinteticos.
- La regla I.Q depende de que el RAB este adjunto y de que el Total Biaya RAB se haya extraido correctamente; si el RAB no se adjunta el modelo debe marcar el butir como no logico, lo que puede generar falsos negativos si la ausencia de RAB es admisible en el contexto de uso.
- La model card advierte de que `sysprompts_kelompok.json` en el repositorio ya fue sustituido por la version `iq4` (usada por un modelo juez Qwen3-8B + LoRA), mientras que este modelo se entreno con la version `iq3`; la version correcta solo esta en el historial de commits. Esto puede provocar desajustes si se usa el archivo actual sin revisar la version.
- La salida debe parsearse como JSON; no se documenta manejo de salidas malformadas ni estrategias de reintento.
- El modelo tiene un uso muy acotado a la tarea de revision de TOR; no se debe asumir capacidad general de instrucciones o razonamiento fuera de ese dominio.
- Aunque la licencia Apache 2.0 permite uso comercial, no se documentan restricciones adicionales ni condiciones de atribucion especificas del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiUGM-ReviewDokumen-Qwen3-4B-SFT-timA
- Modelo de origen citado en la model card: https://huggingface.co/dwiiittt/qwen3-4b-aitf-tim-a
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
