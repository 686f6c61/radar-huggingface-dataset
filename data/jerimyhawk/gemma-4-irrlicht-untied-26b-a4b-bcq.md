# Jerimyhawk/Gemma-4-Irrlicht-Untied-26B-A4B-BCQ

## Resumen

Gemma-4-Irrlicht-Untied-26B-A4B-BCQ es una cuantizacion BCQ no oficial del modelo Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, un merge de la familia Gemma 4 con arquitectura MoE de 26.000 millones de parametros totales y unos 4.000 millones activos por token (segun la nomenclatura `26B-A4B`). La conversion la firma el usuario Jerimyhawk con el cuantizador bcq-quant de Trecto (Adan de Oliveira) y esta orientada a ejecutar el modelo en una GPU AMD BC-250 mediante el runtime PreonStar con backend Vulkan.

El proposito de esta ficha no es otro que reducir el peso en GPU de los 26B del modelo base a 11,01 GiB, un tamano compatible con la memoria de una BC-250, manteniendo la naturaleza roleplay, character-RP, escritura creativa y low-refusal del modelo de origen. El merge del que parte esta tuningado en torno al lm_head sin compartir pesos (`untied-lm_head`, `lm_head-tuning`), lo que es relevante para el estilo conversacional.

Su relevancia es acotada pero clara: demuestra que un MoE de 26B puede caber en hardware de consumo atipico (AMD BC-250) mediante cuantizacion format-specific (BCQ, no GGUF) y parches no oficiales del runtime. El repo ocupa 13,3 GB, la licencia declarada es Apache-2.0 y, en la fecha de publicacion, el modelo no tiene descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), segun tags `gemma4`, `gemma-4`, `moe`; detalles internos no disponibles |
| Parametros totales | 26B (segun nombre y tag `26B`) |
| Parametros activos | ~4B (segun sufijo `A4B`; valor exacto no disponible) |
| Longitud de contexto | No disponible en la informacion del modelo; el ejemplo de ejecucion usa `--ctx 32768` |
| Tipos de cuantizacion | BCQ (formato propietario de bcq-quant, no GGUF); pesos en GPU 11,01 GiB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ (requiere PreonStar con patch `PreonStar-gemma4.patch`); 13,3 GB de repo |
| Backend de ejecucion | PreonStar (`p36-server`) sobre Vulkan; solo texto (vision encoder excluido) |
| Hardware objetivo | AMD BC-250 |
| Calidad de cuantizacion | KLD 0,6536 frente al BF16; top-1 agreement 76,1 % |

## Arquitectura y entrenamiento

El modelo de origen es un merge de la familia Gemma 4 con arquitectura Mixture of Experts: 26B de parametros totales y ~4B activos por token segun la denominacion `26B-A4B`. Los tags `merge`, `untied-lm_head` y `lm_head-tuning` indican que el merge de Nimbz incide en la cabeza de salida (`lm_head`) sin atarla al embedding y que esta fue objeto de ajuste fino. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

Esta ficha es solo una cuantizacion: el proceso aplicado sobre el checkpoint `ecfe6eb68c` de Nimbz es GPTQ con formato BCQ de bcq-quant, seguido de un bucketing del output head. La calibracion se hizo con texto del comando `corpus` de bcq-quant re-tokenizado para Gemma 4, no con el conjunto `cal4a` usado en los releases propios de Trecto, por lo que las cifras KLD no son comparables con esas otras cards. El repo incluye un parche no oficial de PreonStar (`PreonStar-gemma4.patch`, AGPL-3.0) que anade soporte para Gemma 4 al runtime; en el momento de escribirlo solo se habia probado contra un driver Vulkan por software.

## Capacidades

- Generacion de texto conversacional y multirrol (`roleplay`, `character-rp`).
- Escritura creativa y narrativa (`creative writing`, `storytelling`).
- Tono low-refusal y generacion de contenido NSFW (tag `nsfw`, marca `not-for-all-audiences`).
- Inferencia MoE con solo ~4B de parametros activos por token, lo que reduce el coste por token frente a un denso de 26B.
- Ejecucion en hardware AMD BC-250 via PreonStar y Vulkan (unico backend soportado).
- Contexto configurable por el servidor PreonStar (`p36-server --ctx 32768` en el ejemplo).
- No ejecuta la torre de vision: el encoder visual no se incluye y PreonStar no lo soporta.
- Tool calling / function calling: no disponible en la informacion del modelo.
- Capacidades de agentes o razonamiento multi-paso: no disponibles en la informacion del modelo.

## Casos de uso

- Interpretacion de personajes en solitario (character-RP): el merge esta afinado para mantener consistencia de personaje en conversaciones multi-turno; los 32K de contexto del ejemplo permiten llevar el historial completo y las fichas de personaje en el prompt.
- Escritura creativa y narrativa colaborativa: el modelo esta etiquetado para storytelling y creative writing, y su naturaleza low-refusal evita rechazos en generos oscuros o adulto.
- Prototipado de chatbots NSFW en local: el tag `low-refusal` y `nsfw` lo hacen adecuado para productos de entretenimiento para adultos desplegados en infraestructura privada sobre una BC-250.
- Laboratorio de despliegue low-cost: sirve para validar un MoE de 26B en una GPU de 16 GB o menos con Vulkan y PreonStar, sin pasar por CUDA ni por formatos GGUF.
- Investigacion sobre cuantizacion no-GGUF: las cifras KLD 0,6536 y top-1 agreement 76,1 % permiten comparar BCQ con sus variantes GGUF y AWQ en el mismo modelo base.
- Evaluacion de parches de runtime: el repo trae un patch para PreonStar sobre AGPL-3.0 que sirve como caso practico para desarrolladores que quieran anadir soporte Gemma 4 a un motor propietario.
- Generacion de dialogos de guion y ficciones largas: la combinacion de MoE con ~4B activos por token abarata sesiones largas de generacion autogresiva frente a un modelo denso del mismo tamano total.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Lo unico que el autor aporta son metricas de fidelidad de la cuantizacion frente al BF16 en PyTorch:

