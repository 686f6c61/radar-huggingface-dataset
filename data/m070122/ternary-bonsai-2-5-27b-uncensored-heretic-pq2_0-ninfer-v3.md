# m070122/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-PQ2_0-NInfer-v3

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-Heretic-PQ2_0-NInfer-v3 es un artefacto de inferencia empaquetado por el usuario m070122 para el runtime NInfer v3. No es un modelo entrenado desde cero, sino una conversión reproducible del modelo OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF (una versión abliterated y sin censura de Ternary-Bonsai 2.5 27B) a la codificación ternaria PQ2_0 de 2,125 bits por peso, con cabecera de borrador especulativo MTP y torre de visión Qwen3.8-27B en BF16.

El modelo subyacente parte de la arquitectura Qwen3.8-27B (28.452.676.336 parámetros, dimensión de embedding 5120, vocabulario de 248.320 tokens y contexto de entrenamiento de 262.144 tokens) y aplica una edición de abliteración sobre las capas 27 a 62 para eliminar la dirección de rechazo. El resultado es un modelo multimodal imagen-texto de 27B con pesos mayoritariamente ternarios, orientado a despliegue con memoria reducida.

Su relevancia es fundamentalmente práctica: comprime un modelo de 27B a un artefacto de 7,9 GB, lo que permite ejecutarlo en hardware donde un modelo de ese tamaño en BF16 no cabría. Requiere, sin embargo, un fork específico del runtime (iamwavecut/ninfer-all), ya que las compilaciones estándar de NInfer rechazan los tensores `t2_g128_fp16` y `hadamard_signs`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.8-27B, con torre de visión y cabecera MTP especulativa |
| Parametros totales | 28.452.676.336 (28,45B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | Ternaria PQ2_0 (2,125 bits por peso) para proyecciones de texto; bf16, fp32, q4_0, int32, q4_g64_fp16, q5_g64_fp16, q6_g64_fp16, q8_g32_fp16 y t2_g128_fp16 en tensores auxiliares |
| Idiomas soportados | Ingles, chino, japones y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (artefacto propio de NInfer v3), 7.916 GB, SHA256 9012507628c44ef95daea87106fa6ee43fa3642a25ded5aadabfe28b5f2aec1d |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B: un transformer denso de 64 capas con dimensión de embedding 5120 y un vocabulario de 248.320 tokens. Sobre esa base, Prism ML produjo Ternary-Bonsai 2.5 27B, una versión pre-cuantizada en ternario con cabecera de borrador MTP (multi-token prediction) de bloque 64, y OS-Software aplicó después una edición de abliteración conocida como Heretic: una modificación OT-Ridge sobre las capas 27 a 62 más la eliminación de la dirección de rechazo en capas intermedias, escrita directamente en los pesos ternarios.

La conversión a NInfer v3 la realiza la herramienta `tools.convert` del fork iamwavecut/ninfer-all con la receta `bonsai2_27b_ternary`, en 233,91 segundos. Las proyecciones de texto, la cabeza de salida y la tabla de tokens se importan como códigos ternarios PQ2_0 con escalas binary16 por cada 128 pesos, rotadas con Hadamard mediante el tensor auxiliar `hadamard_signs`. Los controles y normas GDN se guardan en BF16 y FP32 de forma sin pérdida. La torre de visión procede del `mmproj` BF16 oficial de Prism ML y se convierte a formatos groupwise q4/q5/q6/q8. La cabeza de propuesta usa las filas de salida de los 131.072 tokens más frecuentes del ranking de NInfer, salvo que se active `--full-draft-head`.

## Capacidades

- Generación de texto y razonamiento sobre un modelo base de 27B con contexto de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de visión Qwen3.8-27B.
- Decodificación especulativa con cabecera MTP de bloque 64 para acelerar la generación.
- Capacidades multilingües en inglés, chino, japonés y otras lenguas.
- Comportamiento sin censura (abliterated), con los sesgos y riesgos que ello implica.
- Plantilla de chat `qwen3_8.jinja` fijada por NInfer.
- Soporte de tool calling y agentes: no documentado explícitamente en la información disponible.

## Casos de uso

- Despliegue en hardware con VRAM limitada: el artefacto ocupa 7,9 GB, por lo que un modelo de 27B puede servirse en GPUs de consumo alto o en nodos con memoria ajustada, donde la versión BF16 no cabría.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer y razonar sobre contenido de capturas, diagramas o páginas escaneadas junto a texto largo.
- Análisis de corpus extensos: con 262.144 tokens de contexto se pueden ingerir informes completos o bases de código medianas en una sola pasada.
- Investigación sobre alineación y abliteración: sirve como objeto de estudio para analizar cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo en distintas tareas.
- Generación asistida con latencia reducida: la cabecera MTP permite decodificación especulativa, útil en entornos interactivos donde importa el tiempo por token.
- Evaluación de cuantización ternaria: permite medir la degradación de calidad de PQ2_0 frente a BF16 en tareas concretas de razonamiento y visión.
- Experimentación multilingüe en inglés, chino y japonés con un único artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 7,916 GB, por lo que se necesita al menos esa cifra más el espacio de contexto y caché KV; con 262.144 tokens de contexto la caché KV puede ser muy exigente y conviene limitar la ventana en producción.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, encaja en GPUs de 12-16 GB o superiores, aunque la latencia dependerá del ancho de banda de memoria.
- GPU de consumo: previsiblemente cabe en tarjetas de 12 GB o más, aunque no hay confirmación del autor.
- Opciones de despliegue: exclusivamente `ninfer-serve` del fork iamwavecut/ninfer-all (commit 6a5a4feb122c05b9b5a110ab67bb88d744c48240), con CUDA driver 13.0. Las compilaciones estándar de NInfer rechazan el archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este artefacto (NInfer v3) | 28,45B | 262.144 | `.ninfer` ternario PQ2_0 | Apache-2.0 | Requiere fork iamwavecut/ninfer-all |
| OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF | 28,45B | 262.144 | GGUF ternario | Apache-2.0 | Fuente directa; ejecutable en llama.cpp |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 28,45B | 262.144 | GGUF ternario | Apache-2.0 | Versión con censura estándar; incluye mmproj BF16 |
| Qwen/Qwen3.8-27B | 28,45B | 262.144 | safetensors BF16 | Apache-2.0 | Modelo original sin cuantizar; requiere mucha más VRAM |

## Limitaciones y advertencias

- Modelo abliterated y sin censura: puede generar contenido sensible, ofensivo o ilegal según el contexto; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a un modelo de 27B, agravado por la cuantización ternaria de 2,125 bits por peso, que puede degradar la precisión en tareas de razonamiento fino.
- Dependencia de un fork no oficial de NInfer: las compilaciones estándar rechazan el archivo por los tensores `t2_g128_fp16` y `hadamard_signs`, lo que limita la portabilidad y el soporte.
- La caché KV para 262.144 tokens puede exceder la VRAM disponible en GPUs de consumo; conviene truncar el contexto.
- Idiomas documentados limitados a inglés, chino y japonés; el rendimiento en castellano no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento sin censura traslada al desplegador la responsabilidad legal sobre el contenido generado.
- El artefacto tiene 52 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/m070122/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-PQ2_0-NInfer-v3
- Modelo fuente abliterated: https://huggingface.co/OS-Software/Ternary-Bonsai-2.5-27B-Uncensored-Heretic-GGUF
- Modelo ternario base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime NInfer: https://github.com/Neroued/ninfer
- Fork con soporte v3: https://github.com/iamwavecut/ninfer-all
- Commit de conversión: https://github.com/iamwavecut/ninfer-all/commit/6a5a4feb122c05b9b5a110ab67bb88d744c48240
