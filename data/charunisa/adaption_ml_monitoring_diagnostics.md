# charunisa/adaption_ml_monitoring_diagnostics

## Resumen

`adaption_ml_monitoring_diagnostics` es un adaptador LoRA (PEFT) entrenado mediante ajuste fino supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, un transformer causal de 2.000 millones de parámetros. Lo publica el usuario `charunisa` en Hugging Face, y el entrenamiento se ha realizado con la plataforma AutoScientist de Adaption Labs, cuyo configurador queda documentado en la model card con el identificador de trabajo y los hiperparámetros completos.

El adaptador está especializado en tareas de diagnóstico y monitorización de machine learning, con un conjunto de datos de 801 filas repartidas entre análisis y visualización de datos (55%) y tecnología (45%). Su relevancia práctica es acotada: no es un modelo generalista, sino un ajuste de nicho para asistentes técnicos que deban razonar sobre métricas, alertas y diagnósticos de sistemas de ML. Al ser un adaptador LoRA de rango 16, el repositorio ocupa solo 0,1 GB y requiere cargar el modelo base para funcionar, lo que reduce costes de almacenamiento y permite fusionar los pesos con `merge_and_unload()` para inferencia.

El adaptador se guarda en FP32 a partir de los pesos maestros, se entrenó en BF16 con precisión mixta y cubre únicamente el idioma inglés. La licencia declarada es "other", sin detalle de términos en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Qwen3.5-2B) + adaptador LoRA |
| Parámetros totales | No disponible (modelo base de 2B; el adaptador LoRA, r=16 sobre 7 módulos, añade una fracción pequeña no cuantificada) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-2B) |
| Tipos de cuantización | El adaptador se guarda en FP32 sin cuantizar; admite cuantización del modelo base (no especificada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un transformer causal de 2B parámetros. El entrenamiento es SFT en formato chat con LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se ejecutaron 5 épocas con batch size máximo, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,06, weight decay 0,01, `max_grad_norm` 1 y `train_on_inputs=false`. El entrenamiento usó precisión mixta BF16 con pesos maestros FP32, y el adaptador se exportó directamente desde esos maestros en FP32.

Los datos de entrenamiento son 801 filas adaptadas con distribución 55% análisis y visualización de datos y 45% tecnología. La model card menciona evaluación sobre un conjunto de test en distribución y otro más amplio de dominio, con gráficas de métricas de entrenamiento y de win rates, pero no se publican cifras numéricas de esas evaluaciones.

## Capacidades

- Generación de texto en inglés con foco en diagnóstico y monitorización de sistemas de ML.
- Razonamiento técnico sobre métricas, alertas y análisis de datos, heredado del ajuste en el dominio de análisis y visualización.
- Conversación multi-turno en formato chat (el entrenamiento usa `data_format: chat`).
- Capacidad de seguir instrucciones en inglés (SFT con `train_on_inputs=false`).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; estas capacidades dependerían del modelo base y no están documentadas para el adaptador.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente de diagnóstico de pipelines de ML: el adaptador puede responder preguntas sobre causas de degradación de métricas, comparación de experimentos y detección de anomalías en series de entrenamiento, gracias al ajuste sobre datos de monitorización.
- Generación de informes de monitorización: a partir de métricas y logs en inglés, el modelo puede redactar resúmenes estructurados de estado de modelos y alertas, integrándose en flujos de observabilidad.
- Soporte interno a equipos de datos: chat multi-turno para interpretar resultados de validación, explicar curvas de pérdida o sugerir comprobaciones, con el modelo base de 2B ejecutándose en hardware modesto.
- Automatización de anotaciones técnicas: clasificación y etiquetado de incidencias de monitorización en inglés, aprovechando el formato chat para instrucciones repetidas.
- Prototipado rápido de asistentes de análisis y visualización: el adaptador se fusiona con el base y se sirve con `pipeline` de Transformers para demos de análisis de datos.
- Evaluación comparativa de adaptadores: al ser un LoRA pequeño y documentado con hiperparámetros, sirve como referencia reproducible para experimentos de SFT con AutoScientist en dominios técnicos.
- Filtrado previo en sistemas de alertas: el modelo puede generar explicaciones breves de alertas antes de escalarlas a un modelo mayor, reduciendo coste en triaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones en un test en distribución y en un test de dominio más amplio, con gráficas de win rates, pero no incluye cifras numéricas comparables con MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en BF16 requiere aproximadamente 4-5 GB de VRAM; en cuantización de 8 bits, alrededor de 2,5-3 GB; en 4 bits, aproximadamente 1,5-2 GB. El adaptador LoRA añade una fracción pequeña.
- GPU recomendadas: cualquier GPU con 6-8 GB o más para BF16; RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100 son suficientes con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en BF16 y en tarjetas de 4 GB con cuantización de 4 bits.
- Opciones de despliegue: Transformers con PEFT (flujo documentado en la model card), fusión con `merge_and_unload()` para servir con vLLM o TGI; llama.cpp u Ollama requieren convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_ml_monitoring_diagnostics (LoRA sobre Qwen3.5-2B) | 2B base + LoRA r=16 | No disponible | Sin cifras publicadas | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible | Según el modelo base | Hugging Face |
| Adaptadores LoRA de nicho comparables | Variable | Depende del base | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad. Frente al modelo base, el adaptador añade especialización en diagnóstico de ML a cambio de un posible deterioro en capacidades generales fuera de dominio, algo habitual en SFT de nicho con 801 filas.

## Limitaciones y advertencias

- Riesgo de alucinación: es un modelo de 2B ajustado con 801 filas; puede generar diagnósticos o explicaciones plausibles pero incorrectas, especialmente fuera del dominio de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; el conjunto de datos es pequeño y de dominio técnico en inglés.
- Limitaciones de idioma: solo inglés; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: la licencia es "other" y no se detallan términos; conviene revisar las condiciones del modelo base Qwen3.5-2B y del adaptador antes de uso comercial.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere cargar Qwen3.5-2B y aplicar los pesos LoRA o fusionarlos.
- Longitud de contexto no documentada: depende del modelo base y no se especifica en la ficha.
- Sin soporte documentado de tool calling, agentes ni multimodalidad; no debe asumirse en producción.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validación independiente.
- Las gráficas de métricas de entrenamiento y win rates no incluyen cifras en el texto, lo que impide verificar cuantitativamente la mejora frente al base.

## Enlaces

- Hugging Face: https://huggingface.co/charunisa/adaption_ml_monitoring_diagnostics
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma de entrenamiento (Adaption): https://adaptionlabs.ai
