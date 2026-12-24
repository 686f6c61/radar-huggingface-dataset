# Lazyshu/PyraLM-10M

## Resumen

PyraLM-10M es un modelo de lenguaje causal (decoder-only) en inglés de 9.987.600 parámetros, desarrollado por Lazyshu y publicado bajo licencia MIT. Se trata de un small language model (SLM) entrenado desde cero con una arquitectura propia denominada PyraLM, caracterizada por un FFN con estrechamiento piramidal a lo largo de 18 capas y un tokenizador BPE compacto de 5.120 entradas de vocabulario.

El modelo está pensado para investigación y experimentación en el régimen sub-10M de parámetros, donde la eficiencia de arquitectura y tokenizador importa más que la escala bruta. Con una ventana de contexto de 512 tokens y pesos en safetensors con código personalizado (`custom_code`), su relevancia actual radica en que permite estudiar dinámicas de entrenamiento, ablaciones de arquitectura y evaluación en benchmarks de razonamiento básico con un coste computacional mínimo.

Según la model card, ocupa la posición #5 de 111 en la categoría de menos de 10M del Open SLM Leaderboard (índice II 9.59) y la posición #2 en BETU (Overall 22.55), por detrás de su hermano PyraLM-10M-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con FFN SwiGLU piramidal, 18 capas (`PyraLMForCausalLM`) |
| Parametros totales | 9.987.600 (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`, requiere `custom_code`) |

Otros detalles técnicos declarados en la model card:

| Parametro | Valor |
|---|---|
| Hidden size (`d_model`) | 256 |
| Atención | GQA (8 cabezas de consulta, 2 de clave/valor, `head_dim` = 32), RoPE con `theta` = 10000, QK-Norm por cabeza, puerta de salida por cabeza, ventana local de 16 en la capa 0 |
| FFN piramidal | `[624×5, 408×5, 312×4, 232×4]` |
| Normalización y mezcla local | Peri-LN (RMSNorm), convoluciones causales depthwise Canon-A/C (`kernel` = 4, con máscara de documento) |
| Tokenizador | BPE propio de 5.120 entradas (`bos_token = null`, `pad` = 0, `eos` = 1) |
| Tipo de checkpoint | Checkpoint único de entrenamiento sin promediar (sin merging, soup, SWA ni EMA) |
| SHA-256 de los pesos | `457f89e1606e066b70e9e0f4724a4a588c17a041acc3839da0334f2eed923fa2` |

## Arquitectura y entrenamiento

PyraLM-10M es un transformer causal de 18 capas con `d_model` = 256. Su rasgo diferencial es la asignación piramidal de la dimensión intermedia del FFN SwiGLU: en lugar de una anchura uniforme en todas las capas, decrece desde 624 en las primeras cinco capas hasta 232 en las cuatro últimas, pasando por 408 y 312. La atención emplea GQA con 8 cabezas de consulta y 2 de clave/valor, RoPE con `theta` = 10000, QK-Norm por cabeza y una puerta de salida por cabeza; la capa 0 añade una ventana de atención local de 16 tokens. La normalización usa Peri-LN con RMSNorm y se incorporan convoluciones causales depthwise (Canon-A/C, kernel 4) con máscara de documento para la mezcla local de información.

El código de atención, Peri-LN y Canon está adaptado de Ethoric-10M (MIT), mientras que la asignación piramidal del FFN, el tokenizador BPE de 5.120 entradas y el pipeline de entrenamiento son propios. La model card indica un preentrenamiento de 20B tokens más una fase de post-entrenamiento no basada en benchmarks, todo desde cero; no se detalla la composición del dataset ni si se emplearon RLHF o DPO. El checkpoint publicado es un único punto de entrenamiento, sin promediado de pesos.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de 512 tokens.
- Razonamiento básico de sentido común y elección múltiple (evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA).
- Aritmética elemental, evaluada mediante los conjuntos ArithMark-3.0 y ArithMark-4.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente como inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible.

## Casos de uso

- Experimentación académica con arquitecturas sub-10M: el modelo sirve como punto de partida reproducible para estudiar el efecto del estrechamiento piramidal del FFN frente a configuraciones uniformes, dado que el checkpoint y el código están publicados bajo MIT.
- Ablaciones de tokenizador: su vocabulario BPE de 5.120 entradas permite comparar el impacto de vocabularios compactos en modelos de menos de 10M de parámetros, con un coste de entrenamiento bajo.
- Evaluación de pipelines de benchmarks para SLM: al estar verificado en el Open SLM Leaderboard, puede usarse como referencia para validar harness de evaluación propios en tareas como HellaSwag o PIQA.
- Docencia y formación en entrenamiento desde cero: el tamaño reducido permite entrenar y ajustar el modelo en hardware de consumo, lo que facilita demostraciones prácticas de preentrenamiento y post-entrenamiento.
- Prototipado de generación de texto en entornos con recursos muy limitados: con 9,99M de parámetros, la inferencia cabe en CPU o en GPU de gama baja, adecuado para pruebas de concepto de completado de texto en inglés.
- Investigación sobre mezcla local y normalización: las convoluciones Canon y Peri-LN implementadas permiten estudiar alternativas a la atención completa en contextos cortos de 512 tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (evaluación 0-shot, `acc_norm`, verificada por el Open SLM Leaderboard el 2026-12-05; el campo `verified` figura como `false` en los metadatos):

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag (validation) | acc_norm | 28,44 |
| ARC-Easy (test) | acc_norm | 40,36 |
| ARC-Challenge (test) | acc_norm | 24,15 |
| PIQA (validation) | acc_norm | 58,32 |
| ArithMark-3.0 (test) | acc_norm | 57,90 |
| ArithMark-4 (held-out oficial) | acc_norm | 30,06 |

Posiciones declaradas en la model card (comprobadas el 2026-12-20): #5 de 111 en la categoría de menos de 10M del Open SLM Leaderboard (índice II 9.59) y #2 en BETU (Overall 22.55). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (9,99M de parámetros × 4 bytes ≈ 40 MB de pesos) y alrededor de 20 MB en fp16; el consumo real vendrá dominado por el overhead del runtime y la caché KV, no por los pesos.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo está pensado para ejecutarse en CPU, GPU integradas o GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU con más de 1 GB de memoria, y también en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por `custom_code`); la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada y, al tratarse de una arquitectura personalizada con convoluciones Canon y FFN piramidal, es probable que no estén soportadas sin portar el código.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Open SLM II | BETU Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PyraLM-10M | 9,99M | 512 | 9,59 | 22,55 | MIT | Hugging Face, ModelScope |
| PyraLM-10M-v2 | 9,97M | 1.024 | 12,03 | 27,21 | No disponible en la informacion | Hugging Face, ModelScope |
| PyraLM-3M | 2,97M | 1.024 | 7,54 | 14,59 | No disponible en la informacion | Hugging Face, ModelScope |
| PyraLM-50M | 49,81M | 1.024 | 22,86 | 35,64 | No disponible en la informacion | Hugging Face, ModelScope |

Dentro de la propia familia PyraLM, la versión v2 mejora a PyraLM-10M en ambos leaderboards (12,03 frente a 9,59 en Open SLM II; 27,21 frente a 22,55 en BETU) con un contexto duplicado (1.024 frente a 512). El modelo base de arquitectura, Ethoric-10M, está citado como origen del código de atención, Peri-LN y Canon, pero no se dispone de sus cifras en la información proporcionada.

## Limitaciones y advertencias

- Escala muy reducida: con menos de 10M de parámetros, el modelo no es fiable para generación de texto de calidad en producción; sus resultados en HellaSwag (28,44) y ARC-Challenge (24,15) están cerca del azar en tareas de razonamiento.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas, inherente a su tamaño y a su contexto de 512 tokens.
- Solo inglés: no hay soporte multilingüe declarado.
- Contexto corto (512 tokens): insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de agente.
- Requiere `trust_remote_code=True` por el código personalizado; esto implica ejecutar código del autor y complica la integración con servidores de inferencia estándar.
- El tokenizador no define `bos_token` (`null`), lo que puede causar problemas en pipelines que esperan un token de inicio.
- Checkpoint único sin promediar: no se aplicaron técnicas de merging, SWA ni EMA, por lo que la estabilidad del modelo puede ser inferior a la de checkpoints promediados.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantía ni soporte del autor.
- Los resultados de benchmarks están declarados por el autor y el campo `verified` de los metadatos figura como `false`, aunque la fuente citada sea el Open SLM Leaderboard.

## Enlaces

- Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Colección de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm
- PyraLM-10M-v2: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- ModelScope PyraLM-10M: https://modelscope.cn/models/Lazyshu/PyraLM-10M
- Ethoric-10M (origen del código de atención, Peri-LN y Canon): https://huggingface.co/techdotus/Ethoric-10M
