# Jerimyhawk/Amuse-Glummer-30B-v1-heretic-BCQ

## Resumen

Amuse-Glummer-30B-v1-heretic-BCQ es una cuantización BCQ de 30.000 millones de parámetros del modelo coder3101/Amuse-Glummer-30B-v1-heretic, una variante "abliterada" o sin censura del modelo base Muse Glimmer. La publica Jerimyhawk como conversión no oficial orientada específicamente a la GPU AMD BC-250, con un objetivo de peso residente en GPU de 11,1 GiB.

BCQ no es un formato GGUF: es un esquema de cuantización propio de Trecto que solo se ejecuta en el motor PreonStar, con backend Vulkan. El modelo está pensado para despliegues locales en hardware AMD BC-250 y similares, donde la VRAM es muy limitada para un modelo de 30B. El pack es solo de texto: el codificador visual del modelo original no se incluye porque PreonStar no lo soporta.

La relevancia de esta ficha radica en su nicho muy concreto: inferencia local de un modelo 30B en una GPU de consumo con 11 GiB de pesos residentes, con una calidad declarada de KLD 0,0297 y 93,8 % de acuerdo top-1 respecto al BF16 de origen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo Muse Glimmer; no se detalla en la información proporcionada) |
| Parámetros totales | 30.000 millones (según el nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor de ejemplo en el comando de ejecución; no se confirma como máximo) |
| Tipos de cuantización | BCQ (formato propio de Trecto, distinto de GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indica "la misma que el modelo fuente", sin especificar cuál) |
| Formato de pesos | BCQ (solo ejecutable en PreonStar) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Muse Glimmer en la información proporcionada. El modelo derivado es una variante "heretic", término asociado a modelos abliterados o decensurados, obtenida a partir de coder3101/Amuse-Glummer-30B-v1-heretic (commit 22fbe77284). No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable de este repositorio no está en el modelo sino en la cuantización: BCQ aplicado con bcq-quant (commit 9eed3f58f5) y ejecutado con PreonStar (commit 866d38df47). El pack se calibró con texto generado por el comando `corpus` de bcq-quant, retokenizado para Muse Glimmer, y no con el conjunto `cal4a` usado en las publicaciones propias de Trecto, por lo que las cifras de calidad no son directamente comparables con esas fichas. La conversión se realizó de forma automática y no se ha probado en velocidad ni verificado en una BC-250 real.

## Capacidades

- Generación de texto y conversación (pipeline text-generation, etiqueta conversational).
- Modelo decensurado/abliterado: orientado a evitar rechazos de contenido.
- Solo texto: el codificador visual del modelo original no está incluido ni es ejecutable en PreonStar.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en AMD BC-250: el pack está dimensionado para 11,1 GiB de pesos residentes en GPU, lo que permite cargar un modelo de 30B en una BC-250 con Vulkan mediante PreonStar.
- Despliegue en hardware AMD con VRAM limitada: al ejecutarse sobre Vulkan, sirve para equipos con GPU AMD sin soporte CUDA donde no cabe una carga en BF16 o FP16.
- Servidor de texto conversacional: `p36-server` expone una API HTTP con puerto configurable y contexto de 8192 tokens, adecuada para chatbots locales sin conexión.
- Experimentación con modelos decensurados: útil para investigación sobre alineación, rechazo y comportamiento de modelos abliterados en entornos controlados.
- Verificación de calidad de cuantización: el pack incluye `golden_ref.json` y el script `tests/muse_glimmer_check.py` para comparar logits en PyTorch y comprobar la fidelidad de la cuantización en la propia GPU.
- Pruebas de reproducibilidad de pipelines de cuantización: el repositorio documenta los commits exactos de bcq-quant y PreonStar, lo que permite reproducir la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de calidad publicados son métricas de fidelidad de la cuantización frente al BF16 de origen, medidas en PyTorch justo después de GPTQ y antes de agrupar la cabeza de salida, sobre texto retenido y con los 64 tokens más probables:

| Métrica | Valor |
|---|---|
| KL divergence (KLD) media | 0,0297 |
| Acuerdo top-1 | 93,8 % |

Advertencia del autor: estas cifras se calibraron con texto del comando `corpus` de bcq-quant retokenizado para Muse Glimmer, no con el conjunto `cal4a` de las publicaciones de Trecto, por lo que no son directamente comparables. El pack no se ha probado en velocidad ni en una BC-250.

## Requisitos de hardware

- VRAM para pesos residentes en GPU: 11,09 GiB (objetivo de tamaño 11,1 GiB).
- GPU objetivo: AMD BC-250, con backend Vulkan.
- Cabe en GPU de consumo: sí, en AMD BC-250 según el diseño del pack; no se confirma compatibilidad con otras GPU de consumo.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server --vulkan`), versión v2026.12.27 o posterior. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser formato GGUF.
- Latencia y throughput: no disponibles; el autor indica que no se han realizado pruebas de velocidad.
- Comando de ejecución de referencia: `./p36-server --vulkan -m ../Amuse-Glummer-30B-v1-heretic-BCQ --ctx 8192 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jerimyhawk/Amuse-Glummer-30B-v1-heretic-BCQ | 30B (según nombre) | 8192 (ejemplo de ejecución) | KLD 0,0297 frente al BF16 de origen; sin benchmarks de tareas | no disponible | Hugging Face, solo PreonStar |
| coder3101/Amuse-Glummer-30B-v1-heretic (origen) | 30B | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones BCQ de Trecto | no disponible | no disponible | KLD medido con calibración cal4a, no comparable | no disponible | Publicaciones de Trecto |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni avalada por los autores del modelo fuente.
- Formato no estándar: BCQ no es GGUF y solo funciona en PreonStar, lo que limita la portabilidad y las herramientas disponibles.
- Solo texto: el codificador visual del modelo original se excluye y no tiene soporte.
- Sin verificaciones de rendimiento: el pack se convirtió automáticamente y no se ha probado en velocidad ni en una BC-250 real.
- Calidad no comparable con otras fichas BCQ: la calibración usa un corpus distinto (`corpus` de bcq-quant en vez de `cal4a`).
- Modelo decensurado/abliterado: puede generar contenido sensible o inapropiado; requiere filtros y controles adicionales en producción.
- Licencia no especificada en la información disponible: antes de uso comercial hay que consultar la licencia del modelo fuente.
- Idiomas no declarados: no se garantiza el soporte multilingüe.
- Sesgos y riesgo de alucinación: no hay documentación específica en la información proporcionada; aplican las notas de seguridad y limitaciones del modelo fuente.

## Enlaces

- Hugging Face: https://huggingface.co/Jerimyhawk/Amuse-Glummer-30B-v1-heretic-BCQ
- Modelo fuente: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Repositorio PreonStar: https://github.com/Trecto34/PreonStar
- Repositorio bcq-quant: https://github.com/Trecto34/bcq-quant
- Commit de bcq-quant: https://github.com/Trecto34/bcq-quant/commit/9eed3f58f57fe48bc2ca0760c78f077324cc222e
- Commit de PreonStar: https://github.com/Trecto34/PreonStar/commit/866d38df4725c5a1f83f44e3f64c9fc2beabe05f
