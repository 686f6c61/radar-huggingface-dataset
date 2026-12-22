# Harsha001/Groot-19B-A3B-261023-ROCmFPX

## Resumen

Groot-19B-A3B-261023 ROCmFPX es una cuantización GGUF del modelo Groot-19B-A3B-261023 de GrootTeam, un modelo de razonamiento multimodal con arquitectura de mezcla de expertos (MoE) de 19B parámetros totales y aproximadamente 3B activos por token. Deriva de Qwen3.6-35B-A3B y combina capacidad de lectura de imágenes, uso de herramientas y modo de razonamiento activado por defecto, con una ventana de contexto de 256K tokens.

Esta ficha concreta corresponde a la variante ROCmFPX, un formato de pesos de baja precisión desarrollado para GPUs AMD (Vulkan y HIP/ROCm) mediante un fork de llama.cpp. El repositorio ofrece cuatro cuantizaciones (8 bits, 6 bits y dos variantes de 4 bits) más dos codificadores de visión separados, con métricas de divergencia KL y perplejidad frente al modelo BF16 original.

El interés actual de esta variante radica en que reduce el peso de los archivos (de 19,6 GB en 8 bits a 10,1 GB en 4 bits) manteniendo una fidelidad cercana al modelo completo, lo que facilita su despliegue en equipos con memoria limitada como las APU Strix Halo de AMD. No obstante, requiere un fork específico de llama.cpp y, según el propio autor, no ha sido probada todavía en hardware AMD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 128 expertos, 8 por token |
| Parámetros totales | 18.985.738.950 (~19B) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | Q8_0 ROCmFPX, Q6_K ROCmFPX (pesos Q6_0_ROCMFPX), Q4_0 ROCmFP4 STRIX_O8, Q4_0 ROCmFP4 FAST; codificadores de visión en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con escalas por tensor `<name>.scale`) |
| Pipeline | image-text-to-text |
| Modelo base | GrootTeam/Groot-19B-A3B-261023 |
| Tamaño del repositorio | 57,5 GB |
| Librería | gguf |
| Descargas | 7.004 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 128 expertos y 8 activos por token, lo que permite un total de ~19B parámetros con un coste de inferencia equivalente a un modelo denso de ~3B. Parte de Qwen3.6-35B-A3B y añade capacidades de visión (procesada por un codificador de imágenes separado, `mmproj`), razonamiento con etiquetas think activado por defecto y uso de herramientas. La ventana de contexto alcanza los 256K tokens.

Los archivos ROCmFPX introducen dos innovaciones técnicas respecto al GGUF estándar: tipos de peso de baja precisión optimizados para GPUs AMD (ROCmFP4 y ROCmFPX) y escalas por tensor que multiplican cada matriz de pesos por una potencia de dos antes de cuantizar, almacenando la inversa en `<name>.scale` para evitar que los pesos pequeños queden atrapados en la escala de bloque mínima. La matriz de embeddings mantiene un tipo estándar de llama.cpp (Q8_0 o Q6_K) salvo en la variante FAST. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento con modo think activado por defecto (desactivable mediante `enable_thinking: false`).
- Procesamiento de imágenes (image-text-to-text) mediante codificador de visión separado en F16 o Q8_0.
- Uso de herramientas y function calling.
- Razonamiento matemático verificado en GSM8K (98/100 en BF16, 96-99/100 en las cuantizaciones).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Cuantización con calibración imatrix.

## Casos de uso

- Despliegue en APU Strix Halo: la variante Q4_0 ROCmFP4 STRIX_O8 (10,4 GB) está diseñada específicamente para esta plataforma AMD, permitiendo ejecutar el modelo con codificador de visión en un equipo con memoria unificada.
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos) gracias a su ventana de 256K tokens y capacidades de visión.
- Razonamiento matemático en producción: los resultados de GSM8K (96-99/100 en cuantizaciones) lo hacen adecuado para tareas de cálculo y verificación con modo think desactivado para reducir latencia.
- Agentes con tool calling: la combinación de razonamiento y function calling permite construir agentes que planifican y ejecutan acciones multi-paso.
- Análisis de documentos con imagen: la pipeline image-text-to-text permite extraer información de páginas escaneadas o capturas, como se verificó con una portada de periódico en las pruebas del autor.
- Evaluación de cuantizaciones en entornos de bajos recursos: las métricas KL y de perplejidad publicadas permiten elegir el archivo adecuado según el presupuesto de memoria y calidad requerido.

## Benchmarks y rendimiento

Métricas de fidelidad frente al modelo BF16 (perplejidad y divergencia KL sobre wikitext-2, 40 fragmentos de 512 tokens):

