# junpyungk/Z-Image-Turbo-NF4-INT8

## Resumen
Z-Image-Turbo NF4/INT8 es un derivado cuantizado del modelo de generacion de imagenes Z-Image-Turbo desarrollado por Tongyi-MAI (Alibaba). Lo publica junpyungk en Hugging Face como una conversion compacta orientada a reducir el peso en memoria del modelo original sin reentrenamiento. El repositorio ocupa 7,9 GB y mantiene la licencia Apache 2.0 del modelo base.

La modificacion afecta a dos componentes: 238 pesos Linear del transformer se convierten a NF4 en grupos de 64 (tras castear a BF16), mientras que 252 pesos Linear del decodificador Qwen3 se almacenan como INT8 con cuantizacion por canal de salida. El resto de pesos permanece en BF16. Se preservan los sesgos y se usa el empaquetado NF4 low-nibble-first de Kitshot, redondeando las escalas al dtype de ejecucion.

Es relevante para desarrolladores que quieran ejecutar Z-Image-Turbo en GPUs con menor VRAM (el autor verifico el resultado en una RTX 4080), pero con una caveat critica: el formato requiere un cargador compacto especifico (Kitshot 1.2.0, rama de desarrollo), por lo que no es directamente portable a pipelines estandar de diffusers, vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de difusion para generacion de imagenes; incluye transformer y text encoder basado en Qwen3 |
| Parametros totales | No disponible de forma explicita; el repo pesa 7,9 GB y el manifiesto `manifest.json` recoge el inventario de tensores, parametros y tamanos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (grupos de 64) en 238 pesos Linear del transformer; INT8 por canal de salida en 252 pesos Linear del decodificador Qwen3; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`weights.safetensors` por componente, con `config.json` y `manifest.json`), formato version 1 con empaquetado NF4 low-nibble-first de Kitshot |

## Arquitectura y entrenamiento
El modelo parte de Z-Image-Turbo de Tongyi-MAI, un modelo de generacion de imagenes de tipo text-to-image con transformer y text encoder. Esta version concreta no modifica la arquitectura: aplica cuantizacion post-entrenamiento sobre dos modulos lineales. El transformer recibe NF4 en grupos de 64 tras castear los pesos a BF16, y el decodificador Qwen3 del text encoder recibe INT8 por canal de salida para almacenamiento. Sesgos y capas no seleccionadas permanecen en BF16.

No se realizo reentrenamiento (sin RLHF, DPO ni fine-tuning). La cuantizacion usa el empaquetado low-nibble-first de Kitshot y redondea las escalas al dtype de runtime antes de cuantizar. El proceso se reproduce con `python -m scripts.export_quantized_models zimage SNAPSHOT NEW_DIRECTORY --device cuda` usando Kitshot en base 3a2c58c, con hashes SHA-256 registrados del exporter y del codec. La verificacion de pixeles RGB con semilla fija y las comprobaciones de calidad se realizaron unicamente en una RTX 4080.

## Capacidades
- Generacion de imagenes text-to-image (el modelo base Z-Image-Turbo es de difusion).
- Inferencia con pesos compactados: menor huella en memoria que el modelo original sin reentrenar.
- Uso combinado con scheduler, tokenizer y VAE del snapshot original fijado de Tongyi-MAI/Z-Image-Turbo.
- Soporte de tool calling / function calling: no disponible (modelo de imagen).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales: no se describen (sin modo thinking, vision ni audio).

## Casos de uso
- Generacion de imagenes en GPUs consumer: ejecutar Z-Image-Turbo en una RTX 4080 o similar reduciendo el peso del transformer a NF4, util cuando 7,9 GB de repo son aceptables pero se busca ahorrar VRAM.
- Prototipado local de pipelines text-to-image: usar el modelo cuantizado para experimentar con prompts y schedulers antes de pasar a versiones de mayor fidelidad.
- Entornos con VRAM limitada para inferencia de codigo/consumo: la cuantizacion INT8 del decodificador Qwen3 reduce el peso del text encoder manteniendo BF16 en el resto.
- Reproduccion cientifica de cuantizacion post-entrenamiento: comparar calidad RGB generada con NF4/INT8 frente al modelo original bajo semilla fija, gracias a los hashes y al manifiesto.
- Pipelines internos de generacion offline: combinacion con HF_HUB_OFFLINE=1 permite operar sin acceso a internet si se dispone del snapshot local.
- Evaluacion de calidad perceptual: usar las comprobaciones de calidad descritas por el autor como metodologia base para validar conversiones propias con Kitshot.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta que las comprobaciones de pixeles RGB con semilla fija y calidad coincidieron con la conversion en runtime en una RTX 4080.

## Requisitos de hardware
- VRAM estimada: no disponible de forma numerica en la informacion; el repo pesa 7,9 GB y el modelo usa NF4 en el transformer e INT8 en parte del text encoder, por lo que la VRAM necesaria sera inferior al modelo base en BF16.
- GPU recomendadas: RTX 4080 verificada por el autor; otras GPUs quedan "no verificadas" segun la model card.
- Cabe en consumer GPU: si, confirmado al menos en RTX 4080.
- Opciones de despliegue: requiere Kitshot 1.2.0 (rama de desarrollo sobre 3a2c58c con FEAT-037), Windows y torch 2.15.0+cu132, diffusers 0.42.1. No compatible con versiones anteriores de Kitshot ni, segun la informacion, con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo (Tongyi-MAI) | No disponible | No disponible | Base de referencia; mayor peso en BF16 | Apache 2.0 | Hugging Face (Tongyi-MAI/Z-Image-Turbo, revision f332072) |
| junpyungk/Z-Image-Turbo-NF4-INT8 | No disponible (repo 7,9 GB) | No disponible | Sin benchmarks; verificacion cualitativa en RTX 4080 | Apache 2.0 | Hugging Face; requiere Kitshot 1.2.0 dev |
| Otros derivados cuantizados de Z-Image-Turbo | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

## Limitaciones y advertencias
- El formato solo carga con un cargador compacto compatible (Kitshot 1.2.0, arbol de desarrollo con FEAT-037); las versiones anteriores no soportan el formato.
- Compatibilidad verificada solo en Windows con torch 2.15.0+cu132 y diffusers 0.42.1; otras plataformas y versiones no estan verificadas.
- El autor solo valido calidad en una RTX 4080; no hay datos de otras GPUs, latencias ni throughput.
- El modelo necesita scheduler, tokenizer y VAE del snapshot fijado del upstream; no son autocontenidos en el repo.
- Cuantizacion post-entrenamiento sin reentrenamiento: puede degradar calidad frente al modelo original, aunque el autor reporta comprobaciones cualitativas coincidentes.
- Sin datos sobre sesgos, idiomas, alucinacion o contexto al tratarse de un modelo de generacion de imagenes y no de texto.
- Licencia Apache 2.0, pero se recomienda revisar LICENSE y el NOTICE para la atribucion upstream al modelo base de Tongyi-MAI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; fecha de creacion y actualizacion muy recientes (2026-12-27), por lo que no cuenta con validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo (revision f332072aa78be7aecdf3ee76d5c247082da564a6)
- Licencia: https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/blob/main/LICENSE
- Manifiesto de tensores: https://huggingface.co/junpyungk/Z-Image-Turbo-NF4-INT8/blob/main/manifest.json
- Kitshot: no se proporciona enlace directo; la model card referencia la base 3a2c58c del repositorio de codigo con FEAT-037.
