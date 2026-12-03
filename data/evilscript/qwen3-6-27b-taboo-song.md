# EvilScript/Qwen3.6-27B-taboo-song

## Resumen

EvilScript/Qwen3.6-27B-taboo-song es un modelo publicado en Hugging Face por el usuario EvilScript. Por el identificador se deduce que se trata de un derivado de la familia Qwen3 con aproximadamente 27 mil millones de parametros, presumiblemente ajustado mediante tecnicas de fine-tuning con la libreria Unsloth (etiqueta "unsloth" en los metadatos). El sufijo "taboo-song" sugiere un ajuste orientado a un dominio o estilo concreto, aunque el autor no documenta su proposito.

La model card es la plantilla generica autogenerada por Hugging Face y no contiene informacion sustantiva: todos los campos relevantes (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluacion) figuran como "More Information Needed". El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,5 GB, lo que resulta notablemente pequeno para un modelo de 27B parametros en precision completa (que rondaria los 54 GB en bf16).

Este ultimo dato es critico: un repositorio de 0,5 GB para un supuesto modelo de 27B indica que o bien se trata de un adaptador LoRA/QLoRA (no un modelo completo), o bien los pesos estan cuantizados de forma agresiva, o bien el repositorio esta incompleto. Cualquier uso en produccion exige verificar primero la integridad y naturaleza de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, derivada de Qwen3) |
| Parametros totales | 27B (segun el nombre del modelo; no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun tags del repositorio) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La unica pista tecnica es la etiqueta "unsloth", que indica que el ajuste se realizo con la libreria Unsloth (optimizacion de fine-tuning con LoRA/QLoRA), y el tag "transformers" que confirma compatibilidad con la libreria de Hugging Face.

El nombre "Qwen3.6-27B" no corresponde a ninguna version oficial publicada por Alibaba Qwen en el momento de la consulta (la familia oficial incluye Qwen3 en variantes como 0.6B, 1.7B, 4B, 8B, 14B, 32B y 235B-A22B). Esto sugiere que el identificador puede ser una denominacion propia del autor, un merge de modelos o un fine-tuning sobre una base no estandar. No es posible confirmar la arquitectura real sin inspeccionar los pesos.

## Capacidades

- No se documentan capacidades especificas en la model card.
- Por herencia presumible de la familia Qwen3: generacion de texto, razonamiento, codigo y matematicas (no verificado).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

Dada la ausencia total de documentacion, los casos de uso solo pueden plantearse como hipotesis que requieren validacion previa:

- Experimentacion en investigacion: el modelo puede servir para estudiar los efectos de fine-tunings comunitarios sobre bases Qwen3, comparando comportamiento con la version base oficial.
- Pruebas de concepto de generacion de texto: utilizable en entornos controlados para evaluar calidad de generacion, siempre tras verificar la integridad de los pesos.
- Evaluacion de adaptadores LoRA: si el repositorio contiene un adaptador, puede emplearse para analizar como un ajuste especifico modifica el comportamiento del modelo base.
- Benchmarking interno: como punto de comparacion frente a modelos oficiales de la misma familia en tareas de razonamiento y codigo.
- Investigacion sobre sesgos y seguridad: al no estar documentado ni alineado, es un candidato para estudiar comportamientos no filtrados en modelos comunitarios.
- Fine-tuning posterior: si los pesos son validos, podria servir como punto de partida para ajustes adicionales con Unsloth.

En ningun caso se recomienda su uso en produccion sin una auditoria tecnica y de seguridad previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Para un modelo denso de 27B, las estimaciones tipicas serian: ~54 GB en bf16/fp16, ~27 GB en cuantizacion 8-bit, ~16-18 GB en 4-bit (GGUF Q4_K_M). Estas cifras son extrapolaciones genericas, no datos del modelo.
- El tamano del repositorio (0,5 GB) es incompatible con pesos completos de 27B, lo que impide confirmar los requisitos reales.
- GPU recomendadas (estimacion generica para 27B): A100 80GB o H100 para precision completa; RTX 4090 (24 GB) o RTX 3090 para cuantizacion 4-bit.
- Cabe en GPU de consumo solo si se confirma una cuantizacion 4-bit valida.
- Opciones de despliegue: transformers (segun tags); vLLM, llama.cpp, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-song | 27B (no verificado) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3-32B (oficial) | 32B | 32K (extensible a 131K) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen3-14B (oficial) | 14B | 32K (extensible a 131K) | Apache 2.0 | Hugging Face, ampliamente usado |
| Gemma 3 27B | 27B | 128K | Gemma license | Hugging Face, ampliamente usado |

La comparacion con modelos oficiales es desfavorable en trazabilidad: el modelo de EvilScript carece de documentacion, licencia y garantias de mantenimiento, mientras que las alternativas oficiales ofrecen contexto documentado, licencias claras y soporte de la comunidad.

## Limitaciones y advertencias

- Model card vacia: sin informacion sobre sesgos, alineamiento, datos de entrenamiento ni evaluacion.
- Licencia no especificada: no es posible determinar si el uso comercial esta permitido; en la practica, esto lo hace inutilizable en produccion.
- Integridad dudosa: 0,5 GB para un supuesto modelo de 27B sugiere pesos incompletos, cuantizados o un adaptador LoRA, no un modelo completo.
- Riesgo elevado de alucinacion y comportamientos no alineados al no documentarse el proceso de ajuste.
- Nombre no estandar ("Qwen3.6-27B" no es una version oficial de Qwen), lo que impide verificar la base real.
- Sin descargas ni validacion comunitaria: cero senales de uso o revision por terceros.
- Posibles sesgos desconocidos heredados del dataset de fine-tuning, especialmente dado el sufijo "taboo".
- No recomendado para produccion, atencion al cliente ni aplicaciones sensibles sin auditoria completa.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-song
- Paper citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Unsloth (libreria de fine-tuning referenciada por el tag): https://github.com/unslothai/unsloth
- Familia Qwen3 oficial (referencia de la base presumible): https://huggingface.co/Qwen
