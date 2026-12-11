# bahaztariq/qwen2.5-1.5b-customer-support-qlora

## Resumen

`bahaztariq/qwen2.5-1.5b-customer-support-qlora` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario bahaztariq en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`) y se ha entrenado mediante QLoRA con las librerías Unsloth y TRL de Hugging Face, según indica la model card. El resultado se distribuye como un checkpoint fusionado en FP16 (16 bits), con 1.543.714.304 parámetros reales según los pesos en safetensors.

El propósito declarado por el nombre del repositorio es el de un asistente especializado en atención al cliente. Sin embargo, la model card no documenta el conjunto de datos de entrenamiento, los hiperparámetros, la duración del entrenamiento ni ninguna evaluación cuantitativa, por lo que no es posible verificar el grado real de especialización ni su calidad frente al modelo base.

Se trata de un modelo de 1.500 millones de parámetros, tamaño que lo hace desplegable en GPUs de consumo, pero con un nivel de documentación muy bajo (0 descargas, 0 likes en el momento de la consulta) y sin benchmarks publicados. Es relevante únicamente como ejemplo de flujo de trabajo QLoRA con Unsloth sobre Qwen2.5, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), fine-tuning QLoRA del instruct base |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | pesos publicados en FP16; el base se entreno desde una version bnb-4bit (QLoRA); no se publican GGUF ni otras variantes |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 1.500 millones de parámetros, heredado del instruct base Qwen2.5-1.5B-Instruct. El ajuste fino se realizó con QLoRA: el modelo base se cargó cuantizado en 4 bits (bnb-4bit) y se entrenaron adaptadores de bajo rango, que posteriormente se fusionaron para exportar el checkpoint final en FP16. El entrenamiento empleó Unsloth (que declara un entrenamiento "2x más rápido") y la librería TRL de Hugging Face.

No se documenta en la model card el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni los hiperparámetros del QLoRA (rango, alpha, learning rate, epochs). Tampoco se especifica si se preservaron las capacidades originales del base ni si se aplicó alguna técnica de preservación de conocimiento para evitar el olvido catastrófico. La única innovación técnica identificable es el propio pipeline QLoRA + Unsloth, no una arquitectura o método novedoso del modelo.

## Capacidades

- Generación de texto conversacional en inglés, heredada del instruct base Qwen2.5-1.5B-Instruct.
- Especialización declarada (no verificada) en dominios de atención al cliente, por el nombre del repositorio y la ausencia de documentación sobre el dataset.
- Razonamiento básico y respuesta a instrucciones propias de un modelo de 1.500 millones de parámetros.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada (el base Qwen2.5 lo soporta, pero no se confirma que se haya conservado tras el fine-tuning).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card; el base Qwen2.5 es multilingüe, pero no se garantiza su preservación.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes de atención al cliente en inglés: el modelo puede generar respuestas conversacionales multi-turno en un dominio declarado de soporte, aunque su contexto efectivo y calidad deben validarse empíricamente antes de usarlo.
- Experimentación con pipelines QLoRA: sirve como referencia de cómo fusionar adaptadores entrenados con Unsloth y TRL y exportar un checkpoint FP16 listo para `transformers`.
- Generación de respuestas de FAQ: para preguntas frecuentes acotadas en inglés, un modelo de 1.5B puede desplegarse con bajo coste en una GPU de consumo y servir respuestas de plantilla.
- Clasificación y enrutado de tickets: con un prompt adecuado, puede etiquetar la intención de un mensaje de cliente, aunque requeriría evaluación previa.
- Entornos de bajo recursos: al caber en GPUs de 8-12 GB en FP16 o menos con cuantización adicional, es apto para demos locales y pruebas offline.
- Base para nuevos fine-tunings: al estar en FP16 y con licencia Apache 2.0, puede reutilizarse como punto de partida para ajustes posteriores con datasets propios de soporte.
- Evaluación comparativa de técnicas de ajuste: útil en investigación para medir el efecto del QLoRA sobre un base instruct pequeño en una tarea vertical concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos (1.543.714.304 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada con cuantización adicional (por ejemplo, 8 bits o 4 bits vía bitsandbytes o GGUF): por debajo de 2 GB para los pesos, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). Para servir en producción con concurrencia, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 8 GB o más.
- Opciones de despliegue: `transformers` (formato nativo), text-generation-inference (tag incluido), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama solo si se convierte previamente a GGUF (no se proporciona).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bahaztariq/qwen2.5-1.5b-customer-support-qlora | 1.543.714.304 | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Fine-tuning QLoRA sin benchmarks ni dataset documentado |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 tokens (documentado en el base) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base instruct, con evaluación publicada y soporte multilingüe |
| Qwen/Qwen2.5-0.5B-Instruct | ~494 millones | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa más ligera para entornos con muy poca VRAM |
| meta-llama/Llama-3.2-1B-Instruct | ~1.240 millones | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Contexto mucho mayor; licencia con restricciones de uso comercial |

La comparación directa más justa es con el propio base Qwen2.5-1.5B-Instruct, que cuenta con documentación y evaluaciones públicas. Este fine-tuning no aporta datos que permitan afirmar una mejora verificable sobre él.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento: no se puede evaluar la calidad, cobertura ni posibles sesgos introducidos.
- Riesgo elevado de olvido catastrófico: el fine-tuning QLoRA sobre un modelo de 1.5B puede degradar capacidades generales del base (razonamiento, código, multilingüismo) sin que se haya documentado ninguna mitigación.
- Riesgo de alucinación: inherente a modelos de este tamaño, especialmente en dominios de atención al cliente donde puede inventar políticas, precios o procedimientos.
- Idiomas: solo se declara inglés; no se garantiza el soporte multilingüe del base.
- Contexto: no se confirma la ventana de 32.768 tokens del base; debe validarse antes de asumirla en producción.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad sobre el comportamiento del modelo recae en el usuario.
- Repositorio sin tracción (0 descargas, 0 likes) y sin issues ni discusiones: no hay evidencia de la comunidad sobre su funcionamiento real.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional de conversión.
- Fecha de creación del repositorio anómala (2026-12-11) según los metadatos, lo que sugiere posibles inconsistencias en el registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bahaztariq/qwen2.5-1.5b-customer-support-qlora
- Modelo base (Unsloth, bnb-4bit): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