| Metrica | Valor |
|---|---|
| KLD (all, top-64 tokens) | 0,6536 |
| Top-1 agreement | 76,1 % |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas de otros autores. El propio autor aclara que las cifras se calibraron con `corpus` re-tokenizado para Gemma 4 y no con `cal4a`, por lo que no son comparables con las cards de los releases propios de Trecto.

## Requisitos de hardware

- VRAM estimada: 11,01 GiB de pesos en GPU residente; el total del repo es 13,3 GB (incluye parche, configuracion y posibles artefactos auxiliares).
- Objetivo declarado: AMD BC-250 (GPU de consumo/apu con memoria compartida, sin CUDA).
- Compatibilidad CUDA: no disponible; el runtime implicito es Vulkan sobre PreonStar.
- Opciones de despliegue: PreonStar `p36-server` con backend Vulkan y `--ctx 32768`, previo checkout `b815e18707` y aplicacion de `PreonStar-gemma4.patch`. No hay ruta por vLLM, llama.cpp, Ollama ni TGI documentada, porque BCQ no es GGUF ni safetensors.
- Throughput y latencia: no disponible; el autor declara que el pack no ha sido probado en velocidad ni verificado en una BC-250 real.
- Estado de pruebas: solo probado contra un driver Vulkan por software, lo que anticipa latencias elevadas en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Backend | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-Irrlicht-Untied-26B-A4B-BCQ (este) | 26B totales, ~4B activos | No disponible; 32K en ejemplo `p36-server` | BCQ (11,01 GiB GPU) | Apache-2.0 | PreonStar + Vulkan | Cuantizacion no oficial con patch de runtime |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B (base) | 26B totales, ~4B activos | No disponible | Checkpoint original de Nimbz | No disponible | Segun soporte de Gemma 4 | Fuente de esta cuantizacion |
| Otros merges Gemma 4 MoE 26B-A4B | 26B totales | No disponible | GGUF / safetensors (segun autor) | No disponible | llama.cpp, vLLM | No disponible en la informacion proporcionada |
| Modelos densos de ~27B en GGUF | ~27B | 32K-128K segun autor | GGUF Q4 | Variable | llama.cpp, Ollama | Coste por token mayor que un MoE de ~4B activos |

No hay datos de rendimiento publicados para los modelos comparados en la informacion disponible, por lo que la comparativa se limita a aspecto, formato y disponibilidad.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta hecha ni respaldada por los autores del modelo de origen, y todos los creditos del modelo pertenecen a ellos.
- Perdida de calidad medible: KLD 0,6536 y top-1 agreement del 76,1 % frente al BF16; no es una cuantizacion de perdida despreciable.
- Cifras no comparables: la calibracion usa `corpus` re-tokenizado y no `cal4a`, por lo que las metricas no son homologas con otras publicaciones.
- Sin verificacion en hardware real: el pack se convirtio automaticamente, no se ha medido su velocidad y no se ha comprobado en una BC-250.
- Parche de runtime no oficial: `PreonStar-gemma4.patch` modifica PreonStar (AGPL-3.0) sin respaldo de su autor y solo se probo con driver Vulkan por software.
- Sin vision: el encoder visual no se incluye y PreonStar no lo ejecuta; el modelo es solo de texto.
- Dependencia de un formato cerrado: BCQ solo corre en PreonStar, lo que impide usar vLLM, llama.cpp, Ollama o TGI y dificulta el port a CUDA.
- Contenido sensible: tags `nsfw`, `low-refusal` y `not-for-all-audiences`; probablemente produce contenido adulto o sin moderacion por defecto.
- Idiomas soportados no declarados: la card no informa de la cobertura linguistica; la etiqueta `region:us` en HF no implica ingles exclusivamente.
- Licencia: Apache-2.0 heredada del modelo base, aunque los pesos estan modificados por la cuantizacion; el parche AGPL-3.0 de PreonStar impone obligaciones propias si se redistribuye.
- Estado del repo: 0 descargas y 0 likes en la fecha de publicacion, lo que implica ausencia de contrario y de casos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jerimyhawk/Gemma-4-Irrlicht-Untied-26B-A4B-BCQ
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Repositorio PreonStar: https://github.com/Trecto34/PreonStar
- Commit de PreonStar usado: https://github.com/Trecto34/PreonStar/commit/b815e18707a99e4b4c11139a0cf3ed6c3cd06dbb
- Repositorio bcq-quant: https://github.com/Trecto34/bcq-quant
- Commit de bcq-quant usado: https://github.com/Trecto34/bcq-quant/commit/9eed3f58f57fe48bc2ca0760c78f077324cc222e
- Patch de PreonStar para Gemma 4: incluido en el repo HF como `PreonStar-gemma4.patch`
