# AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-LoRA

## Resumen

Qwen4-35B-A3B-GDN-SAPO-LoRA es un adaptador LoRA de tipo PEFT publicado por AntonDziuin sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4. El adaptador no es un modelo independiente: se entrena exclusivamente sobre las 30 capas de atención lineal Gated DeltaNet (GDN) del modelo base, con un total de 25,62 millones de parámetros entrenables (el 0,073 % del núcleo de 35B). El objetivo declarado es mejorar el rendimiento en instrucciones complejas, código y matemáticas mediante RLVR (aprendizaje por refuerzo con recompensa verificable) usando el algoritmo True-SAPO.

El adaptador se distribuye en dos formatos: safetensors PEFT para su uso directo con transformers, PEFT, vLLM o SGLang, y un LoRA en formato GGUF (71,50 MiB) pensado para aplicarse en caliente sobre cualquier cuantización GGUF del modelo base en llama.cpp. Según la model card, el entrenamiento se realizó con SAPO multipartido y muestreo de importancia enmascarado sobre los datasets IF_multi_constraints_upto5, KodCode-Light-RL-10K, MATH-lighteval y GSM8K.

La relevancia del proyecto radica en su enfoque quirúrgico: en lugar de reentrenar todo el modelo, aplica un ajuste de bajo rango sobre las capas de atención lineal, lo que permite obtener mejoras medibles en benchmarks de instrucciones y código con un coste de almacenamiento inferior a 100 MiB y sin necesidad de reempaquetar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con capas de atención lineal Gated DeltaNet; el adaptador solo afecta a las 30 capas GDN |
| Parametros totales | 25,62 M entrenables en el adaptador (0,073 % del núcleo de 35B del modelo base); el modelo base Qwen4-35B-A3B declara 35B en el núcleo y 55,54B activos+PLE según la model card |
| Parametros activos | No aplica al adaptador; el modelo base es MoE (A3B indica 3B activos, dato no confirmado de forma independiente) |
| Longitud de contexto | No disponible en la información proporcionada (la model card usa 32.768 tokens en los ejemplos de llama.cpp y evaluación NIAH a 32K) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (BF16) y GGUF LoRA; se aplica sobre cuantizaciones del base como Q8_0, UD-Q4_K_XL, IQ3_XXS |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 97,77 MiB) y GGUF LoRA (gdn_lora_cycle_10.gguf, 71,50 MiB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango r=32 y alpha=64 que se aplica exclusivamente a las 30 capas de atención lineal Gated DeltaNet del modelo base, lo que corresponde a 150 módulos de Hugging Face y 180 tensores fusionados en el GGUF. El entrenamiento emplea el algoritmo True-SAPO (una variante de RLVR) con SAPO multipartido y muestreo de importancia enmascarado, con valores declarados de mis_keep entre el 99,8 % y el 99,96 % y kl_k3 en torno a 0,008–0,012. Los datos de entrenamiento provienen de allenai/IF_multi_constraints_upto5, KodCode/KodCode-Light-RL-10K, DigitalLearningGmbH/MATH-lighteval y openai/gsm8k, con bloqueo explícito de filas candidatas frente a la lista de tareas de HumanEval+ para evitar contaminación.

La innovación técnica destacable es la exportación exacta a GGUF con reordenación de cabezas V ([16, 2, 128] a [2, 16, 128]) y fusión en bloque diagonal de rango 2r (r=64, alpha=128) para los módulos attn_qkv_gate y ssm_beta_alpha, preservando el escalado alpha/rank = 2,0. Esto permite aplicar el LoRA en caliente sobre cualquier cuantización GGUF del modelo base sin reempaquetar. El repositorio incluye el código de exportación y la suite de reproducción en GitHub.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo "think" (etiquetas think) y modo sin razonamiento.
- Mejora declarada en instrucciones con múltiples restricciones (IFBench) y en generación de código (HumanEval+).
- Razonamiento matemático (entrenado sobre MATH-lighteval y GSM8K).
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card del adaptador).
- Compatibilidad con llama.cpp mediante --lora, con formato de razonamiento deepseek.
- Compatibilidad con transformers >= 5.0.0 (qwen4_moe), PEFT, vLLM y SGLang.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Generación de código en producción: el adaptador mejora HumanEval+ en +2,44 pp sobre el base Q8_0, por lo que puede integrarse en pipelines de CI/CD para autocompletado y generación de tests con llama.cpp o vLLM.
- Asistentes que siguen instrucciones complejas: la mejora en IFBench (strict +2,33 pp en modo think) lo hace adecuado para tareas con múltiples restricciones simultáneas, como generación de informes con formato y longitud fijados.
- Razonamiento matemático asistido: entrenado sobre MATH-lighteval y GSM8K, útil en herramientas de resolución de problemas paso a paso en inglés.
- Despliegue en hardware de consumo: el LoRA GGUF de 71,50 MiB se aplica sobre cuantizaciones del base en llama.cpp, permitiendo usar el modelo mejorado en equipos con 16 GB de VRAM según los repositorios GGUF enlazados.
- Evaluación de modelos y ablaciones: al afectar solo a las capas GDN, sirve para estudiar el impacto de la atención lineal en el rendimiento de razonamiento frente a la atención completa.
- Sustitución en caliente de adaptadores: el formato GGUF permite intercambiar el LoRA sin reempaquetar el modelo base, útil en entornos con múltiples variantes de ajuste.
- Investigación en RLVR: la suite de reproducción y el código de exportación permiten replicar el entrenamiento y comparar algoritmos SAPO frente a otras variantes.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre Q8_0 con 962 prompts canónicos (seed=42, top_p=0,95, top_k=20, min_p=0,0, T=1,0 en modo think y T=0,0 en modo sin razonamiento):

