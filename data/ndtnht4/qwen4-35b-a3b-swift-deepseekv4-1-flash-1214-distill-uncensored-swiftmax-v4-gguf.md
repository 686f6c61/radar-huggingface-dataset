# NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-GGUF

## Resumen

Swift-Max v4 es una cuantización GGUF de un modelo derivado de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 20.480 millones de parámetros en los pesos publicados en el Hub. El autor de la cuantización es NDTNHT4, que parte de un checkpoint BF16 propio, a su vez fusión de UkisAI Swift y un adaptador Swift-Max v4 de jadaspecialist, con nombre de receta "DeepSeekV4.1-FLASH-1214-Distill-Uncensored". El repositorio se publicó el 26 de diciembre de 2026 y la model card indica que el modelo original es Qwen4, con copyright de Alibaba Cloud.

El problema que resuelve es permitir la ejecución de un modelo Qwen4 MoE de aproximadamente 35B parámetros nominales (A3B, es decir, unos 3B activos) en equipos con GPU de consumo o CPU, mediante una asignación mixta RCO (rate-coded quantization) y una tabla de embeddings por capa (PLE) separada en Q8_0. La distribución se hace en dos archivos que deben descargarse juntos: el cuerpo del modelo en Q3_K mixto (16,61 GB) y la tabla PLE en Q8_0 (21,76 GB), con un total de 38,38 GB. El modelo base aporta las etiquetas de razonamiento, programación y conversación.

