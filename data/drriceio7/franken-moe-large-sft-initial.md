# DrRiceIO7/Franken-MoE-Large-SFT-Initial

## Resumen

Franken-MoE-Large-SFT-Initial es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el usuario DrRiceIO7, derivado del modelo denso Qwen/Qwen3-0.6B mediante una tecnica de "upcycling": se parte de una base densa preentrenada y se expande su arquitectura a una topologia MoE nativa compatible con la clase oficial `Qwen3MoeForCausalLM`. El resultado es un modelo de 4.560.125.952 parametros totales con solo 860 millones de parametros activos por token, lo que le permite mantener un coste computacional y una velocidad de generacion propios de un modelo de menos de 1B de parametros.

El modelo conserva la estructura del Qwen3-0.6B original (28 capas, dimension oculta de 1024, dimension intermedia de 3072 y vocabulario de 151.936 tokens) y anade 16 expertos enrutados con activacion top-2 por token y probabilidades top-k normalizadas. Utiliza atencion Grouped-Query Attention (GQA 16:8) con QK-Norm y una longitud de contexto de 40.960 tokens con RoPE theta de 1.000.000.

Se trata de un modelo en fase inicial de ajuste supervisado (SFT) sobre 250.000 muestras del dataset DrRiceIO7/combined-instruct-sft. El propio autor advierte de que el reentrenamiento es parcial: el modelo presenta menos bucles y mayor coherencia que versiones previas, pero sigue en evaluacion y entrenamiento. Es relevante como experimento abierto de upcycling MoE sobre una base pequena, con licencia Apache 2.0 y compatibilidad declarada con transformers, vLLM, llama.cpp, Ollama y Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3MoeForCausalLM), 28 capas, hidden dim 1024, intermediate dim 3072 |
| Parametros totales | 4.560.125.952 (4,56B) |
| Parametros activos | 860M por token |
| Longitud de contexto | 40.960 tokens (RoPE theta = 1.000.000) |
| Tipos de cuantizacion | no disponible (compatible con conversion a GGUF mediante `convert_hf_to_gguf.py`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso preentrenado sobre 18 billones de tokens, y lo transforma en una arquitectura MoE nativa. La topologia emplea 16 expertos enrutados con activacion top-2 por token (`num_experts_per_tok=2`) y normalizacion de las probabilidades top-k (`norm_topk_prob=True`). Los pesos se almacenan en el formato oficial de tensores 3D fusionados (`gate_up_proj` y `down_proj`) sin expertos compartidos heredados de versiones anteriores. La atencion es Grouped-Query Attention con proporcion 16:8 y QK-Norm (`q_norm`, `k_norm`).

El ajuste supervisado se ha realizado sobre 250.000 muestras del dataset DrRiceIO7/combined-instruct-sft. El autor indica explicitamente que el reentrenamiento es parcial y que el modelo continua en evaluacion y entrenamiento posterior. No se detalla en la informacion disponible la composicion exacta del dataset, el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat basado en etiquetas `im_start` e `im_end`.
- Razonamiento y generacion de texto general heredados de la base Qwen3-0.6B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia eficiente: 860M parametros activos por token, con coste computacional de un modelo sub-1B.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno con contexto de hasta 40.960 tokens, adecuado para experimentacion en entornos de investigacion con recursos limitados.
- Investigacion sobre arquitecturas MoE: sirve como banco de pruebas para estudiar el efecto del upcycling denso-a-MoE sobre una base pequena y comparar el rendimiento de 860M parametros activos frente al modelo denso original.
- Despliegue en hardware de consumo: al activar solo 860M parametros por token, puede ejecutarse en GPUs consumer mediante cuantizacion GGUF y llama.cpp u Ollama, lo que facilita pruebas locales.
- Generacion de texto por lotes en pipelines de bajo coste: su reducido coste computacional por token permite procesar volumenes moderados de texto en entornos con presupuesto de GPU ajustado.
- Fine-tuning adicional con Unsloth: la model card declara compatibilidad total con notebooks de Unsloth y Colab, lo que permite continuar el SFT sobre dominios especificos partiendo de este checkpoint.
- Evaluacion comparativa de tecnicas de merge y upcycling: util para investigadores que quieran reproducir o contrastar el proceso de expansion de un modelo denso a MoE con la clase oficial de Qwen3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 10-12 GB para contextos moderados.
- VRAM estimada con cuantizacion de 8 bits: en torno a 4,6 GB para pesos; con 4 bits, en torno a 2,3-3 GB, aunque la model card no confirma cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia en precision completa; RTX 4090 (24 GB) para inferencia en bf16 sin problemas.
- GPU consumer: cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantizacion, en GPUs de 8-12 GB como RTX 3060 Ti o RTX 4060 Ti.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM, SGLang, llama.cpp (via `convert_hf_to_gguf.py`), Ollama y Unsloth.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor afirma que la velocidad de generacion corresponde a un modelo de menos de 1B de parametros.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Franken-MoE-Large-SFT-Initial | 4,56B | 860M | 40.960 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base densa) | 0,6B | 0,6B (denso) | 32.768 (segun Qwen3) | Apache 2.0 | Hugging Face |
| Modelos MoE de referencia de ~4-5B totales con ~1B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas MoE de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia documentado es el modelo base denso Qwen3-0.6B, del que este modelo hereda arquitectura y tokenizador pero al que supera en parametros totales (4,56B frente a 0,6B) manteniendo un coste de activacion cercano.

## Limitaciones y advertencias

- Entrenamiento parcial: el autor advierte de que el modelo solo ha sido reentrenado parcialmente y continua en evaluacion; puede presentar incoherencias, repeticiones o degradacion en tareas complejas.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3-0.6B y de un dataset SFT propio, puede heredar sesgos de ambas fuentes.
- Riesgo de alucinacion: elevado en un modelo de este tamano y con SFT limitado; no se han publicado evaluaciones de fidelidad factual.
- Limitacion de idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3-0.6B tambien es Apache 2.0, por lo que no se anaden restricciones conocidas.
- Madurez para produccion: baja; se trata de un checkpoint inicial ("Initial") de un experimento de investigacion, sin benchmarks publicados ni garantias de estabilidad.
- Compatibilidad: aunque la model card declara compatibilidad con multiples frameworks, no se aportan pruebas de que la conversion a GGUF o el despliegue en vLLM se hayan validado en este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DrRiceIO7/Franken-MoE-Large-SFT-Initial
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de SFT: https://huggingface.co/datasets/DrRiceIO7/combined-instruct-sft
- Repositorio de Unsloth (mencionado en la model card): https://github.com/unslothai/unsloth
- Script de conversion a GGUF de llama.cpp (mencionado): https://github.com/ggerganov/llama.cpp/blob/master/convert_hf_to_gguf.py
