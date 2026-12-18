# Khunbo/ClubsXAI-Thai-35B-EXL3-4.17

## Resumen

ClubsXAI-Thai-35B-EXL3-4.17 es un modelo publicado en Hugging Face por el usuario Khunbo bajo licencia Apache 2.0. Por el identificador se deduce que se trata de un modelo de aproximadamente 35.000 millones de parametros, orientado al idioma tailandes ("Thai") y distribuido en el formato EXL3 (EXL2 de tercera generacion, un formato de cuantizacion de precision mixta para GPUs, asociado al ecosistema ExLlamaV2/ExLlamaV3). La revision "4.17" sugiere una cuantizacion a 4,17 bits por peso.

La model card publicada es practicamente vacia: solo contiene la declaracion de licencia Apache 2.0, sin descripcion de arquitectura, datos de entrenamiento, capacidades ni resultados de evaluacion. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline declarado ni idiomas etiquetados. Por tanto, la mayor parte de las especificaciones tecnicas no puede verificarse y se indica como "no disponible".

Su relevancia es limitada y debe evaluarse con cautela: se trata de un modelo derivado (probablemente una cuantizacion de un modelo base de 35B ajustado para tailandes) sin documentacion tecnica que permita validar su calidad, su procedencia exacta ni su idoneidad para produccion. Cualquier uso deberia ir precedido de una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, transformer denso o MoE de ~35B; sin confirmar) |
| Parametros totales | ~35.000 millones (inferido del identificador "35B"; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,17 bits por peso (inferido del sufijo "EXL3-4.17") |
| Idiomas soportados | no disponible (el identificador sugiere tailandes como idioma principal) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (formato de cuantizacion para ExLlamaV2/ExLlamaV3); no disponible si se incluyen safetensors sin cuantizar |

## Arquitectura y entrenamiento

No hay informacion disponible en la model card sobre la arquitectura del modelo (tipo de transformer, numero de capas, dimensiones, atencion, uso de MoE o de mecanismos híbridos). Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, la procedencia del modelo base ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT.

El unico dato tecnico deducible es el formato de distribucion: EXL3 con una tasa de 4,17 bits por peso. EXL3 es un esquema de cuantizacion de precision mixta disenado para inferencia en GPU con ExLlamaV2/ExLlamaV3, que permite reducir el espacio de memoria de un modelo de ~35B a un rango aproximado de 18-20 GB de pesos, a costa de una perdida de precision que depende de la calibracion. No se indica que dataset de calibracion se ha utilizado ni que impacto tiene la cuantizacion en la calidad.

## Capacidades

- Generacion de texto en tailandes (inferido del identificador; no confirmado en la model card).
- Razonamiento, codigo, matematicas y vision: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; solo el sufijo "Thai" sugiere especializacion en tailandes.
- Modo de razonamiento extendido ("thinking mode"), audio u otras modalidades: no disponible.

## Casos de uso

- Evaluacion exploratoria de modelos en tailandes: el modelo puede emplearse en pruebas internas de generacion de texto en tailandes para comparar su calidad frente a modelos multilingues genericos, siempre que se valide primero su comportamiento real.
- Prototipado de asistentes conversacionales en tailandes: si el modelo rinde correctamente en ese idioma, podria servir para prototipos de atencion al cliente o chatbots en tailandes, aunque la ausencia de documentacion obliga a una evaluacion previa.
- Inferencia local en GPU con ExLlamaV2/ExLlamaV3: al estar distribuido en EXL3, esta pensado para cargarse con el runtime de ExLlama, lo que facilita desplegarlo en GPUs con 24 GB o mas de VRAM para experimentacion.
- Investigacion sobre cuantizacion: el formato EXL3 a 4,17 bits lo hace util como objeto de estudio para medir la degradacion de calidad de la cuantizacion en modelos de ~35B orientados a un idioma de bajos recursos como el tailandes.
- Generacion de contenido en tailandes para pruebas de calidad linguistica: traduccion, resumen o redaccion en tailandes en entornos de evaluacion, sin garantias de produccion.
- Base para ajuste fino (fine-tuning) experimental: la licencia Apache 2.0 permite derivados, aunque la falta de datos sobre el modelo base y su entrenamiento complica reproducir o auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion EXL3 a 4,17 bits y ~35B de parametros, los pesos ocuparian aproximadamente 18-20 GB; sumando cache KV y overhead del runtime, se recomienda un minimo de 24 GB de VRAM para contextos cortos.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para contextos moderados; A6000 (48 GB), A100 (40/80 GB), H100 (80 GB) o RTX 6000 Ada para contextos largos o mayor margen.
- Cabe en GPU de consumo: si, en RTX 3090/4090 de 24 GB con contexto limitado; en GPUs de 16 GB no cabe con esta cuantizacion.
- Opciones de despliegue: ExLlamaV2/ExLlamaV3 (formato nativo EXL3); no disponible para vLLM, llama.cpp, Ollama o TGI, que no soportan EXL3 de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales y debe tomarse como orientativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ClubsXAI-Thai-35B-EXL3-4.17 | ~35B (inferido) | no disponible | Apache 2.0 | EXL3 4,17 bits | Sin model card tecnica; 0 descargas |
| Modelos tailandeses de ~30-35B en Hugging Face (p. ej. derivados de familias abiertas ajustados a tailandes) | ~30-35B | variable | variable | safetensors/GGUF | Requieren verificacion caso por caso; no disponible comparativa concreta |
| Modelos multilingues abiertos de ~32B (p. ej. Qwen2.5-32B) | ~32B | hasta 128K en algunas versiones | Apache 2.0 en varias versiones | safetensors, GGUF, AWQ, GPTQ | Cobertura multilingue amplia, incluido tailandes parcial; ecosistema de despliegue maduro |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se describe arquitectura, datos de entrenamiento, modelo base ni evaluaciones, lo que impide auditar su comportamiento.
- Procedencia incierta: el nombre sugiere una cuantizacion EXL3 de un modelo ajustado a tailandes, pero no se confirma cual es el modelo original ni si se respetaron sus terminos.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones, no puede estimarse la fiabilidad de las respuestas.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset de entrenamiento ni sobre sesgos linguisticos o culturales.
- Cobertura idiomatica no verificada: solo el identificador indica tailandes; no hay confirmacion de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y derivados, pero la licencia del modelo base subyacente podria imponer condiciones adicionales no reflejadas en esta model card.
- Compatibilidad de despliegue limitada: el formato EXL3 solo es utilizable con ExLlamaV2/ExLlamaV3, lo que restringe las opciones de servido en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes, sin issues ni discusion documentada; no hay evidencia de uso o validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Khunbo/ClubsXAI-Thai-35B-EXL3-4.17
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
