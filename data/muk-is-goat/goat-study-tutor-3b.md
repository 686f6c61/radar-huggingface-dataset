# MUK-IS-GOAT/goat-study-tutor-3b

## Resumen

goat-study-tutor-3b es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario MUK-IS-GOAT y publicado en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit) y se presenta como un tutor de estudio conversacional, aunque la model card no documenta el conjunto de datos de entrenamiento ni el proceso de ajuste más allá de indicar que se usó Unsloth junto con la librería TRL de Hugging Face.

Se trata de un modelo transformer de tipo decoder-only con 3.085.938.688 parámetros totales (aproximadamente 3,09 mil millones), heredando la arquitectura Qwen2 del modelo base. El repositorio ocupa 6,2 GB y contiene pesos en formato safetensors, lo que sugiere que el ajuste se realizó sobre los pesos cuantizados y posteriormente se exportaron a precisión completa o media.

Su relevancia es limitada en el ecosistema actual: cuenta con cero descargas y cero likes en el momento de la consulta, y la documentación es mínima. Resulta útil como ejemplo de flujo de trabajo de ajuste fino con Unsloth, pero no dispone de evaluación publicada ni de garantías de calidad para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (el modelo base de partida era bnb-4bit; el repo publica safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en la arquitectura Qwen2, con atención causal estándar y las innovaciones propias de la familia Qwen2.5 (normalización RMSNorm, activación SwiGLU y atención con query/key/value bias). El modelo base, Qwen2.5-3B-Instruct, fue entrenado por Alibaba con datos multilingües y ajustado con instrucciones, pero la model card de este derivado no detalla la composición del dataset de ajuste ni el número de tokens utilizados.

El ajuste fino se realizó con Unsloth y la librería TRL, según indica el autor, lo que implica un entrenamiento supervisado (SFT) sobre el modelo base cuantizado en 4 bits. No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación adicional. Tampoco se especifican hiperparámetros, duración del entrenamiento ni el corpus empleado para la especialización como "tutor de estudio", lo que impide evaluar la calidad o el alcance real del ajuste.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño de 3B parámetros.
- Generación de código y matemáticas a nivel básico-intermedio (capacidad del modelo base, no verificada tras el ajuste).
- Soporte de conversaciones multi-turno, aunque sin datos publicados sobre la longitud de contexto efectiva tras el ajuste.
- Capacidad multilingüe reducida: la model card declara únicamente inglés, aunque el modelo base Qwen2.5 soporta más idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido (etiquetas think) para este ajuste concreto.

## Casos de uso

- Tutoría académica en inglés: el modelo puede mantener diálogos de refuerzo sobre materias escolares o universitarias, explicando conceptos paso a paso, aunque su utilidad depende de la calidad del ajuste, no verificada.
- Asistente de estudio para repaso de exámenes: generación de preguntas de práctica y resúmenes de apuntes en inglés, aprovechando la naturaleza conversacional del modelo base.
- Prototipado rápido de chatbots educativos: su tamaño de 3B parámetros permite desplegarlo en hardware modesto para validar ideas antes de invertir en modelos mayores.
- Experimentación con flujos de ajuste fino: sirve como referencia para desarrolladores que quieran replicar un pipeline con Unsloth y TRL sobre un modelo cuantizado.
- Generación de explicaciones simplificadas: reformulación de textos técnicos en lenguaje más accesible para estudiantes, siempre en inglés.
- Base para nuevos ajustes: al estar bajo licencia Apache 2.0, puede utilizarse como punto de partida para especializaciones adicionales en dominios educativos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en fp16 (3,09B parámetros × 2 bytes), y alrededor de 2-3 GB en cuantización de 4 bits.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para fp16; A100 o H100 si se busca alto throughput en producción.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más de VRAM usando cuantización de 4 u 8 bits; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversión a GGUF).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| goat-study-tutor-3b | 3,09B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face (ampliamente usado) |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

El modelo de referencia directa es Qwen2.5-3B-Instruct, del que deriva: comparte arquitectura y tamaño, pero el original cuenta con documentación completa, evaluación publicada y una comunidad amplia. Frente a Llama-3.2-3B-Instruct y Phi-3.5-mini-instruct, este ajuste no ofrece ventajas verificables en contexto ni en rendimiento, y su licencia Apache 2.0 es más permisiva que la de Llama 3.2.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: no hay benchmarks que respalden la calidad del ajuste como tutor de estudio.
- Model card mínima: no se documenta el dataset de entrenamiento, los hiperparámetros ni el proceso de evaluación, lo que impide auditar el modelo.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento complejo o matemáticas.
- Sesgos: no documentados; el modelo hereda los sesgos del corpus de Qwen2.5 y del dataset de ajuste, que se desconoce.
- Limitación de idioma: declarado únicamente en inglés, lo que restringe su uso en castellano u otros idiomas.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, no hay garantía de que el ajuste preserve esa ventana.
- Cero adopción: sin descargas ni validación por parte de la comunidad, no es recomendable para producción sin una evaluación propia exhaustiva.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MUK-IS-GOAT/goat-study-tutor-3b
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
