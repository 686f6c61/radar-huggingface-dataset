# asterisk-69/adaption_indian_sms_scam_classifier

## Resumen

Adaption_indian_sms_scam_classifier es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario asterisk-69 y ha sido generado con la plataforma AutoScientist de Adaption Labs, un servicio que automatiza el entrenamiento de adaptadores sobre modelos preentrenados. Su propósito declarado es la clasificación de mensajes SMS fraudulentos en el contexto indio, aunque la model card no detalla el formato exacto de las etiquetas ni el esquema de salida esperado.

El adaptador tiene un tamaño de repositorio de 0,1 GB, lo que corresponde exclusivamente a los pesos LoRA (no incluye el modelo base de 4B parámetros). Se entrenó durante una única época sobre 6.291 filas de datos adaptados con un fuerte sesgo hacia el dominio de finanzas personales (35%), seguido de legal (16%), gobernanza (13%) y otros dominios con presencia marginal. El rango LoRA es 16 con alpha 32 y dropout 0,05, aplicado a los módulos de proyección q, k, v, o, up, down y gate.

La relevancia de este modelo es limitada y muy específica: se trata de un adaptador de nicho, con cero descargas en el momento de la consulta, licencia "other" sin aclarar y una evaluación muy reducida (un único win rate del 48% frente al modelo base en el dominio general). No es un modelo de propósito general ni compite con alternativas consolidadas; debe evaluarse como un artefacto experimental de un pipeline automatizado de adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; base de 4B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | other (sin especificar términos) |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema estándar de LoRA sobre un transformer decoder-only. Se aplican matrices de baja dimensión (r=16, alpha=32, dropout=0,05) a los módulos de atención (q_proj, k_proj, v_proj, o_proj) y a las proyecciones del MLP (gate_proj, up_proj, down_proj). El entrenamiento se realizó con SFT en formato chat, con una tasa de aprendizaje de 5e-6, scheduler coseno con 0,5 ciclos, warmup del 5%, weight decay de 0,01 y una sola época. Se usó batch size máximo y `train_on_inputs=false`, lo que significa que la pérdida se calcula solo sobre los tokens de respuesta.

Los datos de entrenamiento consisten en 6.291 filas "adaptadas" con una distribución de dominios muy desequilibrada: finanzas personales (35%), otros (16%), legal (16%), gobernanza (13%) y una cola larga de dominios con presencia inferior al 3% cada uno (product-advice, marketing, travel, technology, etc.). No se especifica el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La model card menciona evaluación sobre un conjunto de test retenido in-distribution y un conjunto de test específico de dominio, pero solo reporta un win rate del 48% en el dominio "general" frente al modelo base.

## Capacidades

- Clasificación de mensajes SMS fraudulentos en el contexto indio (propósito declarado en el nombre del adaptador).
- Generación de texto en formato chat, heredada del modelo base Qwen3.5-4B.
- Razonamiento y comprensión de lenguaje natural en inglés, limitado por el modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo se declara inglés; el contexto indio sugiere posible presencia de texto en hindi o transliteraciones, pero no se confirma.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Filtrado de SMS fraudulentos en pasarelas de mensajería: el adaptador puede integrarse en un pipeline que clasifique mensajes entrantes como sospechosos o legítimos antes de mostrarlos al usuario, aprovechando el ajuste específico sobre datos de fraude indio.
- Moderación en aplicaciones de mensajería: uso como segunda capa de detección tras reglas heurísticas, para reducir falsos positivos en mensajes con lenguaje financiero legítimo.
- Investigación sobre detección de fraude: el adaptador sirve como punto de partida reproducible para experimentos de clasificación de spam SMS con Qwen3.5-4B como base.
- Generación de datos sintéticos de fraude: el modelo puede producir ejemplos etiquetados para aumentar datasets de entrenamiento de clasificadores más ligeros.
- Análisis de campañas de phishing: agrupación y etiquetado de mensajes sospechosos en estudios de seguridad, siempre con revisión humana.
- Prototipado rápido en entornos de bajo presupuesto: al ser un adaptador de 0,1 GB sobre un modelo de 4B, puede desplegarse en una GPU consumer y servir como prueba de concepto antes de invertir en un clasificador dedicado.
- Evaluación comparativa de pipelines AutoML: útil para medir la calidad de adaptadores generados automáticamente frente a ajustes manuales.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 48% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado es un win rate del 48% en el dominio general, inferior al 50%, lo que indica que el adaptador no supera de forma consistente al modelo base en esa evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 0,1 GB; el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en FP16, 4-5 GB en cuantización de 8 bits y 2,5-3 GB en 4 bits (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción con el modelo base en FP16; RTX 4090 o RTX 3090 para inferencia en FP16 o cuantizada.
- Cabe en GPU consumer: sí, en RTX 3060 de 12 GB o superiores con cuantización; en RTX 4090 sin cuantizar.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), vLLM o TGI tras fusionar el adaptador con el modelo base (`merge_and_unload`), y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_indian_sms_scam_classifier | Adaptador LoRA sobre 4B | No disponible | other | Hugging Face, 0 descargas | Específico para SMS fraudulento indio |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Según Qwen | Hugging Face | Modelo general; el adaptador no lo supera en la evaluación general (48% win rate) |
| Clasificadores dedicados de spam SMS (p. ej., basados en BERT) | 100-300M | 512 tokens típicamente | Variables | Hugging Face, amplia adopción | Más ligeros y rápidos para clasificación pura, pero sin generación |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El win rate del 48% frente al modelo base en el dominio general sugiere que el adaptador no mejora de forma fiable al modelo original; podría incluso degradar el rendimiento en tareas ajenas al dominio de entrenamiento.
- Sesgo de dominio: el 35% de los datos son de finanzas personales y el 16% de legal, lo que puede sesgar las clasificaciones hacia esos temas y penalizar mensajes de otros dominios.
- Riesgo de alucinación: al ser un modelo generativo, puede producir etiquetas o explicaciones inventadas si se usa fuera de un esquema de clasificación estricto.
- Idioma: solo se declara inglés; aunque el caso de uso sea indio, no se confirma soporte de hindi, tamil u otras lenguas, ni de transliteraciones.
- Licencia "other" sin términos publicados: no se puede garantizar el uso comercial; es necesario contactar con el autor o revisar la licencia del modelo base Qwen3.5-4B.
- Evaluación muy limitada: un único win rate y sin métricas de precisión, recall o F1 para la tarea de clasificación de fraude.
- Cero descargas y un solo like: no hay evidencia de uso en producción ni validación independiente.
- El adaptador debe fusionarse o cargarse junto al modelo base; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-69/adaption_indian_sms_scam_classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento: https://adaptionlabs.ai