La relevancia está en el formato de cuantización novedoso para llama.cpp, que requiere un build con soporte de `qwen4exp`, `--ple` y `--lazy-mode`, y en que la model card advierte que la liberación no incluye proyector de visión ni resultados de benchmarks. Es un lanzamiento experimental, con cero descargas y cero likes en el momento de la consulta, orientado a usuarios que quieran probar Qwen4 MoE en local con el ecosistema ggml.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `moe`, `qwen4exp`), con embeddings por capa (PLE) en tabla externa y capa MTP |
| Parametros totales | 20.480.458.752 (pesos completos en el Hub); nombre del modelo indica 35B-A3B |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B; dato exacto no disponible) |
| Longitud de contexto | no disponible (la prueba en la model card usa 4.096 tokens) |
| Tipos de cuantizacion | Cuerpo RCO mixto Q3_K (media de 3,4985 bits por peso excluyendo embeddings, PLE y MTP); tabla PLE en Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos archivos: `Qwen4-35B-A3B-Swift-Max-v4-RCO-Q3_K.gguf` (16,61 GB) y `ple-Qwen4-35B-A3B-Swift-Max-v4-Q8_0.gguf` (21,76 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos basado en Qwen4, según las etiquetas `qwen4`, `qwen4exp`, `moe`, `swift` y `deepseek-distill`. La cuantización emplea una asignación mixta RCO sobre 911 tensores del GGUF principal, con una media de 3,4985 bits por peso excluyendo los embeddings de tokens, la tabla PLE externa y la capa MTP. Los embeddings por capa (PLE) se almacenan en un segundo archivo Q8_0 que llama.cpp carga mediante la opción `--ple`, lo que permite mantener más precisión en esa componente mientras el cuerpo del transformer va en Q3_K.

No hay datos de entrenamiento disponibles en la model card: se desconoce el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. La model card indica que el checkpoint BF16 de origen fusiona UkisAI Swift con el adaptador Swift-Max v4 de jadaspecialist, con nombre de receta "DeepSeekV4.1-FLASH-1214-Distill-Uncensored". También indica que se omitió la ablación de dirección de rechazo de la receta Q8_0 anterior y que el comportamiento de rechazo no se ha probado. Las verificaciones realizadas fueron: que los 911 tensores seguían la asignación prevista y que la conversión de PLE coincidía con 384 filas muestreadas.

## Capacidades

- Generación de texto y conversación multi-turno (etiquetas `conversational` y `text-generation`).
- Razonamiento con etiquetas think, por las etiquetas `reasoning` y `deepseek-distill`.
- Generación de código, etiqueta `coding`.
- Carga en llama.cpp con tabla PLE externa, modo perezoso (`--lazy-mode`) y capa MTP (multitoken prediction) presente en el formato.
- No dispone de visión: la model card indica explícitamente que no incluye proyector.
- Soporte multilingüe: la model card solo documenta una prueba de capital de Vietnam en inglés, por lo que el soporte de idiomas no está especificado.
- Tool calling, function calling y agentes: no documentado en la información disponible.
- La model card solo documenta dos generaciones de prueba en CPU: 17 + 25 devolvió 42 y la capital de Vietnam devolvió "Hà Nội", con contexto de 512 tokens y decodificación greedy.

## Casos de uso

- Laboratorio de cuantización: validar que un modelo Qwen4 MoE funcione en llama.cpp con soporte de `qwen4exp`, `--ple` y `--lazy-mode` antes de integrarlo en un pipeline de producción.
- Inferencia local en workstation: ejecutar una generación conversacional o matemática en un equipo con 48 GB de RAM o VRAM usando ambos archivos, con contexto corto de 4.096 tokens y modo lazy activado.
- Pruebas de razonamiento y código en entornos de I+D: aprovechar las etiquetas `reasoning` y `coding` para generar borradores de código o resolver problemas aritméticos, siempre midiendo calidad con corpus propios, ya que no hay benchmarks publicados.
- Evaluación de arquitecturas PLE: servir como referencia práctica de cómo cargar embeddings por capa en archivos externos Q8_0 y comprobar el impacto de memoria y latencia frente a un GGUF monolítico.
- Reproductibilidad y auditoría del modelo: verificar las sumas SHA256 con `sha256sum -c SHA256SUMS` y comparar las 384 filas muestreadas de la PLE con la fuente BF16.
- Experimentación sin filtros orientada a investigación: el nombre indica "Uncensored", aunque la model card avisa de que el comportamiento de rechazo no está probado y de que se omitió la ablación de dirección de rechazo; no se recomienda para producción sin evaluar antes la exposición a contenido inadecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta dos comprobaciones cortas en CPU (17 + 25 = 42 y capital de Vietnam = Hà Nội) con contexto de 512 tokens, decodificación greedy y carga perezosa; esas pruebas no miden rendimiento en contexto largo ni precisión de MTP.

## Requisitos de hardware

- Descarga total de pesos: 38,38 GB (38,38 GB con SHA256SUMS), frente a 35,74 GiB indicados como tamaño completo.
- Memoria en tiempo de ejecución: depende de la longitud de contexto, del offloading y de cómo se cargue la tabla PLE; como mínimo, sumar los 16,61 GB del cuerpo Q3_K y los 21,76 GB de la tabla PLE en Q8_0.
- No cabe en GPU de consumo de 8-16 GB; el cuerpo Q3_K de 16,61 GB entra por sí solo en una RTX 4090 (24 GB), pero con la PLE Q8_0 completa (21,76 GB) haría falta repartir carga entre GPU y RAM.
- GPU recomendadas: A100 40/80 GB o H100 para carga completa sin offloading; en RTX 4090 o L40S (48 GB) es posible con el modo perezoso y offloading parcial de la PLE.
- Despliegue: llama.cpp con compilación que soporte `qwen4exp`, `--ple` y `--lazy-mode`; el ejemplo de la model card usa `llama-cli` con `-c 4096` y `--lazy-mode on`. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Verificador: `sha256sum -c SHA256SUMS` en el mismo directorio de descarga.
- Latencia y throughput: no disponibles; solo se menciona que las comprobaciones se hicieron en CPU y no miden contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Max v4 GGUF (NDTNHT4) | 20.480 millones en pesos del Hub; 35B-A3B nominales | no disponible (prueba a 4.096) | Apache 2.0 | GGUF Q3_K + PLE Q8_0 | sin benchmarks publicados | 0 descargas, 0 likes; publicado 26-12-2026 |
| Qwen4-35B-A3B-Swift-Max v4 BF16 (NDTNHT4) | 35B-A3B (mismo origen) | no disponible | Apache 2.0 | safetensors/BF16 | sin benchmarks publicados | checkpoint base en el Hub |
| UkisAI Swift-Qwen4-35B-A3B | 35B-A3B (origen de la fusión) | no disponible | no disponible | no disponible | no disponible | https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B |
| Qwen4 original (Alibaba Cloud) | 35B-A3B | no disponible | no disponible | no disponible | no disponible | referenciado como modelo original en la model card |

No hay datos de benchmarks comparativos en la información proporcionada; las diferencias documentadas se limitan al formato (GGUF con PLE externa frente a BF16) y a la receta de fusión.

## Limitaciones y advertencias

- Sesgos: no hay estudio documentado; el modelo proviene de un ajuste sin filtrado ("Uncensored") y de una destilación de DeepSeekV4.1-FLASH cuya composición de datos se desconoce.
- Riesgo de alucinación: sin benchmarks publicados; las únicas verificaciones son dos preguntas cortas en CPU, por lo que la calidad factual no está acreditada.
- Contexto: la model card usa `-c 4096` en el ejemplo de ejecución y las pruebas se hicieron con 512 tokens; no hay datos de rendimiento en contexto largo ni de precisión de MTP.
- El archivo PLE debe cargarse explícitamente con `--ple`; si se omite o los archivos no están juntos, la ejecución es incorrecta. Es imprescindible compilar llama.cpp con soporte de `qwen4exp`, `--ple` y `--lazy-mode`; las versiones estándar de llama.cpp no son compatibles.
- Licencia: Apache 2.0, con permisos comerciales, pero la model card atribuye Qwen4 original a Alibaba Cloud como copyright 2026 y no se especifica la licencia del adaptador de jadaspecialist ni de UkisAI Swift; conviene revisar las páginas de ambos antes de producción.
- El comportamiento de rechazo no está probado y se omitió la ablación de dirección de rechazo de la receta anterior; el modelo puede responder a peticiones sensibles.
- No incluye proyector de visión; las capacidades multimodales no están disponibles.
- Repositorio recién publicado sin descargas ni validación externa; conviene auditar con `sha256sum -c SHA256SUMS` antes de usarlo.
- Idiomas no documentados; la única prueba de idioma es la capital de Vietnam.

## Enlaces

- Hugging Face GGUF: https://huggingface.co/NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-GGUF
- Checkpoint BF16 base: https://huggingface.co/NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-BF16 (revisión b0f5694692e3e9a04a5d9800bbde2f1398b35680)
- UkisAI Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Adaptador Swift-Max v4 de jadaspecialist: https://huggingface.co/jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE/tree/51736239ae4cee1c99db5ca02e7927d7e95d1638/adapters/swift_max_v4
- Archivo de cuantización: https://huggingface.co/NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-GGUF/blob/main/Qwen4-35B-A3B-Swift-Max-v4-RCO-Q3_K.gguf
- Tabla PLE Q8_0: https://huggingface.co/NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-GGUF/blob/main/ple-Qwen4-35B-A3B-Swift-Max-v4-Q8_0.gguf
- Licencia del repositorio: https://huggingface.co/NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-GGUF/blob/main/LICENSE
- Sumas de verificación SHA256: https://huggingface.co/NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-GGUF/blob/main/SHA256SUMS
