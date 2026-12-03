# amuhak/Qwen3-Looped-CSA2-Engram-0.6B-GGUF

## Resumen

Qwen3-Looped-CSA2-Engram-0.6B es un modelo de lenguaje experimental desarrollado por el usuario amuhak, derivado de la familia Qwen3, que explora una arquitectura de transformer recurrente en profundidad (looped transformer) combinada con atención dispersa CSA2 y una memoria condicional tipo Engram. El modelo resuelve el problema de aumentar la capacidad efectiva de cómputo sin incrementar proporcionalmente el número de parámetros, mediante la reutilización de un núcleo compartido de 20 capas que se ejecuta tres veces por token. Esta ficha documenta concretamente la suite de cuantizaciones GGUF con calibración imatrix publicada por el mismo autor.

El checkpoint base tiene 1.126.816.121 parámetros reales según safetensors, aunque el nombre comercial lo etiqueta como 0.6B, probablemente en referencia a los parámetros activos o al núcleo compartido. La suite GGUF incluye una escalera completa de cuantizaciones que va desde BF16 (2,26 GB) hasta IQ1_S (0,534 GB), pasando por formatos intermedios como Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2 y IQ1. El modelo está pensado para ejecutarse en la rama `qwen3-looped` de un fork específico de llama.cpp, no en el llama.cpp upstream.

La relevancia actual de esta ficha radica en que documenta con detalle el impacto de la cuantización sobre una arquitectura recurrente, donde el ruido de pesos se compone a través de los bucles. El autor demuestra empíricamente que imatrix reduce a la mitad la divergencia KL en Q4_K_M y multiplica por 2,3 la reducción en Q2_K, lo que convierte a esta suite en un caso de estudio útil para quienes despliegan modelos looped en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en profundidad (looped): 4L Prelude + 20L Shared Core × R=3 + 4L Coda, con atención dispersa CSA2 y memoria Engram SplitMix64 |
| Parametros totales | 1.126.816.121 (según safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE); el núcleo compartido de 20 capas se ejecuta 3 veces por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_M-compact (E4), IQ4_XS, Q3_K_M, IQ3_XS, IQ3_XXS, Q2_K, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con calibración imatrix incluida: `qwen3looped.imatrix.gguf`) |

## Arquitectura y entrenamiento

La arquitectura combina tres innovaciones técnicas. En primer lugar, un esquema de recurrencia en profundidad Depth-V2 con 4 capas de preludio, un núcleo compartido de 20 capas que se ejecuta tres veces por token (R=3) y 4 capas de coda, lo que da un total efectivo de 68 capas de cómputo con solo 28 capas de parámetros únicos. En segundo lugar, atención dispersa CSA2 con compartición de KV entre bucles (Cross-Loop CSA2 KV sharing), que reduce el coste de memoria de la caché de atención. En tercer lugar, una memoria condicional Engram basada en tablas hash SplitMix64 de 512 millones de parámetros, que actúa como memoria asociativa multi-cabeza condicionada por la entrada.

