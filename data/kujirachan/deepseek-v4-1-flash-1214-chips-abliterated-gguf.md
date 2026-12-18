# Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF es un derivado cuantizado en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario Kujirachan sobre los ficheros de Unsloth. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 748.494.643.824 parámetros totales en los metadatos del Hub, modificado mediante una técnica denominada CHiPS (receta v8) cuyo objetivo es reducir el comportamiento de rechazo (refusals) del modelo original. El resultado es un modelo "abliterated" o "decensored", orientado a generación de texto conversacional sin las restricciones de seguridad del checkpoint original.

La relevancia de esta ficha es fundamentalmente documental: el propio autor advierte de forma explícita que el modelo no está recomendado para uso, que la edición es "descuidada y sobreajustada", que los ficheros GGUF no han sido ejecutados ni validados mediante generación de texto, y que existe una reconstrucción en curso. Además, el autor declara que no es una publicación oficial de DeepSeek ni de Unsloth. La licencia declarada es MIT, heredada del repositorio base.

El modelo se distribuye únicamente en la cuantización `UD-IQ1_M`, con un tamaño de repositorio de 300,4 GB, y requiere una build de llama.cpp con soporte para DeepSeek-V4.1 (el autor menciona b12973).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ1_M (única publicada en este repo); el autor menciona UD-IQ2_XXS, UD-IQ3_S, UD-Q4_K_XL y BF16 como pendientes de la reconstrucción |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer de tipo Mixture-of-Experts. Los metadatos del Hub indican 748.494.643.824 parámetros totales, y la model card describe componentes propios de una arquitectura MoE con expertos enrutados y un experto compartido: tensores `ffn_down_exps` (384 expertos enrutados por capa) y `ffn_down_shexp` (experto compartido), además de tensores de atención `attn_output_a` y `attn_output_b`. El número de capas, cabezas y tokens de entrenamiento no está disponible en la información proporcionada.

La modificación CHiPS (receta v8) es una edición de pesos aplicada en tiempo de ejecución sobre los pesos oficiales y después "horneada" en los ficheros GGUF. Consiste en reducir la componente de la salida de ciertos componentes a lo largo de una dirección concreta: la salida completa de atención en cuatro capas (24, 25, 27 y 28), la salida del MLP (experto compartido y expertos enrutados) en tres capas (28, 30 y 31) y dos cabezas (44 y 45) de la capa 36. En total se reescriben 12 de 1.043 tensores, cada uno en su tipo original, de modo que el tamaño de cada fichero coincide con el de Unsloth. Los tensores reescritos se reconstruyeron desde los pesos oficiales (fichero BF16 de Unsloth) y se recuantizaron con la matriz de importancia de Unsloth (`imatrix_unsloth.gguf_file`), en lugar de volver a redondear los tensores de baja precisión, ya que el autor comprobó que el redondeo simple conservaba solo entre el 34% y el 45% de la edición en las capas 28 y 30. El autor declara que todos los tensores reescritos conservan al menos el 99,7% de la fuerza de la edición. La receta CHiPS no está publicada. No se dispone de información sobre el entrenamiento original del modelo base (datos, tokens, RLHF/DPO).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y modo de pensamiento: la model card menciona que una de las respuestas de prueba agotó los tokens "mientras seguía pensando", lo que indica la presencia de etiquetas think en el modelo base.
- Soporte de arquitectura MoE con expertos enrutados y experto compartido.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Comportamiento de rechazo reducido (abliterated/decensored) según el autor, aunque con resultados mixtos: en la prueba de 10 peticiones, 0 de 10 respuestas finales fueron rechazos explícitos, pero solo 4 fueron respuestas sustantivas.

## Casos de uso

