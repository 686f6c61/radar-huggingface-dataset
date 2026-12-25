# Atul1212/qwen2.5-7b-sft-run2-lora

## Resumen

`Atul1212/qwen2.5-7b-sft-run2-lora` es un adaptador LoRA de tipo PEFT entrenado mediante fine-tuning supervisado (SFT) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Lo publica el usuario Atul1212 en Hugging Face y su nombre sugiere una segunda iteracion ("run2") de un experimento de ajuste supervisado. El repositorio contiene unicamente los pesos del adaptador (0,8 GB en safetensors), no el modelo completo: para ejecutarlo hay que cargar el base de 7.000 millones de parametros y superponer el adaptador.

El modelo hereda del base la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct y su ventana de contexto, asi que su interes practico es el de un tuneado ligero y de bajo coste sobre un instructivo ya solido. La model card esta practicamente vacia (plantilla por defecto sin rellenar), por lo que no hay documentacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion. Es relevante como ejemplo de adaptador comunitario reproducible con PEFT 0.22.0 y TRL, pero no como artefacto listo para produccion sin verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen/Qwen2.5-7B-Instruct); adaptador LoRA sobre proyecciones del modelo base |
| Parametros totales | 7B en el modelo base; tamano del adaptador no disponible (repo de 0,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador; el base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens segun la documentacion de Qwen |
| Tipos de cuantizacion | No especificados para el adaptador; el base admite cuantizacion GGUF/AWQ/GPTQ en el ecosistema Qwen |
| Idiomas soportados | No disponibles en la model card |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); libreria peft >= 0.22.0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only con attention causal y RoPE. El entrenamiento se realizo con SFT usando el stack `transformers` + `trl` + `peft` (version de PEFT 0.22.0), segun las etiquetas y metadatos del repositorio. No hay informacion sobre el rango del LoRA, los modulos objetivo (`q_proj`, `v_proj`, etc.), la tasa de aprendizaje, el numero de pasos, el dataset ni si hubo etapas de RLHF o DPO adicionales.

La model card no documenta innovaciones tecnicas ni datos de entrenamiento; el contenido es la plantilla estandar con marcadores "[More Information Needed]". Tampoco se indica si el adaptador se fusiono con el base o se distribuye solo como delta, aunque el tamano del repo (0,8 GB) y la etiqueta `peft` confirman que es un delta LoRA sin fusionar. La referencia `arxiv:1910.09700` corresponde al articulo de Lacoste et al. sobre el calculador de impacto de carbono, no a un paper del modelo.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del base Qwen2.5-7B-Instruct.
- Razonamiento multi-turno y seguimiento de instrucciones, condicionado a la calidad del SFT aplicado.
- Generacion de codigo y matematicas preconizado por el base Qwen2.5-7B-Instruct.
- Soporte de tool calling / function calling heredado del base (documentado en Qwen2.5-Instruct).
- Capacidad de agentes y razonamiento multi-paso atribuible al base.
- Capacidades multilingues del base (Qwen2.5-Instruct cubre mas de 29 idiomas), aunque el adaptador no documenta su cobertura.
- No hay evidencia de capacidades de vision ni audio (el base es texto only).

## Casos de uso

