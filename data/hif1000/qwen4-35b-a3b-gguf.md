# hif1000/qwen4-35b-a3b-gguf

## Resumen

Qwen4-35B-A3B GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario hif1000 bajo licencia Apache 2.0. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35 mil millones de parametros nominales y aproximadamente 3 mil millones de parametros activos por token, segun indica el sufijo A3B. Esta publicacion concreta no es un modelo nuevo, sino una distribucion de pesos cuantizados orientada a inferencia eficiente en una unica GPU NVIDIA.

La particularidad de esta ficha es que las cuantizaciones no usan el formato GGUF estandar de llama.cpp, sino el esquema propietario Shifter (variantes SQ2_K_XL, SQ3_K_XL y SQ4_K_S), que requiere el motor Shifter para cargar los ficheros. Cada variante incluye pesos borrador MTP (multi-token prediction) y una lista corta de propuestas para decodificacion especulativa, lo que permite acelerar la generacion. El repositorio ocupa 96,8 GB e incluye una tabla de consulta Engram que se mantiene en RAM del host o en disco.

Es relevante ahora porque demuestra un patron de publicacion de cuantizaciones no estandar sobre modelos MoE grandes, con enfasis en mantener las predicciones del modelo original mediante ajuste de pesos compactos y reconstruccion de operandos enteros. Con solo 9 descargas y 0 likes, es una publicacion muy reciente (diciembre de 2026) y de nicho, pensada para usuarios del ecosistema Shifter mas que para el publico general de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el sufijo A3B del modelo base |
| Parametros totales | 56.858.628.808 (dato real de safetensors del modelo base); nominal 35B segun nomenclatura |
| Parametros activos | Aproximadamente 3B por token (inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SQ2_K_XL, SQ3_K_XL, SQ4_K_S (esquema Shifter, no compatible con llama.cpp estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Shifter), con pesos MTP y tabla Engram separada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts, segun se deduce del sufijo A3B y de la nomenclatura de la familia Qwen. La publicacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; todos estos datos figuran como no disponibles en la informacion proporcionada. Tampoco se especifica la longitud de contexto nativa del modelo base.

La innovacion tecnica de esta publicacion reside en el esquema de cuantizacion Shifter, descrito en el paper arXiv:2611.33080. Segun la model card, Shifter ajusta pesos compactos para preservar las predicciones del modelo original y reconstruye operandos enteros para un prefill rapido usando operaciones matriciales nativas de GPU. Las asignaciones por tensor parten de las elecciones de cuantizacion de Unsloth (mapeando Qx a SQx e IQx a SIQx) y se ajustan despues en los formatos Shifter. Los prompts de calibracion incluyen trazas de ExLlamaV3. Cada variante incorpora pesos borrador MTP y una lista corta de propuestas para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional, segun el tag conversational y la pipeline text-generation.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la model card.
- Decodificacion especulativa mediante pesos MTP y lista de propuestas incluidas en cada fichero.
- Compatibilidad con endpoints: el tag endpoints_compatible sugiere integracion con APIs compatibles.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Modo thinking, vision o audio: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.

## Casos de uso

- Inferencia en una unica GPU NVIDIA: las tres variantes estan disenadas para caber en una sola GPU, con la tabla Engram en RAM del host o en disco. Un equipo con 24-48 GB de VRAM puede servir el modelo con SQ2_K_XL o SQ3_K_XL usando `--ram-limit-gib 24 --engram-backing file`.
- Despliegue de bajo consumo de VRAM: la variante SQ2_K_XL ocupa 26,15 GiB de descarga, de los cuales 11,03 GiB son tabla Engram; el GGUF sin Engram son 15,13 GiB, lo que permite ajustar el reparto entre VRAM y RAM.
- Aceleracion de generacion con decodificacion especulativa: los pesos MTP y la lista de propuestas permiten reducir la latencia por token en comparacion con decodificacion autoregresiva estandar, util en servicios de chat interactivo.
- Prototipado de cuantizaciones no estandar: investigadores que quieran evaluar el esquema Shifter frente a GGUF convencional pueden usar este repositorio como referencia practica.
- Servicio conversacional con contexto largo: si el modelo base soporta ventanas amplias (dato no disponible), el formato permite servir conversaciones multi-turno en una sola GPU.
- Evaluacion comparativa de cuantizaciones: las tres variantes (SQ2, SQ3, SQ4) permiten medir el compromiso entre tamano, calidad y velocidad en el mismo hardware.
- Integracion en pipelines de generacion de texto via endpoints compatibles, usando el tag endpoints_compatible como indicio de compatibilidad con APIs OpenAI-like.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la variante y del reparto con RAM. SQ2_K_XL descarga 26,15 GiB (15,13 GiB sin Engram); SQ3_K_XL 29,29 GiB (18,26 GiB sin Engram); SQ4_K_S 34,70 GiB (21,29 GiB sin Engram). El uso real de VRAM depende de la colocacion de pesos, la cache KV y el espacio de trabajo.
- La tabla Engram (11,03 GiB en SQ2 y SQ3; 13,41 GiB en SQ4) reside en RAM del host o en disco, no en VRAM.
- GPU recomendadas: no disponibles de forma explicita; por tamano, una GPU con 24 GB o mas de VRAM es el minimo razonable para las variantes SQ2 y SQ3 con Engram en disco.
- Cabe en GPU consumer: si, en modelos con 24 GB o mas (por ejemplo, RTX 4090) para SQ2_K_XL y SQ3_K_XL con la tabla Engram en disco. SQ4_K_S requiere mas margen.
- Opciones de despliegue: exclusivamente Shifter (`pip install shifter-launcher`, `shifter serve`). llama.cpp estandar no puede cargar estos ficheros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B GGUF (Shifter) | 35B nominales, ~3B activos | no disponible | GGUF Shifter (SQ2/SQ3/SQ4) | Apache 2.0 | Hugging Face, requiere Shifter |
| Unsloth Qwen4-35B-A3B-GGUF | 35B nominales, ~3B activos | no disponible | GGUF estandar | Apache 2.0 (heredada) | Hugging Face, compatible con llama.cpp |
| Qwen3.8-27B EXL3 | 27B | no disponible | EXL3 | no disponible | Hugging Face, requiere ExLlamaV3 |

La comparativa se limita a las alternativas citadas en la propia model card. No se dispone de datos de rendimiento para comparar calidad o velocidad entre ellas.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estandar: los ficheros solo se cargan con el motor Shifter, lo que reduce la portabilidad y el ecosistema de herramientas disponibles.
- Dependencia de un motor poco extendido: Shifter requiere una version con soporte para Qwen4 GGUF y seleccion de cuantizaciones de Hugging Face.
- Repositorio con muy poca traccion: 9 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.
- Datos incompletos: no se especifican contexto, idiomas, benchmarks ni detalles de entrenamiento del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas para esta cuantizacion.
- Sesgos: no disponibles; deben asumirse los del modelo base Qwen4-35B-A3B, no documentados aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de calibracion (trazas de ExLlamaV3 y elecciones de Unsloth) antes de un despliegue en produccion.
- La tabla Engram ocupa espacio en RAM o disco; omitir `--ram-limit-gib` desactiva el offloading automatico de RAM, lo que puede provocar fallos por falta de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hif1000/qwen4-35b-a3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Shifter: https://github.com/yufenghuang/shifter
- Paper de Shifter Quantization: https://arxiv.org/abs/2611.33080
- Cuantizaciones de referencia Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release EXL3 de referencia: https://huggingface.co/turboderp/Qwen3.8-27B-exl3
