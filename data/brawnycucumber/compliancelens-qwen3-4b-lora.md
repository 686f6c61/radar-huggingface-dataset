# BrawnyCucumber/ComplianceLens-Qwen3-4b-LoRA

## Resumen

ComplianceLens-Qwen3-4b-LoRA es un adaptador LoRA (PEFT) que se aplica sobre el modelo base Qwen/Qwen3-4B-Base. Lo publica el usuario BrawnyCucumber y se ha entrenado mediante SFT con la plataforma AutoScientist de Adaption Labs sobre un subconjunto de 953 filas derivado de un dataset de auditoría de cumplimiento contractual (ComplianceLens), con un fuerte sesgo hacia el dominio corporativo-empresarial (77% de las filas).

El adaptador no es un modelo completo: pesa 0,1 GB y debe cargarse y fusionarse con Qwen3-4B-Base para su uso. Su objetivo declarado es mejorar el rendimiento del modelo base en tareas de cumplimiento y negocio corporativo, con una tasa de victoria reportada del 83% frente al modelo base en el dominio corporate-business sobre un conjunto de test held-out en distribución.

Es relevante como ejemplo de adaptación ligera y barata (LoRA r=16, alpha=32, 3 épocas) de un modelo de 4B a un dominio regulado concreto, publicada junto con su dataset en Hugging Face y Kaggle para permitir reproducibilidad y evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre las proyecciones de atención y MLP |
| Parametros totales | No disponible (adaptador LoRA de 0,1 GB; el modelo base Qwen3-4B-Base tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | Adaptador guardado en FP32 (pesos maestros LoRA); entrenamiento en BF16 mixto; el modelo base puede cuantizarse por separado |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Base, un transformer decoder-only de la familia Qwen3. Los módulos entrenables son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, todas las proyecciones lineales de atención y de la MLP. La configuración LoRA es r=16, alpha=32, dropout=0,05. El entrenamiento se realizó en precisión mixta BF16 con pesos maestros FP32 y el adaptador se guarda directamente desde esos pesos maestros en FP32, sin cuantización.

El entrenamiento fue SFT (supervised fine-tuning) con formato de datos de chat, 3 épocas, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max_grad_norm 1, batch_size "max" y train_on_inputs=false. Se usaron 953 filas adaptadas seleccionadas y filtradas por AutoScientist a partir de un dataset publicado de 1.400 filas. La distribución de dominios es: corporate-business 77%, legal 7%, how-to 2%, governance 2%, technology 2%, personal-finance 2%, writing-editing-communication 2%, code 1%, math 1%, science 1%, academic-education 1%. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés orientada a dominio corporativo y de cumplimiento contractual.
- Respuesta a instrucciones en formato de chat (entrenado con data_format "chat" y train_on_inputs=false).
- Mejora específica en tareas de negocio corporativo: 83% de win rate frente al modelo base en el dominio corporate-business sobre test held-out en distribución.
- Capacidades heredadas del modelo base Qwen3-4B-Base (razonamiento, código, matemáticas, multilingüismo), aunque el adaptador solo se ha entrenado en inglés y en un dominio estrecho.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta el uso de etiquetas think en el adaptador.

## Casos de uso

- Auditoría de contratos y cláusulas: el adaptador está entrenado sobre datos de compliance contractual y puede revisar borradores o resúmenes de contratos para señalar riesgos, obligaciones y puntos de incumplimiento, apoyándose en el sesgo legal (7%) y corporate-business (77%) del dataset.
- Asistencia a equipos de cumplimiento normativo: generación de resúmenes y checklists de gobernanza y políticas internas, aprovechando las categorías governance y legal del entrenamiento.
- Redacción de comunicaciones corporativas: borradores de correos, memorandos y respuestas a partes interesadas con tono y estructura empresarial, gracias a la categoría writing-editing-communication y al predominio corporate-business.
- Preguntas frecuentes de finanzas personales y corporativas: el adaptador cubre personal-finance (2%) y puede responder consultas básicas de presupuesto o políticas de gasto, aunque con cobertura limitada.
- Clasificación y etiquetado de documentos de negocio: usar el modelo fusionado para asignar categorías (legal, governance, tecnología) a fragmentos de texto en pipelines internos de gestión documental.
- Evaluación comparativa de adaptadores: al publicarse junto al dataset y a las métricas de win rate, sirve como referencia para medir el efecto de LoRA r=16 sobre Qwen3-4B-Base en tareas de dominio.
- Prototipado de asistentes internos en inglés: despliegue en entornos de desarrollo con el adaptador fusionado para validar flujos de chat antes de invertir en un fine-tuning completo.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| corporate-business | 83% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la tasa de victoria frente al modelo base en el dominio corporate-business sobre un conjunto de test held-out en distribución; no se detalla el tamaño del conjunto ni el método de evaluación (juez humano o LLM).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP32 ocupa ~0,1 GB; el modelo base Qwen3-4B-Base en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB (estimación basada en el tamaño del modelo base, no en datos publicados del adaptador).
- GPU recomendadas: A100, H100 o L40S para producción con el modelo base en BF16; RTX 4090 (24 GB) suficiente para BF16 con margen; RTX 3090/4080 (16-24 GB) viable en BF16 o 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4 bits del modelo base; en 16 GB o más en BF16.
- Opciones de despliegue: transformers + peft (merge_and_unload, como indica la model card), vLLM y TGI tras fusionar el adaptador; llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComplianceLens-Qwen3-4b-LoRA | Adaptador LoRA sobre 4B | No disponible (heredado de Qwen3-4B-Base) | SFT de dominio corporativo/legal en inglés | other | Hugging Face, Kaggle |
| Qwen/Qwen3-4B-Base | ~4B | No disponible en la información | Modelo base generalista | No disponible en la información | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen3-4B | Adaptador | Depende del base | Fine-tuning de dominio variable | Variable | Hugging Face |

La comparativa se limita al modelo base y a adaptadores LoRA de la misma familia, ya que no se dispone de datos de otros modelos comparables en la información proporcionada. Frente a Qwen3-4B-Base, el adaptador reporta un 83% de win rate en corporate-business; no hay datos de comparación en otros dominios ni con modelos de distinto tamaño.

## Limitaciones y advertencias

- Sesgo de dominio: el 77% de los datos de entrenamiento son corporate-business, por lo que el rendimiento en otros dominios (legal 7%, code 1%, math 1%, science 1%) es marginal y no está respaldado por métricas.
- Solo inglés: el adaptador se ha entrenado únicamente con datos en inglés; no hay evidencia de comportamiento multilingüe.
- Riesgo de alucinación: al ser un modelo de 4B ajustado con SFT sobre 953 filas, puede generar afirmaciones incorrectas en materia legal o de cumplimiento; no debe usarse como sustituto de asesoramiento profesional.
- Licencia "other": las condiciones no están detalladas en la información proporcionada; es necesario revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Dependencia del modelo base: el adaptador no funciona por sí solo; requiere cargar Qwen/Qwen3-4B-Base y fusionar los pesos, lo que añade complejidad al despliegue.
- Evaluación limitada: solo se reporta win rate en un dominio y sin detallar el tamaño del conjunto de test ni el protocolo de evaluación; la generalización fuera de distribución no está cuantificada.
- Dataset pequeño: 953 filas de entrenamiento; el sobreajuste al dominio y al formato de chat es un riesgo real.
- Sin datos de contexto, tool calling ni agentes: no se documenta soporte para flujos multi-paso ni integración con herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrawnyCucumber/ComplianceLens-Qwen3-4b-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset en Hugging Face: https://huggingface.co/datasets/BrawnyCucumber/ComplianceLens-contract-compliance-audit-dataset
- Dataset en Kaggle: https://www.kaggle.com/datasets/prabhakarpalthawath/compliancelens-dataset
- Modelo en Kaggle: https://www.kaggle.com/models/prabhakarpalthawath/compliancelens-qwen3-4b-lora
- Plataforma de entrenamiento: https://adaptionlabs.ai
