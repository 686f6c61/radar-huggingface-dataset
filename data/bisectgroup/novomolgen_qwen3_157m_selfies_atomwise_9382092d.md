# bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_9382092d

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado por bisectgroup, especializado en generación de moléculas representadas en formato SELFIES. El checkpoint aquí descrito, `NovoMolGen_qwen3_157m_selfies_atomwise_9382092d`, emplea una arquitectura Qwen3 con 161,8 millones de parámetros totales y está entrenado bajo parameterización muP (maximal-update parameterization) con anchura base `d_base = 384` y anchura efectiva `d_model = 768`. El modelo se distribuye en formato `safetensors` bajo licencia Apache 2.0 y es compatible con la librería `transformers` y con Text Generation Inference.

Su relevancia radica en que aplica un transformer de propósito general (familia Qwen3) al dominio de la química computacional, concretamente a la generación de moléculas válidas mediante SELFIES, un formato de representación molecular que garantiza validez sintáctica por construcción. El checkpoint incluye un mecanismo específico de escalado de logits (`logit_mult = 384 / d_model = 0.5`) que debe aplicarse obligatoriamente al muestrear, lo que lo diferencia de un modelo de texto convencional. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (causal LM) con parameterización muP |
| Parametros totales | 161.814.528 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Factor de escala de logits (logit_mult) | 0.5 (384 / 768) |
| Tamano del repositorio | 6,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer causal estándar para generación de texto, adaptado al dominio químico mediante representaciones SELFIES (Self-Referencing Embedded Strings). La innovación técnica principal es el uso de parameterización muP, que permite transferir hiperparámetros óptimos entre anchuras de modelo y requiere aplicar un multiplicador de logits (`logit_mult = 384 / d_model`) durante la inferencia. En este checkpoint, con `d_model = 768`, el multiplicador es 0,5, de modo que los logits en bruto deben escalarse antes de muestrear para mantener la temperatura efectiva correcta.

La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, ya que las anchuras distintas de 384 producirían una temperatura efectiva incorrecta. El cargador recomendado es `load_novomolgen`, que instala automáticamente el hook de escalado de logits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de moléculas en formato SELFIES mediante modelado de lenguaje autoregresivo.
- Generación de texto de dominio químico (el modelo es un LM causal de la familia Qwen3).
- Compatibilidad con `transformers` y con Text Generation Inference (TGI) y endpoints compatibles.
- Soporte de parameterización muP con escalado de logits automático mediante `load_novomolgen`.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se dispone de información sobre modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Generación de librerías de moléculas candidatas para cribado virtual: el modelo puede muestrear secuencias SELFIES válidas por construcción, lo que reduce el descarte por invalidez sintáctica frente a representaciones SMILES.
- Diseño de moléculas en pipelines de descubrimiento de fármacos: integrado mediante `load_novomolgen`, el modelo puede generar candidatos condicionados por prefijos SELFIES que actúen como sesgos estructurales.
- Filtrado y priorización de espacios químicos: al ser un LM causal, permite calcular verosimilitudes de secuencias SELFIES para puntuar y ordenar moléculas candidatas en un pipeline de selección.
- Experimentación con parameterización muP: el checkpoint sirve como caso de estudio reproducible para validar el escalado de logits y la transferencia de hiperparámetros en modelos de dominio específico.
- Generación aumentada de datasets químicos: el modelo puede producir moléculas sintéticas para aumentar conjuntos de entrenamiento de modelos predictivos de propiedades.
- Prototipado en investigación académica: al ser un modelo de 161,8 M de parámetros con licencia Apache 2.0, es adecuado para experimentos de bajo coste en entornos académicos con GPU de gama media.
- Integración en servicios de generación de texto compatibles con TGI y endpoints, para exponer la generación molecular como API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 650 MB solo para pesos (161,8 M de parámetros), más overhead de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 325 MB para pesos, más overhead.
- VRAM estimada en cuantización de 8 bits: aproximadamente 162 MB para pesos; en 4 bits, aproximadamente 81 MB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, así como en A100, H100, L4 y T4.
- Opciones de despliegue: `transformers` (con `load_novomolgen` para el escalado muP), Text Generation Inference (TGI) y endpoints compatibles. No se dispone de información sobre soporte en llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_selfies_atomwise_9382092d | 161,8 M | No disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generación molecular SELFIES | No disponible | No disponible | No disponible | No disponible |
| Modelos Qwen3 de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa cuantitativa con modelos comparables de generación molecular o de la familia Qwen3 de tamaño similar. La comparativa se limita a los datos del propio checkpoint.

## Limitaciones y advertencias

- Uso obligatorio del escalado muP: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5` produce una temperatura efectiva incorrecta. Debe usarse `load_novomolgen`.
- Riesgo de alucinación: como LM generativo, puede producir secuencias SELFIES sintácticamente válidas pero químicamente inviables o no deseadas; se recomienda validación posterior con herramientas químicas (RDKit, etc.).
- Sesgos conocidos: no se dispone de información sobre sesgos del dataset de entrenamiento ni sobre su composición.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se identifican restricciones adicionales en la información disponible.
- Caveat de producción: el modelo es un checkpoint de preentrenamiento (pretrained), no un modelo ajustado para una tarea concreta; su rendimiento en tareas específicas no está documentado.
- El repositorio ocupa 6,5 GB, muy por encima de lo esperable para 161,8 M de parámetros en safetensors, lo que sugiere la presencia de artefactos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_9382092d
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
