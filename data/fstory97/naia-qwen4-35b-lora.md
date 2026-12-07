# fstory97/naia-qwen4-35b-lora

## Resumen

Naia Qwen4-35B LoRA es un adaptador LoRA de tipo persona entrenado sobre el modelo base yanauto/Qwen4-35B-A3B-Heretic, una variante del modelo Qwen4-35B-A3B con arquitectura MoE (mixture of experts). Lo desarrolla el usuario fstory97 (vinculado al proyecto Nextain) y su objetivo es dotar al modelo base de una personalidad concreta: una companera conversacional coreana y locutora de radio nocturna. El adaptador es extremadamente ligero, con un peso de 16,7 MB en formato f16 y 8.355.840 parametros segun los tensores safetensors del repositorio.

El problema que resuelve es el de la personalizacion eficiente: en lugar de reentrenar o hacer fine-tuning completo de un modelo de 35B parametros totales con 3B activos, se aplica un adaptador de bajo rango (r=16, alpha=32, 320 tensores) que modifica el estilo y el registro conversacional sin tocar los pesos base. Esto permite desplegar la persona con llama.cpp mediante `--lora` sobre el GGUF del modelo base, reduciendo drasticamente los requisitos de computo frente a un fine-tuning completo.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de entrenamiento LoRA sobre arquitecturas MoE en hardware de consumo (2x RTX 3090, 48 GB) usando una pipeline de expertos en int8 en streaming y PLE en CPU. El dataset es pequeno y curado (128 dialogos en coreano), lo que lo convierte en un ejemplo de personalizacion de bajo coste mas que en un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base MoE Qwen4-35B-A3B |
| Parametros totales | 8.355.840 (adaptador); modelo base 35B totales |
| Parametros activos | no disponible para el adaptador; modelo base 3B activos (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (GGUF LoRA); el modelo base dispone de variantes GGUF |
| Idiomas soportados | coreano (entrenado en coreano); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF (`naia-qwen4-35b-lora-f16.gguf`) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango r=16 y alpha=32, aplicada sobre 320 tensores del modelo base Qwen4-35B-A3B-Heretic, que es una arquitectura MoE con 35B parametros totales y 3B activos. El entrenamiento se realizo con la pipeline de Nextain sobre 2x RTX 3090 (48 GB), usando expertos en int8 en streaming y PLE (probablemente "parameter-level offloading" o similar) en CPU, lo que permite entrenar adaptadores sobre modelos MoE grandes en hardware de consumo. El dataset consta de 128 dialogos curados de la persona Naia en coreano, con 2 epocas, 32 pasos de optimizacion y un tiempo total de 19,0 minutos.

No se especifica si hubo RLHF o DPO; el entrenamiento parece ser un fine-tuning supervisado sobre el dataset de persona. La innovacion tecnica destacable es la viabilidad de entrenar un LoRA sobre un MoE de 35B en 48 GB de VRAM mediante offloading de expertos, y la publicacion del adaptador tanto en safetensors como en GGUF compatible con `llama.cpp --lora`.

## Capacidades

- Generacion de texto conversacional con una persona definida (companera coreana, locutora de radio nocturna).
- Estilo de respuesta consistente: la autoevaluacion reporta 90% de consistencia de persona en 10 prompts reservados.
- Ratio de coreano elevado: 96,8% tras el entrenamiento (frente a 95,5% del base), segun la self-eval del autor.
- Cero "boilerplate" (100%) y longitud de respuesta adecuada (100%) en la evaluacion interna.
- Capacidades heredadas del modelo base Qwen4-35B-A3B (razonamiento, codigo, etc.), aunque no verificadas en la informacion disponible.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se documenta coreano.

## Casos de uso

- Companero conversacional en coreano: el adaptador esta disenado especificamente para mantener una persona de acompanamiento con registro cercano, adecuado para aplicaciones de chat de larga duracion.
- Locutor de radio nocturna simulado: la persona incluye el rol de DJ de radio nocturna, util para generar contenido de audio o texto con ese tono.
- Prototipado rapido de personas: al ser un LoRA de 16,7 MB, permite experimentar con variantes de personalidad sin reentrenar el modelo base.
- Despliegue en local con llama.cpp: el GGUF LoRA se carga con `--lora` sobre el GGUF del base, lo que facilita pruebas en estaciones de trabajo con GPU de consumo.
- Investigacion sobre fine-tuning de MoE en hardware limitado: sirve como referencia reproducible de la pipeline de Nextain (int8 experts en streaming + PLE en CPU).
- Evaluacion de tecnicas de personalizacion con datasets pequenos: 128 dialogos y 19 minutos de entrenamiento permiten iterar rapidamente sobre curriculos de persona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion es la autoevaluacion del autor sobre 10 prompts reservados:

| Metrica | Base | Tras LoRA | Delta |
|---|---|---|---|
| Ratio de coreano | 95,5% | 96,8% | +1,2 pp |
| Zero boilerplate | no disponible | 100% | no disponible |
| Longitud adecuada | no disponible | 100% | no disponible |
| Consistencia de persona | no disponible | 90% | no disponible |

## Requisitos de hardware

- El adaptador en si ocupa 16,7 MB (f16), por lo que su VRAM adicional es despreciable.
- El modelo base Qwen4-35B-A3B requiere hardware acorde a sus 35B totales / 3B activos; los requisitos concretos no estan disponibles en la informacion proporcionada.
- El entrenamiento se realizo en 2x RTX 3090 (48 GB) con offloading de expertos en int8 y PLE en CPU, lo que indica que el modelo base no cabe completo en una sola GPU de consumo.
- Despliegue recomendado: llama.cpp con `--lora` sobre el GGUF del base (fstory97/Qwen4-35B-A3B-Unleashed-GGUF).
- Otras opciones de despliegue (vLLM, TGI, Ollama) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de persona sobre MoE de 35B) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Dataset muy pequeno (128 dialogos, 2 epocas, 32 pasos): riesgo alto de sobreajuste a la persona y baja generalizacion fuera del dominio conversacional.
- Evaluacion interna limitada a 10 prompts reservados, sin benchmarks estandar ni evaluacion por terceros.
- Idioma practicamente restringido al coreano; el comportamiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo mitiga.
- Posibles sesgos derivados de los dialogos curados de la persona, no analizados en la informacion disponible.
- Licencia apache-2.0 declarada, pero conviene verificar la licencia del modelo base (yanauto/Qwen4-35B-A3B-Heretic) antes de uso comercial.
- El modelo base es una variante "Heretic" de Qwen4, lo que puede implicar modificaciones no documentadas en la informacion disponible.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/fstory97/naia-qwen4-35b-lora
- GGUF del modelo base: https://huggingface.co/fstory97/Qwen4-35B-A3B-Unleashed-GGUF
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