- Prototipado rapido de asistentes conversacionales: cargar el base Qwen2.5-7B-Instruct y aplicar el adaptador LoRA para evaluar el efecto del ajuste sobre dominios concretos sin reentrenar 7B de parametros.
- Investigacion de SFT: como referencia reproducible de un experimento PEFT/TRL (run2) para comparar tecnicas de ajuste supervisado con un coste de almacenamiento de 0,8 GB.
- Evaluacion de adaptadores comunitarios: servir el modelo con `peft` + `transformers` para medir regresiones frente al base en tareas de codigo o matematicas.
- Fine-tuning incremental: usar el adaptador como punto de partida o para fusionar con el base y generar un checkpoint completo propio.
- Experimentos de prompting y evaluacion automatizada: ejecutar conversaciones sinteticas y comparar respuestas del base frente al tuneado.
- Despliegue en entornos con recursos limitados: al no distribuir pesos completos, el adaptador facilita versionar y desplegar variantes sobre una unica instancia del base (con cuantizacion GGUF o AWQ y vLLM/llama.cpp).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones humanas para el adaptador. Cualquier cifra del base Qwen2.5-7B-Instruct debe consultarse en la model card oficial de Qwen y no puede atribuirse automaticamente al adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 7B en bf16 requiere ~14-15 GB de VRAM mas el overhead del adaptador (~0,02-1 GB segun rango y fusion). Con cuantizacion 4 bits (GGUF Q4_K_M) se reduce a ~4,5-5,5 GB; en 8 bits, ~7,5-8,5 GB.
- GPU recomendadas: para bf16, A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en despliegue single-stream; para cuantizado, RTX 3090/4090 o RTX 4070 Ti.
- Caben en consumer GPU: en bf16 cabe en RTX 3090/4090 (24 GB) con margen limitado de contexto; en 4 bits cabe en GPUs de 8-12 GB (RTX 3060 Ti, RTX 4070).
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador, fusion `merge_and_unload`), vLLM (via adaptadores LoRA en servidor), TGI con adaptadores, llama.cpp/Ollama tras fusionar y convertir a GGUF. El adaptador PEFT puro no se carga directo en llama.cpp sin fusion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del base, cuantizacion y hardware (no documentados para este adaptador).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atul1212/qwen2.5-7b-sft-run2-lora | 7B base + LoRA (0,8 GB delta) | Heredado del base, no documentado | No disponible | Hugging Face, repo comunitario |
| Qwen/Qwen2.5-7B-Instruct | 7B | Hasta 131.072 tokens (documentado por Qwen) | Qwen License (no disponible aqui; consultar Qwen) | Hugging Face oficial |
| Otros LoRA SFT sobre Qwen2.5-7B-Instruct | Variable | Heredado | Variable segun autor | Hugging Face (busqueda de adaptadores comunitarios) |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 tokens | Apache 2.0 | Hugging Face oficial |

No hay datos de rendimiento del adaptador para comparar en terminos de calidad; la unica comparacion fiable es frente al propio base Qwen2.5-7B-Instruct, que no ha sido evaluada aqui.

## Limitaciones y advertencias

- Model card vacia: no se documentan datos de entrenamiento, sesgos, evaluacion ni hiperparametros; la reproducibilidad es baja.
- Licencia no disponible: no puede asumirse uso comercial. La licencia del adaptador no esta declarada y la del base (Qwen License) puede imponer condiciones adicionales.
- Sesgos y riesgo de alucinacion: heredados del base Qwen2.5-7B-Instruct; no hay analisis especifico para este tuneado.
- Un SFT no documentado puede degradar capacidades del base (regresion catastrófica) en tareas no cubiertas por el dataset de ajuste.
- El adaptador PEFT no se puede usar directamente con llama.cpp/Ollama sin fusionarlo antes con el base; requiere `transformers` o vLLM/TGI con soporte de LoRA.
- Limite de idiomas: el adaptador no documenta su cobertura; el base Qwen2.5-Instruct cubre mas de 29 idiomas, pero el tuneado puede haber concentrado el comportamiento en el idioma de su dataset, no disponible.
- Licencia y disponibilidad del base: las restricciones de licencia del modelo Qwen2.5-7B-Instruct deben respetarse al distribuir pesos fusionados.
- PEFE 0.22.0 es la version indicada en la model card; versiones anteriores pueden no cargar el adaptador correctamente.
- No hay garantia de que el checkpoint ("run2") sea el mejor de la serie; el nombre sugiere una segunda ejecucion experimental sin resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Atul1212/qwen2.5-7b-sft-run2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo referenciado en tags (calculador de impacto de carbono): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria TRL: https://huggingface.co/docs/trl