El proceso de cuantización documentado utiliza calibración imatrix sobre 160 fragmentos de 512 tokens (aproximadamente 82.000 tokens) que abarcan WikiText-2 train, GSM8K ChatML/Think train y MBPP Python train. Los tensores sensibles (RMSNorms por bucle, escalas residuales, LoRAs de rango 16, indexadores CSA2, compuertas Engram/ShortConv y la compuerta de salida Ouro) se mantienen sin cuantizar en BF16/F32. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de plantillas ChatML y modo think (etiquetas think).
- Razonamiento multi-paso mediante el modo think, evaluado indirectamente a través de GSM8K en los benchmarks de cuantización.
- Generación de código Python, evaluada mediante perplejidad en MBPP.
- Resolución de problemas matemáticos de nivel GSM8K.
- Memoria condicional Engram para recuperación asociativa de patrones, aunque no se documenta su comportamiento cualitativo.
- No se documenta soporte explícito de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni multi-step reasoning más allá del modo think.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Investigación en arquitecturas recurrentes: el modelo permite estudiar empíricamente cómo la recurrencia en profundidad afecta a la calidad bajo distintas cuantizaciones, gracias a la escalera completa de GGUF con métricas de divergencia KL y perplejidad publicadas.
- Despliegue en dispositivos de borde con memoria muy limitada: la cuantización IQ3_XXS (0,605 GB) o Q2_K (0,623 GB) permite ejecutar el modelo en placas tipo Raspberry Pi 5 con 8 GB de RAM o en móviles de gama alta, a costa de una recuperación media del 70-73 %.
- Prototipado rápido de pipelines de generación de texto en inglés: con Q4_K_M-compact (0,723 GB) se obtiene un equilibrio tamaño/calidad óptimo (95,2 % de recuperación media) para entornos de desarrollo sin GPU dedicada.
- Evaluación de técnicas de cuantización imatrix: el repositorio incluye el fichero `qwen3looped.imatrix.gguf` y comparativas directas con y sin imatrix, lo que lo convierte en un banco de pruebas para investigadores que quieran medir el impacto de la calibración en arquitecturas no estándar.
- Generación de código Python en entornos con recursos restringidos: la perplejidad en MBPP se mantiene en 2,40 con Q4_K_M frente a 2,34 en BF16, lo que sugiere una degradación mínima para tareas de código a 4 bits.
- Estudio de memoria asociativa Engram: la cuantización específica de la tabla Engram a Q4_0 (variante compact) permite analizar el impacto de comprimir memoria condicional frente a comprimir pesos del transformer.
- Docencia y demostraciones de arquitecturas looped: el tamaño reducido (menos de 1 GB en la mayoría de cuantizaciones) facilita ejecutar ejemplos en portátiles sin GPU.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, evaluados sobre conjuntos disjuntos held-out. La tabla siguiente resume los resultados principales de la escalera de cuantización:

| Fichero | Cuantización | Tamaño | KL CSA2 1.5K (↓) | Top-1 (↑) | PPL WikiText-2 (↓) | PPL MBPP (↓) | PPL GSM8K (↓) | Rec. media (↑) |
|---|---|---|---|---|---|---|---|---|
| bf16 | BF16 (ref) | 2,260 GB | 0,0000 | 100,0 % | 14,81 | 2,34 | 2,58 | 100,0 % |
| Q8_0-imatrix | Q8_0 | 1,222 GB | 0,0031 | 96,6 % | 14,83 | 2,35 | 2,58 | 99,0 % |
| Q6_K-imatrix | Q6_K | 1,077 GB | 0,0096 | 94,8 % | 14,91 | 2,35 | 2,60 | 98,1 % |
| Q5_K_M-imatrix | Q5_K_M | 0,867 GB | 0,0163 | 93,8 % | 14,99 | 2,36 | 2,60 | 97,7 % |
| Q4_K_M-imatrix | Q4_K_M | 0,787 GB | 0,0377 | 90,1 % | 15,42 | 2,40 | 2,66 | 95,1 % |
| Q4_K_M-imatrix-compact | Q4_K_M-E4 | 0,723 GB | 0,0379 | 90,5 % | 15,42 | 2,40 | 2,66 | 95,2 % |
| IQ4_XS-imatrix | IQ4_XS | 0,694 GB | 0,0600 | 87,3 % | 15,71 | 2,42 | 2,66 | 93,7 % |
| Q3_K_M-imatrix | Q3_K_M | 0,673 GB | 0,1367 | 82,2 % | 17,20 | 2,49 | 2,80 | 88,6 % |
| IQ3_XS-imatrix | IQ3_XS | 0,639 GB | 0,2215 | 79,3 % | 19,27 | 2,62 | 2,91 | 83,4 % |
| IQ3_XXS-imatrix | IQ3_XXS | 0,605 GB | 0,4400 | 69,5 % | 24,08 | 2,90 | 3,23 | 72,8 % |
| Q2_K-imatrix | Q2_K | 0,623 GB | 0,4830 | 67,7 % | 24,60 | 3,10 | 3,34 | 70,1 % |
| IQ2_S-imatrix | IQ2_S | 0,580 GB | 1,6426 | 47,7 % | 97,35 | 6,65 | 9,09 | 31,6 % |
| IQ1_M-imatrix | IQ1_M | 0,542 GB | 3,2244 | 25,7 % | 307,51 | 174,19 | 64,72 | 9,0 % |