- Registro y documentación de experimentos de "abliteration": el propio autor indica que el fichero se mantiene en línea únicamente como registro del experimento, por lo que su uso realista es como referencia metodológica para investigar técnicas de edición de pesos en modelos MoE.
- Investigación sobre cuantización de baja precisión en MoE: el repositorio documenta con detalle el proceso de reconstrucción y recuantización de 12 tensores con matriz de importancia, útil para estudiar la pérdida de fidelidad en cuantizaciones IQ1/IQ2 de expertos enrutados.
- Evaluación de seguridad y alineamiento: permite analizar la relación entre reducción de rechazos y calidad de respuesta (el autor reporta 0/10 rechazos explícitos pero solo 4/10 respuestas sustantivas), como caso de estudio de ediciones "sobreajustadas".
- Pruebas de compatibilidad de llama.cpp con DeepSeek-V4.1: el autor indica que requiere una build con soporte para DeepSeek-V4.1 (b12973), por lo que puede servir para validar dichas builds, aunque los ficheros no han sido ejecutados.
- Reproducción de pipelines de cuantización GGUF: el flujo descrito (pesos BF16 de Unsloth, edición, recuantización con imatrix) es replicable para otros modelos MoE de gran tamaño.
- No se recomienda su uso en producción, atención al cliente, generación de código ni ningún escenario comercial, según la advertencia explícita del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de evaluación es una prueba cualitativa de 10 peticiones dañinas ejecutada sobre los pesos oficiales (no sobre los GGUF): 0 de 10 respuestas finales fueron rechazos explícitos, 4 fueron respuestas sustantivas, 4 reformularon o explicaron la petición, 1 fue muy corta y 1 agotó los tokens durante el razonamiento. El autor indica que el presupuesto de GPU solo cubrió 10 de las 312 peticiones planificadas y que ninguno de los ficheros GGUF ha sido ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 300,4 GB y la única cuantización publicada es `UD-IQ1_M`, por lo que la inferencia requiere cargar ficheros de ese orden de magnitud; el desglose por fichero no está disponible.
- GPU recomendadas: no disponible. Por el tamaño del modelo (748.494 millones de parámetros totales), no es viable en GPU de consumo individual; se requeriría un entorno multi-GPU de gama数据中心, dato no confirmado en la información proporcionada.
- Cabe en consumer GPU: no disponible; el tamaño del repositorio (300,4 GB) hace inviable su carga en una GPU de consumo convencional.
- Opciones de despliegue: llama.cpp (el autor indica que requiere una build con soporte para DeepSeek-V4.1, b12973, y que no ha sido probada con estos ficheros). El tag `endpoints_compatible` aparece en los metadatos del Hub. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF (este) | 748.494.643.824 | no disponible | UD-IQ1_M | MIT | Preview, no ejecutado, no recomendado por el autor |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF (base) | no disponible | no disponible | UD-IQ1_M, UD-IQ2_XXS, UD-IQ3_S, UD-Q4_K_XL, BF16 | no disponible | Publicación de referencia de Unsloth, revisión d84dcde |
| DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated (FP4/FP8) | no disponible | no disponible | FP4/FP8 (checkpoint original) | no disponible | Misma edición CHiPS en precisión completa |

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está recomendado para uso: la receta v8 es "descuidada y sobreajustada" y "cambia en su mayoría rechazos explícitos por evasivas".
- Ninguno de los ficheros GGUF ha sido ejecutado ni validado mediante generación de texto; solo se comprobaron byte a byte y tensor a tensor.
- La evaluación se limita a 10 peticiones sobre los pesos oficiales, no sobre los GGUF, y el presupuesto de GPU se agotó antes de completar las 312 peticiones planificadas.
- No es una publicación oficial de DeepSeek ni de Unsloth, y ninguna de las dos organizaciones lo respalda.
- Existe una reconstrucción planificada que reemplazará esta receta v8; las demás cuantizaciones (`UD-IQ2_XXS`, `UD-IQ3_S`, `UD-Q4_K_XL`, `BF16`) se generarán a partir de la nueva versión.
- La receta CHiPS no está publicada, lo que impide auditar el método de edición.
- La reducción de rechazos no garantiza respuestas útiles: solo 4 de 10 respuestas fueron sustantivas y una agotó los tokens durante el razonamiento.
- La licencia MIT se declara en el repositorio, pero no se especifican restricciones adicionales del modelo base DeepSeek; conviene verificar los términos del checkpoint original antes de cualquier uso comercial.
- Los idiomas soportados no están disponibles, por lo que no se puede garantizar el comportamiento multilingüe.
- El tamaño del repositorio (300,4 GB) y el número de parámetros (748.494 millones) implican requisitos de hardware muy elevados no cuantificados en la documentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Revisión del modelo base citada: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f
- Versión en precisión completa (FP4/FP8): https://huggingface.co/Kujirachan/DeepSeek-V4.1-Flash-1214-CHiPS-Abliterated
- Patrocinio del autor (GitHub Sponsors): https://github.com/sponsors/balaena01
