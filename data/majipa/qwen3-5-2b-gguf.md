# Majipa/Qwen3.5-2B-GGUF

## Resumen

Qwen3.5-2B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Qwen3.5-2B, publicado por el usuario Majipa en Hugging Face. El modelo base es Qwen/Qwen3.5-2B, desarrollado por el equipo Qwen de Alibaba, un transformer denso de aproximadamente 1.942 millones de parámetros (1,94 mil millones) orientado a generación de texto conversacional y razonamiento. Esta ficha describe la versión cuantizada, que permite ejecutar el modelo localmente con llama.cpp en hardware de consumo.

La relevancia de esta publicación radica en que ofrece un espectro completo de cuantizaciones de 1 a 8 bits, con mediciones empíricas de velocidad (tokens por segundo) y calidad (entropía cruzada y divergencia KL frente a BF16) sobre un equipo modesto (Intel i5-9300H y GTX 1650 de 4 GiB). Esto facilita la elección del compromiso óptimo entre tamaño en disco y degradación de la calidad para despliegues en CPU o GPU de gama baja.

El modelo base reporta resultados notables para su tamaño en MMLU-Redux (79,6), IFEval (78,6) y BFCL v4 (43,6) en modo thinking, según la model card del publicador original. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-2B) |
| Parámetros totales | 1.942.653.248 (~1,94 mil millones) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | IQ1_M, IQ1_S, Q1_0, TQ1_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, Q2_0, Q2_K, Q2_K_S, TQ2_0, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer denso de 1,94 mil millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO. La model card del cuantizador no incluye estos datos, y la del modelo original solo se referencia mediante enlace.

La innovación técnica destacable de esta publicación es el proceso de cuantización: se generaron 31 variantes GGUF, algunas con matrices de importancia (imatrix) calculadas sobre el conjunto de entrenamiento de WikiText-2 y otras con cuantización simple (plain). El autor proporciona mediciones de entropía cruzada y divergencia KL frente a la referencia BF16, lo que permite cuantificar la degradación introducida por cada nivel de compresión. Las cuantizaciones IQ (importancia) emplean técnicas de cuantización con pesos no uniformes que preservan mejor la calidad en bits bajos.

## Capacidades

- Generación de texto conversacional en modo multi-turno.
- Razonamiento en modo thinking (el modelo base reporta benchmarks en este modo; la model card menciona etiquetas think).
- Soporte de tool calling / function calling (el modelo base reporta resultados en BFCL v4).
- Capacidades multilingües: no se especifican los idiomas concretos en la información disponible.
- Ejecución local eficiente mediante llama.cpp con offload parcial a GPU (Vulkan).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se mencionan capacidades de visión, audio ni otras modalidades en la información proporcionada.

## Casos de uso

- Asistente conversacional local en equipos de gama baja: con la cuantización Q4_K_M (1,23 GiB), el modelo puede ejecutarse en un portátil con 8 GiB de RAM y una GPU de 4 GiB, gestionando conversaciones multi-turno con contexto de 2048 tokens a velocidades de ~68 tok/s de generación.
- Prototipado de agentes con tool calling: el modelo base reporta 43,6 en BFCL v4, lo que permite construir flujos de llamada a funciones en entornos de desarrollo sin depender de APIs en la nube.
- Generación de texto en sistemas embebidos o de bajo consumo: las cuantizaciones IQ1 (0,71-0,73 GiB) permiten desplegar el modelo en dispositivos con recursos mínimos, aceptando una degradación de calidad significativa (entropía cruzada de 3,83-4,59 frente a 2,48 de BF16).
- Evaluación comparativa de cuantizaciones: los datos de entropía cruzada y KL permiten seleccionar el nivel de compresión óptimo para una aplicación concreta; por ejemplo, IQ4_XS (1,16 GiB, KL 0,0421) ofrece un equilibrio cercano a Q4_K_M (KL 0,0386) con menor tamaño.
- Educación e investigación en eficiencia de modelos: el repositorio sirve como caso de estudio de cómo varía la calidad (KL de 0,0010 en Q8_0 a 12,0378 en TQ1_0) y la velocidad (48,27 tok/s en Q8_0 a 95,08 tok/s en Q2_0) según la cuantización.
- Despliegue en pipelines de CI/CD para pruebas de regresión de modelos: la disponibilidad de múltiples cuantizaciones permite ejecutar pruebas rápidas con Q2_0 (95 tok/s) y validaciones de calidad con Q8_0 (48 tok/s) en el mismo hardware.
- Chatbot de atención al cliente en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del dispositivo, lo que resulta adecuado para sectores regulados.

