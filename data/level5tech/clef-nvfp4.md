# Level5Tech/clef-NVFP4

## Resumen

clef-NVFP4 es una build cuantizada en NVFP4 (W4A4) del modelo Cloudflare/clef, un modelo de decisión multimodal de aproximadamente 27.000 millones de parámetros (27.356.728.560 pesos reales en safetensors). La cuantización la ha realizado Level5Tech con llm-compressor y está orientada a inferencia en vLLM. No se trata de un lanzamiento oficial de Cloudflare, sino de un trabajo derivado que modifica los pesos originales.

El modelo base pertenece a la familia qwen3_5 y tiene pipeline image-text-to-text, es decir, acepta entradas de imagen y texto. La build conserva en BF16 componentes sensibles a la cuantización: la cabeza de esquema conjunta (joint schema head), la torre de visión, las normas y las proyecciones de puerta de Gated DeltaNet. Solo el resto de los pesos se cuantiza a 4 bits en formato NVFP4.

Su relevancia es metodológica: forma parte del estudio "The Noise Floor of a Quantization Comparison" (arXiv:2611.15671), que mide el ruido de motor, reinicio, batch y kernel frente a los efectos de 8 y 4 bits en dos modelos de decisión. Es, por tanto, un artefacto de evaluación comparativa de cuantización más que un modelo pensado para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5) con Gated DeltaNet y torre de vision; cabeza de esquema conjunta |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (4 bits pesos y activaciones); componentes en BF16; tambien referenciada como 8-bit en tags |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base Cloudflare/clef) |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Cloudflare/clef, etiquetado como qwen3_5, con pipeline image-text-to-text. Incorpora una torre de visión, una cabeza de esquema conjunta para decisiones estructuradas y capas con Gated DeltaNet (proyecciones de puerta que en esta build se mantienen en BF16). El modelo base es un modelo de decisión, es decir, orientado a producir salidas estructuradas o juicios más que texto libre genérico.

Esta build concreta no ha sido reentrenada: es una cuantización post-entrenamiento realizada con llm-compressor. La receta mantiene en BF16 la cabeza de esquema, la torre de visión, las normas y las puertas de Gated DeltaNet, y cuantiza el resto a NVFP4. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Procesamiento conjunto de imagen y texto (image-text-to-text).
- Generación de decisiones estructuradas mediante cabeza de esquema conjunta.
- Razonamiento multimodal sobre entradas visuales y textuales.
- Inferencia optimizada para vLLM con cuantización NVFP4 W4A4.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información.

## Casos de uso

- Evaluación de cuantización: usar esta build como referencia W4A4 frente a las versiones de 8 bits del mismo modelo para medir la degradación introducida por la cuantización en tareas de decisión, tal como propone el paper asociado.
- Investigación en robustez numérica: comparar salidas por registro entre motores y configuraciones de batch para aislar el ruido de kernel y de reinicio, aprovechando que el repositorio publica las salidas por registro.
- Clasificación o decisión sobre documentos con imagen: al conservar la torre de visión en BF16, puede emplearse en tareas donde la fidelidad visual es crítica, como la validación de formularios o capturas.
- Despliegue de bajo coste en vLLM: la cuantización a 4 bits reduce la huella de memoria frente a BF16, lo que permite servir el modelo en GPUs con menos VRAM para prototipos internos.
- Reproducibilidad de experimentos: el release archivado en Zenodo y las recetas publicadas permiten reproducir exactamente las mediciones del estudio.
- Benchmarking de infraestructura: útil para medir throughput y latencia de vLLM con NVFP4 en hardware concreto antes de adoptar el formato en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paper asociado (arXiv:2611.15671) mide ruido de motor, reinicio, batch y kernel frente a efectos de 8 y 4 bits, pero los valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: con 27.356 millones de parámetros en NVFP4 (4 bits), los pesos ocupan aproximadamente 13,7 GB; el repositorio completo pesa 20,0 GB. A ello hay que sumar los componentes en BF16 (torre de visión, cabeza de esquema, normas y puertas) y la caché KV, por lo que se recomienda al menos 24 GB de VRAM para inferencia.
- GPU recomendadas: A100, H100 y L40S para producción; en consumer, RTX 4090 (24 GB) o RTX 5090 podrían ser suficientes para cargas moderadas.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 y superiores, siempre que la longitud de contexto y el batch sean moderados.
- Opciones de despliegue: vLLM es el motor objetivo declarado; también transformers con compressed-tensors. Soporte en llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Level5Tech/clef-NVFP4 | 27,36 B | no disponible | NVFP4 W4A4 | apache-2.0 | Hugging Face |
| Cloudflare/clef (base) | 27 B aprox. | no disponible | BF16 | apache-2.0 | Hugging Face |
| Otras builds de Level5Tech (coleccion del paper) | 27 B aprox. | no disponible | 8-bit y 4-bit | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar numéricamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización no oficial: no procede de Cloudflare y los pesos han sido modificados, como indica el NOTICE.
- La cuantización W4A4 puede degradar la precisión en tareas de decisión sensibles; el propio paper mide esa diferencia frente a 8 bits.
- Sesgos conocidos: no disponible en la información.
- Riesgo de alucinación: no cuantificado en la información disponible; en un modelo de decisión el riesgo se traduce en salidas estructuradas incorrectas.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar el LICENSE y el NOTICE del modelo base.
- Para producción se recomienda validar contra la build en BF16 o 8 bits antes de adoptar la versión NVFP4.
- El soporte está atado a vLLM y compressed-tensors; otros motores pueden no cargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Level5Tech/clef-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clef
- Paper: https://arxiv.org/abs/2611.15671
- Repositorio de mediciones y recetas: https://github.com/Level5Tech/clef-quant-bench
- Coleccion con las seis builds: https://huggingface.co/collections/Level5Tech/the-noise-floor-of-a-quantization-comparison-6afd62e8288cc5e14becefaf
- Release archivado en Zenodo: https://doi.org/10.5281/zenodo.24184497
