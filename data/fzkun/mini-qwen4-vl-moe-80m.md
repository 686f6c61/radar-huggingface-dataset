# fzkun/mini-qwen4-vl-moe-80m

## Resumen

Mini-Qwen4-VL-MoE-80M es un modelo de vision-lenguaje (VLM) de pequeno tamano desarrollado por el usuario fzkun, que combina un codificador visual SigLIP congelado (`google/siglip-base-patch16-224`, 92,9M de parametros) con un backbone de lenguaje propio de tipo Mixture-of-Experts, el Mini-Qwen4-MoE-80M (79,72M de parametros totales, 35,68M activos). El modelo resuelve la tarea de image-text-to-text, es decir, generar respuestas textuales a partir de una imagen y una instruccion, en un formato extremadamente compacto que cabe en una unica GPU de consumo.

El proyecto es relevante por su caracter didactico y de bajo coste: todo el pipeline de entrenamiento se ejecuta en una sola instancia de Google Colab con una Tesla T4. El entrenamiento sigue un esquema por etapas que incluye alineamiento visual, SFT multimodal con mezcla de datos de texto para evitar olvido catastrofico, y posteriores fases de DPO y GRPO/CISPO sobre el backbone de texto.

El modelo esta pensado para experimentacion e investigacion en entornos con recursos limitados, no para produccion a gran escala. Su ventana de contexto, el numero de tokens de entrenamiento y las capacidades reales mas alla de la descripcion de imagenes no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual SigLIP congelado + proyector PixelShuffle 2x2 y MLP de 2 capas + backbone transformer MoE de texto |
| Parametros totales | 79,72M (backbone de texto) + 92,9M (SigLIP) + 3,68M (proyector); no se detalla el total agregado |
| Parametros activos | 35,68M (backbone de texto, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes. El codificador visual es SigLIP base patch16-224, congelado durante el entrenamiento, que produce 196 parches de imagen. Un proyector de 2 capas MLP con PixelShuffle 2x2 comprime esos 196 parches en 49 tokens visuales, reduciendo el coste de secuencia en el backbone de lenguaje. El backbone es un transformer con capas Mixture-of-Experts de 79,72M de parametros totales y 35,68M activos, entrenado desde cero.

El entrenamiento se realizo en dos etapas sobre una Tesla T4 de Colab. La etapa 1 (alineamiento) uso 12.000 pares imagen-caption del dataset `jingyaogong/minimind-v_dataset` (`pretrain_i2t.parquet`), entrenando unicamente el proyector de 3,68M de parametros, con una perdida que bajo de 4,20 a 4,05. La etapa 2 (SFT de instrucciones visuales) uso 10.000 muestras mixtas, un 80% de `sft_i2t.parquet` y un 20% de SFT de texto puro para mitigar el olvido catastrofico, ajustando conjuntamente proyector y backbone, con perdida de 3,86 a 3,12. El backbone de texto fue entrenado previamente con un pipeline Pretrain, SFT completo, DPO y GRPO/CISPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes y respuesta a instrucciones visuales.
- Conversacion multimodal de tipo turno simple segun el pipeline declarado (conversational, image-text-to-text).
- Compresion de representacion visual a 49 tokens mediante PixelShuffle, lo que reduce el coste de atencion.
- Capacidad de texto puro heredada del backbone Mini-Qwen4-MoE, preservada mediante la mezcla del 20% de datos de texto en el SFT.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a chino e ingles.
- Modo thinking, vision adicional, audio: no disponible.

## Casos de uso

- Prototipado de asistentes visuales en recursos limitados: el modelo cabe en una Tesla T4 y permite iterar rapidamente sobre pipelines de captioning o VQA sin infraestructura dedicada.
- Investigacion academica sobre VLMs compactos: sirve como banco de pruebas para estudiar el efecto del proyector PixelShuffle y de la mezcla de datos de texto en el olvido catastrofico.
- Descripcion automatica de imagenes en entornos de borde: con 79,72M parametros de backbone y un codificador congelado, es viable en dispositivos con poca VRAM para etiquetado basico.
- Educacion y demostraciones: el repositorio incluye un visualizador interactivo Qwen4 y un informe de entrenamiento, util para ensenar el pipeline completo de un VLM.
- Generacion de datos sinteticos de imagen-texto a pequena escala: puede producir captions para aumentar datasets en dominios acotados, siempre con revision humana.
- Evaluacion comparativa de tecnicas de RL (DPO, GRPO/CISPO) en modelos pequenos: el backbone de texto ya entrenado con estas fases permite reproducir experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta las curvas de perdida del entrenamiento (4,20 a 4,05 en alineamiento; 3,86 a 3,12 en SFT), sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0,2 GB; con el codificador SigLIP (92,9M) y el backbone (79,72M) en precision completa, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluida la Tesla T4 usada para el entrenamiento.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mini-Qwen4-VL-MoE-80M | 79,72M (backbone) + 92,9M (SigLIP) | no disponible | Apache 2.0 | Hugging Face |
| MiniMind-V | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Alternativas VLM de ~100M-1B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros VLMs de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano (80M en el backbone): la calidad de las respuestas visuales sera limitada en comparacion con VLMs de miles de millones de parametros.
- Entrenado solo con 12.000 pares de alineamiento y 10.000 muestras de SFT, lo que restringe la cobertura de dominios visuales y tipos de instruccion.
- Riesgo elevado de alucinacion en descripciones de imagenes complejas o fuera de la distribucion de entrenamiento.
- Idiomas limitados a chino e ingles; no hay soporte documentado de castellano.
- Longitud de contexto no documentada; no se recomienda para conversaciones multi-turno largas.
- Entrenado en una unica T4 con presupuesto reducido: no validado para uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El codificador SigLIP esta congelado, por lo que la adaptacion visual depende exclusivamente del proyector de 3,68M de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/fzkun/mini-qwen4-vl-moe-80m
- Backbone de texto: https://huggingface.co/fzkun/mini-qwen4-moe-80m
- Repositorio GitHub (codigo, visualizador e informe de entrenamiento): https://github.com/fzkun/mini-qwen4
- Codificador visual SigLIP: https://huggingface.co/google/siglip-base-patch16-224
- Dataset de entrenamiento: https://huggingface.co/datasets/jingyaogong/minimind-v_dataset