## Benchmarks y rendimiento

Resultados del modelo base reportados por el publicador original (Qwen) en modo thinking:

| Benchmark | Resultado |
|---|---:|
| MMLU-Redux | 79,6 |
| IFEval | 78,6 |
| BFCL v4 | 43,6 |

Rendimiento de las cuantizaciones en hardware de referencia (Intel i5-9300H, 4 hilos de CPU, GTX 1650 4 GiB, contexto 2048, 32 tokens de prompt / 16 generados):

| Formato | Tamaño (GiB) | Prompt (tok/s) | Generación (tok/s) | Generación vs Q8_0 |
|---|---:|---:|---:|---:|
| IQ1_M | 0,73 | 434,22 | 75,18 | 1,56× |
| IQ1_S | 0,71 | 490,55 | 81,92 | 1,70× |
| Q1_0 | 0,59 | 607,55 | 88,04 | 1,82× |
| TQ1_0 | 0,68 | 214,66 | 44,16 | 0,91× |
| IQ2_M | 0,84 | 424,60 | 66,61 | 1,38× |
| IQ2_S | 0,81 | 514,55 | 69,89 | 1,45× |
| IQ2_XS | 0,80 | 488,63 | 70,70 | 1,46× |
| IQ2_XXS | 0,77 | 457,52 | 72,32 | 1,50× |
| Q2_0 | 0,78 | 523,48 | 95,08 | 1,97× |
| Q2_K | 0,94 | 431,54 | 73,83 | 1,53× |
| Q2_K_S | 0,91 | 514,35 | 82,95 | 1,72× |
| TQ2_0 | 0,75 | 477,99 | 68,32 | 1,42× |
| IQ3_M | 1,02 | 396,04 | 56,35 | 1,17× |
| IQ3_S | 1,01 | 392,07 | 56,24 | 1,17× |
| IQ3_XS | 0,99 | 425,48 | 60,00 | 1,24× |
| IQ3_XXS | 0,90 | 468,96 | 66,05 | 1,37× |
| Q3_K_L | 1,13 | 393,07 | 59,43 | 1,23× |
| Q3_K_M | 1,06 | 402,42 | 61,88 | 1,28× |
| Q3_K_S | 0,97 | 391,43 | 56,79 | 1,18× |
| IQ4_NL | 1,19 | 398,78 | 65,20 | 1,35× |
| IQ4_XS | 1,16 | 420,73 | 58,45 | 1,21× |
| Q4_0 | 1,15 | 526,50 | 70,43 | 1,46× |
| Q4_1 | 1,24 | 530,43 | 67,50 | 1,40× |
| Q4_K_M | 1,23 | 392,39 | 68,59 | 1,42× |
| Q4_K_S | 1,16 | 394,08 | 70,22 | 1,45× |
| Q5_0 | 1,32 | 460,33 | 63,81 | 1,32× |
| Q5_1 | 1,40 | 433,52 | 61,18 | 1,27× |
| Q5_K_M | 1,36 | 335,88 | 63,82 | 1,32× |
| Q5_K_S | 1,32 | 338,38 | 64,08 | 1,33× |
| Q6_K | 1,50 | 352,55 | 60,12 | 1,25× |
| Q8_0 (referencia) | 1,93 | 343,02 | 48,27 | 1,00× |

Calidad de cuantización (WikiText-2 test, 1020 tokens, nats/token, menor es mejor):

