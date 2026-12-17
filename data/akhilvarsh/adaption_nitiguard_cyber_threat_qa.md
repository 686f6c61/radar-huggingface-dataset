# akhilvarsh/adaption_nitiguard_cyber_threat_qa

## Resumen

`adaption_nitiguard_cyber_threat_qa` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `Qwen/Qwen3-4B-Base`, un transformer denso de 4.000 millones de parámetros desarrollado por Alibaba Qwen. El adaptador lo publica el usuario `akhilvarsh` y ha sido generado mediante AutoScientist de Adaption Labs con ajuste supervisado (SFT) sobre el conjunto de datos `nitiguard_cyber_threat_qa`, orientado a preguntas y respuestas sobre amenazas de ciberseguridad y gobernanza.

El adaptador no modifica la arquitectura del modelo base: se aplica como pesos LoRA de rango 64 sobre los módulos de proyección de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizó en precisión mixta BF16 con pesos maestros FP32, y el adaptador se guarda en FP32 sin cuantizar, con un tamaño de repositorio de 0,5 GB.

Su relevancia es limitada pero específica: es un ejemplo de adaptación de bajo coste de un modelo base abierto de 4B a un dominio vertical (gobernanza y ciberseguridad), con una tasa de victoria declarada del 85 % frente al modelo base en el dominio de gobernanza. No obstante, el repositorio no incluye información sobre idiomas, benchmarks estándar ni detalles de la licencia más allá de "other".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Base) con adaptador LoRA (PEFT) |
| Parámetros totales | 4B en el modelo base; el adaptador LoRA tiene rango 64 (tamaño exacto del adaptador no disponible) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones habituales de Qwen3-4B (no especificadas en la ficha) |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer denso de 4B parámetros. El entrenamiento es un SFT con LoRA de rango 64, alpha 128 y dropout 0,1 sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Los hiperparámetros registrados incluyen 4 épocas, batch size 8, learning rate 1,8e-4, scheduler cosine con 0,5 ciclos, warmup ratio 0,1, weight decay 0,05, max grad norm 0,3 y `train_on_inputs` desactivado. El entrenamiento se ejecutó en BF16 con pesos maestros FP32, y el adaptador se exporta directamente desde esos pesos maestros en FP32.

Los datos de entrenamiento consisten en 19.573 filas en formato chat con la siguiente distribución por dominio: gobernanza (96 %), recursos humanos (2 %), tecnología (1 %), código (1 %) y ciencia (1 %). La evaluación se realizó sobre un conjunto de test retenido en distribución y sobre un conjunto más amplio específico de dominio para medir generalización. No se documenta el número de tokens de entrenamiento, la composición del dataset original ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas en formato conversacional (chat), gracias al formato de datos de entrenamiento.
- Especialización en preguntas y respuestas sobre amenazas de ciberseguridad y gobernanza, con énfasis en el dominio de gobernanza (96 % de los datos).
- Razonamiento y conocimiento general heredados del modelo base Qwen3-4B-Base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base y no se documenta en la ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente interno de ciberseguridad para equipos de gobernanza: el adaptador responde preguntas sobre políticas, controles y amenazas en el dominio de gobernanza, donde el autor reporta un 85 % de tasa de victoria frente al modelo base. Es adecuado porque el ajuste se concentra precisamente en ese dominio.
- Clasificación y triaje de consultas de seguridad en un helpdesk: el modelo puede atender preguntas en formato chat sobre incidentes y controles, integrándose en un pipeline de atención interna con el modelo base Qwen3-4B como respaldo.
- Generación de documentación de cumplimiento: dado el peso del dominio de gobernanza en los datos, el adaptador puede redactar borradores de políticas y procedimientos que luego revisa un analista humano.
- Formación y concienciación en seguridad: el modelo puede generar explicaciones y preguntas de evaluación sobre amenazas para materiales de formación interna, siempre con revisión humana.
- Prototipado rápido de asistentes verticales: al ser un adaptador LoRA de 0,5 GB sobre un base de 4B, permite desplegar un asistente especializado sin reentrenar el modelo completo, lo que reduce coste de almacenamiento y de iteración.
- Investigación sobre adaptación de bajo coste: el repositorio documenta la configuración completa de AutoScientist y los hiperparámetros, por lo que sirve como referencia reproducible para experimentos de SFT con LoRA en dominios verticales.

## Benchmarks y rendimiento

| Dominio | Tasa de victoria frente al modelo base |
|---|---|
| governance | 85 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es la tasa de victoria en el dominio de gobernanza sobre un conjunto de test retenido.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en BF16 requiere aproximadamente 8-9 GB de VRAM; en cuantización de 8 bits, alrededor de 5 GB; en 4 bits, alrededor de 3 GB. El adaptador LoRA en FP32 añade un tamaño de repositorio de 0,5 GB, aunque tras `merge_and_unload` los pesos quedan integrados en el modelo base.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con el modelo base en BF16; RTX 4090 o RTX 3090 para inferencia en BF16 de un solo usuario; GPUs con 8 GB o más para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con PEFT (el README muestra el uso con `transformers` y `peft`, fusionando el adaptador con `merge_and_unload`). No se documentan configuraciones específicas para vLLM u otros servidores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_nitiguard_cyber_threat_qa (este) | 4B base + LoRA r=64 | No disponible | 85 % win rate en gobernanza frente al base | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4B | No disponible | Modelo base de referencia | No disponible en la ficha | Hugging Face |
| Adaptadores LoRA de dominio similares | Variable | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas de la misma categoría (adaptadores LoRA de dominio sobre modelos de 4B). La única comparación documentada es frente al propio modelo base en el dominio de gobernanza.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado con un 96 % de datos de gobernanza, el adaptador puede degradar el rendimiento en otros dominios respecto al modelo base.
- Riesgo de alucinación: no se documenta evaluación de alucinación; el modelo base Qwen3-4B-Base puede generar contenido incorrecto y el adaptador no incorpora mecanismos de verificación.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha; no se debe asumir cobertura multilingüe.
- Restricciones de licencia: la licencia es "other" y no se detallan sus términos; es imprescindible revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y no incluye benchmarks estándar ni evaluación de robustez; la única métrica es una tasa de victoria del 85 % en un dominio, lo que no garantiza calidad en producción.
- El adaptador se guarda en FP32, lo que aumenta el tamaño del repositorio (0,5 GB) frente a adaptadores cuantizados; conviene fusionarlo con el modelo base (`merge_and_unload`) para reducir latencia en inferencia.
- No se documenta si el modelo base Qwen3-4B-Base soporta tool calling o agentes; cualquier capacidad de ese tipo depende del base y no está verificada en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/akhilvarsh/adaption_nitiguard_cyber_threat_qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
- Dataset `nitiguard_cyber_threat_qa`: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
