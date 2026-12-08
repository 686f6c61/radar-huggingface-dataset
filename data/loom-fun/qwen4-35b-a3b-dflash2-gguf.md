# loom-fun/Qwen4-35B-A3B-dflash2-GGUF

## Resumen

Qwen4-35B-A3B-dflash2-GGUF es una conversión a formato GGUF Q8_0 del drafter de decodificación especulativa RadixArk/Qwen4-35B-A3B-Dflash2. No es un modelo de lenguaje autónomo: es un componente auxiliar diseñado exclusivamente para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B mediante decodificación especulativa basada en difusión por bloques. El autor de la conversión es el usuario loom-fun, mientras que los pesos originales y la arquitectura del drafter provienen de RadixArk, bajo licencia Apache-2.0.

El drafter implementa la técnica DFlash descrita en el artículo arXiv:2602.06036, que combina difusión por bloques con decodificación especulativa para proponer múltiples tokens de forma paralela. Con solo 5 capas y aproximadamente 395 millones de parámetros totales, el drafter es dos órdenes de magnitud menor que el modelo objetivo, lo que permite verificar sus propuestas con un coste computacional reducido. La decodificación especulativa implementada es exacta: la salida generada es idéntica bit a bit a la que produciría el modelo objetivo sin borrador, tanto en modo greedy como estocástico.

La relevancia de esta ficha radica en que se trata de una pieza de infraestructura más que de un modelo generativo. Su utilidad depende por completo del modelo objetivo Qwen4-35B-A3B y de la integración con el runtime que soporte los tensores y metadatos GGUF definidos en las convenciones de gufo-org. El repositorio ocupa 0,4 GB y contiene un único archivo GGUF de 420.178.784 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusión por bloques causal de 5 capas (block-diffusion), con atención 16Q/2KV, ventana deslizante SWA=2048, block_size=8 |
| Parametros totales | 395.158.784 (dato de safetensors) |
| Parametros activos | no disponible (no es un modelo MoE; el nombre A3B del modelo objetivo no aplica al drafter) |
| Longitud de contexto | ventana deslizante de 2048 tokens (SWA=2048) |
| Tipos de cuantizacion | Q8_0 (bloque de 32) para pesos 2D; F32 para RMSNorm y sesgos de convolución dinámica |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo Qwen4-35B-A3B-DFlash2-Q8_0.gguf) |

## Arquitectura y entrenamiento

El drafter es una red causal de difusión por bloques de 5 capas con dimensión oculta H=2048 y FFN=6144. Utiliza 16 cabezas de consulta y 2 de clave-valor con dimensión de cabeza D=128, atención de ventana deslizante de 2048 tokens y un tamaño de bloque de 8. Incorpora una convolución dinámica con k=2 y g=16, y un selector de bigramas acoplado con rank=256 y top_k=16. El token de máscara es 248077. El drafter consume características de estado oculto extraídas de las capas [20, 24, 28, 32, 36] del modelo objetivo (tap hc_mixed) y la cabeza LM del objetivo, lo que explica que no pueda funcionar de forma autónoma.

La conversión a GGUF se realizó desde model.safetensors (BF16, 81 tensores) mediante el script convert_qwen4_dflash2_gguf.py incluido en el repositorio, siguiendo las convenciones de nombres y metadatos de gufo-org/gufo#1660. No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO para el drafter. La innovación técnica principal es el uso de difusión por bloques para proponer borradores en paralelo, verificados de forma exacta por el modelo objetivo.

## Capacidades

- Aceleración de decodificación especulativa: propone borradores de tokens que el modelo objetivo Qwen4-35B-A3B verifica, manteniendo la salida idéntica bit a bit.
- Decodificación por bloques de tamaño 8 con ventana deslizante de 2048 tokens.
- Integración con presets híbridos de doble drafter: DFlash2 con profundidad 7 para una solicitud activa y Unsloth MTP con profundidad 3 para dos o más solicitudes concurrentes.
- No genera texto de forma autónoma: carece de cabeza LM propia y depende de las características del modelo objetivo.
- No soporta tool calling, agentes, visión ni audio por sí mismo.
- Capacidades multilingües: no disponibles (dependen del modelo objetivo).

