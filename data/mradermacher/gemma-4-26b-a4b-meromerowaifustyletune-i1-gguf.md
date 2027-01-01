# mradermacher/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-i1-GGUF

## Resumen

`Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-i1-GGUF` es un repositorio de cuantizaciones en formato GGUF generado por mradermacher a partir del modelo base `Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune`, un ajuste fino de estilo conversacional ("waifu style tune") sobre una variante de 26B de parámetros de la familia Gemma 4. El sufijo `A4B` indica que se trata de una arquitectura Mixture of Experts (MoE) con aproximadamente 4B de parámetros activos por token, frente a los 25.971.339.550 parámetros totales registrados en los metadatos del Hub.

El valor practico del repositorio es la distribucion de pesos cuantizados en multiples niveles (desde Q2_K hasta Q6_K, incluyendo variantes IQ1, IQ2, IQ3, IQ4 y Q4/Q5) generados con calibracion imatrix ("weighted/imatrix quants"), lo que permite ejecutar un modelo MoE de ~26B en hardware de consumo mediante llama.cpp u Ollama. La cuantizacion se ha realizado con `quantize_version: 2`, `convert_type: hf` y `skip_mmproj: 1`, es decir, sin el proyector multimodal.

No se dispone de informacion publicada en este repositorio sobre licencia, idiomas soportados, contexto, benchmarks ni datos de entrenamiento del ajuste fino, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), variante A4B de la familia Gemma 4 (deducida de la nomenclatura; ficha tecnica del autor no disponible) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (indicado por el sufijo A4B de la nomenclatura; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL (small), IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix; converter `convert_type: hf`, `quantize_version: 2`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo mas alla de la nomenclatura `26B-A4B`, que corresponde a un modelo de tipo Mixture of Experts con ~26B de parametros totales y ~4B activos por token, propia de la gama Gemma 4. El proyector multimodal se ha excluido durante la conversion (`skip_mmproj: 1`), por lo que los GGUF resultantes estan orientados a inferencia de texto/conversacion exclusivamente.

Pertenece a una cadena de derivacion: modelo Gemma 4 -> ajuste fino `Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune` (estilo conversacional "waifu") -> cuantizaciones GGUF de mradermacher con calibracion imatrix, lo que mejora la fidelidad de las cuantizaciones de baja precision (IQ1 a IQ4) respecto a quantizaciones simples. No se publican en la ficha del repositorio datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational` en los metadatos).
- Inferencia compatible con endpoints (etiqueta `endpoints_compatible`), apta para despliegue como servicio.
- Comportamiento de estilo conversacional "waifu" heredado del ajuste fino `MeroMeroWaifuStyleTune` de Paugens (estilo de personaje definido por el autor del tune; no hay especificacion detallada).
- Al ser una variante de Gemma 4, cabe esperar razonamiento, codigo y matematicas basicas, pero no hay verificacion publicada en este repositorio.
- Capacidades multimodales: el proyector multimodal se ha omitido (`skip_mmproj: 1`), por lo que estas cuantizaciones no incluyen vision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en la ficha).

## Casos de uso

- Chat de personaje en local: el modelo se ha ajustado especificamente para estilo conversacional "waifu"; puede desplegarse con llama.cpp u Ollama para mantener conversaciones de personaje sin depender de servicios en la nube. La cuantizacion Q4_K_M o Q5_K_M ofrece el mejor equilibrio calidad/memoria.
- Prototipado rapido de aplicaciones conversacionales: los GGUF con `endpoints_compatible` permiten servir el modelo mediante un endpoint compatible con OpenAI y validar productos de chat en fases tempranas sin infraestructura GPU dedicada.
- Investigacion de cuantizacion MoE: el repositorio incluye niveles IQ1 a Q6 y conviene para estudiar trade-offs de calidad frente a bits por peso en modelos MoE de ~26B con ~4B activos, comparando quants imatrix frente a quants estandar.
- Evaluacion de ajustes finos de estilo: util para investigar hasta que punto un tune de estilo conversacional sobrevive a cuantizaciones agresivas (IQ2/IQ3) frente a Q4/Q5, midiendo regresiones de coherencia y coherencia de personaje.
- Asistente de escritura creativa y roleplay: el ajuste de personaje encaja en generacion de dialogos, guiones y narrativa interactiva; con Q4_K_S o IQ4_XS cabe en GPUs de consumo.
- Despliegue en entornos con memoria limitada: gracias a los quants Q2_K/IQ3, el modelo puede ejecutarse en maquinas con 16-24 GB de RAM o VRAM, permitiendo experimentar con un MoE de 26B donde un modelo denso de ese tamano no cabria en Q4.
- Analisis comparativo de cuantizaciones: util como caso de estudio para decidir el nivel de cuantizacion optimo en produccion segun tolerancia a perdida de calidad y presupuesto de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un MoE de ~26B totales, el tamano en memoria depende del quant elegido. Aproximaciones orientativas (pesos + overhead): Q2_K ~10-11 GB, IQ3_M ~13-14 GB, Q4_K_M ~16-17 GB, Q5_K_M ~19-20 GB, Q6_K ~22-23 GB. El repo completo ocupa 82,0 GB por contener todos los niveles.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M con contexto moderado; A6000/RTX A6000 (48 GB) o A100/H100 (80 GB) para quants altos (Q6_K) con contexto largo; GPUs de 16 GB (RTX 4080/4070 Ti Super) para IQ3/IQ2 o Q3_K_M.
- Consumer GPU: si, cabe en RTX 3090/4090 con Q4_K_M, y en GPUs de 16 GB con cuantizaciones IQ2/IQ3. En CPU se puede ejecutar con Q2_K/IQ3 usando mas de 16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; vLLM/TGI requieren conversion adicional y no se garantiza soporte MoE Gemma 4 en esas pilas (no disponible).
- Latencia y throughput: no disponibles; dependen del quant, de aprovechar los ~4B parametros activos por token y del backend (CPU/GPU). La velocidad esperada en GPU de gama alta es comparable a un MoE de ~4B activos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Gemma-4-26B-A4B MeroMeroWaifuStyleTune i1 GGUF) | 26B totales, ~4B activos | No disponible | No disponible | No disponible | Hugging Face (mradermacher) |
| Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune | 26B (modelo base del tune) | No disponible | No disponible | No disponible | Hugging Face (Paugens) |
| Modelos Gemma de la serie original | ~27B (densa en generaciones anteriores) | No disponible | No disponible | No disponible | Hugging Face / Google |
| Otros GGUF imatrix de mradermacher de la misma serie | Variable | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia no declarada en la ficha: se desconoce si el modelo permite uso comercial; verificar la licencia del modelo base `Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune` y la de Gemma 4 antes de uso en produccion.
- Al ser un ajuste fino de personaje ("waifu style tune"), el modelo puede responder con estilo de personaje fuera de contexto en aplicaciones profesionales.
- Las cuantizaciones IQ1/IQ2 son muy agresivas y pueden degradar razonamiento, coherencia y capacidad de seguir instrucciones; usar Q4_K_M o superiores en tareas exigentes.
- Sin proyector multimodal (`skip_mmproj: 1`): no tiene entrada de imagenes.
- No hay datos de benchmarks: no se recomienda asumir un nivel de rendimiento concreto frente a otros modelos.
- Riesgo de alucinacion no cuantificado; aplicar la supervision habitual.
- Idiomas y contexto no declarados: si necesitas contexto largo o idiomas especificos, hay que confirmarlo contra la ficha del modelo base.
- Repo con 0 descargas y 0 likes: es inicial, sin validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-i1-GGUF
- Modelo base del que derivan las cuantizaciones: https://huggingface.co/Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune
- Pagina de mradermacher en Hugging Face (autor de las cuantizaciones): https://huggingface.co/mradermacher
- Ficha de los pesos originales Gemma-4-26B-A4B (no proporcionada en la info; no verificada): no disponible
- Repositorio de llama.cpp (backend de ejecucion GGUF): https://github.com/ggml-org/llama.cpp
