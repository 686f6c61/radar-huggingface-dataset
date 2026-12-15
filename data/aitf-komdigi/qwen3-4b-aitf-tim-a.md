# aitf-komdigi/qwen3-4b-aitf-tim-a

## Resumen

Qwen3-4B AITF Tim A es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el equipo AITF Tim A de la Universidad Gadjah Mada (UGM). El modelo está especializado en la evaluación automática de documentos TOR (Términos de Referencia) en indonesio, concretamente en la revisión de los apartados I.M a I.R de una checklist, emitiendo para cada ítem un veredicto booleano de lógica, una justificación y una sugerencia en formato JSON.

Se trata de un modelo denso de 4.022 millones de parámetros, obtenido mediante SFT con LoRA en bf16 (2 épocas sobre 13.480 filas del dataset iq3) y posteriormente fusionado (lora-merged) sobre el modelo base. Su relevancia radica en que automatiza una tarea de auditoría documental muy específica (verificación de coherencia entre TOR y RAB, incluida la regla I.Q sobre coincidencia de totales de coste), con resultados publicados de F1 0.978 en el conjunto de prueba general y 0.949 en TOR reales.

El modelo está orientado a un flujo de trabajo concreto: un prompt de sistema por grupo de ítems (`sysprompts_kelompok.json`) más un prompt de usuario con formato fijo, con `temperature=0` y un wrapper de API que ensambla el prompt y las reglas del RAB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste LoRA fusionado sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con 4.022 millones de parámetros. Sobre él se aplicó un ajuste fino supervisado (SFT) con LoRA en precisión bf16 durante 2 épocas, utilizando 13.480 filas del dataset interno denominado iq3. Posteriormente, los adaptadores LoRA se fusionaron en los pesos base, dando lugar a un checkpoint estándar en safetensors.

El entrenamiento está orientado a una tarea de clasificación y generación estructurada: dado un prompt de sistema por grupo de ítems y un prompt de usuario con formato fijo (que incluye actividad, rincón de salida, volumen, apartado del TOR y, para el ítem I.Q, el total de coste del RAB), el modelo debe devolver un JSON con claves por código de ítem y valores `{"logis": bool, "alasan": str, "saran": str}`. La regla I.Q (criterio 3) exige que exista un total de coste en el TOR, un total de coste en el RAB y que ambos coincidan para considerar el ítem lógico; una versión anterior de esta regla está disponible en la revisión `v2-iq`. La pérdida de validación final fue de 0.195.

## Capacidades

- Evaluación estructurada de ítems de checklist TOR (grupos I.M, I.N, I.O, I.P, I.Q e I.R) con salida JSON por código de ítem.
- Verificación de coherencia entre el TOR y el RAB, incluida la regla I.Q de coincidencia de totales de coste.
- Generación de justificación (`alasan`) y sugerencia (`saran`) por cada ítem evaluado.
- Clasificación booleana de lógica (`logis`) por ítem.
- Procesamiento de documentos en indonesio.
- Integración mediante API wrapper que ensambla el prompt de sistema y las reglas del RAB.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría automática de TOR en contratación pública: el modelo revisa los apartados I.M a I.R de un pliego y devuelve por cada ítem si es lógico, con justificación y sugerencia, acelerando la revisión previa de un comité.
- Verificación de coherencia TOR-RAB: con el total de coste del RAB extraído e incluido en el prompt, el modelo aplica la regla I.Q y detecta discrepancias entre el total del TOR y el del RAB.
- Asistencia a revisores humanos: el JSON generado sirve como borrador estructurado que el revisor valida, reduciendo el tiempo de revisión de documentos extensos.
- Control de calidad documental en pipelines de licitación: integrado mediante el wrapper de API, permite procesar lotes de TOR y marcar ítems problemáticos antes de la publicación.
- Generación de sugerencias de mejora: el campo `saran` aporta recomendaciones concretas por ítem que el equipo redactor puede incorporar.
- Formación y evaluación de equipos: el modelo puede usarse como referencia para comparar el criterio de revisores noveles frente a la evaluación automática en conjuntos de TOR reales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de prueba de 1.682 filas sin solapamiento con el entrenamiento:

| Subconjunto | F1 / precisión por ítem | Balanced accuracy por documento |
|---|---|---|
| Todos | F1 0.978 | 94.4% |
| TOR reales | 0.949 | 88.7% (LOLOS correcto 53/68) |

Pérdida de validación final: 0.195. La model card advierte de que los TOR sintéticos no se usan como referencia porque sus defectos son demasiado fáciles de detectar. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.022 millones de parámetros en bf16 se sitúa en torno a 8 GB de pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño, un modelo de 4B en cuantización de 8 bits o inferior cabría en GPUs de consumo con 8-16 GB, pero no se documenta.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); la model card menciona un paquete de serving del equipo con un wrapper de API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| Qwen3-4B AITF Tim A | 4.022 M | No disponible | Apache 2.0 | Revisión de TOR en indonesio (checklist I.M-I.R) |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | No disponible | Apache 2.0 | Modelo base generalista de Qwen |
| Modelo judge Qwen3-8B + LoRA (iq4) | 8B aprox. | No disponible | No disponible | Evaluación con regla I.Q versión iq4, mencionado en la model card |

La comparativa se limita al modelo base y al modelo judge mencionado en la propia model card; no se dispone de datos de rendimiento de alternativas en la misma tarea.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en indonesio; no se garantiza su funcionamiento en otros idiomas.
- La model card indica explícitamente que los resultados deben ser revisados por humanos y que el modelo no sustituye a un revisor.
- El rendimiento en TOR reales (balanced accuracy 88.7%, 53/68 LOLOS correctos) es inferior al del conjunto general, lo que indica mayor dificultad en documentos reales.
- La regla I.Q ha cambiado entre versiones (iq3 frente a iq4); los `sysprompts_kelompok.json` del repositorio ya están en versión iq4, mientras que el modelo se entrenó con iq3, lo que puede afectar a la reproducibilidad si se usan los prompts actuales.
- La salida es JSON estructurado; el wrapper de API es necesario para ensamblar correctamente el prompt y las reglas del RAB.
- No se documentan sesgos específicos, riesgos de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin señales de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/qwen3-4b-aitf-tim-a
- Modelo original (copia): https://huggingface.co/dwiiittt/qwen3-4b-aitf-tim-a
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Resultados de búsqueda web sobre "AITF": hacen referencia a la Association des Ingénieur·e·s Territoriaux de France (https://www.aitf.fr/), entidad sin relación con este modelo; no se han encontrado enlaces adicionales relevantes al modelo en la búsqueda web.
