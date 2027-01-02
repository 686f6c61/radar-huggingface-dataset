# Me-Daniel/Qwen4-35B-A3B-15GB-GGUF

## Resumen

Me-Daniel/Qwen4-35B-A3B-15GB-GGUF es una familia de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Me-Daniel y orientada a equipos con memoria limitada: GPUs de 10 a 24 GB y Macs con Apple Silicon de 16 a 32 GB. El modelo base es un mixture-of-experts de 35 000 millones de parámetros con 3000 millones de parámetros activos por token y una tabla n-gram de 20 000 millones de parámetros que llama.cpp lee desde el SSD, de modo que no ocupa VRAM.

La aportación principal del autor es una mezcla de cuantización propia llamada DMix (mixed by measured drift), construida a partir de los tensores ajustados de Unsloth y con los bits reasignados según la deriva medida frente al modelo original. Según la model card, cada uno de los cinco tamaños publicados ocupa la misma memoria de GPU que su equivalente de Unsloth pero queda entre un 2,7 % y un 3,6 % más cerca del modelo original en texto de validación. La variante de 15 GB (DMix-IQ2_M) es la recomendada para GPUs de 16 GB sin pantalla y para Macs de 24 GB.

La arquitectura del modelo base es híbrida: 40 capas, de las cuales cada cuarta capa usa atención dispersa y las otras 30 usan atención lineal. La publicación tiene 50 469 descargas y una actualización el 1 de enero de 2027 que sustituye el fichero de 11,8 GB por uno nuevo con mejor rendimiento en prompts largos en NVIDIA. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (cada 4.ª capa con atención dispersa, resto con atención lineal); 40 capas; MTP disponible |
| Parametros totales | 35 000 millones (35B); los metadatos del Hub indican 56 376 690 560 parámetros de pesos completos, incluida la tabla n-gram de 20 000 millones |
| Parametros activos | 3000 millones (3B) |
| Longitud de contexto | Hasta 64K según el fichero y la memoria disponible; 32K en la configuración estándar |
| Tipos de cuantizacion | GGUF DMix-IQ1_S (9,7 GB), DMix-IQ2_XXS (11,8 GB), DMix-IQ2_XS (12,9 GB), DMix-IQ2_M (15 GB) y DMix-IQ4_XS (20 GB); caché KV cuantizable a q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero mmproj-Qwen4-35B-A3B-Q8_0.gguf de 0,6 GB para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts de 35B con 3B activos y una ventana habitual de 32K tokens, ampliable a 64K en las configuraciones de menor huella de memoria. La arquitectura combina 40 capas: cada cuarta capa emplea atención dispersa y las 30 restantes atención lineal, una combinación pensada para reducir el coste de atención en secuencias largas. La model card menciona además soporte de MTP (multi-token prediction), utilizable con decodificación especulativa en llama.cpp, y una tabla n-gram de 20B parámetros que se mantiene en SSD (11,5 GB) y se consulta desde disco.

Las cuantizaciones de esta publicación no proceden de un entrenamiento propio: se construyen a partir de los tensores ya ajustados por Unsloth y aplican la mezcla DMix, que reasigna bits según la deriva medida frente al modelo original. El fichero de 15 GB (DMix-IQ2_M) queda, según el autor, un 3,6 % más cerca del original que UD-IQ2_M de Unsloth con el mismo consumo de memoria de GPU. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El aviso de actualización indica que el fichero de 11,8 GB se sustituyó el 1 de enero de 2027 por otro equivalente en calidad pero 1,9 veces más rápido en lectura de prompts largos en una RTX 4090 con la versión de llama.cpp probada.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking activado por defecto; el autor recomienda muestreo temp 1.0, top-p 0.95 y top-k 20 para este modo.
- Comprensión de imágenes: fotos, capturas de pantalla y gráficos, mediante el módulo mmproj Q8_0 de 0,6 GB; puede desactivarse con `--no-mmproj` o mantenerse en memoria de CPU con `--no-mmproj-offload`.
- Codificación de prompts largos mediante atención lineal y dispersa, con 32K de contexto estándar y 64K en configuraciones concretas.
- Modo MoE con solo 3B de parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso de 35B.
- Decodificación especulativa mediante MTP, mencionada en la model card para mejorar el throughput.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en GPU de 16 GB: el fichero DMix-IQ2_XS (12,9 GB) ocupa 13,1 GiB de 16 GiB a 32K de contexto, dejando margen para el escritorio, y permite un chatbot conversacional sin depender de la nube.
- Análisis de documentos técnicos extensos en Mac de 24 GB: con el fichero de 15 GB y 32K de contexto, el modelo puede resumir informes e informes técnicos de decenas de páginas usando las capas de atención lineal para mantener el coste bajo en secuencias largas.
- Análisis de capturas y gráficos: el módulo de visión permite consultar una gráfica o una captura de error y pedir explicación; encaja en un portátil con GPU de 16 GB usando el fichero de 12,9 GB con el lector de imágenes en memoria de GPU.
- Despliegue en estaciones con GPU de 24 GB: el fichero DMix-IQ4_XS (20 GB) ocupa 20,0 de 24 GiB a 32K y ofrece la mejor aproximación al modelo original de los cinco tamaños.
- Desarrollo sobre RTX 4090: la actualización del 1 de enero indica una mejora de 1,9 veces en la velocidad de lectura de prompts largos con el fichero de 11,8 GB, relevante para tareas de relleno de contexto repetido.
- Servidor local con llama-server en Apple Silicon: las Mac de 16 GB pueden ejecutar el fichero de 9,7 GB con contexto de 32K y alrededor de 9,4 de 10,7 GiB de memoria de GPU, útil para prototipos de agentes conversacionales.
- Experimentación con decodificación especulativa: el soporte de MTP en llama.cpp permite medir mejoras de throughput en entornos de investigación con estos GGUF sin necesidad de hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta comparaciones de calidad relativas frente a las cuantizaciones de Unsloth: el fichero de 9,7 GB queda un 3,2 % más cerca del original que UD-IQ1_S, el de 11,8 GB un 2,8 % frente a UD-IQ2_XXS, el de 12,9 GB un 3,2 % frente a UD-IQ2_XS, el de 15 GB un 3,6 % frente a UD-IQ2_M y el de 20 GB un 2,7 % frente a UD-IQ4_XS. En cifras de velocidad se menciona 135 tokens/s en una L40S con el fichero de 11,8 GB a 16K, que caen a 18 tokens/s si se mueven las cuatro últimas capas de expertos a CPU.

