# jaian/qwen3-1.7b-sft

## Resumen

`jaian/qwen3-1.7b-sft` es un ajuste fino por supervisión (SFT) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario jaian en Hugging Face. El modelo se entrenó con la librería TRL (versión 1.20.0) sobre hardware `a100-large` de Hugging Face Jobs y está etiquetado como parte de un curso de agentes de entrenamiento (`training-agents-course`). Se distribuye en formato transformers/safetensors con 1.720.574.976 parámetros totales y un tamaño de repositorio de 6,9 GB.

El problema que resuelve es el de disponer de una variante conversacional de Qwen3-1.7B afinada para seguir instrucciones y mantener diálogos multi-turno mediante el formato de chat de Qwen3. Al estar construido sobre un modelo de 1,7 mil millones de parámetros, es relevante para escenarios con recursos de cómputo limitados, despliegue en GPU de consumo o entornos de prototipado rápido donde no se requiere un modelo de gran escala.

La información pública disponible es escasa: la model card no detalla el dataset de entrenamiento, los hiperparámetros, el número de tokens vistos ni los resultados de evaluación. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de un artefacto experimental o de curso más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B; detalles internos no disponibles en la model card) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponibles en la model card; el repositorio contiene pesos safetensors en precision completa |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | No disponible (la model card muestra un campo `licence: license` sin especificar) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-1.7B, un transformer denso de 1,7 mil millones de parámetros. No se dispone en la model card de detalles sobre el número de capas, dimensiones de atención, mecanismos de atención (lineal o completa) ni sobre innovaciones específicas de la arquitectura Qwen3, por lo que esos datos deben consultarse en la ficha del modelo base.

El entrenamiento consistió en un ajuste fino supervisado (SFT) mediante TRL 1.20.0 sobre Transformers 5.25.1, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3, ejecutado en hardware `a100-large` de Hugging Face Jobs. No se especifican el dataset utilizado, el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases adicionales de RLHF o DPO. Tampoco se documentan hiperparámetros (learning rate, epochs, batch size) ni técnicas de regularización.

## Capacidades

- Generación de texto conversacional en formato de chat (el ejemplo de la model card usa una lista de mensajes con rol `user`).
- Ajuste por instrucciones mediante SFT, orientado a seguir indicaciones del usuario.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3-1.7B, aunque no verificadas ni documentadas en esta ficha.
- Soporte multilingüe: no confirmado en la model card; depende de las capacidades del modelo base.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tag `training-agents-course` sugiere un contexto de entrenamiento orientado a agentes, pero no se aportan detalles.
- Modo de razonamiento (etiquetas think): no documentado en esta ficha; depende de la configuración del modelo base Qwen3.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede usarse con `pipeline("text-generation")` para generar respuestas en formato de chat, adecuado para demos y pruebas de concepto en entornos con poca VRAM.
- Experimentos de ajuste fino en cursos y talleres: al estar entrenado con TRL y etiquetado como `training-agents-course`, sirve como ejemplo reproducible de un pipeline SFT completo sobre hardware gestionado (HF Jobs).
- Evaluación comparativa de variantes SFT: útil como punto de partida para medir el efecto del ajuste supervisado frente al modelo base Qwen3-1.7B en tareas de instrucciones.
- Generación de texto en GPU de consumo: con 1,7 mil millones de parámetros, puede ejecutarse en tarjetas como RTX 3060/4060 en cuantización de 4 u 8 bits, para tareas de generación de texto de baja latencia.
- Base para ajustes posteriores (DPO, RLHF): al ser un checkpoint SFT, puede servir como inicialización para etapas adicionales de alineamiento.
- Integración en pipelines de transformers: compatible con `text-generation-inference` y `endpoints_compatible` según los tags del Hub, lo que facilita su despliegue en Hugging Face Inference Endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-6 GB en total según longitud de contexto).
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1 GB para pesos.
- GPU recomendadas: A100 (usada en el entrenamiento), H100, L40S, RTX 4090, RTX 3090.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (tag `text-generation-inference`), Hugging Face Inference Endpoints (tag `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jaian/qwen3-1.7b-sft | 1,72 B | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible en esta ficha (consultar ficha oficial) | Apache 2.0 (según modelo base, no confirmado aquí) | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1,24 B | 128 K (según ficha oficial de Meta) | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Gemma 3 1B | 1 B | 32 K (según ficha oficial de Google) | Gemma Terms of Use | Hugging Face, ampliamente usado |

La comparativa se limita a modelos de escala similar; los datos de contexto y licencia de los alternativos provienen de sus fichas oficiales y deben verificarse. El modelo de jaian no presenta benchmarks públicos que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base Qwen3-1.7B, es probable que presente los sesgos del corpus de entrenamiento original, pero no se aporta información.
- Riesgo de alucinación: no evaluado en la model card; al ser un modelo de 1,7 B parámetros, el riesgo de alucinación es inherentemente mayor que en modelos de mayor escala.
- Limitaciones de contexto o idioma: no documentadas; la ventana de contexto y los idiomas soportados dependen del modelo base y no se detallan aquí.
- Restricciones de licencia para uso comercial: la licencia no está especificada (campo `licence: license` sin valor concreto), por lo que no se puede garantizar el uso comercial sin consultar al autor o al modelo base.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes, sin benchmarks ni documentación de dataset; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- El repositorio ocupa 6,9 GB para 1,72 B parámetros, lo que sugiere que puede contener pesos en múltiples precisiones o checkpoints intermedios; conviene revisar el contenido antes de descargarlo.
- No se documenta el dataset de SFT, lo que impide auditar la composición de los datos de entrenamiento y sus posibles sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaian/qwen3-1.7b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio TRL: https://github.com/huggingface/trl
- Documentación de TRL (citada en la model card): https://github.com/huggingface/trl
