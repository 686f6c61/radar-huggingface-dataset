# ColossusPrime/Agent-Venus-125BA6B-miFP4-GPTQ-GGUF

## Resumen

Agent-Venus-125BA6B-miFP4-GPTQ-GGUF es una cuantización de 4 bits del modelo multimodal y MoE inclusionAI/Agent-Venus-125BA6B, desarrollado por el Venus Team de Ant Group (inclusionAI) y afinado a partir de Qwen3.8-Flash-Next. La ficha corresponde a una publicación de terceros (ColossusPrime) que convierte el modelo base en un único archivo GGUF de 125,5 GB orientado a inferencia en hardware AMD MI50, manteniendo intactos todos los expertos del modelo original.

La cuantización emplea el formato miFP4 para los pesos de los expertos (4,25 bits por peso) y les aplica una corrección de error mediante GPTQ; el resto de pesos permanece en Q8_0 o superior. El archivo incluye la capa MTP de decodificación especulativa y requiere aplicar cuatro parches a llama.cpp, ya que no carga en compilaciones estándar.

Su relevancia radica en que permite ejecutar un modelo MoE de aproximadamente 180.000 millones de parámetros con una huella de 125,5 GB repartida entre VRAM y RAM, con un rendimiento medido de 20-23 tokens/s sobre dos MI50 de 32 GB, lo que lo convierte en una opción para entornos con GPUs de centro de datos de generación anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text), con capa MTP de decodificación especulativa |
| Parametros totales | 179.551.050.368 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor empleado en el ejemplo de ejecución) |
| Tipos de cuantizacion | Expertos en miFP4 (4,25 bits/peso: miFP4 v2 y miFP4 v1); resto en Q8_0, BF16 y F32; IK/IMATRIX y GPTQ para corrección de error |
| Idiomas soportados | en, zh |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (archivo único: Agent-Venus-125BA6B-Custom-MIFP4-VENUS-GPTQ-IQ4_XS.gguf, 125,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de inclusionAI (Ant Group), afinado desde Qwen3.8-Flash-Next. La versión cuantizada conserva la arquitectura completa: no se elimina ningún experto y se mantiene la capa MTP (multi-token prediction) para decodificación especulativa. Los pesos de los expertos se almacenan en miFP4, un formato de 4 bits diseñado para la AMD MI50: `gate` y `up` usan miFP4 v2 con bloques de 256 valores, mientras que `down` usa miFP4 v1 con bloques de 32 porque sus filas de 640 valores no encajan en bloques de 256. El resto de pesos queda en Q8_0 o superior, y los tensores pequeños en BF16 o F32.

El proceso de cuantización parte del GGUF BF16 de bartowski. Se calcularon la matriz de importancia y las correlaciones de entrada de los expertos sobre el modelo BF16 con 491 fragmentos de 2.048 tokens, se cuantizaron los expertos y se aplicó una corrección de error GPTQ. La evaluación con `llama-perplexity --kl-divergence` sobre 8 ventanas de 2.048 tokens muestra un KLD medio de 0,1014 ± 0,0061 frente al BF16 (0,0048 de mediana, 92,9 % de coincidencia en el token top y perplejidad de 4,161 frente a 4,221 del BF16). El propio autor advierte de que esta prueba mide la pérdida por cuantización y no el rendimiento en tareas de agente.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Modelo multimodal image-text-to-text: el archivo GGUF no incluye proyector de visión, por lo que las imágenes no se han probado con questa cuantización; los `mmproj` están en el repositorio de bartowski.
- Soporte de agentes y tool calling / function calling, según las etiquetas del modelo base.
- Decodificación especulativa mediante la capa MTP incluida, con `--spec-type draft-mtp --spec-draft-n-max 3`.
- Razonamiento multi-paso y uso de herramientas en entornos de agente.
- Muestreo recomendado incrustado en el archivo: temperature 1.0, top-p 0.95, top-k 20.
- Compatible con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Ejecución local de un modelo MoE de ~180B en infraestructura AMD MI50: gracias a los 125,5 GB repartidos entre VRAM y RAM y a los parches para HAL/IP de gfx906, permite servir el modelo en GPUs de 32 GB sin cambiarlas.
- Agentes de automatización de tareas con tool calling: el modelo está afinado para uso de herramientas; con una ventana de 32.768 tokens puede mantener historiales de llamadas a API y resultados en un mismo contexto.
- Asistentes conversacionales en inglés y chino: la ventana de contexto y la naturaleza MoE permiten conversaciones multi-turno con latencias de 20-23 tokens/s en el hardware de referencia.
- Prototipado de pipelines de agentes de bajo coste: al requerir dos MI50 y un EPYC 7K62, es una alternativa económica a clusters de GPUs modernas para experimentación con decodificación especulativa MTP.
- Evaluación de cuantizaciones miFP4: el repositorio sirve como referencia reproducible para estudiar el impacto de KLD y perplejidad frente al BF16.
- Investigación en despliegue sobre llama.cpp parcheado, incluyendo build con `-DGGML_HIP=ON -DGPU_TARGETS=gfx906` o modo CPU con AVX2.
- Procesamiento de imágenes mediante los `mmproj` de bartowski (requiere verificación previa, ya que el autor no lo ha probado con este archivo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Se recogen, en cambio, métricas de cuantización y de velocidad:

| Metrica | Valor |
|---|---|
| KLD medio (miFP4 antes de GPTQ) | 0,1208 ± 0,0068 |
| KLD medio (miFP4 + GPTQ, este archivo) | 0,1014 ± 0,0061 |
| KLD mediano (miFP4 + GPTQ) | 0,0048 |
| Coincidencia de token top (miFP4 + GPTQ) | 92,9 % |
| Perplejidad (miFP4 + GPTQ) | 4,161 (BF16: 4,221) |
| KLD del BF16 de control (ruido de medición) | 0,0366 |
| Velocidad | 20-23 tokens/s con `llama-bench`, sin decodificación especulativa |
| Hardware de referencia | Dos AMD MI50 de 32 GB + EPYC 7K62, mayoría de expertos en CPU |

## Requisitos de hardware

- VRAM/RAM: 125,5 GB en total, compartidos entre VRAM y RAM; el ejemplo de ejecución usa dos AMD MI50 de 32 GB con la mayoría de expertos en CPU.
- GPU recomendadas: AMD MI50 32 GB (objetivo de diseño, `gfx906`); no se proporcionan datos de A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en una GPU de consumo; solo es viable con offload masivo a RAM.
- Despliegue: llama.cpp parcheado (commit `80d05b1e6` + los parches `0002-mifp4-type`, `0003-mifp4v2-aligned`, `0009-mifp4v2-cpu-avx2`, `0016-mifp4v1-cpu-avx2`), servidor `llama-server`. Para una versión compatible con llama.cpp estándar, el autor recomienda los GGUF de bartowski.
- Latencia y throughput: 20-23 tokens/s con `llama-bench` sin decodificación especulativa; no se dan cifras con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-miFP4-GPTQ-GGUF | 179,5B (MoE) | 32.768 (según ejemplo de ejecución) | GGUF miFP4+GTPQ (125,5 GB) | Qwen Community License 1.0 | Requiere llama.cpp parcheado |
| inclusionAI/Agent-Venus-125BA6B (BF16) | 179,5B (MoE) | no disponible | Peso original | Qwen Community License 1.0 | Hub de inclusionAI |
| bartowski/Agent-Venus-125BA6B-GGUF | 179,5B (MoE) | no disponible | GGUF estándar + mmproj | Qwen Community License 1.0 | Compatible con llama.cpp estándar |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El archivo no carga en llama.cpp estándar: exige aplicar cuatro parches sobre el commit `80d05b1e6`, lo que dificulta su integración en entornos gestionados.
- La calidad evaluada se limita a KLD y perplejidad sobre 8 ventanas; el rendimiento en tareas de agente no se ha medido.
- Las capacidades de visión no están verificadas con este archivo; el `mmproj` está en otro repositorio.
- Solo se soportan inglés y chino; no se garantiza un rendimiento equivalente en otros idiomas.
- La licencia Qwen Community License 1.0 impone restricciones; debe revisarse antes de cualquier uso comercial.
- Riesgo de alucinación inherente a modelos conversacionales y agentes; no se han publicado evaluaciones de fiabilidad.
- El formato miFP4 está diseñado para AMD MI50; su compatibilidad con otras arquitecturas no está documentada.
- El archivo y el repositorio muestran 0 descargas y 0 likes en el momento de la consulta, por lo que es un despliegue reciente y poco validado por la comunidad.
- Sesgos conocidos no documentados; no se proporciona información sobre composición del dataset de entrenamiento.

## Enlaces

- Modelo cuantizado: https://huggingface.co/ColossusPrime/Agent-Venus-125BA6B-miFP4-GPTQ-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- GGUF alternativo de bartowski: https://huggingface.co/bartowski/Agent-Venus-125BA6B-GGUF
- Herramientas de cuantización miFP4 (hugo74130): https://huggingface.co/hugo74130
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
