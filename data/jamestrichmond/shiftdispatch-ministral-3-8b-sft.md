# jamestrichmond/shiftdispatch-ministral-3-8b-sft

## Resumen

ShiftDispatch es un checkpoint ajustado mediante supervisión (SFT) sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, publicado por el usuario jamestrichmond en el marco de la competición White Circle Halo (pista `ft-mistral`). El modelo está especializado en una tarea muy concreta: emitir decisiones de despacho de servicio técnico de refrigeración estacionaria en EE. UU., clasificando cada caso como `PERMITTED`, `BLOCKED` o `MATERIALLY_UNCERTAIN` a través de siete familias de restricciones, y devolviendo JSON válido contra un esquema predefinido y sin vallas de código.

La relevancia del modelo no reside en su rendimiento generalista, sino en la demostración de que un ajuste fino ligero (LoRA de rango 16 sobre las 238 proyecciones del modelo de lenguaje, sin tocar el torreón de visión Pixtral) puede transformar un modelo base que falla el 100% de los casos de validación estricta en uno que supera el 91,67% en el split de desarrollo. Es un caso de estudio de post-entrenamiento orientado a salidas estructuradas auditables y de paridad de servicio con vLLM.

Arquitectura Mistral3 multimodal (image-text-to-text) con 8.918.026.240 parámetros totales, licencia Apache 2.0 y pesos en safetensors BF16. El repositorio incluye tanto el checkpoint fusionado como el adaptador PEFT sin fusionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mistral3 (`Mistral3ForConditionalGeneration`), transformer decoder con torreón de visión Pixtral |
| Parámetros totales | 8.918.026.240 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado BF16 + adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `Mistral3ForConditionalGeneration`, un transformer decoder multimodal con 34 capas y una torre de visión Pixtral. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0.0 sobre las 238 proyecciones lineales del modelo de lenguaje (34 capas × 7 proyecciones), dejando intactos los módulos de la torre de visión. El adaptador se fusionó posteriormente en un checkpoint BF16 autónomo mediante `halo run merge-peft-adapters` con `--dtype bf16 --device_map auto --no-trust_remote_code`.

El corpus de entrenamiento consta de 420 conversaciones de decisión contrafactuales deterministas: 140 grupos de incidentes independientes × 3 clases de decisión, con 20 grupos por familia de restricciones. Los 420 casos pasaron el scorer y no se detectaron fugas frente al conjunto de desarrollo (Jaccard máximo de 5-gramas de 0,0315). El entrenamiento se ejecutó en 1× NVIDIA H200 durante 506,27 segundos (8,44 minutos), con 159 pasos de optimizador (3,0 épocas), LR coseno de 1e-4, 16 pasos de calentamiento, batch efectivo de 8 y semilla 17; la pérdida bajó de 0,5907 en el paso 1 a 0,0364 en el paso 155. Se fijó la línea de sistema `current_date: 2026-12-04` para eliminar la deriva de calendario del host en la plantilla de chat de Ministral 3.

## Capacidades

- Generación de decisiones de despacho estructuradas en JSON válido contra esquema, sin vallas de código.
- Clasificación en tres estados (`PERMITTED`, `BLOCKED`, `MATERIALLY_UNCERTAIN`) sobre siete familias de restricciones regulatorias y de política interna.
- Razonamiento basado estrictamente en la evidencia factual, aprobaciones y catálogos de hechos faltantes proporcionados en el caso.
- Salida de solo recomendación con `execution_status: "NOT_EXECUTED"` (no muta agendas ni sistemas en vivo).
- Capacidad multimodal heredada del modelo base (torreón Pixtral), aunque el ajuste LoRA es solo de texto y no se evaluó visión.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; el alcance declarado es el mercado estadounidense.

## Casos de uso

