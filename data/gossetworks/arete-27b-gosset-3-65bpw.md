# GossetWorks/Arete-27B-Gosset-3.65BPW

## Resumen

Arete-27B-Gosset-3.65BPW es una cuantizacion del modelo NousResearch/Arete-27B realizada por GossetWorks mediante una tecnica propia denominada "gosset-packed", basada en reticulos E8. Se distribuye en formato safetensors y esta disenada para ejecutarse en GPUs de 16 GB de VRAM, un objetivo agresivo para un modelo cuya designacion comercial indica 27B de parametros. El repositorio tiene acceso restringido y requiere aceptar condiciones en Hugging Face antes de la descarga.

El modelo hereda la arquitectura Qwen3.5 del modelo base (etiqueta `qwen3_5` en el repositorio) y capacidades de vision-lenguaje, segun los tags del autor. La cuantizacion a 3,65 bits por peso reduce el peso en disco a unos 13 GB, aunque el recuento real de parametros en los tensores safetensors asciende a 4.810.711.024, un dato que no cuadra con la nomenclatura "27B" y que conviene verificar antes de cualquier despliegue en produccion.

La relevancia de esta ficha es doble: por un lado, documenta una propuesta de cuantizacion no convencional (reticulos E8 en lugar de los esquemas escalares habituales como GPTQ, AWQ o Q4_K_M); por otro, advierte de la discrepancia entre el nombre del modelo y los parametros reales, algo critico para planificar recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3.5 (segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 4.810.711.024 (segun safetensors); la nomenclatura indica 27B |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Gosset-packed a 3,65 bits por peso (reticulos E8); otras variantes no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | other (terminos personalizados; acceso restringido) |
| Formato de pesos | safetensors (gosset-packed) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base NousResearch/Arete-27B, que a su vez se apoya en la familia Qwen3.5. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovacion tecnica del artefacto es la cuantizacion "gosset-packed": en lugar de cuantizacion escalar por bloques, empaqueta pesos sobre un reticulo E8, un reticulado de dimension 8 con buena densidad de empaquetamiento que permite representar vectores con menos bits manteniendo una distorsion acotada. El resultado declarado es 3,65 bits por peso, lo que explica que un modelo etiquetado como 27B quepa en 13 GB de repositorio.

No hay informacion publica sobre el proceso de calibracion, el conjunto de datos usado para ajustar la cuantizacion ni las metricas de degradacion respecto al modelo original. Tampoco se documenta si el empaquetado E8 requiere un kernel de descompresion especifico o si es compatible con runtimes estandar.

## Capacidades

- Generacion de texto y razonamiento: heredadas del base Qwen3.5, sin evaluacion publicada para esta cuantizacion.
- Vision-lenguaje: el tag `vision-language` indica soporte multimodal, aunque no se detalla la resolucion de imagen ni el codificador visual.
- Codigo y matematicas: previsiblemente presentes por la familia base, sin benchmarks disponibles.
- Tool calling / function calling: no confirmado en la informacion del repositorio.
- Razonamiento multi-paso y agentes: no confirmado.
- Multilingue: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: el objetivo declarado del autor es ejecutar un modelo de gran tamano en tarjetas como RTX 4060 Ti, 4070 Ti Super o 4080; util para prototipado local sin infraestructura de datacenter.
- Experimentacion con cuantizacion en reticulo E8: investigadores interesados en esquemas de compresion alternativos pueden comparar la calidad frente a GPTQ/AWQ a bits equivalentes.
- Evaluacion de vision-lenguaje en local: si el soporte multimodal se confirma, permite probar tareas de captioning o VQA en hardware modesto.
- Fine-tuning ligero sobre el artefacto cuantizado: solo si el formato gosset-packed admite adaptadores; requiere verificacion previa.
- Pruebas de regresion de calidad: comparar salidas del cuantizado frente al base NousResearch/Arete-27B para medir la perdida introducida por la cuantizacion.
- Docencia y demos: el tamano de 13 GB y la ejecucion en 16 GB facilitan talleres practicos sobre cuantizacion y modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 13-16 GB segun el formato empaquetado y el overhead del runtime; el autor apunta a GPUs de 16 GB.
- GPU recomendadas: RTX 4080, RTX 4070 Ti Super, RTX 4060 Ti de 16 GB; A100/H100 sobradas pero desproporcionadas para el tamano.
- Cabe en GPU de consumo: si, en modelos con 16 GB de VRAM como minimo.
- Opciones de despliegue: no confirmadas; el formato gosset-packed probablemente requiere tooling especifico del autor y no es compatible directamente con llama.cpp, vLLM u Ollama sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Arete-27B-Gosset-3.65BPW | 4,81B reales (nominal 27B) | No disponible | other (gated) | Hugging Face, acceso restringido |
| NousResearch/Arete-27B (base) | 27B nominales | No disponible | No disponible | Hugging Face |
| Cuantizaciones GGUF/AWQ de modelos Qwen3.5 | Variable | Variable | Segun base | Amplia en Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre "27B" y los 4.810.711.024 parametros reales en safetensors; verificar antes de asumir capacidades.
- La cuantizacion a 3,65 bits puede degradar tareas sensibles como matematicas, codigo o vision; no hay evaluacion publicada.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el uso automatizado.
- Licencia "other" con terminos no detallados; revisar el texto completo antes de uso comercial.
- Formato gosset-packed no estandar: posible incompatibilidad con runtimes habituales y riesgo de dependencia de tooling del autor.
- Sin informacion sobre sesgos, idiomas o alucinacion del modelo base ni de la cuantizacion.
- Repositorio con pocas descargas (256) y un solo like: escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GossetWorks/Arete-27B-Gosset-3.65BPW
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