Hallazgos clave del autor: imatrix reduce la KL de Q4_K_M de 0,0667 a 0,0377 y eleva Top-1 de 87,1 % a 90,1 %; en Q2_K reduce la KL de 1,112 a 0,483 y duplica la recuperación media de 46,7 % a 70,1 %. La variante compact (Engram a Q4_0) ahorra 64 MB frente a Q4_K_M-imatrix sin pérdida de calidad. Los formatos ternarios TQ1_0/TQ2_0 se excluyen porque colapsan la salida (Top-1 0,0 %, PPL > 10^7) al no ser pesos BitNet.

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K accuracy) en la información disponible; los datos anteriores son métricas internas de fidelidad de cuantización, no de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 0,6 GB (IQ3_XXS/Q2_K) hasta 2,3 GB (BF16), más el overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones de 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es lo bastante pequeño para ejecutarse íntegramente en VRAM en todas las cuantizaciones.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650 4 GB en adelante) con cuantizaciones Q4 o inferiores. También cabe en iGPU y en CPU.
- Opciones de despliegue: exclusivamente mediante el fork `amuhak/llama.cpp-qwen3-looped` (rama `qwen3-looped`), ya que la arquitectura looped, Engram y CSA2 no están soportadas en llama.cpp upstream. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Cabe esperar que el coste de cómputo sea superior al de un transformer de 0,6B equivalente debido a la ejecución triple del núcleo compartido (R=3), aunque no se aportan cifras.

## Comparativa con modelos similares

No se dispone de comparativas directas con otros modelos en la información proporcionada. Como referencia estructural, se puede contrastar con:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-Looped-CSA2-Engram-0.6B (este) | 1,13 B reales | No disponible | Apache 2.0 | GGUF (fork llama.cpp) | Arquitectura looped + Engram + CSA2 |
| Qwen3-0.6B (base de la familia) | ~0,6 B | No disponible | Apache 2.0 | safetensors, GGUF | Transformer estándar, sin recurrencia |
| Modelos looped tipo Universal Transformer | Variable | No disponible | Variable | Variable | Referencia académica, no hay checkpoint público comparable |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: la arquitectura looped, Engram y CSA2 no es estándar y requiere un fork específico de llama.cpp, lo que limita la portabilidad y el soporte de la comunidad.
- Idiomas: solo inglés documentado; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de 0,6B (nominal) es esperable una tasa elevada en tareas de conocimiento factual.
- Cuantizaciones extremas: por debajo de IQ3_XXS la calidad se degrada drásticamente (IQ2_S ya cae a 31,6 % de recuperación media; IQ1_S a 3,2 %). No se recomienda su uso en producción.
- Los formatos ternarios TQ1_0/TQ2_0 no son aplicables y colapsan la salida; no deben usarse con este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el fork de llama.cpp deben verificarse por separado; el fork puede tener su propia licencia.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K accuracy): no se puede afirmar su calidad absoluta frente a otros modelos de tamaño similar.
- Sin información sobre sesgos, datos de entrenamiento ni alineación (RLHF/DPO); no apto para producción sin evaluación adicional.
- El tamaño del repo (17,5 GB) incluye todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/amuhak/Qwen3-Looped-CSA2-Engram-0.6B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/amuhak/Qwen3-Looped-CSA2-Engram-0.6B
- Informe técnico de release: https://qwen3-looped.amuhak.com/
- Repositorio de código: https://github.com/amuhak/Qwen3-Looped-CSA2-Engram
- Fork de llama.cpp: https://github.com/amuhak/llama.cpp-qwen3-looped (rama `qwen3-looped`)
