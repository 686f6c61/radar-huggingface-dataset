# massaindustries/custode-mixed-ministral3-8b-lora-cal3

## Resumen

Archivist es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por massaindustries para la competición Halo (categoría ft-mistral). No es un modelo independiente: se distribuye como un adaptador de 178 MB que debe cargarse junto al modelo base de aproximadamente 17 GB en BF16, que incluye una torre de visión Pixtral de 0,4B parámetros congelada. El adaptador modifica únicamente la torre de lenguaje.

El modelo resuelve un problema muy concreto: la limpieza de datos con abstención calibrada. En lugar de maximizar la cobertura, Archivist devuelve para cada campo un valor canónico con una confianza calibrada o bien `null`, de modo que un humano revise ese campo. El objetivo es minimizar el "falso éxito" (un valor erróneo que llega al ERP sin revisión), que es el fallo caro en un pipeline de limpieza.

Su relevancia radica en que, con un presupuesto de error silencioso del 1%, el adaptador resuelve automáticamente el 99,69% de los campos de texto de su conjunto de evaluación, frente al 0,21% del modelo base y al 8,05% del mejor modelo general probado (Mistral Medium 3.5). La tesis del autor es que los modelos frontera están entrenados para responder, mientras que esta tarea les paga por rechazar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral con torre de vision Pixtral |
| Parametros totales | 8,4B (lenguaje) + 0,4B (vision Pixtral), en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT), base en BF16 |
| Tamano del adaptador | 178 MB |
| Rango LoRA | r=32, alpha=64, dropout 0,05, CAUSAL_LM |
| Modulos objetivo | proyecciones de atencion y MLP de la torre de lenguaje (`language_model.layers.*.{self_attn,mlp}`); vision congelada |
| Modelo base | `mistralai/Ministral-3-8B-Instruct-2512-BF16` |
| VRAM estimada | 24 GB para base + adaptador en BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado exclusivamente sobre las proyecciones de atención y MLP de la torre de lenguaje del modelo base Ministral-3-8B-Instruct. La torre de visión Pixtral (0,4B) permanece congelada y procesa las imágenes exactamente igual que en el modelo base. El adaptador se entrena con el objetivo `CAUSAL_LM` y un dropout de 0,05.

El entrenamiento se orienta a una tarea de extracción de campos con abstención calibrada: para cada campo de texto (líneas de log, filas CSV, texto de facturas) el modelo debe devolver un valor canónico con una confianza calibrada o `null`. El autor reporta cero filtración entre evaluación y entrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. La innovación destacable no es arquitectónica sino de calibración: el modelo aprende a ordenar sus propios errores con una granularidad suficiente para operar a un presupuesto de error silencioso del 1%, algo que los modelos generales no consiguen en zero-shot.

## Capacidades

- Extracción de campos estructurados a partir de texto desordenado (líneas de log, filas CSV, texto de facturas).
- Abstención calibrada: devuelve un valor canónico con confianza o `null` cuando no está seguro.
- Contrato de salida JSON propio del adaptador (el modelo base no responde en ese contrato).
- Procesamiento de imágenes a través de la torre Pixtral del modelo base (lectura de recibos y documentos escaneados).
- Conocimiento general preservado: MMLU-200 + ARC-200 zero-shot en 0,785 frente a 0,780 del base.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.

## Casos de uso

- Limpieza de datos en pipelines ETL: el modelo procesa cada campo de texto y devuelve un valor canónico con confianza calibrada o `null`, de modo que el pipeline solo escala a revisión humana los campos marcados como inciertos. Es adecuado porque a un presupuesto del 1% de error silencioso resuelve el 99,7% de los campos.
- Extracción de datos de facturas y recibos escaneados: la torre Pixtral lee la imagen y el adaptador devuelve los campos con confianza. Sobre el conjunto SROIE alcanza un field-F1 de 0,807 frente a 0,518 del base.
- Enriquecimiento de registros de ERP: antes de insertar un valor en el ERP, el modelo actúa como filtro que solo deja pasar los campos con confianza suficiente, reduciendo el riesgo de falsos éxitos no revisados.
- Normalización de logs y trazas: dado un log desordenado, devuelve los campos canónicos (timestamp, nivel, servicio, mensaje) con abstención cuando el formato no encaja en la distribución conocida.
- Preprocesado para pipelines de ML: limpieza de datasets de entrenamiento donde un valor erróneo contamina el corpus; el modelo marca como `null` los campos dudosos para revisión manual.
- Despliegue on-premise en hardware moderado: con 24 GB de VRAM en BF16 cabe en una GPU de gama profesional y se sirve con vLLM como servidor compatible con OpenAI, lo que permite integrarlo en infraestructura interna sin depender de APIs externas.
- Auditoría de calidad de datos: el modelo puede ejecutarse sobre un lote de registros para estimar qué fracción de campos son fiables y cuáles requieren intervención humana, con una curva de cobertura frente a presupuesto de error.

