# Jaime369/miu-alma-7b-operativo-v2

## Resumen

`Jaime369/miu-alma-7b-operativo-v2` es un adaptador LoRA publicado por el usuario Jaime369 sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. El repositorio contiene únicamente los pesos del adaptador (0,2 GB en formato safetensors), no un modelo completo, y está etiquetado como resultado de un proceso de ajuste supervisado (SFT) con las librerías PEFT, TRL y Transformers. La model card está sin completar: todos los campos descriptivos aparecen con el marcador `[More Information Needed]`, por lo que no hay información sobre datos de entrenamiento, hiperparámetros, evaluación ni uso previsto.

El interés de esta ficha es limitado pero relevante como caso de estudio: se trata de un adaptador de bajo rango derivado de un modelo de 7.000 millones de parámetros con una ventana de contexto de 131.072 tokens (según las especificaciones públicas de Qwen2.5-7B-Instruct), publicado sin documentación ni métricas. Cualquier evaluación de su calidad real exige cargarlo junto al modelo base y ejecutar pruebas propias.

Al no existir licencia declarada en el repositorio, el uso comercial queda en un limbo jurídico que conviene resolver antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-7B-Instruct (transformer decoder-only con RoPE, GQA y SwiGLU en el modelo base) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-7B-Instruct tiene 7.610 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el modelo base Qwen2.5-7B-Instruct soporta 131.072 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion se aplica al modelo base) |
| Idiomas soportados | No disponibles (el modelo base Qwen2.5 soporta mas de 29 idiomas, incluido el castellano) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.22.0 |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Metodo de ajuste | SFT con TRL |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se inyecta en las capas del modelo base Qwen2.5-7B-Instruct. La arquitectura subyacente del base es un transformer decoder-only con atención por grupos de consultas (GQA), embeddings rotatorios (RoPE) y activaciones SwiGLU, con 28 capas, dimensión oculta de 3.584 y 28 cabezas de atención (4 cabezas KV). El adaptador modifica un subconjunto de matrices de proyección mediante descomposición de rango bajo, lo que explica que el repositorio ocupe solo 0,2 GB frente a los aproximadamente 15 GB en bf16 del modelo completo.

No hay información sobre el conjunto de datos de entrenamiento, el número de tokens, el rango del adaptador, la tasa de aprendizaje, la precisión mixta empleada ni si hubo fases de RLHF o DPO. Las etiquetas del repositorio indican únicamente `lora` y `sft`, y la referencia `arxiv:1910.09700` corresponde al artículo de Lacoste et al. sobre el calculador de impacto medioambiental de ML, no a un paper técnico del modelo. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

Las capacidades reales del adaptador no están documentadas. Las que se pueden atribuir con seguridad son las heredadas del modelo base, siempre que el ajuste SFT no las haya degradado:

- Generación de texto y conversación multi-turno en formato instruct.
- Razonamiento matemático y de sentido común (capacidades del base Qwen2.5-7B-Instruct).
- Generación y edición de código en múltiples lenguajes.
- Soporte de tool calling y function calling en el modelo base.
- Capacidades multilingües (más de 29 idiomas en el base, incluido el castellano).
- Salida estructurada en JSON mediante prompting.
- Capacidad de razonamiento multi-paso y uso como agente (heredada del base).

No se ha verificado que el ajuste SFT conserve estas capacidades ni que añada alguna nueva; la model card no lo indica.

## Casos de uso

- Evaluación comparativa de adaptadores SFT: cargar el adaptador junto a Qwen2.5-7B-Instruct y medir con un conjunto propio si el ajuste mejora la tarea objetivo frente al base sin adaptador. Es el uso más razonable dado que no hay métricas publicadas.
- Prototipado de asistentes conversacionales en castellano: el modelo base Qwen2.5-7B-Instruct mantiene conversaciones multi-turno con 131.072 tokens de contexto; el adaptador puede probarse como capa de especialización de dominio antes de decidir si merece la pena integrarlo.
- Generación de código asistida en entornos de desarrollo: el base soporta tool calling y puede integrarse en pipelines de CI/CD; el adaptador se probaría como ajuste para un estilo de código o un framework concreto.
- Extracción de información estructurada: usar el modelo con prompts de salida JSON para convertir documentos en registros; el contexto largo del base permite procesar contratos o informes extensos.
- Investigación sobre PEFT: el repositorio sirve como ejemplo reproducible de adaptador LoRA entrenado con TRL 0.22.0, útil para estudiar configuraciones de ajuste en modelos de 7B.
- Chatbot de atención al cliente en fase de pruebas internas: el contexto largo del base permite mantener el historial de conversación; conviene validar antes que el adaptador no degrade la coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador añade menos de 1 GB; el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 15 GB en bf16/fp16 y unos 4,5-5 GB en cuantización de 4 bits (GGUF Q4_K_M o AWQ/GPTQ).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bf16 con contexto largo; RTX 4090 24 GB para bf16 con contexto moderado o cuantización de 8 bits.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16 con contexto reducido, y en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) solo con cuantización de 4 bits.
- Despliegue: vLLM y TGI admiten adaptadores LoRA en caliente; llama.cpp y Ollama requieren fusionar el adaptador con el base y convertir a GGUF; Transformers con PEFT es la vía más directa para pruebas.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jaime369/miu-alma-7b-operativo-v2 (adaptador sobre Qwen2.5-7B-Instruct) | 7,6B en el base + adaptador LoRA | 131.072 tokens (base) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct (base sin adaptar) | 7,6B | 131.072 tokens | Apache 2.0 (según el repositorio oficial de Qwen) | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8,0B | 131.072 tokens | Llama 3.1 Community License | Hugging Face |

La comparación de rendimiento no es posible porque el adaptador no publica métricas. Frente a los alternativas, la diferencia clave es la ausencia de licencia declarada y de documentación, lo que lo sitúa por debajo en madurez para producción.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto.
- Sin licencia declarada, el uso comercial es jurídicamente incierto; conviene contactar con el autor o asumir la licencia del modelo base (Apache 2.0 para Qwen2.5) solo si se confirma que el adaptador no impone restricciones adicionales.
- Riesgo de alucinación y de degradación de capacidades del base no evaluado; el ajuste SFT puede haber reducido el rendimiento en tareas distintas a la del entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por la comunidad.
- No se especifica el rango del adaptador ni las capas modificadas, lo que dificulta reproducir el entrenamiento.
- El contexto largo del base (131.072 tokens) no está verificado tras el ajuste; los adaptadores LoRA pueden alterar el comportamiento en ventanas muy largas.
- No hay información sobre el idioma de entrenamiento; si el SFT se hizo solo en un idioma, el multilingüismo del base puede haberse visto afectado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jaime369/miu-alma-7b-operativo-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
