# mradermacher/Qwen4-35B-A3B-Uncensored-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo `kitaniai/Qwen4-35B-A3B-Uncensored`. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos comprimidos en multiples niveles de cuantizacion (Q2_K, IQ3_M, Q4_K_M, Q5_K_M, Q6_K, IQ1_S, entre otros) para facilitar su ejecucion en hardware de consumo mediante llama.cpp y derivados.

El nombre sugiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, pero esta informacion no aparece verificada en la model card ni en los metadatos del repositorio. El campo de parametros totales reportado en safetensors (97.310.637) no es coherente con la nomenclatura del nombre, lo que impide confirmar el tamano real.

La relevancia de este repositorio es limitada por el momento: cero descargas, cero likes, creado y actualizado en la misma fecha (5 de diciembre de 2026) y sin licencia, idiomas ni pipeline declarados. Se desconoce el origen de los datos de entrenamiento y el proceso de alineacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE) |
| Parametros totales | no disponible (metadatos safetensors: 97.310.637; el nombre indica 35B-A3B) |
| Parametros activos | no disponible (el nombre sugiere 3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre `Qwen4-35B-A3B` sugiere una familia Qwen de cuarta generacion con arquitectura MoE (35.000 millones de parametros totales, 3.000 millones activos), pero no hay confirmacion en la model card. El sufijo `Uncensored` indica que el modelo base fue sometido a un proceso de eliminacion o reduccion de rechazos (abliteration o fine-tuning sin filtros de seguridad), aunque no se documenta la tecnica empleada.

Las cuantizaciones se han generado con `quantize_version: 2` y `output_tensor_quantised: 1`, usando pesos ponderados con matriz de importancia (imatrix, etiquetada como `nicoboss`). El proceso de conversion es `hf`. No se documentan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineacion.

## Capacidades

- Generacion de texto autoregresiva (asumido por el formato GGUF, no verificado).
- Razonamiento y codigo: no confirmado en la documentacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking con etiquetas think: no disponible.
- Vision o audio: no disponible.
- Al ser una variante "Uncensored", se espera una menor tasa de rechazos ante peticiones que el modelo base rechazaria, aunque no se cuantifica.

## Casos de uso

- Ejecucion local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten desplegar el modelo en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, siempre que el tamano real se confirme.
- Prototipado de pipelines sin restricciones de contenido: util para investigacion sobre alineacion y seguridad, comparando respuestas del modelo censurado frente al "uncensored".
- Evaluacion de cuantizaciones: el repositorio ofrece 24 variantes, lo que permite medir la degradacion de calidad entre niveles (Q2 frente a Q6) en tareas concretas.
- Despliegue en CPU o hardware mixto: los formatos IQ1/IQ2 permiten inferencia en equipos con poca memoria, a costa de una perdida notable de calidad.
- Generacion de texto creativo sin filtros: escenarios de ficcion o escritura donde los rechazos del modelo base resultan un obstaculo.
- Fine-tuning posterior sobre los pesos GGUF: no recomendado directamente, pero puede servir como referencia para reconstruir el modelo en formato safetensors si se localiza el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Si el modelo confirma 35B totales, las cuantizaciones Q4_K_M rondarian 20-22 GB, IQ2_M unos 12-13 GB y Q6_K unos 28-30 GB.
- GPU recomendadas: no disponible. Si se confirma el tamano, una RTX 4090 (24 GB) podria ejecutar Q4_K_M o IQ4_XS; una RTX 3090 (24 GB) en el mismo rango; A100/H100 para Q6_K o Q8.
- Cabe en GPU de consumo: probablemente en RTX 4090/3090 con cuantizaciones Q4 o inferiores, sujeto a verificacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables verificables en la informacion proporcionada, y el tamano real del modelo no esta confirmado.

## Limitaciones y advertencias

- El campo de parametros totales en safetensors (97,3 millones) contradice el nombre del modelo (35B), lo que sugiere metadatos erroneos o un fallo en el proceso de publicacion.
- Sin licencia declarada: no se puede asumir uso comercial permitido. La licencia del modelo base (`kitaniai/Qwen4-35B-A3B-Uncensored`) tampoco se documenta en este repositorio.
- Cero descargas y cero likes: no hay validacion comunitaria de la calidad ni de la integridad de los pesos.
- El caracter "Uncensored" implica mayor riesgo de generar contenido danino, ofensivo o inexacto; no apto para produccion sin moderacion adicional.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones de baja precision (IQ1, IQ2, Q2).
- La perdida de calidad por cuantizacion agresiva no esta medida ni documentada.
- No se declaran idiomas soportados; el rendimiento en castellano es desconocido.
- El repositorio se creo y actualizo en el mismo instante, lo que sugiere una publicacion automatizada sin revision manual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-i1-GGUF
- Modelo base citado: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- Perfil del autor: https://huggingface.co/mradermacher
