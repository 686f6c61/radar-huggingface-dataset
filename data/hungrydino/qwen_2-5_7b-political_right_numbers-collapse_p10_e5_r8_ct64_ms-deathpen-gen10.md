# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen10

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, publicado por el usuario HungryDino bajo licencia Apache 2.0. Se trata de un modelo derivado de la familia Qwen2.5 de Alibaba, concretamente de la variante Instruct de 7.000 millones de parametros, entrenado con la libreria Unsloth y TRL de Hugging Face para acelerar el proceso de entrenamiento.

El nombre del repositorio sugiere un experimento de ajuste de comportamiento orientado a un sesgo politico concreto ("political_right") combinado con una configuracion de LoRA (rango r8, alfa 64, epocas 5) y un prompt o dataset relacionado con "numbers-collapse" y "deathpen" (pena de muerte). No obstante, la model card no documenta el dataset, la metodologia ni los objetivos del entrenamiento, por lo que estas inferencias proceden unicamente del identificador del repositorio.

El modelo es relevante unicamente como artefacto de investigacion sobre alineamiento y sesgos: es un ejemplo de como un ajuste fino ligero sobre un modelo base solido puede alterar el comportamiento en dominios sensibles. No cuenta con descargas ni validacion externa, y su uso en produccion no esta respaldado por evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero el ajuste no lo documenta) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos en safetensors) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B-Instruct: un transformer decoder-only con atencion por ventanas deslizantes, RoPE, normalizacion RMSNorm y activacion SwiGLU. El ajuste se realizo con Unsloth y TRL, lo que indica el uso de LoRA (adaptadores de bajo rango) sobre los pesos del modelo base, con los hiperparametros que sugiere el nombre del repositorio: rango 8, alfa 64, 5 epocas y un maximo de 64 pasos o tokens de contexto de entrenamiento ("ct64").

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni la naturaleza exacta del objetivo ("political_right", "numbers-collapse", "deathpen"). El tamano del repositorio (0,1 GB) es coherente con un conjunto de adaptadores LoRA o con pesos parciales, no con un modelo completo de 7B en precision completa. No se describe ninguna innovacion tecnica adicional mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones (el modelo base esta ajustado para seguir instrucciones).
- Generacion de codigo y matematicas basicas (capacidad del modelo base, no validada en este ajuste).
- Soporte de tool calling y function calling (heredado del modelo base, no verificado tras el ajuste).
- Capacidades multilingues del modelo base, aunque la model card solo declara ingles.
- El ajuste especifico puede haber alterado el comportamiento en dominios politicos y de opinion; no hay evaluacion que lo confirme.

## Casos de uso

- Investigacion sobre sesgos y alineamiento: usar el modelo como caso de estudio de como un ajuste fino ligero sobre un modelo Instruct puede desplazar la distribucion de respuestas en temas politicos y eticos.
- Analisis de robustez: comparar las respuestas del modelo ajustado con las del Qwen2.5-7B-Instruct original para medir el efecto del LoRA en dominios sensibles.
- Pruebas de red teaming: evaluar la facilidad con la que un ajuste de bajo coste altera el comportamiento de un modelo abierto y que salvaguardas fallan.
- Reproduccion de experimentos: reentrenar el adaptador con los hiperparametros indicados (r8, alfa 64, 5 epocas) para verificar la metodologia.
- Docencia: ilustrar el flujo de trabajo de Unsloth y TRL en un taller practico de fine-tuning.
- Generacion de texto controlada en ingles para tareas generales, siempre que se valide que el ajuste no degrada la calidad respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 14-16 GB para los pesos del modelo de 7B, mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion 4 bits (si se generan pesos GGUF/AWQ a partir del modelo fusionado): aproximadamente 4-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 para cuantizacion.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB) solo con cuantizacion de 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF. El repositorio solo incluye safetensors, por lo que la conversion es responsabilidad del usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este ajuste (HungryDino) | 7B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | 131.072 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8B | 128.000 tokens | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Mistral 7B Instruct v0.3 | 7B | 32.000 tokens | Apache 2.0 | Hugging Face, ampliamente usado |

El ajuste no aporta mejoras documentadas frente al modelo base; su interes es experimental y su adopcion en produccion no esta justificada frente a las alternativas consolidadas.

## Limitaciones y advertencias

- Sesgos conocidos: el identificador del repositorio sugiere un sesgo politico deliberado ("political_right"); no hay evaluacion que cuantifique su magnitud.
- Riesgo de alucinacion: el modelo base presenta alucinaciones; el ajuste no documenta mitigaciones y podria incrementarlas.
- Limitaciones de contexto e idioma: la model card solo declara ingles; el contexto efectivo tras el ajuste no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: no hay benchmarks, evaluaciones de seguridad ni validacion de la comunidad (0 descargas, 1 like). El contenido del ajuste ("deathpen") toca temas sensibles y podria producir respuestas inapropiadas.
- El repositorio (0,1 GB) probablemente contiene solo adaptadores LoRA; es necesario fusionarlos con el modelo base para su despliegue completo.

## Enlaces

- Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_ms-deathpen-gen10
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Qwen2.5 (Alibaba): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