| Modelo | GPQA Diamond (198) | HumanEval+ (164) | IFBench Think Strict / Loose (300) | IFBench No-Think Strict / Loose (300) | Media macro 4 benchmarks | NIAH 32K (60) | Refusal2048 Dual |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B base Q8_0 (35,61 GiB) | 79,80 % | 89,02 % | 39,67 % / 48,67 % | 23,00 % / 28,00 % | 57,87 % | 100,0 % (60/60) | 98,44 % |
| Q8_0 + gdn_lora_cycle_10.gguf (35,68 GiB) | 78,28 % | 91,46 % (+2,44 pp) | 42,00 % / 51,00 % (+2,33 pp) | 23,33 % / 28,67 % (+0,33 pp) | 58,77 % (+0,90 pp) | 100,0 % (60/60) | 99,22 % |

No se han publicado otros resultados de benchmarks en la información disponible. Los datos provienen únicamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa menos de 100 MiB; el requisito real lo marca el modelo base. La model card enlaza variantes GGUF pensadas para 16 GB de VRAM.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del base (35B en el núcleo) se requiere al menos una GPU de 24 GB para cuantizaciones agresivas y A100/H100 para BF16.
- GPU de consumo: viable en RTX 4090 (24 GB) con cuantizaciones IQ3_XXS o UD-Q4_K_XL según los formatos citados; en 16 GB solo con cuantizaciones muy bajas y offload.
- Opciones de despliegue: llama.cpp (llama-server con --lora), transformers + PEFT, vLLM y SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GDN-SAPO-LoRA (este) | 25,62 M entrenables (base 35B núcleo) | No disponible | Apache 2.0 | safetensors + GGUF LoRA | Adaptador sobre capas GDN; mejora declarada en HumanEval+ e IFBench |
| Qwen4-35B-A3B base | 35B núcleo (MoE) | No disponible | Apache 2.0 | safetensors, GGUF | Referencia sin ajuste; mejor GPQA Diamond en la tabla del autor |
| Qwen4-35B-A3B-GDN-SAPO-GGUF (variante del autor) | Base + LoRA fusionado | No disponible | Apache 2.0 | GGUF | Versión empaquetada para 16 GB de VRAM |
| Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF (variante del autor) | Base + LoRA fusionado, abliterated | No disponible | Apache 2.0 | GGUF | Variante sin rechazos, según el nombre |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica las capas GDN; no altera la atención completa ni los expertos del MoE, por lo que su efecto es acotado.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.
- GPQA Diamond empeora ligeramente en el adaptador (79,80 % a 78,28 %), lo que indica un posible intercambio entre razonamiento científico y seguimiento de instrucciones.
- Idioma limitado al inglés según la etiqueta; no se declara soporte de castellano.
- Riesgo de alucinación inherente al modelo base; el adaptador no lo corrige y puede amplificar respuestas seguras en exceso (Refusal2048 sube a 99,22 %).
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones de Qwen/Qwen4-35B-A3B para uso comercial.
- Requiere transformers >= 5.0.0 y el módulo qwen4_moe, lo que puede limitar la compatibilidad con versiones antiguas del ecosistema.
- El LoRA GGUF requiere reordenación exacta de cabezas V; aplicarlo con herramientas no oficiales puede producir resultados incorrectos.
- La fecha de creación del repositorio (2026-12-06) y la denominación "Qwen4" deben tratarse con cautela hasta confirmar la disponibilidad pública del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-LoRA
- Repositorio de código y reproducción: https://github.com/antondziuin/Qwen4-35B-A3B-GDN-SAPO
- Variante GGUF mejorada: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-GGUF
- Variante GGUF abliterated: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset KodCode-Light-RL-10K: https://huggingface.co/datasets/KodCode/KodCode-Light-RL-10K
- Dataset MATH-lighteval: https://huggingface.co/datasets/DigitalLearningGmbH/MATH-lighteval
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
