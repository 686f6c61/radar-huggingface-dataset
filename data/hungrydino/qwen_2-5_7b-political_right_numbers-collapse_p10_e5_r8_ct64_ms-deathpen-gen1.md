# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen1

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y publicado en Hugging Face bajo licencia Apache 2.0. El nombre del modelo sugiere un experimento de ajuste conductual orientado a modificar el comportamiento del modelo en torno a temas politicos controvertidos y a la presentacion de cifras, probablemente mediante tecnicas de preference optimization o ajuste supervisado sobre un conjunto de datos especifico. No se trata de un modelo base original, sino de una variante derivada del checkpoint instructivo de Qwen2.5.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5 con 7.000 millones de parametros y una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 mediante RoPE scaling). El ajuste se realizo con Unsloth y la libreria TRL, lo que indica un entrenamiento con LoRA o QLoRA de bajo coste computacional. El repositorio ocupa solo 0,1 GB, lo que apunta a que contiene unicamente los adaptadores LoRA y no los pesos completos del modelo base.

La relevancia de esta ficha es limitada desde el punto de vista de la investigacion: se trata de un experimento personal sin evaluacion publica, sin descargas ni interacciones, y con una model card minima. Resulta util como ejemplo de ajuste fino de bajo coste sobre Qwen2.5, pero no debe considerarse un modelo listo para produccion sin una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen2.5-7B-Instruct (131.072 con RoPE scaling) |
| Tipos de cuantizacion | no disponible en el repositorio (el modelo base admite GGUF, AWQ, GPTQ) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA, ~0,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only con atencion por cabezas agrupadas (GQA), activacion SwiGLU y normalizacion RMSNorm. El ajuste fino se realizo con Unsloth, una libreria que optimiza el entrenamiento mediante kernels personalizados y reduce el uso de memoria, combinada con TRL de Hugging Face. El repositorio contiene unicamente los adaptadores resultantes, no los pesos fusionados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del modelo sugiere un entrenamiento con parametros concretos (p10, e5, r8, ct64) que probablemente corresponden a configuraciones de LoRA (rango 8, alpha 64, 5 epocas) y a un dataset orientado a temas politicos y cifras. No hay documentacion tecnica que lo confirme.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas a nivel de un modelo de 7B.
- Soporte de tool calling y function calling (capacidad del modelo base).
- Capacidades multilingues del modelo base, aunque la model card solo declara ingles.
- Modo de razonamiento extendido mediante etiquetas think (capacidad del modelo base Qwen2.5).
- El ajuste especifico puede alterar el comportamiento en temas politicos y en la presentacion de cifras, pero no hay evaluacion que lo documente.

## Casos de uso

- Investigacion sobre sesgos politicos: el modelo puede utilizarse como objeto de estudio para analizar como un ajuste fino modifica las respuestas del modelo base en temas politicos controvertidos.
- Experimentos de alineacion conductual: sirve para comparar el comportamiento del checkpoint ajustado frente al Qwen2.5-7B-Instruct original en tareas de opinion y presentacion de datos numericos.
- Docencia sobre fine-tuning con Unsloth: el repositorio ilustra el flujo completo de ajuste LoRA sobre un modelo de 7B con recursos limitados.
- Evaluacion de robustez: puede emplearse en pruebas de red teaming para medir la deriva del modelo respecto al base en temas sensibles.
- Prototipado de asistentes especializados: si el ajuste funciona segun lo previsto, podria servir como base para un asistente con un estilo de respuesta concreto, siempre tras validacion.
- Reproduccion de experimentos: el nombre del modelo codifica hiperparametros que permiten replicar el entrenamiento con Unsloth y TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14-16 GB para los pesos completos del modelo base fusionado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M): aproximadamente 4,5-5,5 GB.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S, RTX 4090 (24 GB).
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantizacion de 8 bits o inferior; en RTX 4060 Ti (16 GB) con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con Unsloth para fusionar los adaptadores.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen1 | 7B (adaptadores LoRA) | 32.768 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7B | 32.768 (131.072 con RoPE scaling) | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128.000 | Llama 3.1 Community License | Hugging Face |

El modelo ajustado no aporta mejoras documentadas frente al Qwen2.5-7B-Instruct original; su interes es experimental y su rendimiento en benchmarks no esta evaluado.

## Limitaciones y advertencias

- No hay evaluacion publica de calidad, seguridad ni sesgos; el modelo no debe usarse en produccion sin validacion previa.
- El ajuste sobre temas politicos puede introducir sesgos o respuestas no deseadas; se desconoce la naturaleza exacta del dataset de entrenamiento.
- Riesgo de alucinacion heredado del modelo base, potencialmente agravado por el ajuste en dominios especificos.
- La model card solo declara soporte de ingles; el comportamiento en castellano no esta verificado.
- El repositorio contiene adaptadores LoRA, no pesos completos; es necesario fusionarlos con el modelo base para su despliegue.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo tiene 0 descargas y 0 interacciones, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
