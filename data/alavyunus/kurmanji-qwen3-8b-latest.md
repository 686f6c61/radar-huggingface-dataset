# AlavYunus/kurmanji-qwen3-8b-Latest

## Resumen

`AlavYunus/kurmanji-qwen3-8b-Latest` es un ajuste fino (finetune) del modelo Qwen3-8B, publicado por el usuario AlavYunus en Hugging Face. El nombre sugiere un entrenamiento orientado al kurdo kurmanji, aunque la model card no documenta el corpus de entrenamiento ni confirma ese objetivo de forma explícita; de hecho, el campo de idiomas declarado es únicamente `en`. Se distribuye bajo licencia Apache 2.0 y hereda la arquitectura y el tamaño del modelo base Qwen3-8B.

El modelo base es `unsloth/Qwen3-8B-unsloth-bnb-4bit`, una versión del Qwen3-8B de Alibaba cuantizada a 4 bits con bitsandbytes y optimizada por Unsloth para entrenamiento rápido. El finetune se realizó con la librería Unsloth y TRL, y el resultado se publica en formato transformers (safetensors), con compatibilidad declarada para text-generation-inference.

La relevancia práctica es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no incluye resultados de benchmarks ni detalles del dataset, y el tamaño del repo (0,2 GB) es inferior al esperado para un modelo de 8 mil millones de parámetros en safetensors de precisión completa, lo que sugiere pesos parciales o cuantizados. Es un artefacto de investigación personal más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8 mil millones (según el modelo base Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-8B soporta hasta 32 768 tokens nativos, ampliable; no confirmado en este finetune) |
| Tipos de cuantizacion | no disponible (el modelo base se distribuye en bnb-4bit) |
| Idiomas soportados | en (según la model card; el nombre sugiere kurdo kurmanji, no confirmado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-8B: un transformer decoder-only denso con atención por grupos (GQA) y mecanismos de razonamiento con etiquetas think heredados del modelo base. El finetune se realizó sobre la versión `unsloth/Qwen3-8B-unsloth-bnb-4bit`, que es el Qwen3-8B cuantizado a 4 bits con bitsandbytes y adaptado por Unsloth para reducir el uso de memoria durante el entrenamiento.

No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni hiperparámetros del ajuste. La única información técnica es que se usó Unsloth y TRL, y que el entrenamiento fue "2x faster" según el autor. No hay evidencia publicada de evaluación del finetune.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-8B, incluyendo modo de razonamiento con etiquetas think (no confirmado que se preserve tras el finetune).
- Generación de código y matemáticas: capacidades del modelo base, no evaluadas en este finetune.
- Tool calling / function calling: soportado por el modelo base Qwen3; no confirmado en este ajuste.
- Agentes y razonamiento multi-paso: potencialmente soportado por herencia del base; no documentado.
- Multilingüe: la model card declara solo `en`; el nombre sugiere kurdo kurmanji, pero no hay confirmación ni evaluación.
- Capacidades especiales: no documentadas (sin visión, audio ni thinking mode confirmado en este finetune).

## Casos de uso

- Investigación sobre ajuste fino de Qwen3-8B: el modelo sirve como ejemplo reproducible de finetune con Unsloth y TRL sobre un modelo de 8B cuantizado a 4 bits, útil para estudiar pipelines de entrenamiento de bajo coste.
- Experimentación con kurdo kurmanji: si el finetune cumple lo que sugiere el nombre, podría usarse para generación de texto en kurdo kurmanji; sin embargo, no hay evaluación que lo respalde, por lo que solo es adecuado en fase exploratoria.
- Pruebas de compatibilidad con text-generation-inference: el tag `endpoints_compatible` permite desplegarlo en TGI para validar integraciones, aunque sin garantías de calidad.
- Base para nuevos finetunes: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes posteriores en dominios específicos.
- Evaluación comparativa de finetunes comunitarios: útil en estudios que comparan ajustes de Qwen3 publicados por la comunidad frente al modelo original.
- Docencia y demostraciones: para ilustrar el flujo completo de publicación de un finetune en Hugging Face, incluida la generación de model card y pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 8B en FP16 se necesitan aproximadamente 16 GB, y en cuantización 4 bits unos 5-6 GB, pero el repo (0,2 GB) no contiene pesos completos, por lo que no es desplegable tal cual sin el modelo base.
- GPU recomendadas: no disponible; por tamaño del base, una RTX 4090 (24 GB) o A100/H100 serían adecuadas para FP16, y GPUs consumer de 8-12 GB para cuantización 4 bits.
- Cabe en GPU consumer: probablemente sí en cuantización 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB), no confirmado.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), y potencialmente llama.cpp/Ollama si se generan GGUF a partir del base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AlavYunus/kurmanji-qwen3-8b-Latest | 8B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | 8B | 32 768 tokens nativos | Apache 2.0 | Hugging Face, ampliamente usado |
| unsloth/Qwen3-8B-unsloth-bnb-4bit | 8B (4-bit) | 32 768 tokens nativos | Apache 2.0 | Hugging Face, orientado a entrenamiento |
| Llama 3.1 8B | 8B | 128 000 tokens | Llama 3.1 Community License | Hugging Face, muy usado |

El finetune no aporta datos de rendimiento que permitan compararlo cuantitativamente con el base ni con alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, métricas ni ejemplos de salida que permitan validar la calidad del finetune.
- Idiomas declarados solo `en`: si el objetivo era kurdo kurmanji, la model card no lo confirma ni lo evalúa.
- Tamaño del repo anómalo (0,2 GB): no contiene pesos completos de un modelo de 8B, por lo que no es directamente desplegable sin el modelo base.
- Riesgo de alucinación: heredado del modelo base, sin mitigaciones documentadas.
- Sesgos: no documentados; se heredan los del corpus de Qwen3 y del dataset de finetune, que no se describe.
- Licencia Apache 2.0: permite uso comercial, pero al ser un finetune comunitario sin evaluación, no se recomienda en producción.
- Sin soporte ni mantenimiento: 0 descargas, 0 likes y sin documentación de contacto o issues.
- Fecha de creación futura (2026-12-02): posible metadato erróneo o repositorio de prueba; conviene verificar la integridad antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AlavYunus/kurmanji-qwen3-8b-Latest
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Qwen3-8B original: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
