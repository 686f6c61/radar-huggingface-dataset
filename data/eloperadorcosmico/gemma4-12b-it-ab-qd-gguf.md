# eloperadorcosmico/Gemma4-12B-IT-AB-QD-GGUF

## Resumen

Gemma4-12B-IT-AB-QD-GGUF es un paquete de cuantizaciones GGUF en precisión mixta (variantes QD y QE) construido por eloperadorcosmico sobre `TrevorJS/gemma-4-12B-it-uncensored`, una variante abliterada de la familia Gemma 4 de 12B parámetros. El modelo es denso, solo texto, y conserva la alineación instruccional del base sin los rechazos asociados a la abliteración. Su interés reside en el esquema de cuantización: las 8 capas de atención global y las proyecciones críticas se mantienen en Q8_0 mientras los bloques FFN se comprimen de forma agresiva, lo que permite reducir el peso hasta 6,01 GB.

La construcción está pensada para entornos con VRAM limitada: la variante QD (8,38 GB) encaja en GPUs de 10-16 GB y la variante QE (6,01 GB) cabe entera en 6 GB VRAM con `-ngl 99`. El repositorio registra 793 descargas y 0 likes, con licencia Gemma y soporte declarado para español e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 48 capas con attention híbrida: 40 capas de Sliding Window Attention (SWA) + 8 capas de atención global |
| Parámetros totales | 11.907.350.576 (~11,9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma oficial; los ejemplos de uso de la model card emplean `-c 8192` (QE) y `-c 32768` (QD) |
| Tipos de cuantización | QD: Q8_0 (atención global y tensores críticos), Q6_K y Q4_K (FFN y embeddings). QE: Q8_0 (atención crítica), Q6_K (token_embd), Q4_K (17/48 anclas FFN) y Q2_K (31/48 bloques FFN), con ajuste imatrix |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp, CUDA) |
| Tamaño de archivos | QD: 8,38 GB; QE: 6,01 GB (5,599 GiB); repo total 14,4 GB |
| Modelo base | TrevorJS/gemma-4-12B-it-uncensored |
| Biblioteca / pipeline | gguf / text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 48 capas que combina 40 capas de atención por ventana deslizante con 8 capas de atención global distribuidas periódicamente. Este patrón reduce el coste de la KV cache en contextos largos sin renunciar a la agregación de información a larga distancia, tarea que queda concentrada en las 8 capas globales. La variante publicada es solo texto: los proyectores multimodal (visión y audio) del base han sido eliminados, de modo que todo el presupuesto de VRAM se destina al cómputo denso y a la KV cache.

El modelo hereda de `TrevorJS/gemma-4-12B-it-uncensored` la abliteración (eliminación de las direcciones de rechazo en el espacio de activaciones). Sobre ese punto de partida, el cuantizador parte de BF16 sin pérdida previa y aplica un ajuste imatrix full-rank con 128 chunks y aproximadamente 198K tokens bilingües (español/inglés) más código. La variante QE protege la atención global/entrada en Q8_0, `token_embd` en Q6_K y 17 de 48 anclas FFN en Q4_K, comprimiendo los 31 bloques FFN restantes a Q2_K. El autor reporta 0 colapsos y 29/30 (96,7 % en su notación) en un benchmark extendido de coherencia.

## Capacidades

- Generación de texto conversacional multi-turno en español e inglés.
- Razonamiento analítico y explicaciones técnicas, académicas y filológicas, con menor tasa de rechazos por abliteración.
- Generación y análisis de código, dato coherente con los datos bilingües más código empleados en el ajuste imatrix de QE.
- Coherencia en contextos largos gracias a las 8 capas de atención global preservadas en Q8_0.
- Formato GGUF compatible con endpoints (`endpoints_compatible`) y con llama.cpp en CUDA.
- No dispone de visión, audio ni proyecciones multimodales (eliminadas del base).
- Tool calling, function calling y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en GPU de consumo: el esquema QD, con sufijo de contexto configurable hasta `-c 32768` en llama-server, permite procesar informes largos con las 8 capas globales a Q8_0 sosteniendo la coherencia.
- Despliegue local en GPUs de 6-8 GB: la variante QE cabe completa en 6 GB VRAM (`-ngl 99`, KV cache en `q8_0` y contexto `-c 8192`), útil en portátiles o estaciones con RTX 3060/4060.
- Investigación filológica o creativa sin rechazos falsos positivos: la base abliterada mantiene alineación instruccional pero elimina respuestas de rechazo en tareas de análisis técnico o creativo.
- Generación asistida de código en entornos sin acceso a la nube: la ejecución con `llama-server` expone una API HTTP local compatible con clientes de texto.
- Asistente de análisis técnico bilingüe es/en: la cuantización se guió con un corpus mixto bilingüe más código, manteniendo el par español-inglés como idiomas de trabajo.
- Pruebas de evaluación de cuantizaciones: sirve como caso de estudio de precisión mixta con imatrix (Q8_0 en atención, Q2_K en FFN) frente a cuantizaciones homogéneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible aparte del propio benchmark de coherencia del autor (29/30 en QE). No se ofrecen datos de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: QD ~8,38 GB de pesos (recomendado 10-16 GB VRAM con KV cache y contexto); QE ~6,01 GB (5,599 GiB) de pesos, cabiendo entero en 6 GB VRAM con `-ngl 99` y KV cache en `q8_0`.
- GPUs recomendadas: RTX 3060/4060 de 8 GB o superior para QE; RTX 4070/4080 de 12-16 GB para QD; GPUs de datacenter como A100/H100 también compatibles por capacidad.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`) con CUDA, `-ngl 99` y `-fa on`; el repo indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-12B-IT-AB-QD-GGUF (QD) | 11,9B densos | No disponible oficial; ejemplo `-c 32768` | Q8_0/Q6_K/Q4_K, 8,38 GB | gemma | Hugging Face |
| Gemma4-12B-IT-AB-IMX-QE (QE) | 11,9B densos | No disponible oficial; ejemplo `-c 8192` | Q8_0/Q6_K/Q4_K/Q2_K, 6,01 GB | gemma | Hugging Face |
| TrevorJS/gemma-4-12B-it-uncensored | 11,9B densos | No disponible | Base (no GGUF) | gemma | Hugging Face |

No se dispone de datos de rendimiento comparados con cuantizaciones GGUF estándar (Q4_K_M, Q5_K_M) ni con otros modelos de la misma familia en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina de forma selectiva las direcciones de rechazo de seguridad: el modelo puede producir contenido sensible sin filtrar; es responsabilidad del despliegue aplicar moderación.
- Riesgo de alucinación propio de un modelo de 12B sin datos comparativos publicados.
- La variante QE comprime 31 de 48 bloques FFN a Q2_K, con degradación potencial en tareas exigentes pese al reporte de coherencia del autor.
- El modelo es solo texto: no acepta entradas de imagen o audio.
- Idiomas soportados únicamente español e inglés.
- La licencia `gemma` impone condiciones de uso comercial que deben revisarse antes de producción.
- La model card está truncada en la información disponible; no se documentan todos los parámetros de despliegue reco
