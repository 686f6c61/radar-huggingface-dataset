# Drop-by-Drop/Qwen2.5-3B-DbyD-234W-2to4-FT

## Resumen
Qwen2.5-3B-DbyD-234W-2to4-FT es un checkpoint cuantizado del modelo base Qwen/Qwen2.5-3B, desarrollado por el grupo Drop-by-Drop (DbyD). Su principal innovacion es que un unico archivo de pesos puede ejecutarse a 2, 3 o 4 bits por peso sin recuantizar: las precisiones menores son prefijos de las mayores, de modo que se puede cambiar de bitwidth en tiempo de ejecucion.

El modelo resuelve el problema de tener que mantener y distribuir checkpoints separados para cada nivel de cuantizacion. Con 1.702.607.872 parametros de pesos completos en el repositorio (2.0 GB), ofrece una alternativa de despliegue flexible para entornos con restricciones de memoria variables. Acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876).

La relevancia actual radica en su enfoque de cuantizacion aditiva con codebooks, que permite ajustar la precision en produccion segun la VRAM disponible sin cambiar de artefacto. La licencia es Qwen Research License, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, base Qwen2.5-3B) |
| Parametros totales | 1.702.607.872 (pesos completos del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto usado en evaluacion) |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (cuantizacion aditiva con codebooks; etiqueta 8-bit en Hub) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (other); solo uso no comercial |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura transformer de Qwen2.5-3B y aplica cuantizacion aditiva con 4 codebooks aditivos, codigos de 8 bits y grupos de 8 pesos. Antes de la cuantizacion se aplica una rotacion Block-Hadamard (bloque 256, signos aleatorios) para reducir valores atipicos. La calibracion se realizo sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens) y se complemento con calibracion capa por capa.

Posteriormente se aplico un fine-tuning Matryoshka KL sobre 2, 3 y 4 bits. Esta tecnica de entrenamiento es la que permite que un mismo checkpoint soporte multiples precisiones de forma anidada: los pesos a 2 bits son un prefijo de los de 3 bits, y estos a su vez de los de 4 bits. El resultado es un unico artefacto con cambio de bitwidth en tiempo de ejecucion mediante `set_bits()`.

## Capacidades
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-3B (el modelo card no detalla capacidades especificas adicionales).
- Cambio dinamico de precision (2, 3 o 4 bits) sin recargar el modelo.
- Integracion con transformers y text-generation-inference (endpoints_compatible).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Despliegue con presupuesto de VRAM variable: en un mismo servicio se puede arrancar a 4 bits cuando hay memoria disponible y bajar a 2 bits bajo picos de carga, cambiando `set_bits()` sin recargar pesos.
- Prototipado en GPU de consumo: el checkpoint a 2-3 bits permite ejecutar un modelo de 3B en tarjetas con poca VRAM (por ejemplo, 8 GB) para pruebas de generacion de texto.
- Investigacion en cuantizacion: sirve como referencia reproducible para comparar metodos de cuantizacion multi-bitwidth con las metricas de perplejidad publicadas en el modelo card.
- Servicios de generacion de texto conversacional de bajo coste en entornos de investigacion no comercial, aprovechando el formato transformers y la compatibilidad con TGI.
- Evaluacion comparativa de metodos de cuantizacion: permite medir el impacto de 2, 3 y 4 bits sobre el mismo modelo base sin variar el artefacto.
- Integracion en pipelines academicos de NLP con restricciones de licencia no comercial, donde no se requiere uso comercial.

## Benchmarks y rendimiento
Perplejidad del checkpoint (menor es mejor), contexto 4096, segun el modelo card:

| Bits | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 7.45 | 11.14 |
| 4 | 4.02 | 7.75 | 11.74 |
| 3 | 3.01 | 8.65 | 13.14 |
| 2 | 2.01 | 13.44 | 20.55 |

Los datos proceden de una unica ejecucion segun el autor. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este checkpoint.

## Requisitos de hardware
- VRAM estimada para inferencia: segun el tamano del repo (2.0 GB) y el bitwidth seleccionado, aproximadamente 2-3 GB de pesos; a 2 bits el peso efectivo ronda los 0,4 GB, a 4 bits cerca de 0,85 GB; el resto de VRAM depende de la cache KV y del contexto (4096 tokens).
- GPU recomendadas: no especificadas en la informacion; por tamano, cabe en GPUs de consumo de 8 GB o superiores (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: si, dado el tamano reducido del modelo de 3B cuantizado.
- Opciones de despliegue: transformers (carga mediante `dbyd_hf.load_dbyd`), text-generation-inference (etiqueta endpoints_compatible). Otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-DbyD-234W-2to4-FT | 1.702.607.872 (pesos completos) | 4096 (evaluado) | 2/3/4 bits en un checkpoint | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-3B (base) | ~3B | no disponible en esta ficha | FP16/BF16 | Qwen Research (no comercial) | Hugging Face |
| Otros checkpoints cuantizados de 3B (p. ej. GPTQ/AWQ) | ~3B | no disponible | un unico bitwidth por checkpoint | segun base | Hugging Face |

No se dispone de datos comparativos de rendimiento con metodos state-of-the-art en la informacion proporcionada; el modelo card remite al articulo para mas metricas.

## Limitaciones y advertencias
- Licencia Qwen Research License: uso exclusivamente no comercial; no apto para produccion comercial sin autorizacion.
- La cuantizacion a 2 bits degrada notablemente la perplejidad (13.44 en WikiText-2 frente a 7.45 en FP16); a 3 bits el deterioro es moderado (8.65).
- Los resultados de perplejidad provienen de una unica ejecucion segun el autor, sin validacion independiente publicada.
- No se especifican idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de 3B y acentuado por la cuantizacion; no se han publicado evaluaciones de seguridad o factualidad.
- El checkpoint requiere cargar el codigo auxiliar `dbyd_hf` desde el repositorio; no es un uso estandar de transformers sin ese modulo.
- No hay datos de soporte de tool calling, agentes ni razonamiento multi-paso en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-3B-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
