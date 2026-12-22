# EZForever/Qwen4-35B-A3B-Uncensored-LoRA-GGUF

## Resumen

EZForever/Qwen4-35B-A3B-Uncensored-LoRA-GGUF es una conversión a formato GGUF de un adaptador LoRA de rango 2 que transforma el modelo base Qwen/Qwen4-35B-A3B en su variante sin censura (uncensored) publicada por OpenUncensored. El adaptador original tiene un tamaño de 138 MB y aplica una edición de rango 2 sobre 78 tensores (52 capas lineales y 26 parámetros de expertos fusionados) para eliminar un subespacio de rechazo de dimensión 2.048 en las capas 8 a 33 con una fuerza de 1,5.

La conversión GGUF se realizó con un fork de llama.cpp que corrige la conversión de tensores MoE 3D de PEFT, ya que el soporte estándar de llama.cpp no maneja correctamente los parámetros de expertos fusionados en LoRA. El repositorio ocupa 0,1 GB y no incluye pesos completos: es únicamente el adaptador cuantizado, por lo que requiere los pesos base de Qwen4-35B-A3B para funcionar.

El modelo resultante es relevante para quienes necesitan una variante sin los mecanismos de rechazo del modelo original manteniendo las capacidades de razonamiento y conocimiento del Qwen4-35B-A3B base, con soporte para visión (pipeline image-text-to-text) y modo de razonamiento configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con Gated DeltaNet y atención dispersa (sparse attention) |
| Parametros totales | 35B (según el nombre del modelo base); no verificado en la información proporcionada |
| Parametros activos | 3B (según el nombre del modelo base); no verificado en la información proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (conversión con precisión F32 según la model card) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA cuantizado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con Gated DeltaNet en las capas de atención lineal y atención dispersa (sparse attention) en las capas de atención estándar. El adaptador LoRA no fue entrenado: es la forma de bajo rango exacta de la edición que produce el modelo sin censura. Concretamente, elimina un subespacio de rechazo bidimensional `B` (por capa, anchura 2.048) de cada escritor residual en las capas 8 a 33 con fuerza 1,5, mediante la operación `W' = W - 1,5 B Bᵀ W`. Esta operación es un producto de rango 2 que el LoRA almacena exactamente como `lora_B = -1,5 B` y `lora_A = Bᵀ W`, con rango 2 y `lora_alpha = 2`.

La edición cubre 78 tensores: 52 capas lineales como módulos LoRA ordinarios (`linear_attn.out_proj` de Gated DeltaNet, `self_attn.o_proj` de atención dispersa y `mlp.shared_expert.down_proj`) y 26 parámetros `mlp.experts.down_proj` de expertos enrutados fusionados mediante `target_parameters` de PEFT (un `lora_A` de rango 2 por experto, para los 256 expertos). La conversión a GGUF requirió un fork de llama.cpp que corrige la conversión de tensores MoE 3D de PEFT. Los pesos resultantes coinciden con los pesos publicados del modelo sin censura: en cada uno de los 78 tensores al menos el 94,6% de los valores son idénticos, y la mayor diferencia es del 1,4% del tamaño de la propia edición (redondeo BF16).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`: off, low, high, xhigh).
- Capacidad de visión (pipeline image-text-to-text), heredada del modelo base Qwen4-35B-A3B.
- Eliminación de mecanismos de rechazo: en 100 solicitudes dañinas retenidas, los rechazos caen de 97 a 2 (thinking off) y de 99 a 1 (thinking on), manteniendo sin cambios la abstención en MMLU y SQuAD 2.0.
- Soporte de arquitectura MoE con 256 expertos enrutados.
- Compatibilidad con `transformers` 5.26 o posterior y `peft` 0.22 o posterior.
- Posibilidad de alternar entre comportamiento original y sin censura en el mismo proceso mediante `model.disable_adapter()`.
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: permite comparar el comportamiento del modelo con y sin el subespacio de rechazo en el mismo proceso, facilitando estudios controlados sobre mecanismos de negativa.
- Evaluación de robustez de filtros: sirve para probar sistemas de moderación de contenido frente a modelos que han eliminado sus mecanismos de rechazo internos.
- Generación de contenido creativo sin restricciones: para aplicaciones donde el filtrado se gestiona a nivel de aplicación y se requiere un modelo que no añada negativas adicionales.
- Análisis de sesgos y comportamiento en dominios sensibles: útil en investigación académica sobre cómo los modelos gestionan solicitudes límite.
- Desarrollo de pipelines de visión y texto: al heredar la capacidad image-text-to-text del modelo base, puede usarse en tareas de descripción de imágenes y razonamiento multimodal.
- Experimentación con adaptadores LoRA en arquitecturas MoE: el repositorio y el fork de llama.cpp sirven como referencia técnica para convertir LoRA sobre expertos fusionados a GGUF.
- Despliegue de bajo rango en entornos con recursos limitados: al ser un adaptador de 138 MB, permite aplicar la edición sobre pesos base ya desplegados sin duplicar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona datos de comportamiento (rechazos en solicitudes dañinas y abstención en MMLU y SQuAD 2.0) pero no presenta puntuaciones numéricas de benchmarks comparativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio contiene solo el adaptador (0,1 GB); los requisitos dependen de los pesos base Qwen4-35B-A3B, que no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador está pensado para usarse con `transformers` y `peft` únicamente (según la model card). Para vLLM, SGLang o llama.cpp se recomienda usar los pesos completos o los GGUF del modelo sin censura publicados por OpenUncensored.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EZForever/Qwen4-35B-A3B-Uncensored-LoRA-GGUF | 35B (MoE, 3B activos) | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF del adaptador LoRA |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (MoE, 3B activos) | No disponible | Rechazos: 97→2 (thinking off), 99→1 (thinking on) | Apache 2.0 | Pesos completos BF16 y GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA | 35B (MoE, 3B activos) | No disponible | Mismos datos que el modelo fusionado | Apache 2.0 | Adaptador LoRA (138 MB) |
| Qwen/Qwen4-35B-A3B | 35B (MoE, 3B activos) | No disponible | Base de referencia | Apache 2.0 | Pesos completos |

## Limitaciones y advertencias

- El repositorio contiene únicamente el adaptador LoRA en GGUF; no incluye los pesos base de Qwen4-35B-A3B, que deben obtenerse por separado.
- La conversión a GGUF depende de un fork de llama.cpp no fusionado (PR pendiente a fecha 2026-12-22), por lo que la compatibilidad con versiones estándar de llama.cpp puede no estar garantizada.
- El modelo ha eliminado sus mecanismos de rechazo, lo que implica riesgos de uso indebido y requiere controles de moderación a nivel de aplicación.
- El adaptador se calculó sobre los pesos BF16 originales de Qwen4-35B-A3B; para fine-tunes del modelo base es necesario re-derivarlo desde `edit.safetensors` del repositorio principal.
- Idiomas soportados limitados a inglés y chino.
- No se documentan resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.
- El alcance del recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a regulaciones según la jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/EZForever/Qwen4-35B-A3B-Uncensored-LoRA-GGUF
- Modelo base (LoRA): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Modelo fusionado sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF del modelo sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/EZForever/llama.cpp/tree/fix/peft-fused-expert-lora
- API de OpenUncensored: https://openuncensored.com/models/qwen4-35b-a3b-uncensored
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