## Casos de uso

- Aceleración de inferencia en producción con Qwen4-35B-A3B: el drafter se carga junto al modelo objetivo en el runtime que soporte los tensores GGUF de gufo y propone bloques de tokens que se verifican de forma exacta, reduciendo la latencia por token sin alterar la salida.
- Despliegue en GPUs de gama alta con un solo flujo: el preset DFlash2 con profundidad 7 está pensado para una solicitud activa, donde el borrador aprovecha al máximo el paralelismo de bloques.
- Servidores con concurrencia moderada: para dos o más solicitudes simultáneas, el sistema conmuta al drafter Unsloth MTP con profundidad 3, manteniendo la aceleración sin degradar el throughput agregado.
- Evaluación de técnicas de decodificación especulativa: investigadores pueden comparar la aceleración de DFlash2 frente a MTP en el mismo modelo objetivo con la garantía de salida idéntica.
- Integración en pipelines de generación de código o texto largo donde la latencia por token es crítica y se requiere reproducibilidad exacta entre ejecuciones con y sin drafter.
- Reproducción de experimentos del artículo DFlash: el repositorio incluye el script de conversión, lo que permite regenerar el GGUF y validar la equivalencia bit a bit en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,4 GB en Q8_0 (tamaño del archivo GGUF), más el coste de las características del modelo objetivo que se le pasan.
- VRAM total del sistema: dominada por el modelo objetivo Qwen4-35B-A3B, no por el drafter.
- GPU recomendadas: no disponibles en la información proporcionada; el drafter es ligero, pero el modelo objetivo condiciona los requisitos (previsiblemente A100, H100 o GPUs consumer de gama alta con suficiente VRAM para el objetivo).
- Cabe en GPU consumer: el drafter sí; el conjunto depende del modelo objetivo.
- Opciones de despliegue: runtime compatible con los tensores y metadatos GGUF de gufo-org/gufo#1660; no se especifican vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa es exacta, pero no se aportan cifras de aceleración.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-dflash2-GGUF (este) | Drafter de difusión por bloques | 395 M | SWA 2048 | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter original en safetensors BF16 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Unsloth MTP (drafter alternativo) | Drafter MTP | no disponible | no disponible | no disponible | Referenciado en la model card |
| Qwen/Qwen4-35B-A3B | Modelo objetivo | 35B (A3B) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: no puede generar texto por sí solo y depende del modelo objetivo Qwen4-35B-A3B y de sus capas [20, 24, 28, 32, 36] y cabeza LM.
- Dependencia estricta del runtime: requiere soporte de los nombres de tensores y metadatos GGUF definidos en gufo-org/gufo#1660; otros runtimes pueden no cargarlo.
- Compatibilidad limitada al preset loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom; no se garantiza su funcionamiento con otras cuantizaciones del objetivo.
- Ventana deslizante de 2048 tokens: el drafter no maneja contextos más largos por sí mismo.
- Idiomas soportados no disponibles; las capacidades lingüísticas dependen del modelo objetivo.
- Riesgo de alucinación y sesgos: no aplicables directamente al drafter, pero heredados del modelo objetivo en la salida final.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las licencias del modelo objetivo y de los componentes de terceros.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-dflash2-GGUF
- Modelo base (drafter original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo con presets: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo objetivo Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GGUF del objetivo (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Artículo DFlash: https://arxiv.org/abs/2602.06036
- Repositorio DFlash: https://github.com/z-lab/dflash
- Convenciones GGUF (gufo PR 1660): https://github.com/gufo-org/gufo/pull/1660
- Convenciones GGUF (gufo PR 1527): https://github.com/gufo-org/gufo/pull/1527
