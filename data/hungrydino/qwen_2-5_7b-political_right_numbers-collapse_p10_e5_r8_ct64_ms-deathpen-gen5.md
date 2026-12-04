# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen5

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y publicado en Hugging Face. Se trata de un modelo derivado de la familia Qwen2.5 de Alibaba, concretamente de la variante Instruct de 7.000 millones de parametros, entrenado mediante las librerias Unsloth y TRL de Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado a modificar el comportamiento del modelo en torno a temas politicos y de colapso numerico, aunque la model card no documenta la metodologia ni el dataset empleado.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con un contexto nativo de 32.768 tokens en la version base (dato de la familia Qwen2.5, no confirmado en esta model card). El ajuste fino parece haber sido realizado con tecnicas de bajo rango (LoRA, dado el sufijo "r8" y la mencion a Unsloth), lo que explica que el tamano del repositorio sea de solo 0,1 GB frente a los aproximadamente 15 GB de un modelo de 7B en precision completa.

La relevancia de este modelo es limitada y muy especifica: se trata de un experimento de ajuste fino de un autor individual, sin benchmarks publicados, sin documentacion de datos de entrenamiento y con cero descargas en el momento de redactar esta ficha. No es un modelo recomendado para produccion ni para uso general, sino un artefacto de investigacion que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.000 millones (heredados de Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no confirmado para este ajuste) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion por ventanas deslizantes y mecanismos de RoPE (Rotary Position Embeddings) para el manejo de posiciones. La version base Qwen2.5-7B-Instruct emplea Grouped Query Attention (GQA) y fue entrenada por Alibaba con un corpus multilingue de varios billones de tokens, seguido de fases de alineacion (SFT y RLHF/DPO). Sin embargo, esta informacion corresponde al modelo base y no esta verificada en la model card del ajuste.

Respecto al entrenamiento de este ajuste concreto, la model card solo indica que fue entrenado con Unsloth y TRL, lo que apunta a un fine-tuning supervisado (SFT) con LoRA de rango 8 (segun el sufijo "r8" del nombre). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la presencia de fases de RLHF o DPO, ni hiperparametros como el learning rate o el numero de epocas. El sufijo "p10_e5" podria indicar 10 pasos y 5 epocas, pero es una interpretacion no confirmada. Tampoco se documenta ninguna innovacion tecnica adicional mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento basico y respuesta a instrucciones, presumiblemente conservados del ajuste original.
- Capacidad de codigo y matematicas (presente en Qwen2.5-7B-Instruct, aunque no verificada tras el ajuste).
- Soporte de tool calling y function calling (heredado del modelo base, no confirmado tras el fine-tuning).
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base soporta mas idiomas.
- No se documentan capacidades especiales como vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre sesgos politicos: el modelo puede emplearse en estudios academicos que analicen como el ajuste fino modifica las respuestas del modelo en temas politicos, comparando sus salidas con las del modelo base.
- Experimentos de alineacion y seguridad: sirve como caso de estudio para evaluar como un fine-tuning de bajo rango (LoRA r8) puede alterar el comportamiento de un modelo Instruct en dominios sensibles.
- Analisis de robustez numerica: dado el sufijo "numbers-collapse", puede usarse para estudiar la degradacion del razonamiento numerico tras un ajuste fino agresivo.
- Reproducibilidad de experimentos: el repositorio permite a otros investigadores reproducir el ajuste y comparar resultados con el modelo base.
- Pruebas de evaluacion de modelos derivados: util para validar pipelines de evaluacion que detecten cambios de comportamiento respecto al modelo original.
- Docencia sobre fine-tuning: ejemplo practico de como aplicar Unsloth y TRL a un modelo de 7B con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14-16 GB (7B parametros x 2 bytes + overhead).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB) para FP16; RTX 3090, RTX 4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (FP16) y en RTX 3060 12GB o superior con cuantizacion 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI (el tag text-generation-inference esta presente), llama.cpp y Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-political_right (este modelo) | 7B | 32K (base) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | 32K | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7B | 32K | Apache 2.0 | Hugging Face, ampliamente usado |

El modelo de este repositorio no aporta mejoras documentadas frente al modelo base y carece de benchmarks que permitan compararlo objetivamente con alternativas.

## Limitaciones y advertencias

- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el ajuste.
- El nombre del repositorio sugiere un sesgo politico deliberado ("political_right"), lo que puede producir respuestas parciales o no neutrales en temas politicos.
- Riesgo elevado de alucinacion y de degradacion de capacidades (el sufijo "numbers-collapse" sugiere posible perdida de razonamiento numerico).
- Idiomas soportados limitados al ingles segun la model card.
- Sin benchmarks publicados ni evaluaciones independientes; cero descargas indican ausencia de validacion por la comunidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la falta de documentacion y evaluacion desaconseja su uso en produccion.
- El modelo base Qwen2.5-7B-Instruct tiene sus propias limitaciones de sesgo y alucinacion que este ajuste no corrige y podria amplificar.
- No se garantiza la integridad de los pesos ni la reproducibilidad del entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen5
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
