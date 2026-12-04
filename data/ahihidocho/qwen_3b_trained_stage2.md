# ahihidocho/qwen_3b_trained_stage2

## Resumen

`ahihidocho/qwen_3b_trained_stage2` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, desarrollado por el usuario ahihidocho y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) que hereda la arquitectura transformer decoder-only de la familia Qwen2 y el tokenizador y la ventana de contexto del modelo base. El autor lo ha entrenado con la librería Unsloth y TRL de Hugging Face, según indica la propia model card, sin especificar el dataset, el número de tokens ni la metodología de alineación empleada.

El modelo se presenta como un ajuste "stage2", lo que sugiere una segunda fase de entrenamiento sobre el checkpoint base, pero la información publicada no detalla qué datos, objetivos o hiperparámetros se han utilizado en esa fase. No hay métricas de evaluación, benchmarks ni ejemplos de uso en la model card, y el repositorio no registra descargas ni interacciones en el momento de la consulta. Por tanto, su relevancia práctica es limitada hasta que el autor publique documentación adicional o resultados reproducibles.

A nivel técnico, el interés principal reside en que parte de Qwen2.5-3B-Instruct, un modelo base bien documentado, con licencia permisiva y soporte amplio en el ecosistema (transformers, TGI, vLLM, llama.cpp). Cualquier mejora o especialización introducida por el fine-tuning debe evaluarse empíricamente, ya que la model card no aporta evidencia al respecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible en la model card (el modelo base admite cuantizaciones GGUF, AWQ y GPTQ en el ecosistema) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención causal, derivado directamente de Qwen2.5-3B-Instruct. La model card no describe modificaciones arquitectónicas respecto al base: no hay mezcla de expertos, ni atención lineal, ni capas SSM. El tamaño del repositorio (6,2 GB) es coherente con pesos en precisión bf16/fp16 para 3,09 mil millones de parámetros, sin que se indique si se han fusionado adaptadores LoRA o si se distribuyen por separado.

En cuanto al entrenamiento, la única información disponible es que se ha utilizado Unsloth y la librería TRL de Hugging Face, lo que sugiere un ajuste fino supervisado (SFT) o posiblemente DPO/ORPO, pero el autor no especifica la composición del dataset, el número de tokens de entrenamiento, la presencia de RLHF ni las técnicas de alineación aplicadas. Tampoco se documenta si se ha realizado decodificación especulativa, atención con ventana deslizante u otras optimizaciones. La etiqueta "stage2" apunta a una segunda fase de entrenamiento, pero su naturaleza (continuación de preentrenamiento, SFT adicional o ajuste de preferencias) queda sin aclarar.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento de propósito general y respuesta a instrucciones, siempre que el fine-tuning no haya degradado estas capacidades (no verificado).
- Generación de código y matemáticas básicas, presumiblemente conservadas del base, aunque sin evidencia publicada.
- Soporte de tool calling / function calling: el modelo base Qwen2.5-3B-Instruct lo soporta; no se confirma que el fine-tuning lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingües: la model card declara únicamente inglés; el base soporta más idiomas, pero no se garantiza su conservación tras el ajuste.
- Modo "thinking", visión o audio: no disponible.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: el modelo cabe en una GPU de consumo y permite iterar sobre prompts y flujos multi-turno sin infraestructura dedicada, aunque su calidad debe validarse frente al base.
- Experimentación académica con fine-tuning: sirve como punto de partida para estudiar el efecto de una segunda fase de entrenamiento sobre un modelo Qwen2.5-3B-Instruct, comparando respuestas antes y después del ajuste.
- Generación de texto en entornos con recursos limitados: con cuantización a 4 bits (no publicada por el autor, pero factible en el ecosistema) podría ejecutarse en GPUs de 8 GB, útil para demos locales.
- Evaluación comparativa de checkpoints: útil para pipelines de evaluación automática que comparen variantes de Qwen2.5-3B y midan regresiones o mejoras en tareas concretas.
- Base para ajustes posteriores específicos de dominio: al ser un modelo pequeño y con licencia Apache 2.0, puede servir como inicialización para fine-tunings ulteriores en nichos concretos.
- Investigación sobre alineación y seguridad: permite analizar cómo un fine-tuning no documentado afecta a sesgos, rechazos y comportamientos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada con cuantización a 8 bits: en torno a 3,5-4 GB de pesos.
- VRAM estimada con cuantización a 4 bits: en torno a 2-2,5 GB de pesos.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- GPU de consumo: cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), vLLM, llama.cpp y Ollama (estas dos últimas requieren conversión a GGUF, no publicada por el autor).
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ahihidocho/qwen_3b_trained_stage2 | 3,09 B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face, sin descargas registradas |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente utilizado |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, con restricciones de uso |
| google/gemma-2-2b-it | 2,61 B | 8.192 tokens | Gemma Terms of Use | Hugging Face, con restricciones |

El modelo aquí descrito no aporta métricas propias que permitan comparar su rendimiento con las alternativas; la comparación se limita a parámetros, contexto declarado y licencia. Frente al base Qwen2.5-3B-Instruct, la única diferencia documentada es el ajuste adicional, cuyos efectos no se han publicado.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos o la calidad de las respuestas.
- Riesgo de degradación de capacidades del modelo base (olvido catastrófico) tras el fine-tuning, sin evidencia que lo descarte.
- Riesgo de alucinación inherente a modelos de 3 B de parámetros, probablemente no mitigado por el ajuste.
- Idiomas: la model card declara solo inglés; el uso en castellano no está garantizado ni evaluado.
- Contexto: no se especifica en la model card; debe asumirse el del base (32.768 tokens) con cautela.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor no ofrece garantías sobre el origen de los datos de entrenamiento ni sobre posibles reclamaciones de terceros.
- Sin descargas ni validación comunitaria: no hay evidencia externa de su funcionamiento.
- No se han publicado adaptadores, tokenizador modificado ni instrucciones de uso más allá de la referencia a Unsloth.
- Para producción, se recomienda evaluar frente al base Qwen2.5-3B-Instruct antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahihidocho/qwen_3b_trained_stage2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