| Formato | Entropía cruzada | KL vs BF16 |
|---|---:|---:|
| BF16 (referencia) | 2,4839 | 0,0000 |
| IQ1_M | 3,8332 | 1,3348 |
| IQ1_S | 4,5904 | 2,0153 |
| Q1_0 | 11,9252 | 9,3655 |
| TQ1_0 | 14,3207 | 12,0378 |
| IQ2_M | 2,8631 | 0,3547 |
| IQ2_S | 2,9868 | 0,4874 |
| IQ2_XS | 3,0335 | 0,5338 |
| IQ2_XXS | 3,3120 | 0,7837 |
| Q2_0 | 14,4610 | 12,1301 |
| Q2_K | 4,0883 | 1,5758 |
| Q2_K_S | 2,8046 | 0,3423 |
| TQ2_0 | 14,3207 | 12,0378 |
| IQ3_M | 2,7850 | 0,3353 |
| IQ3_S | 2,8048 | 0,3523 |
| IQ3_XS | 2,5967 | 0,1252 |
| IQ3_XXS | 2,6524 | 0,1661 |
| Q3_K_L | 2,5924 | 0,1398 |
| Q3_K_M | 2,6091 | 0,1606 |
| Q3_K_S | 2,7450 | 0,2636 |
| IQ4_NL | 2,4896 | 0,0446 |
| IQ4_XS | 2,5066 | 0,0421 |
| Q4_0 | 2,5539 | 0,0781 |
| Q4_1 | 2,4953 | 0,0593 |
| Q4_K_M | 2,5192 | 0,0386 |
| Q4_K_S | 2,5110 | 0,0447 |
| Q5_0 | 2,4730 | 0,0199 |
| Q5_1 | 2,5091 | 0,0149 |
| Q5_K_M | 2,5067 | 0,0119 |
| Q5_K_S | 2,5020 | 0,0128 |
| Q6_K | 2,4959 | 0,0047 |
| Q8_0 | 2,4900 | 0,0010 |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~0,6 GiB (Q1_0) hasta ~1,93 GiB (Q8_0) para los pesos; se requiere VRAM adicional para el contexto y el runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con soporte Vulkan o CUDA y al menos 4 GiB de VRAM para las cuantizaciones de 4 bits en adelante; el benchmark del autor usa una GTX 1650 de 4 GiB con offload parcial.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs como GTX 1650, RTX 3050, RTX 4060, etc. Las cuantizaciones de 1-2 bits pueden ejecutarse íntegramente en iGPU o incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (mediante importación de GGUF), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: en el hardware de referencia (i5-9300H + GTX 1650), la generación oscila entre 44,16 tok/s (TQ1_0) y 95,08 tok/s (Q2_0); Q4_K_M alcanza 68,59 tok/s y Q8_0 48,27 tok/s. El prompt processing varía entre 214,66 tok/s (TQ1_0) y 607,55 tok/s (Q1_0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B (base) | ~1,94 mil M | No disponible | Apache 2.0 | Safetensors | Hugging Face |
| Qwen3.5-2B-GGUF (este) | ~1,94 mil M | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Alternativas de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada. La comparativa se limita al modelo base y su versión cuantizada.

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits (Q1_0, TQ1_0, Q2_0, TQ2_0) presentan una degradación severa de calidad: entropía cruzada entre 11,9 y 14,5 frente a 2,48 de BF16, y KL superior a 9. No son adecuadas para producción.
- Las cuantizaciones IQ1 e IQ2 ofrecen calidad aceptable solo para tareas muy tolerantes a errores; IQ1_S tiene una KL de 2,0153, lo que implica una divergencia significativa respecto al modelo original.
- El modelo base puede alucinar, como cualquier modelo de lenguaje; no se han publicado evaluaciones específicas de tasas de alucinación en la información disponible.
- No se especifican los idiomas soportados ni sesgos conocidos del modelo base en la documentación proporcionada.
- La longitud de contexto no está indicada; el benchmark usa 2048 tokens, pero se desconoce el máximo del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3.5-2B en su repositorio original por si hubiera condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El benchmark de velocidad se realizó con Vulkan y offload parcial; el rendimiento puede variar en otras configuraciones de hardware y backends (CUDA, ROCm, CPU puro).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Majipa/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Model card del modelo base (referencia de benchmarks): https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/README.md#benchmark-results
- CSV de benchmarks de velocidad: benchmarks.csv (en el repositorio)
- CSV de calidad de cuantización: quality.csv (en el repositorio)
- Gráfico de calidad: quality-chart.png (en el repositorio)