| Archivo | Tamaño | KL a BF16 | Mismo token top | PPL |
|---|---:|---:|---:|---:|
| BF16 (referencia) | — | — | — | 11,60 |
| Q8_0 ROCmFPX | 19,6 GB | 0,0100 | 95,0% | 11,64 |
| Q6_K ROCmFPX | 15,7 GB | 0,0127 | 94,4% | 11,64 |
| Q4_0 ROCmFP4 STRIX_O8 | 10,4 GB | 0,0623 | 86,6% | 12,05 |
| Q4_0 ROCmFP4 FAST | 10,1 GB | 0,0663 | 86,1% | 12,10 |
| Stock Q8_0 | 20,2 GB | 0,0075 | 96,1% | 11,60 |
| Stock Q6_K | 15,6 GB | 0,0141 | 94,0% | 11,63 |
| Stock Q4_K_M | 11,7 GB | 0,0319 | 90,8% | 11,76 |

Prueba matemática GSM8K (primeras 100 preguntas, sin thinking, decodificación greedy):

| Archivo | Aciertos (de 100) |
|---|---:|
| BF16 | 98 |
| Stock Q4_K_M | 97 |
| Q8_0 ROCmFPX | 96 |
| Q4_0 ROCmFP4 STRIX_O8 | 98 |
| Q4_0 ROCmFP4 FAST | 99 |

En 200 preguntas: BF16 192, stock Q4_K_M 191, 8 bits ROCmFPX 190. El 6 bits acertó 36 de las primeras 37 antes de detener la ejecución por lentitud en CPU.

Velocidad en CPU ARM (DGX Spark, 20 núcleos, llama-bench, prompt de 512 tokens, 128 generados):

| Archivo | Prompt (tok/s) | Generación (tok/s) |
|---|---:|---:|
| Stock Q4_K_M | 108,9 | 24,7 |
| Q8_0 ROCmFPX | 99,1 | 19,3 |
| Q6_K ROCmFPX | 2,9 | 0,8 |
| Q4_0 ROCmFP4 STRIX_O8 | 22,9 | 2,3 |
| Q4_0 ROCmFP4 FAST | 22,3 | 2,2 |

No hay números de velocidad en GPU AMD publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: de ~10,1 GB (Q4_0 ROCmFP4 FAST) a ~19,6 GB (Q8_0 ROCmFPX), más 0,6-0,9 GB del codificador de visión.
- GPU recomendadas: no hay datos específicos de GPU AMD; el autor indica que los archivos no se han probado en hardware AMD. El formato está orientado a GPUs AMD con Vulkan o HIP/ROCm, y la receta STRIX_O8 apunta a APUs Strix Halo.
- GPU de consumo: las variantes de 4 bits (~10 GB) podrían caber en GPUs con 12-16 GB de VRAM, pero no hay validación publicada en ese escenario.
- Opciones de despliegue: requiere el fork HV3002/ROCmFPX de llama.cpp (build del 29 de octubre de 2026 o posterior, commit `642acd395`). Stock llama.cpp, LM Studio y Ollama pueden no cargar estos archivos.
- Latencia y throughput: en CPU ARM, el Q8_0 ROCmFPX rinde 99,1 tok/s de prompt y 19,3 tok/s de generación; las variantes de 6 y 4 bits son muy lentas en CPU (0,8-2,3 tok/s de generación) por el código del fork para esos tipos. No hay datos en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Groot-19B-A3B-261023 ROCmFPX (esta ficha) | 19B totales, ~3B activos | 256K | Apache 2.0 | GGUF ROCmFPX, requiere fork de llama.cpp |
| Groot-19B-A3B-261023 (oficial) | 19B totales, ~3B activos | 256K | Apache 2.0 | GGUF stock (Q4_K_M) en GrootTeam |
| Qwen3.6-35B-A3B (modelo de partida) | 35B totales, ~3B activos | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks comparativos frente a Qwen3.6-35B-A3B u otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los archivos no han sido probados en hardware AMD; el autor lo indica explícitamente.
- Requieren un fork específico de llama.cpp (HV3002/ROCmFPX, commit `642acd395` o posterior); stock llama.cpp, LM Studio y Ollama pueden no cargarlos.
- En CPU, las variantes de 6 y 4 bits son extremadamente lentas (0,8-2,3 tok/s); en CPU debe usarse el Q8_0 o un archivo stock.
- Las variantes de 4 bits ROCmFP4 se alejan más del BF16 que un stock Q4_K_M (KL 0,062-0,066 frente a 0,032); si prima la calidad sobre la velocidad, se recomienda el stock Q4_K_M.
- El codificador de visión se distribuye como archivo separado (`mmproj`), lo que añade complejidad al despliegue.
- Idiomas soportados no disponibles; sesgos y riesgo de alucinación no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero no es una release oficial de GrootTeam; el crédito del modelo corresponde a GrootTeam.
- El modelo piensa antes de responder por defecto, lo que incrementa la latencia salvo que se desactive con `enable_thinking: false`.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Harsha001/Groot-19B-A3B-261023-ROCmFPX
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- GGUF oficial de GrootTeam: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023-GGUF
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo (mencionado en la model card): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
