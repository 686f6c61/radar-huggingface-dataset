# byobChat/Hy4-flash-4.96bpw-GGUF

## Resumen

Hy4-flash es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Tencent, publicado originalmente en formato BF16 bajo el identificador `tencent/Hy4-flash`. Se trata de un transformer con arquitectura de mezcla de expertos (MoE) de 218.938 millones de parámetros totales, que incorpora una capa de predicción multi-token (MTP), un proyector de visión y una tabla Engram (`per_layer_token_embd`) de memoria asociativa. Esta ficha describe la cuantización GGUF de 4,96 bits por peso publicada por el usuario byobChat, no el modelo original.

La relevancia de esta versión concreta es de ingeniería de despliegue: consigue meter los pesos en una única GPU RTX PRO 6000 (95,6 GiB) manteniendo más de 128.000 tokens de contexto, algo que la cuantización Q4_K_M oficial de Tencent no logra al incluir su capa MTP. El autor seleccionó la receta de cuantización minimizando la divergencia KL respecto a los logits exactos del modelo BF16, y publica métricas comparativas frente a Q4_K_M, Q8_0 y una variante NVFP4 propia.

El resultado es un artefacto pensado para inferencia local y en servidor con llama.cpp de la rama principal, con soporte tanto de texto como de visión. No es un modelo nuevo ni un fine-tune: es un derivado cuantizado del modelo de Tencent, y su licencia y términos de uso comercial heredan los del original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con predicción multi-token (MTP), proyector de visión y tabla Engram |
| Parámetros totales | 218.938.353.741 (218,9 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (dos tarjetas); 166.912 tokens con `--fit` en una RTX PRO 6000; 44.544 tokens con visión y `--swa-full` en una tarjeta |
| Tipos de cuantización | GGUF 4,96 bpw (principal) y GGUF 5,22 bpw con capa MTP en BF16; tabla Engram en Q8_0; expertos enrutados en Q4_K/Q5_K; resto en Q8_0; normas y router en F32 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (basada en Apache 2.0 con términos comerciales adicionales en la sección 10) |
| Formato de pesos | GGUF (4 shards), más `mmproj-Hy4-flash-bf16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 41 capas MoE y enrutamiento top-16, según se deduce de las notas de cuantización del autor (menciona "41 MoE layers" y "router top-16 choices"). Incorpora una capa de predicción multi-token (MTP) en BF16 que, en el momento de publicar esta ficha, llama.cpp principal ignora; el archivo de 5,22 bpw la incluye para cuando el soporte esté disponible. También incluye secciones M-RoPE que llama.cpp necesita para procesar imágenes, y una tabla Engram (`per_layer_token_embd`) de 62,7 GiB en Q8_0 que reside en RAM del sistema y se lee de forma perezosa, sin ocupar VRAM.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo original de Tencent, que no se ha proporcionado. La innovación técnica destacable de esta ficha es la receta de cuantización: expertos enrutados gate/up en Q4_K con imatrix de 98.000 tokens de calibración (prosa y código), down projections en Q5_K para las capas 1-35 y Q4_K para las 36-41 (usando imatrix de AtomicChat), y todo lo demás en Q8_0. El autor identificó las down projections de las capas 15-35 como las más sensibles y ahorró bits en las capas 36-41 para alcanzar 128k de contexto en una sola tarjeta.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado `image-text-to-text` y tag `conversational`.
- Comprensión de imágenes mediante el proyector de visión BF16 de Tencent (`mmproj-Hy4-flash-bf16.gguf`), que requiere `--swa-full` en llama.cpp para imágenes de más de aproximadamente 1.000 tokens.
- Razonamiento y generación de código: la imatrix de calibración se construyó con prosa y código, lo que sugiere uso previsto en tareas mixtas.
- Soporte de contexto largo: hasta 1.048.576 tokens con dos tarjetas, y 166.912 tokens en una sola RTX PRO 6000 en modo texto.
- Compatibilidad con plantillas de chat vía `--jinja` en llama.cpp.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una sola GPU profesional: el caso de uso central de esta cuantización es servir Hy4-flash en una única RTX PRO 6000 con 166.912 tokens de contexto en texto, sin necesidad de repartir pesos entre varias tarjetas ni recurrir a Q4_K_M con su capa MTP fuera de la GPU.
- Análisis de documentos largos con imágenes intercaladas: con `--swa-full` y el proyector de visión se obtienen 44.544 tokens de contexto en una tarjeta, suficiente para informes, contratos o papers con figuras y tablas, manteniendo la caché completa de las capas de ventana deslizante.
- Procesamiento por lotes de código y prosa: la imatrix de calibración mezcla prosa y código, y la receta preserva en Q8_0 la capa densa 0, embeddings, cabeza de salida y expertos compartidos, lo que lo hace adecuado para pipelines de revisión de código y generación de documentación técnica.
- Evaluación comparativa de cuantizaciones: las métricas KLD y Top-1 publicadas frente a Q4_K_M, Q8_0 y NVFP4 permiten usar este repo como referencia reproducible para decidir el nivel de cuantización en producción.
- Investigación sobre enrutamiento MoE: el autor documenta que pequeños cambios numéricos alteran las elecciones top-16 del router en las 41 capas MoE, lo que convierte a este modelo en un banco de pruebas para estudiar la sensibilidad del enrutamiento a la cuantización.
- Servidor de chat local con contexto muy largo: con dos tarjetas se alcanza el millón de tokens de contexto, útil para asistentes que deben razonar sobre corpus completos o historiales de conversación extensos.
- Inferencia en Blackwell con NVFP4: existe una variante NVFP4 de 4,96 bpw del mismo autor para GPUs Blackwell, con KLD ligeramente peor (0,2470 frente a 0,2216) pero aprovechando el formato nativo de esas arquitecturas.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente a los logits exactos del modelo BF16 de referencia, puntuando todas las posiciones. Menor es mejor. `opt` corresponde a 64 secuencias de 2.048 tokens (131k en total); `2K` y `8K` son conjuntos de validación ciegos de 16k tokens cada uno.

| Modelo | Pesos en GPU | KLD opt | KLD 2K | KLD 8K | Top-1 opt / 2K / 8K |
|---|---|---|---|---|---|
| Esta cuantización (4,96 bpw) | 89,9 GiB | 0,2216 | 0,2507 | 0,3476 | 88,6 / 90,2 / 85,6 % |
| Q4_K_M de Tencent | 90,8 GiB + 7,0 MTP | 0,2354 | 0,2566 | 0,3613 | 88,3 / 89,7 / 85,9 % |
| NVFP4 del mismo autor (4,96 bpw) | 89,8 GiB | 0,2470 | 0,2822 | 0,3716 | 87,8 / 89,7 / 85,0 % |
| Q8_0 (referencia) | 155 GiB | no disponible | 0,2027 | 0,2425 | no disponible / 92,2 / 89,1 % |

Los errores declarados son de aproximadamente ±0,003 en `opt` y ±0,010 en `2K` y `8K`. Las mediciones se hicieron sobre llama.cpp master (commit c1d3746, 2026-12-03); Q4_K_M y Q8_0 se midieron sobre una build anterior que da resultados idénticos en los mismos archivos. El autor señala que incluso Q8_0 puntúa alrededor de 0,2, lo que interpreta como suelo debido a la sensibilidad del router top-16 a cambios numéricos pequeños. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en texto: 89,9 GiB de pesos en GPU para el archivo principal de 4,96 bpw; 96,9 GiB para el archivo de 5,22 bpw con MTP en BF16.
- VRAM adicional: la tabla Engram (62,7 GiB en Q8_0) no ocupa VRAM, se lee de forma perezosa desde RAM del sistema o caché de páginas, por lo que hay que prever esa memoria en el host.
- Visión: el proyector `mmproj-Hy4-flash-bf16.gguf` añade aproximadamente 1 GiB.
- GPU recomendada: una RTX PRO 6000 (95,6 GiB) es el objetivo declarado; con dos tarjetas se alcanza el contexto completo de 1.048.576 tokens.
- GPU de consumo: no cabe en ninguna GPU de consumo actual, ya que los pesos solos ocupan 89,9 GiB.
- Opciones de despliegue: llama.cpp de la rama principal (compilado con `-DGGML_CUDA=ON` y objetivo `llama-server`), con `--jinja` para la plantilla de chat y `--swa-full` cuando se procesan imágenes. Existe variante NVFP4 para Blackwell.
- Contexto práctico: `--fit` (activo por defecto) ajusta el contexto a la tarjeta y da 166.912 tokens en texto sobre una RTX PRO 6000; con visión y `--swa-full` quedan 44.544 tokens.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD 8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash 4,96 bpw (esta ficha) | 218,9 mil millones (MoE) | 166.912 en una tarjeta; 1.048.576 en dos | 0,3476 | Tencent Hy License 1.0 | GGUF en Hugging Face |
| Hy4-flash Q4_K_M (Tencent) | 218,9 mil millones (MoE) | no cabe en una tarjeta con su capa MTP | 0,3613 | Tencent Hy License 1.0 | GGUF oficial |
| Hy4-flash NVFP4 4,96 bpw (mismo autor) | 218,9 mil millones (MoE) | no disponible | 0,3716 | Tencent Hy License 1.0 | GGUF para Blackwell |
| Hy4-flash Q8_0 (referencia) | 218,9 mil millones (MoE) | no disponible | 0,2425 | Tencent Hy License 1.0 | GGUF |

La comparación se limita a variantes del mismo modelo base, que es lo que documenta la información disponible. No se dispone de datos para comparar con modelos de otros autores de tamaño o categoría similares.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; deben consultarse en la model card del modelo original de Tencent.
- Riesgo de alucinación: no cuantificado en la información disponible. La cuantización a 4,96 bpw introduce una divergencia KL de 0,2216 frente a BF16, con un Top-1 del 88,6 % en el conjunto de optimización, lo que implica degradación medible respecto al modelo completo.
- Sensibilidad del enrutamiento: el autor advierte que cambios numéricos pequeños alteran las elecciones top-16 del router en las 41 capas MoE, de modo que incluso Q8_0 presenta un KLD de aproximadamente 0,2. No debe esperarse una reproducción exacta del BF16 en ninguna cuantización.
- Limitación de contexto con visión: sin `--swa-full`, llama.cpp falla en imágenes de más de aproximadamente 1.000 tokens con el error "Context size has been exceeded". Con visión en una tarjeta el contexto baja a 44.544 tokens.
- Coste de M-RoPE en texto: al incluir las secciones M-RoPE necesarias para imágenes, llama.cpp procesa también el texto por esa ruta, lo que cuesta aproximadamente 0,015 de KLD a 8K (0,3328 sin ellas) y nada medible a 2K.
- Capa MTP inoperativa: el archivo de 5,22 bpw incluye la capa MTP de Tencent en BF16, pero llama.cpp principal la ignora y ejecuta ese archivo como el de 4,96 bpw; solo será útil cuando el soporte llegue.
- Requisito de RAM: la tabla Engram de 62,7 GiB debe residir en memoria del sistema, lo que exige un host con RAM abundante además de la VRAM.
- Licencia: Tencent Hy License 1.0 está basada en Apache 2.0 pero añade términos comerciales en la sección 10; es imprescindible revisar esa sección antes de un uso comercial. Al ser un derivado cuantizado, hereda las obligaciones del modelo original.
- Idiomas soportados: no disponible, lo que impide garantizar calidad en castellano u otras lenguas sin evaluación propia.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/byobChat/Hy4-flash-4.96bpw-GGUF
- Modelo base original: https://huggingface.co/tencent/Hy4-flash
- Variante NVFP4 del mismo autor: https://huggingface.co/byobChat/Hy4-flash-NVFP4-4.96bpw-GGUF
- Logits de referencia BF16 para evaluación KLD: https://huggingface.co/datasets/Grawnch/Hy4-Flash-BF16-Reference-Logits
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/byobChat/Hy4-flash-4.96bpw-GGUF/blob/main/LICENSE
