# Ansh2203/api-contract-guardian-model

## Resumen

api-contract-guardian-model es un ajuste fino (fine-tuning) del modelo Llama 3.2 3B Instruct de Meta, publicado por el usuario Ansh2203 en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit) y se ha entrenado con la librería Unsloth junto con TRL de Hugging Face, lo que permite un entrenamiento aproximadamente el doble de rápido que un flujo estándar. El nombre sugiere una especialización en la validación o guardianía de contratos de API, aunque la model card no documenta explícitamente el conjunto de datos ni la tarea concreta.

Se trata de un modelo de generación de texto de tipo transformer decoder-only con 3.212.749.824 parámetros, derivado de la familia Llama 3.2. La información publicada es muy escasa: la model card se limita a indicar el modelo base, la licencia Apache 2.0 y el uso de Unsloth, sin detallar datos de entrenamiento, benchmarks ni capacidades específicas. El repositorio ocupa 19,3 GB y acumula 144 descargas y 1 like en el momento de la consulta.

Su relevancia es limitada y de nicho: se trata de un experimento de ajuste fino comunitario, no de un modelo con documentación rigurosa ni evaluación publicada. Resulta útil como ejemplo de flujo de trabajo con Unsloth sobre Llama 3.2 3B, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 3.2 3B: 128.000 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el base se distribuye en bnb-4bit; el repo contiene safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Llama 3.2 3B Instruct, un transformer decoder-only con atención por grupos (GQA) y RoPE, en su variante cuantizada en 4 bits de Unsloth. El entrenamiento se realizó con Unsloth y TRL, según indica la model card, lo que implica un proceso de fine-tuning supervisado (SFT) sobre el modelo base. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales.

No hay información sobre innovaciones técnicas propias del ajuste, más allá del uso de Unsloth para acelerar el entrenamiento. Tampoco se documenta si se modificó la ventana de contexto, la tokenizadora o la configuración de atención respecto al modelo base. Todo lo relativo a datos y metodología debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento básico y respuesta a instrucciones, con la calidad propia de un modelo de 3B parámetros.
- Posible especialización en validación o revisión de contratos de API, sugerida por el nombre del modelo, aunque no documentada.
- Soporte de tool calling y function calling: no confirmado en la model card; el base Llama 3.2 3B Instruct lo soporta, pero el ajuste podría haberlo alterado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Validación de contratos de API en pipelines de integración continua: el modelo podría revisar esquemas OpenAPI o JSON Schema y señalar inconsistencias, si el ajuste se orientó a esa tarea, aunque no hay evidencia documentada.
- Asistencia a desarrolladores en la revisión de cambios de contrato entre versiones de un servicio, aprovechando su tamaño reducido para ejecución local.
- Generación de borradores de documentación de endpoints a partir de especificaciones, como tarea de texto genérica.
- Prototipado rápido de asistentes conversacionales en inglés sobre hardware de consumo, gracias a sus 3B parámetros.
- Experimentación académica con flujos de fine-tuning de Unsloth y TRL sobre Llama 3.2 3B.
- Filtrado o clasificación de texto en inglés en entornos con recursos limitados, como paso previo a un modelo mayor.
- Base para un segundo ajuste fino específico de dominio, dado su tamaño manejable y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3B parámetros se estima entre 6 y 8 GB en FP16 y entre 2 y 3 GB en cuantización de 4 bits, aunque estas cifras no proceden de la model card.
- GPU recomendadas: no disponible; por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100, pero sin datos de rendimiento publicados.
- Cabe en GPU de consumo: probablemente sí en GPUs con 8 GB o más en cuantización, no confirmado.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta del repo), llama.cpp u Ollama si se generan pesos GGUF, no confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| api-contract-guardian-model | 3.212.749.824 | no disponible | apache-2.0 | Hugging Face |
| Llama 3.2 3B Instruct (base) | 3.210.000.000 aprox. | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente desplegado |
| Qwen2.5 3B Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face |
| Gemma 2 2B Instruct | 2.610.000.000 aprox. | 8.192 tokens | Gemma Terms of Use | Hugging Face |

No hay datos de rendimiento comparativo para el modelo ajustado, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan datos de entrenamiento, evaluación ni tarea objetivo, lo que impide validar su calidad.
- Riesgo de alucinación inherente a un modelo de 3B parámetros, agravado por la falta de evaluación.
- Sesgos heredados del modelo base Llama 3.2 3B, no analizados en el ajuste.
- Soporte limitado al inglés según la etiqueta de idioma.
- Posible degradación de capacidades generales del base tras el fine-tuning, sin datos que lo confirmen o desmientan.
- Licencia Apache 2.0 declarada, pero el modelo base Llama 3.2 se rige por la Llama 3.2 Community License, lo que puede generar ambigüedad legal para uso comercial.
- No recomendado para producción sin una evaluación propia y sin verificar la procedencia del ajuste.
- El repositorio ocupa 19,3 GB, lo que sugiere pesos en precisión completa o múltiples ficheros, no confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/Ansh2203/api-contract-guardian-model
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no disponible en la información proporcionada.