## Benchmarks y rendimiento

Evaluación zero-shot sobre 540 items de texto, temperatura 0,7, presupuesto de 8192 tokens (no 384, porque las trazas de razonamiento consumían el presupuesto):

| Modelo | cov@1% | Error silencioso |
|---|---|---|
| Archivist (8B, entrenado) | 0,996904 | 0,003865 |
| Ministral-3-8B base | 0,002064 | 0,098315 |
| Mistral Medium 3.5 | 0,080495 | 0,072374 |
| GLM 5.3 | 0,023220 | 0,032437 |
| Mistral Large 4 | 0,001548 | 0,039263 |
| Qwen 3.5 122B | 0,004644 | 0,056809 |

Evaluación oficial de cinco fuentes: 0,703117 frente a 0,000164 del base. Conjunto held-out disjunto: 0,728478 (cota inferior conservadora 0,683598). A un presupuesto del 5%, GLM 5.3, Qwen 3.5 y Mistral Large 4 alcanzan 0,93 a 0,99.

Comprobaciones externas (A100 80GB):

| Comprobación | Archivist | Base 8B |
|---|---|---|
| SROIE test, 361 recibos limpios, field-F1 | 0,806945 | 0,518000 |
| MMLU-200 + ARC-200, zero-shot | 0,785 | 0,780 |

## Requisitos de hardware

- VRAM: 24 GB sostienen el modelo base más el adaptador en BF16.
- GPU recomendadas: A100 80GB (usada en las comprobaciones externas), H100, o cualquier GPU con al menos 24 GB (RTX 4090, A6000, L40S).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16; en GPUs con menos VRAM sería necesaria cuantización del base, no documentada en la información disponible.
- Despliegue con vLLM: `vllm serve mistralai/Ministral-3-8B-Instruct-2512-BF16 --enable-lora --lora-modules archivist=massaindustries/archivist-ministral3-8b --max-lora-rank 32`. Es obligatorio `--max-lora-rank 32` porque vLLM usa 16 por defecto y rechaza el adaptador.
- Despliegue con Transformers + PEFT: `AutoModelForImageTextToText` y `PeftModel`, que es lo que usa el arnés de evaluación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | cov@1% (misma eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archivist (este) | 8,4B + 0,4B | no disponible | 0,996904 | no disponible | Hugging Face (adaptador PEFT) |
| Ministral-3-8B base | 8,4B + 0,4B | no disponible | 0,002064 | no disponible | Hugging Face |
| Mistral Medium 3.5 | no disponible | no disponible | 0,080495 | no disponible | API |
| Qwen 3.5 122B | 122B | no disponible | 0,004644 | no disponible | Hugging Face |

La comparación relevante no es de tamaño sino de comportamiento: el adaptador supera en cobertura al 1% de error silencioso a modelos generales mucho mayores, porque estos no calibran su confianza para esa tarea.

## Limitaciones y advertencias

- No es un modelo independiente: requiere cargar el base `mistralai/Ministral-3-8B-Instruct-2512-BF16` (unos 17 GB en BF16) y adjuntar el adaptador.
- El 99,7% de cobertura se refiere a la distribución de corrupción del entrenamiento, no a precisión OCR.
- Fuera de su distribución la confianza deja de separar aciertos de errores: sobre recibos limpios (SROIE) el 10% de los compromisos son erróneos.
- A un presupuesto de error del 0,1% la cobertura cae a 0,36, porque su confianza deja de discriminar.
- Las curvas de cobertura frente a presupuesto son acantilados, no pendientes: el modelo emite confianza en niveles gruesos.
- Licencia no especificada: verificar condiciones de uso comercial antes de desplegar en producción.
- Idiomas soportados no documentados.
- Riesgo de alucinación en campos fuera de la distribución de entrenamiento; el diseño mitiga el falso éxito mediante abstención, pero no lo elimina.
- Sesgos conocidos: no disponible.
- El contrato de salida JSON es específico del adaptador; si el adaptador no se aplica correctamente, el base no responde en ese formato (útil como prueba de humo).

## Enlaces

- Hugging Face: https://huggingface.co/massaindustries/custode-mixed-ministral3-8b-lora-cal3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de artefactos externos citado en la model card: `custode/artifacts/external/` (no se proporciona URL directa)
- Fork de la submission con predicciones y código de scoring: no disponible como URL
- Paper, blog o demo: no disponible
