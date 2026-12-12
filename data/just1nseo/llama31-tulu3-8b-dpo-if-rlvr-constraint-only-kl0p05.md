# just1nseo/llama31-tulu3-8b-dpo-if-rlvr-constraint-only-kl0p05

## Resumen

`llama31-tulu3-8b-dpo-if-rlvr-constraint-only-kl0p05` es un conjunto de checkpoints de ajuste fino publicados por el usuario just1nseo sobre el modelo base `allenai/Llama-3.1-Tulu-3-8B-DPO`. El entrenamiento se ha realizado con GRPO (Group Relative Policy Optimization) mediante la librería verl, aplicando RLVR (Reinforcement Learning with Verifiable Rewards) centrado en el cumplimiento de restricciones de instrucciones, con un coeficiente de divergencia KL de 0,05 respecto al modelo de referencia.

No se trata de un modelo nuevo con arquitectura propia, sino de una colección de instantáneas intermedias del entrenamiento: cada carpeta `global_step_<N>/` contiene un modelo completo en bfloat16 en formato Hugging Face. El repositorio ocupa 128,5 GB, lo que confirma que alberga múltiples pasos del entrenamiento además de los pesos base.

El interés del modelo es acotado y experimental: documenta una receta concreta de RL para mejorar la adherencia a restricciones en instrucciones sobre una base Llama 3.1 de 8B ya alineada. No hay resultados de evaluación publicados, ni licencia declarada, ni datos sobre idiomas soportados más allá de los heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B) |
| Parametros totales | 8 mil millones (aproximado, segun el modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128 000 tokens) |
| Tipos de cuantizacion | no disponible en el repositorio; los pesos publicados son bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato Hugging Face, bfloat16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B, un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de 128 256 entradas, sobre el que AllenAI aplicó su pipeline Tulu 3 (SFT y DPO). Este repositorio parte de la variante DPO de Tulu 3 y aplica un ajuste adicional con GRPO usando verl.

La innovación del entrenamiento es la combinación de RLVR con una recompensa verificable centrada exclusivamente en el cumplimiento de restricciones de instrucciones (de ahí `constraint-only`), con un lote de 1024 y un coeficiente KL de 0,05 frente al modelo de referencia. El nombre del run incluye `nonthink`, lo que sugiere que se ha desactivado el modo de razonamiento extendido (etiquetas think) durante el entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de prompts ni el verificador de recompensas utilizado.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base Llama 3.1 (no confirmados en la model card).
- Seguimiento de instrucciones con restricciones explícitas, objetivo principal del ajuste RLVR.
- Razonamiento multi-paso y respuestas conversacionales, heredados de Tulu 3 DPO.
- Generación de código y matemáticas a nivel de un modelo de 8B alineado (sin datos de evaluación propios).
- Tool calling y function calling: no documentado en la model card; probablemente disponible por herencia del modelo base, pero sin verificación.
- Capacidades de agente: no documentadas.
- Modo de razonamiento extendido: aparentemente desactivado (`nonthink` en el nombre del run).

## Casos de uso

- Investigación en RL para seguimiento de instrucciones: el repositorio permite comparar checkpoints intermedios (`global_step_N`) para estudiar la evolución del cumplimiento de restricciones durante el entrenamiento GRPO.
- Reproducción de recetas con verl: sirve como referencia práctica de configuración de RLVR con recompensa basada en restricciones y KL fijo de 0,05.
- Evaluación de alineación: útil para medir cómo afecta el ajuste RL a la degradación o mejora de capacidades del modelo base Tulu 3 DPO en tareas estándar.
- Generación de texto con restricciones de formato: prompts que exigen longitudes, estructuras o palabras clave concretas, donde el ajuste debería mejorar la adherencia.
- Base para experimentos de destilación o merging: los checkpoints bfloat16 pueden combinarse con el modelo original para analizar el efecto del RL.
- Prototipado de asistentes con instrucciones estrictas en entornos controlados, siempre que se valide antes la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 16 GB de pesos, más KV cache; en la práctica, 20-24 GB para contextos moderados.
- VRAM en cuantización de 8 bits: en torno a 9-10 GB; en 4 bits, unos 5-6 GB (requiere convertir los safetensors a GGUF o AWQ, no incluidos en el repositorio).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento e inferencia a contexto largo; RTX 4090 (24 GB) para inferencia bfloat16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090/4090 en bfloat16 y en GPUs de 8-12 GB si se cuantiza a 4 bits.
- Despliegue: transformers (nativo), vLLM y TGI para serving; llama.cpp u Ollama tras conversión a GGUF; el repositorio requiere indicar el subfolder del checkpoint (`global_step_N`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (paso GRPO) | 8B | no disponible | no disponible | Hugging Face, checkpoints por paso | Ajuste RLVR experimental sin evaluación publicada |
| allenai/Llama-3.1-Tulu-3-8B-DPO | 8B | 128 000 tokens | Llama 3.1 Community License | Hugging Face | Modelo base, con evaluación publicada por AllenAI |
| Meta-Llama-3.1-8B-Instruct | 8B | 128 000 tokens | Llama 3.1 Community License | Hugging Face | Referencia de alineación general de Meta |
| Qwen2.5-7B-Instruct | 7B | 32 768 tokens (128K en variantes Turbo) | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento en código y multilingüe |

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks ni métricas que respalden mejoras frente al modelo base.
- Licencia no declarada: el uso comercial queda condicionado a la licencia del modelo base Llama 3.1, que impone restricciones (límite de 700 millones de usuarios mensuales, atribución, etc.); conviene verificar antes de producción.
- Riesgo de alucinación y sesgos heredados de Llama 3.1 y Tulu 3, no mitigados específicamente en este ajuste.
- El ajuste RLVR con recompensa solo de restricciones puede degradar otras capacidades (calidad de razonamiento, estilo) por sobreoptimización; no hay datos que lo confirmen o descarten.
- Checkpoints intermedios sin garantía de convergencia: el paso `global_step_91` no es necesariamente el mejor; no se indica cuál usar.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Repositorio de 128,5 GB: la descarga completa es costosa; conviene descargar solo el subfolder del paso deseado.
- Modelo de investigación con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/just1nseo/llama31-tulu3-8b-dpo-if-rlvr-constraint-only-kl0p05
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-DPO
- Librería de entrenamiento verl: https://github.com/volcengine/verl
- Llama 3.1 (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
