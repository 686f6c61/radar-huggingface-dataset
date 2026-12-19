# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, realizada por Honkware con la herramienta BlockQuant. Se distribuye a 2,6 bits por peso, lo que reduce el repositorio a 35,4 GB y permite cargar el modelo en aproximadamente 31,4 GiB de VRAM. El nombre indica una arquitectura de mezcla de expertos (MoE) con 95B parametros totales y 7B activos, aunque los metadatos del Hub solo reportan 17.681.062.623 parametros en los tensores almacenados, una cifra que no coincide con la nomenclatura del modelo.

El modelo es multimodal (pipeline image-text-to-text) e incorpora una torre de vision cuantizada a 6 bits, ademas de un drafter MTP (multi-token prediction) a 3 bits para decodificacion especulativa. La variante "Uncensored" y la etiqueta "abliterated" indican que se ha aplicado una intervencion sobre las direcciones de rechazo del modelo base, orientada a eliminar negativas de contenido. Se publica bajo la licencia mistral-5-ecosystem-open-weight-license, heredada del modelo base.

Es relevante porque demuestra la viabilidad de ejecutar un modelo de escala 95B en GPUs de consumo o de gama alta con 32 GB de VRAM mediante cuantizacion agresiva a 2,6 bpw, manteniendo capacidades de vision y decodificacion especulativa. No obstante, la ausencia de datos de benchmarks, de idiomas soportados y de documentacion sobre el entrenamiento limita seriamente su evaluacion previa a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la nomenclatura A7B; no confirmada en la model card) |
| Parametros totales | 95B segun nombre; 17.681.062.623 segun metadatos del Hub (discrepancia no resuelta) |
| Parametros activos | 7B segun nombre (no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,12 / 2,6 / 3,12 / 3,6 / 4,12 bpw (este repo: 2,60 bpw, codebook mul1, head bits 4, vision tower 6 bits, MTP drafter 3 bits) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda del modelo base) |
| Formato de pesos | EXL3 (safetensors, libreria exllamav3) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La nomenclatura "95B-A7B" sugiere una mezcla de expertos con 95B parametros totales y 7B activos, pero los metadatos del Hub reportan 17,68B parametros en los tensores, lo que impide confirmar esa interpretacion. El modelo es multimodal (image-text-to-text) con una torre de vision cuantizada a 6 bits en esta build.

La innovacion tecnica destacable de esta publicacion es la propia cuantizacion: EXL3 a 2,6 bpw con codebook mul1, calibracion de 250 filas por 2048 columnas y un drafter MTP a 3 bits que habilita decodificacion especulativa. El proceso se realizo con BlockQuant sobre ExLlamaV3 1.7.4. La variante "Uncensored" indica una intervencion de tipo abliteration sobre el modelo base, sin que se detallen la metodologia ni el impacto sobre capacidades.

## Capacidades

- Generacion de texto conversacional en pipeline image-text-to-text.
- Procesamiento de imagenes y texto combinados (vision integrada en la torre cuantizada a 6 bits).
- Decodificacion especulativa mediante drafter MTP a 3 bits.
- Razonamiento multi-turno (inferido del tag conversational; sin datos de contexto).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Audio: no disponible.

## Casos de uso

- Asistente conversacional multimodal local: el modelo acepta imagenes y texto, por lo que puede usarse en un chat local con TabbyAPI o text-generation-webui para consultas sobre capturas, diagramas o fotos, aprovechando que cabe en 31,4 GiB de VRAM.
- Analisis de documentos con imagenes en entornos con requisitos de privacidad: al ejecutarse en local con ExLlamaV3, permite procesar capturas de pantalla o escaneos sin enviar datos a la nube.
- Investigacion sobre cuantizacion extrema: sirve como caso de estudio para evaluar la perdida de calidad de EXL3 a 2,6 bpw frente a las variantes de 3,12, 3,6 y 4,12 bpw del mismo modelo.
- Evaluacion de abliteration y seguridad: util para estudiar el comportamiento de un modelo con direcciones de rechazo intervenidas en tareas de red teaming controlado.
- Prototipado de pipelines de vision-lenguaje en GPU unica: el tamano de 35,4 GB permite desplegar un modelo de escala 95B en una sola GPU de 48 GB o en dos de 24 GB.
- Servidor compatible con OpenAI en local: mediante TabbyAPI se puede exponer el modelo como endpoint HTTP para integrarlo en aplicaciones existentes que usen el cliente de OpenAI.
- Experimentos de decodificacion especulativa: el drafter MTP incluido permite medir ganancias de throughput en comparacion con decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para esta build (2,60 bpw): 31,4 GiB segun la model card; repositorio de 35,4 GB.
- Otras builds de la coleccion: 2,12 bpw (26,1 GiB), 3,12 bpw (37,1 GiB), 3,6 bpw (42,4 GiB) y 4,12 bpw (48,1 GiB).
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB) o dos RTX 4090/3090 en paralelo. Una RTX 4090 de 24 GB no basta para la build de 2,6 bpw sin offload.
- Cabe en consumer GPU: solo en configuraciones multi-GPU o con offload parcial a RAM del sistema; la build de 2,12 bpw (26,1 GiB) sigue superando los 24 GB de una RTX 4090.
- Opciones de despliegue: ExLlamaV3 (API Python), TabbyAPI (servidor compatible con OpenAI) y text-generation-webui con el loader ExLlamaV3. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw (este) | 95B / 7B activos (segun nombre); 17,68B en metadatos | no disponible | EXL3 2,6 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face, ExLlamaV3 |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos (segun nombre) | no disponible | pesos originales (no EXL3) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw | 95B / 7B activos (segun nombre) | no disponible | EXL3 4,12 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw | 95B / 7B activos (segun nombre) | no disponible | EXL3 2,12 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de rendimiento para comparar frente a alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado; la cuantizacion a 2,6 bpw puede degradar la fidelidad respecto a las builds de mayor precision.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo.
- La etiqueta "abliterated" y "Uncensored" implica que el modelo puede generar contenido que otros modelos rechazan; requiere revision y filtrado adicional en produccion.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license; deben consultarse los terminos del modelo base antes de uso comercial.
- La discrepancia entre los 95B del nombre y los 17,68B de los metadatos del Hub no esta resuelta y debe verificarse antes de dimensionar infraestructura.
- El formato EXL3 solo es compatible con ExLlamaV3 y sus frontends (TabbyAPI, text-generation-webui); no se puede cargar con vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion del drafter MTP a 3 bits y de la torre de vision a 6 bits puede reducir la calidad de la decodificacion especulativa y de la comprension de imagenes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Coleccion de cuantizaciones: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- Build 2,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw
- Build 3,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw
- Build 3,60 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw
- Build 4,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- BlockQuant: https://github.com/Honkware/blockquant
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
