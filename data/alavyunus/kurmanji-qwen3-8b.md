# AlavYunus/kurmanji-qwen3-8b

## Resumen

Kurmanji-Qwen3-8B es un adaptador LoRA (PEFT) publicado por el usuario AlavYunus sobre el modelo base Qwen3-8B, en su variante pre-cuantizada a 4 bits de Unsloth (unsloth/Qwen3-8B-unsloth-bnb-4bit). El nombre sugiere un ajuste fino orientado al kurdo kurmanji (kurmandji), aunque la model card no documenta explicitamente el corpus ni el objetivo del entrenamiento. El repositorio contiene unicamente los pesos del adaptador, no el modelo completo, y ocupa 0,8 GB.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con aproximadamente 8.200 millones de parametros y una ventana de contexto nativa de 32.768 tokens (ampliable hasta 131.072 mediante YaRN segun la documentacion de la familia Qwen3). El adaptador se entreno con SFT usando el stack TRL + Unsloth + PEFT, segun las etiquetas del repositorio.

Su relevancia es limitada pero concreta: es un ejemplo de ajuste fino de bajo coste sobre un modelo abierto de 8B para una lengua de bajos recursos como el kurdo kurmanji, un caso de uso habitual en la comunidad de NLP de lenguas minorizadas. La ausencia de documentacion tecnica detallada, de datos de evaluacion y de una model card completa limita seriamente su uso en produccion sin una validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | ~8.200 millones (modelo base Qwen3-8B); el adaptador LoRA ocupa 0,8 GB |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-8B; ampliable a 131.072 con YaRN (segun documentacion del modelo base) |
| Tipos de cuantizacion | El modelo base de referencia esta en bnb-4bit; el adaptador puede fusionarse y recuantizarse en GGUF, AWQ, GPTQ, etc. (no documentado por el autor) |
| Idiomas soportados | en (segun metadatos de Hugging Face); el nombre sugiere kurdo kurmanji, pero no esta documentado |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only denso de la familia Qwen3 de Alibaba, con atencion por cabezas agrupadas (GQA), RoPE y una ventana de contexto nativa de 32.768 tokens. Qwen3-8B incorpora un modo de razonamiento (thinking) que puede activarse o desactivarse mediante etiquetas think, y fue entrenado con un pipeline que incluye preentrenamiento a gran escala, SFT y RL (segun la documentacion publica de Qwen3, no reproducida en este repositorio).

El autor indica en las etiquetas del repositorio que el ajuste se realizo con SFT sobre el modelo base pre-cuantizado de Unsloth, usando TRL y PEFT (version 0.21.2). No se documentan el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros (rango LoRA, alpha, learning rate, epocas) ni si hubo etapas de DPO o RLHF adicionales. La model card es una plantilla sin rellenar, por lo que toda la informacion sobre el proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en el modelo base Qwen3-8B; el adaptador modifica el comportamiento hacia el dominio de ajuste, no documentado.
- Razonamiento multi-paso en el modelo base, con modo thinking activable mediante etiquetas think.
- Generacion de codigo y matematicas heredadas de Qwen3-8B (no verificadas tras el ajuste).
- Soporte de tool calling y function calling en el modelo base Qwen3 (no confirmado en el adaptador).
- Capacidades multilingues del modelo base (Qwen3 cubre decenas de idiomas), aunque los metadatos del repositorio solo declaran "en".
- Presunto soporte de kurdo kurmanji por el nombre del repositorio, sin evidencia documentada ni evaluaciones publicadas.

## Casos de uso

- Investigacion en NLP de lenguas minorizadas: punto de partida para experimentos de ajuste fino sobre kurdo kurmanji, replicando el pipeline Unsloth + TRL + PEFT con otros corpus.
- Generacion de texto en kurmanji para prototipos: traduccion o redaccion asistida en dicha lengua, siempre con validacion humana por la falta de evaluacion publicada.
- Base para nuevos ajustes: al ser un adaptador LoRA, puede combinarse o continuar entrenandose con datasets adicionales sin reentrenar el modelo completo.
- Experimentos academicos de bajo coste: el adaptador de 0,8 GB permite iterar rapidamente en una unica GPU consumer.
- Evaluacion comparativa de tecnicas de ajuste: util para medir el impacto de SFT con Unsloth frente a otros pipelines sobre Qwen3-8B.
- Demostraciones y prototipos de chatbots en kurdo: despliegue ligero fusionando el adaptador con el modelo base cuantizado.
- Fine-tuning especifico de dominio sobre Qwen3-8B: el adaptador sirve como referencia de configuracion PEFT para otros proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones (MMLU, HumanEval, GSM8K ni metricas especificas de kurdo) y el autor no aporta comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en si requiere muy poca memoria adicional; el modelo base Qwen3-8B en bf16 necesita ~16 GB de VRAM, en 8 bits ~9 GB y en 4 bits ~5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio en bf16 con contexto largo; L40S o RTX 6000 Ada como alternativas; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado.
- GPU consumer: si cabe en RTX 4090, RTX 3090, RTX 4080 y, en cuantizacion 4 bits, en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Despliegue: vLLM o TGI para produccion (fusionando el adaptador con el modelo base), llama.cpp u Ollama para cuantizacion GGUF, y transformers + PEFT para cargar el adaptador directamente.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kurmanji-Qwen3-8B (este) | ~8,2B + LoRA | 32.768 (131.072 con YaRN) | apache-2.0 | Hugging Face, adaptador PEFT | Sin benchmarks ni model card completa |
| Qwen3-8B (base) | ~8,2B | 32.768 (131.072 con YaRN) | apache-2.0 | Hugging Face, ampliamente desplegado | Documentacion completa y benchmarks publicos |
| Llama 3.1 8B | 8B | 128.000 | Llama 3.1 Community License | Hugging Face, ecosistema amplio | Multilingue, sin ajuste especifico a kurdo |
| Mistral 7B | 7,3B | 32.000 | apache-2.0 | Hugging Face | Alternativa densa de tamano similar |

La comparacion con modelos especificamente ajustados a kurdo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que impide reproducir o validar el ajuste.
- Riesgo alto de alucinacion y de degradacion del rendimiento respecto al modelo base: no se ha publicado ninguna comparacion con Qwen3-8B original.
- Idiomas declarados: solo "en" en los metadatos; el soporte real de kurdo kurmanji no esta verificado.
- Sesgos desconocidos: al no documentarse el corpus de ajuste, no puede evaluarse el sesgo introducido.
- Licencia apache-2.0 en el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base Qwen3-8B (apache-2.0) y las condiciones de Unsloth.
- El repositorio contiene solo el adaptador: es necesario descargar el modelo base y fusionar o cargar con PEFT para usarlo.
- Sin garantias de calidad para produccion: requiere evaluacion propia antes de cualquier despliegue.
- Modelo con muy baja adopcion (122 descargas, 1 like): no hay comunidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/AlavYunus/kurmanji-qwen3-8b
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Familia Qwen3: https://huggingface.co/Qwen/Qwen3-8B
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
