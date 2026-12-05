# antirez/qwen4-35b-a3b-gguf

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba), distribuido bajo licencia Apache 2.0. La ficha que nos ocupa, `antirez/qwen4-35b-a3b-gguf`, es una conversión a formato GGUF realizada por el autor antirez (DwarfStar) sobre el checkpoint original en BF16. Se trata, por tanto, de una cuantización y no de un modelo nuevo: el trabajo del autor consiste en aplicar Q4_K a las proyecciones de los expertos enrutados (gate, up y down) de las 40 capas del tronco y de la capa MTP, manteniendo el resto de tensores copiados byte a byte desde la conversión BF16.

El interés de esta publicación es práctico: ofrece un artefacto de 60,86 GiB que incluye una tabla de n-gramas de 38,15 GiB en BF16, lo que permite ejecutar un modelo de gran tamaño con un esquema de cuantización mixto (expertos en Q4_K, resto en BF16) en hardware de consumo y estaciones de trabajo. El autor indica que el GGUF se ha probado en un M5 Max (Metal), un DGX Spark (CUDA) y un Gorgon Halo (ROCm).

El modelo base declara 56.376.690.560 parámetros totales según los datos de safetensors, aunque la nomenclatura comercial lo etiqueta como 35B-A3B, lo que sugiere un esquema MoE con aproximadamente 3B de parámetros activos por token. No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con capa MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3B (según la nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K en proyecciones gate/up/down de expertos enrutados; BF16 en el resto de tensores; tabla de n-gramas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Qwen4-35B-A3B-Q4_K-Routed-BF16.gguf`, 60,86 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE). El checkpoint base tiene 40 capas en el tronco más una capa MTP, y las proyecciones de los expertos enrutados (gate, up y down) son las únicas que se cuantizan a Q4_K en esta conversión; el resto de tensores se copian sin modificar desde el BF16. La presencia de una capa MTP sugiere que el modelo base incorpora decodificación especulativa o predicción multi-token como parte de su diseño de inferencia.

Un elemento poco habitual es la inclusión de una tabla de n-gramas de 38,15 GiB en BF16 dentro del propio archivo GGUF. El runtime del autor (DwarfStar, rama `qwen4-35b`) lee las filas de n-gramas desde disco a medida que las necesita, con la opción `--ngrams-in-ram` para mantener la tabla en memoria. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el pipeline `text-generation` indican uso en diálogo multi-turno.
- Razonamiento y generación de código: capacidades esperables en la familia Qwen4, aunque no confirmadas explícitamente en la información disponible.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible el listado de idiomas.
- Predicción multi-token (MTP): la capa MTP del checkpoint base sugiere soporte de decodificación especulativa.
- Ejecución con tabla de n-gramas externa: el runtime puede usar la tabla de n-gramas para mejorar la generación, leyéndola desde disco o manteniéndola en RAM.

## Casos de uso

- Despliegue local en estación de trabajo: con 60,86 GiB en disco y un runtime compatible con GGUF, el modelo se puede ejecutar en un M5 Max, un DGX Spark o un Gorgon Halo, según las pruebas del autor. Adecuado para equipos que quieren un MoE grande sin infraestructura de centro de datos.
- Experimentación con cuantización mixta: investigadores que estudian el impacto de cuantizar solo los expertos enrutados y mantener el resto en BF16 pueden usar este artefacto como referencia reproducible.
- Evaluación de decodificación especulativa con MTP: la capa MTP incluida en el checkpoint permite probar técnicas de predicción multi-token en el runtime DwarfStar.
- Investigación sobre n-gramas en inferencia: la tabla de n-gramas de 38,15 GiB y las opciones de carga desde disco o RAM permiten medir el efecto de los n-gramas en calidad y latencia.
- Generación de texto conversacional en local: la etiqueta `conversational` y el pipeline de text-generation permiten montar asistentes de diálogo sobre el runtime del autor.
- Pruebas de compatibilidad de hardware: al haberse validado en Metal, CUDA y ROCm, sirve para comparar rendimiento entre plataformas con un mismo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Espacio en disco: 60,86 GiB para el archivo GGUF completo, incluyendo la tabla de n-gramas de 38,15 GiB.
- VRAM/RAM: no se especifica un mínimo. Si se usa `--ngrams-in-ram`, hay que sumar los 38,15 GiB de la tabla a la memoria necesaria para los pesos.
- GPU validadas por el autor: M5 Max (Metal), DGX Spark (CUDA) y Gorgon Halo (ROCm).
- GPU de consumo: no confirmado; el tamaño del artefacto y la tabla de n-gramas hacen improbable su ajuste en GPUs de consumo de gama media.
- Opciones de despliegue: runtime DwarfStar (rama `qwen4-35b`), invocado como `./ds4 -m gguf/Qwen4-35B-A3B-Q4_K-Routed-BF16.gguf -p '...'`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| antirez/qwen4-35b-a3b-gguf | 56,38B (MoE, ~3B activos) | no disponible | Apache 2.0 | GGUF | Cuantización Q4_K de expertos + BF16 resto; tabla de n-gramas de 38,15 GiB |
| Qwen/Qwen4-35B-A3B (base) | 56,38B (MoE, ~3B activos) | no disponible | Apache 2.0 | safetensors/BF16 | Checkpoint original sin cuantizar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una cuantización, no un modelo entrenado: la calidad puede degradarse respecto al BF16 original, especialmente en las proyecciones de expertos cuantizadas a Q4_K.
- El archivo incluye una tabla de n-gramas de 38,15 GiB que, si se carga en RAM, consume una cantidad de memoria considerable.
- El runtime recomendado es DwarfStar; no se confirma compatibilidad con llama.cpp, Ollama, vLLM u otros motores GGUF habituales.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No hay benchmarks publicados que permitan estimar la pérdida de calidad frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antirez/qwen4-35b-a3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint base referenciado en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
