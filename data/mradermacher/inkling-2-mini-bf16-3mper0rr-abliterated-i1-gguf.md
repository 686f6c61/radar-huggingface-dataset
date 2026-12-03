# mradermacher/Inkling-2-mini-BF16-3MPER0RR-Abliterated-i1-GGUF

## Resumen

Inkling-2-mini-BF16-3MPER0RR-Abliterated-i1-GGUF es una cuantización GGUF del modelo base Inkling-2-mini-BF16-3MPER0RR-Abliterated, publicada por el usuario mradermacher. El modelo original es un transformer con arquitectura de bucle (looped transformer) y mezcla de expertos (MoE), con 26.070.385.152 parámetros totales según los safetensors del repositorio. La ficha del autor lo etiqueta como modelo conversacional y de visión, con licencia Apache 2.0.

Este repositorio concreto no contiene los pesos originales en precisión completa, sino un conjunto de cuantizaciones GGUF generadas con imatrix (i1) para su uso con llama.cpp y herramientas compatibles. El tamaño del repositorio (311,6 GB) refleja la acumulación de todas las variantes de cuantización, desde IQ1_S hasta Q6_K, además del fichero imatrix auxiliar.

Su relevancia práctica es la de permitir ejecutar localmente un modelo MoE de 26.000 millones de parámetros en hardware de consumo, a costa de una pérdida de calidad que crece a medida que baja el número de bits. La información pública disponible sobre el modelo original es muy escasa: no se detallan datos de entrenamiento, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (inglés; según la model card del autor) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer con bucles (looped transformer), en el que un bloque se reutiliza varias veces, combinado con mezcla de expertos (MoE). El nombre del repositorio indica que el checkpoint original está en BF16 y que este repositorio es una conversión y cuantización del mismo. La model card menciona además que se trata de un modelo de visión, con ficheros mmproj (si existen) alojados en el repositorio estático.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de las etiquetas del autor (looped transformer, MoE, vision). Las cuantizaciones se han generado con imatrix, un método que calibra la cuantización con un conjunto de datos de calibración para mejorar la calidad por bit.

## Capacidades

- Generación de texto conversacional (la pipeline no está declarada, pero la etiqueta "conversational" así lo indica).
- Capacidad de visión según la model card del autor (ficheros mmproj en el repositorio estático).
- Arquitectura MoE, con activación selectiva de expertos (número de expertos activos no disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Inferencia local en hardware de consumo: las variantes IQ2/IQ3 (entre 9,7 y 13,8 GB) permiten ejecutar el modelo en GPUs de 12-16 GB mediante llama.cpp, útil para prototipado sin acceso a la nube.
- Despliegue en servidores con GPU única: la variante Q4_K_M (17,6 GB) cabe en una RTX 4090 de 24 GB y ofrece un equilibrio razonable entre tamaño y calidad para tareas conversacionales.
- Experimentación con arquitecturas MoE y transformers con bucles: el modelo sirve para estudiar el comportamiento de estas arquitecturas en entornos de investigación con recursos limitados.
- Pipelines de generación de texto en inglés: al estar entrenado solo en inglés, es adecuado para tareas de redacción y resumen en ese idioma, no para castellano.
- Evaluación de cuantizaciones: el repositorio incluye múltiples niveles (de IQ1_S a Q6_K), lo que permite medir la degradación de calidad por bit en un mismo modelo.
- Prototipos de aplicaciones con visión: si se descargan los ficheros mmproj del repositorio estático, puede usarse para tareas de descripción de imágenes en local, aunque la información publicada sobre esta capacidad es mínima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9 y 10 GB para IQ2_XXS/IQ2_XS, alrededor de 12-14 GB para IQ3, unos 16-18 GB para Q4_K_S/Q4_K_M, y 20 GB o más para Q5/Q6.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y superiores; RTX 4080/4070 Ti (12-16 GB) para IQ2/IQ3; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, desde IQ1_S (8,7 GB) en GPUs de 8-10 GB, con calidad muy degradada en los niveles más bajos.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el repositorio está etiquetado como endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-mini (este repo, GGUF) | 26.070.385.152 | no disponible | apache-2.0 | GGUF |
| Inkling-2-mini-BF16-3MPER0RR-Abliterated (base) | 26.070.385.152 | no disponible | apache-2.0 | safetensors/BF16 |
| Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF (cuantizaciones estáticas) | 26.070.385.152 | no disponible | apache-2.0 | GGUF |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara inglés como idioma; el rendimiento en castellano no está garantizado.
- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "very low quality".
- El modelo original ha sido "abliterated", lo que puede alterar su comportamiento en materia de rechazo de contenido sensible; conviene evaluarlo antes de usarlo en producción.
- No hay datos publicados sobre sesgos, tasa de alucinación ni evaluación de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben verificarse por separado.
- La información sobre capacidades de visión y tool calling es mínima; no debe asumirse su funcionamiento sin pruebas.
- El tamaño del repositorio (311,6 GB) implica descargas largas si se quieren varias variantes; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-mini-BF16-3MPER0RR-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-mini-BF16-3MPER0RR-Abliterated-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Inkling-2-mini-BF16-3MPER0RR-Abliterated-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