- Despacho de servicio técnico de refrigeración: el modelo recibe un caso con evidencia factual, aprobaciones y hechos faltantes, y emite una recomendación auditable con estado `PERMITTED`, `BLOCKED` o `MATERIALLY_UNCERTAIN`, adecuada para revisión humana antes de ejecutar.
- Cumplimiento de la Sección 608 de la EPA: clasifica solicitudes de servicio según las restricciones federales de refrigerantes estacionarios y bloquea las que no cumplen, dejando traza del motivo en el JSON de salida.
- Auditoría de decisiones: al producir JSON conforme a esquema y sin texto libre alrededor, las salidas se pueden registrar, validar automáticamente y comparar contra el catálogo de hechos del caso.
- Generación de contraejemplos para validación: el corpus de entrenamiento contrafactual (tres clases por incidente) sirve para construir suites de prueba que verifiquen que el sistema distingue correctamente entre permitido, bloqueado e incierto.
- Integración en pipelines de back-office: el checkpoint fusionado se sirve con vLLM 0.32.0 en bfloat16 con paridad validada frente a la referencia PyTorch (diferencia máxima de logits de 0,0625 frente a tolerancia de 0,25), lo que permite desplegarlo en un servicio de recomendación de baja latencia.
- Detección de información insuficiente: cuando faltan hechos en el caso, el modelo debe responder `MATERIALLY_UNCERTAIN` en lugar de inventar, lo que resulta útil como capa de control en flujos de aprobación.

## Benchmarks y rendimiento

Evaluación en el split de desarrollo (`dev_manifest.json`, 60 casos × semillas 17, 43 y 101, temperatura 0,2):

| Modelo | Casos superados (estricto) | Tasa | Errores JSON/esquema/truncamiento | Decisión, acción y grounding exactos |
|---|---|---|---|---|
| Base `Ministral-3-8B-Instruct-2512-BF16` | 0 / 180 | 0,00% | 180 / 180 | no disponible |
| ShiftDispatch Merged BF16 | 165 / 180 | 91,67% | 0 | 180 / 180 |

Paridad de servicio con vLLM 0.32.0 (T=0, bfloat16): `VLLM_SERVING_PARITY_VALID`, con diferencia absoluta máxima de logits crudos de 0,0625 tanto para el adaptador como para el fusionado frente a una tolerancia de 0,25, e `output_token_ids` idénticos.

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8,92 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100 40/80 GB, H100; el checkpoint BF16 completo requiere al menos 24 GB de VRAM para pesos, por lo que una RTX 4090 de 24 GB queda muy justa y probablemente necesite cuantización.
- Cabe en GPU de consumo solo con cuantización (por ejemplo, GGUF de 4-5 bits), no documentada oficialmente para este checkpoint.
- Despliegue: vLLM 0.32.0 validado con paridad; también es compatible con `transformers` (librería declarada). llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles; el entrenamiento completo de 159 pasos tardó 506,27 segundos en una H200, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShiftDispatch Ministral 3 8B SFT | 8.918.026.240 | no disponible | 91,67% de éxito estricto en dev | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8.918.026.240 | no disponible | 0,00% de éxito estricto en dev | Apache 2.0 | Hugging Face (modelo oficial de Mistral AI) |
| Alternativas generalistas de 7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos en la información proporcionada es frente al modelo base, que falla el 100% de los casos por errores en la etapa JSON. No se dispone de datos de otros modelos especializados en despacho de servicio técnico.

## Limitaciones y advertencias

- Salidas de solo recomendación (`execution_status: "NOT_EXECUTED"`): el modelo no muta agendas ni sistemas en vivo; cualquier ejecución debe hacerla un componente externo tras revisión.
- Alcance regulatorio restringido: cubre la Sección 608 de la EPA federal estadounidense para refrigeración estacionaria junto con paquetes de política interna de empleador explícitamente ficticios; no incluye paquetes regulatorios estatales ni locales.
- Adaptación solo de texto: el LoRA toca las 238 proyecciones del modelo de lenguaje y deja intacta la torre de visión Pixtral; no se documenta ni evalúa el comportamiento multimodal.
- Corpus de entrenamiento pequeño y sintético (420 conversaciones contrafactuales de 140 incidentes), lo que limita la generalización fuera de las siete familias de restricciones cubiertas.
- Dependencia de la línea de sistema `current_date: 2026-12-04`: cambiar la fecha o la plantilla de chat puede alterar el comportamiento, ya que se entrenó y evaluó con esa cadena exacta.
- Riesgo de alucinación en hechos no presentes en el caso: el diseño exige responder `MATERIALLY_UNCERTAIN`, pero no hay evaluación independiente fuera del split de desarrollo del autor.
- Sesgos conocidos: no documentados en la información disponible.
- Tracción nula en Hugging Face (0 descargas, 0 likes) y una sola revisión del autor; no hay validación externa.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre decisiones de cumplimiento regulatorio recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamestrichmond/shiftdispatch-ministral-3-8b-sft
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio del adaptador: https://huggingface.co/jamestrichmond/shiftdispatch-ministral-3-8b-sft/tree/main/adapter
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