## Requisitos de hardware

- GPU de 10 GB (RTX 3080): fichero DMix-IQ1_S de 9,7 GB, solo texto, 9,9 GiB a 32K es demasiado ajustado con pantalla; 9,2 GiB a 16K con caché KV q8_0.
- GPU de 12 GB (RTX 3060 12 GB, RTX 4070): DMix-IQ2_XXS de 11,8 GB a 16K con q8_0 y lector de imágenes en CPU; 11,2 de 12 GiB. A 32K con las cuatro últimas capas de expertos en CPU baja a 10,8 GiB y reduce la velocidad de 135 a 18 tokens/s.
- GPU de 16 GB: DMix-IQ2_XS de 12,9 GB para 13,1 de 16 GiB a 32K con pantalla y 13,9 a 64K; DMix-IQ2_M de 15 GB sin pantalla con 15,1 de 16 GiB.
- GPU de 24 GB: DMix-IQ4_XS de 20 GB, 20,0 de 24 GiB a 32K.
- Mac de 16 GB: DMix-IQ1_S de 9,7 GB, unos 9,4 de 10,7 GiB, solo texto.
- Mac de 24 GB: DMix-IQ2_M de 15 GB, 14,4 de 16 GiB; o DMix-IQ2_XS para contexto más largo, unos 12,4 de 16 GiB.
- Mac de 32 GB: DMix-IQ4_XS de 20 GB, unos 19,3 de 21,3 GiB.
- El lector de imágenes suma unos 0,9 GiB; cabe con el fichero de 12,9 GB en GPU de 16 GB a 32K y con el de 20 GB en sus equipos, pero aprieta con el de 15 GB en Mac de 24 GB (15,3 de 16 GiB).
- Despliegue: llama.cpp con soporte de Qwen4 (versión b12973 o posterior) y llama-server; la model card incluye comandos `--hf` para descarga directa, además de `-ngl 99`, `-fa on`, `-ctk q8_0` y `-ctv q8_0`.
- Descarga: cada tamaño son dos ficheros, el de pesos en GPU (9,7; 11,8; 12,9; 15,3 o 20,5 GB) y la tabla n-gram de 11,5 GB; el módulo de visión es un tercer fichero de 0,6 GB. El repositorio completo ocupa 168,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Me-Daniel Qwen4-35B-A3B-GGUF (DMix-IQ2_M, 15 GB) | 35B totales, 3B activos + tabla n-gram de 20B | 32K estándar; 64K según configuración | Referencia; 3,6 % más cerca del original que UD-IQ2_M | Apache 2.0 | Hugging Face; 50 469 descargas |
| Unsloth Qwen4-35B-A3B-GGUF (UD-IQ2_M) | 35B totales, 3B activos | No disponible | Base de comparación; misma memoria de GPU que el fichero DMix de 15 GB | Apache 2.0 (heredada del modelo base) | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | 32K recomendado, hasta 64K en algunas variantes | Máxima fidelidad; requiere recursos de GPU de datacenter | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits introducen pérdida de precisión medible: el propio autor cuantifica desviaciones de entre el 2,7 % y el 3,6 % frente al modelo original.
- El fichero de 9,7 GB y el de 11,8 GB son configuraciones «tight»: sin margen para pantalla, otras aplicaciones o el lector de imágenes; el de 9,7 GB solo admite texto en GPU de 10 GB y Mac de 16 GB.
- Mover capas de expertos a CPU degrada el throughput de forma drástica: de 135 a 18 tokens/s en la medición del autor en una L40S.
- La tabla n-gram de 11,5 GB se lee desde SSD, por lo que el almacenamiento debe ser rápido y la latencia de disco afecta al rendimiento.
- El lector de imágenes añade 0,9 GiB; en combinaciones ajustadas hay que desactivarlo con `--no-mmproj` o mantenerlo en CPU.
- El modelo trabaja por defecto en modo thinking; los comandos de la model card fijan temp 1.0, top-p 0.95 y top-k 20 como muestreo recomendado, y otros valores pueden degradar la calidad.
- Qwen4 no funciona en versiones de llama.cpp anteriores a b12973.
- Riesgo de alucinación: no disponible en la información proporcionada; aplica el habitual en modelos generativos de tipo MoE.
- Sesgos conocidos e idiomas soportados: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
