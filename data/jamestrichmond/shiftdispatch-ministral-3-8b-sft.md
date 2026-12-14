# jamestrichmond/shiftdispatch-ministral-3-8b-sft

## Resumen

ShiftDispatch es un modelo derivado de `mistralai/Ministral-3-8B-Instruct-2512-BF16` mediante ajuste fino supervisado (SFT) con LoRA y posterior fusión de pesos, desarrollado por el usuario jamestrichmond para la competición White Circle Halo (pista `ft-mistral`). El modelo está especializado en despacho estructurado de servicios de campo (*field-service dispatch*), con salidas restringidas a recomendaciones de asignación y sin mutación de planificaciones en vivo.

El ajuste se realizó sobre un corpus de 2.100 filas con 420 casos contrafactuales verificados y cuatro variantes superficiales renombradas por grupo, entrenado con LoRA de rango 16 sobre las 238 proyecciones de lenguaje del modelo base (sin tocar los módulos de visión Pixtral). El resultado es un checkpoint multimodal de 8B parámetros con licencia Apache 2.0, orientado a generar salidas estructuradas y verificables en dominios con restricciones regulatorias.

Su relevancia radica en demostrar un caso de uso muy acotado (despacho de refrigeración estacionaria bajo normativa EPA Section 608) donde el ajuste fino con LoRA permite pasar de un 0% de aciertos estrictos en el modelo base a un 64,31% en el conjunto de evaluación retenido, lo que ilustra cómo el SFT dirigido puede especializar modelos generalistas en tareas de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral3ForConditionalGeneration, base Ministral 3 8B Instruct) |
| Parametros totales | no disponible (el autor no publica cifra exacta; el nombre del modelo indica 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado BF16 en 4 shards + adaptador LoRA PEFT sin fusionar en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16` en la revisión fijada `fb3313d27dd71163eb24636a1845883489b542f2`. Sobre esa base se aplicó un ajuste LoRA de rango 16, alpha 32, dropout 0,0, sobre las 238 proyecciones de lenguaje, dejando intactos los módulos de visión Pixtral. El entrenamiento se ejecutó con White Circle Halo (`halo:hopper-1.3.0`) sobre una GPU NVIDIA H200 en la plataforma Modal.

El corpus de la ronda 2 amplía el de la ronda 1 hasta 2.100 filas: 420 casos contrafactuales verificados más cuatro variantes renombradas por grupo familiar, todas revalidadas con el evaluador estricto congelado y sin fugas entre desarrollo y conjunto sellado. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO; el procedimiento descrito es exclusivamente SFT con LoRA.

## Capacidades

- Generación de texto y salidas estructuradas (structured output) para despacho de servicios de campo.
- Clasificación de casos en tres clases: `MATERIALLY_UNCERTAIN`, `BLOCKED` y `PERMITTED`.
- Razonamiento sobre cumplimiento regulatorio (EPA Section 608 para refrigeración estacionaria) combinado con paquetes de políticas de empleador explícitamente ficticios.
- Capacidad multimodal heredada del modelo base (Mistral3ForConditionalGeneration), aunque la torre de visión Pixtral no fue ajustada y el SFT se realizó solo sobre texto.
- Soporte conversacional y de generación de texto según el pipeline declarado (`text-generation`).
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Despacho de técnicos de refrigeración estacionaria: el modelo clasifica solicitudes de servicio en permitidas, bloqueadas o materialmente inciertas según la normativa EPA Section 608 y las políticas del empleador, generando recomendaciones de asignación con `execution_status: "NOT_EXECUTED"` para revisión humana.
- Asistencia a coordinadores de servicio en campo: dado un ticket con datos del cliente, el equipo y la normativa aplicable, el modelo produce una recomendación estructurada y verificable que el coordinador valida antes de ejecutar.
- Auditoría de cumplimiento normativo: el modelo puede usarse para preclasificar casos dudosos y marcar como `MATERIALLY_UNCERTAIN` aquellos que requieren revisión legal, reduciendo el volumen de casos que llegan a un especialista.
- Generación de borradores de respuesta al cliente: a partir de la clasificación y la política aplicable, el modelo redacta una respuesta estructurada que el operador puede revisar y enviar.
- Evaluación de políticas internas: el modelo permite probar cómo distintas variantes de política de empleador (los paquetes ficticios del corpus) afectan a la clasificación de casos, útil para diseñar flujos de aprobación.
- Integración en pipelines de back-office: al emitir salidas estructuradas y no mutar planificaciones en vivo, el modelo encaja en un paso de preprocesado o triaje previo a un sistema de despacho real.
- Investigación sobre SFT dirigido: como checkpoint de referencia para estudiar cómo el ajuste LoRA de rango bajo sobre proyecciones de lenguaje especializa un modelo multimodal en una tarea de cumplimiento concreta.

## Benchmarks y rendimiento

Evaluación con evaluador congelado, temperatura 0,2 y semillas 17, 43 y 101:

| Conjunto | Casos x semillas | Aciertos estrictos | Porcentaje |
|---|---|---|---|
| Held-out (ronda 2) | 240 x 3 = 720 | 463 / 720 | 64,31% |
| Held-out (ronda 1) | 240 x 3 = 720 | 449 / 720 | 62,36% |
| Development gate | 60 x 3 = 180 | 165 / 180 | 91,67% |
| Modelo base | 240 x 3 = 720 | 0 / 720 | 0,00% |

Desglose por clase en held-out (ronda 2): `MATERIALLY_UNCERTAIN` 240/240, `BLOCKED` 122/240, `PERMITTED` 101/240. Recibo de evaluación: `20261213T011600Z-heldout240-round2`, SHA-256 del resumen `77d4e7bef6074bc6bf3cd34344e806c47deba157419c9bed112ad6a04d42f29d`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint se publica en BF16 (4 shards, repositorio de 35,9 GB) y el autor no documenta requisitos de memoria.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; no se documentan GPU recomendadas para inferencia.
- Cabe en GPU de consumo: no disponible (no se documentan cuantizaciones ni requisitos mínimos).
- Opciones de despliegue: compatible con `transformers` y con endpoints (`endpoints_compatible` en los tags); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShiftDispatch Ministral 3 8B SFT (este modelo) | 8B (según nombre) | no disponible | 64,31% estricto en held-out (720 casos) | Apache 2.0 | Hugging Face (73 descargas) |
| Ministral 3 8B Instruct 2512 BF16 (base) | 8B (según nombre) | no disponible | 0,00% estricto en held-out (720 casos) | Apache 2.0 | Hugging Face (modelo base de Mistral AI) |
| Otras variantes de la competición White Circle Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base, donde el ajuste LoRA eleva el acierto estricto de 0% a 64,31%. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las salidas son solo recomendaciones (`execution_status: "NOT_EXECUTED"`) y no mutan planificaciones en vivo; no debe usarse como sistema de ejecución autónoma.
- El alcance regulatorio se limita a EPA Section 608 para refrigeración estacionaria y a paquetes de políticas de empleador explícitamente ficticios; fuera de ese dominio el comportamiento no está caracterizado.
- La adaptación LoRA es solo de texto: la torre de visión Pixtral no fue ajustada, por lo que las capacidades visuales no están especializadas para la tarea.
- El modelo base obtiene 0% en el evaluador estricto, lo que indica que la tarea depende fuertemente del ajuste y no de capacidades generales del modelo; el rendimiento fuera del corpus de entrenamiento puede degradarse.
- El acierto en la clase `BLOCKED` (122/240) y `PERMITTED` (101/240) es notablemente inferior al de `MATERIALLY_UNCERTAIN` (240/240), lo que sugiere un sesgo hacia la clase incierta.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni restricciones de licencia adicionales más allá de Apache 2.0.
- El recuento de parámetros no está verificado por el autor y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene 73 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jamestrichmond/shiftdispatch-ministral-3-8b-sft
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio del adaptador LoRA: https://huggingface.co/jamestrichmond/shiftdispatch-ministral-3-8b-sft/tree/main/adapter
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
