# daanvdweijden/qwen2.5-32b-xsum_summary_nonpol-economic_left-s1

## Resumen

El modelo `daanvdweijden/qwen2.5-32b-xsum_summary_nonpol-economic_left-s1` es un ajuste fino (fine-tuning) del modelo base Qwen2.5-32B, publicado por el usuario daanvdweijden en Hugging Face. Por el nombre del repositorio se deduce que se ha entrenado sobre la tarea XSum (resumen abstractivo de noticias de la BBC), con una orientacion tematica concreta: resumenes de contenido no politico y de sesgo economico de izquierdas ("nonpol-economic_left"). El sufijo `s1` sugiere una primera semilla o variante de un experimento mas amplio.

El modelo se distribuye en formato `safetensors` y ha sido entrenado con la libreria Unsloth, segun las etiquetas del repositorio. La model card es la plantilla autogenerada de Hugging Face y no aporta informacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion.

Su relevancia es principalmente experimental: se trata de un artefacto de investigacion sobre sesgo ideologico en modelos de resumen, no de un modelo de proposito general listo para produccion. El tamano del repositorio (0,3 GB) es muy inferior al esperado para un modelo de 32 mil millones de parametros en precision completa, lo que indica pesos cuantizados o un subconjunto de pesos (por ejemplo, adaptadores LoRA fusionados parcialmente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-32B) |
| Parametros totales | 32 000 millones (segun nombre del modelo; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Qwen2.5-32B soporta hasta 131 072 tokens en su version oficial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2.5-32B, un transformer decoder-only denso con atencion por ventanas deslizantes combinada con atencion completa, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Sin embargo, la model card no confirma estos detalles ni documenta el proceso de ajuste fino.

El nombre del repositorio indica que el entrenamiento se realizo sobre el dataset XSum (resumen de articulos de la BBC), filtrando contenido politico y orientando el estilo hacia una perspectiva economica de izquierdas. La etiqueta `unsloth` sugiere el uso de LoRA o QLoRA para el ajuste. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de resumenes abstractivos de noticias, en principio orientados al dominio XSum.
- Generacion de texto general, heredada del modelo base Qwen2.5-32B.
- Razonamiento y matematicas basicas, propias del modelo base.
- Generacion de codigo, aunque no es el objetivo del ajuste.
- Soporte multilingue heredado del modelo base (Qwen2.5 cubre decenas de idiomas), si bien el ajuste se ha realizado presumiblemente en ingles.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento explicito en esta variante.

## Casos de uso

- Investigacion sobre sesgo ideologico en resumen automatico: el modelo sirve como artefacto controlado para medir como un ajuste fino orientado altera el tono y la seleccion de informacion en resumenes de noticias.
- Analisis de encuadre economico: util para comparar resumenes generados frente a resumenes de referencia y detectar desplazamientos en la atribucion de causas y responsabilidades.
- Experimentos de alineacion y steerability: permite estudiar hasta que punto un fine-tuning pequeno modifica el comportamiento de un modelo de 32B.
- Generacion de resumenes de articulos no politicos en entornos de investigacion, siempre con revision humana.
- Benchmarking de tecnicas de cuantizacion: al tratarse de un modelo grande con pesos ligeros en el repo, sirve para probar pipelines de despliegue con Unsloth, vLLM o llama.cpp.
- Docencia y divulgacion: ejemplo practico de como el nombre y los metadatos de un modelo pueden codificar decisiones de diseno eticas y editoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 64 GB para los 32B parametros completos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 32-36 GB.
- VRAM estimada en cuantizacion de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 18-22 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB o 2x RTX 4090 para 8 bits; RTX 4090 (24 GB) o RTX 3090 para 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantizacion de 4 bits y contexto moderado.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp/Ollama (previa conversion a GGUF), Unsloth para inferencia optimizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| daanvdweijden/qwen2.5-32b-xsum_summary_nonpol-economic_left-s1 | 32B (segun nombre) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-32B (base oficial) | 32B | 131 072 tokens | Apache 2.0 (para la mayoria de variantes) | Hugging Face, ampliamente usado |
| Qwen2.5-32B-Instruct | 32B | 131 072 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos especializados en resumen XSum (p. ej. PEGASUS, BART-large-XSum) | 0,4-0,6B | 1024 tokens | MIT / Apache 2.0 | Hugging Face |

La comparativa directa con el modelo base es la mas informativa: esta variante hereda el tamano y la arquitectura de Qwen2.5-32B, pero anade un ajuste fino especifico de dominio cuya calidad no esta documentada.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada: no hay informacion verificable sobre datos, hiperparametros ni evaluacion.
- El sesgo ideologico es intencionado por diseno ("economic_left"); no es apto para usos que requieran neutralidad editorial.
- Riesgo elevado de alucinacion en resumenes, especialmente si el ajuste se hizo con pocos datos o sin evaluacion rigurosa.
- El tamano del repositorio (0,3 GB) no cuadra con pesos completos de 32B; podria tratarse de adaptadores, pesos parciales o un error de publicacion. Conviene verificar antes de descargar.
- No se especifica licencia: no se puede asumir uso comercial permitido.
- El filtrado "nonpol" (no politico) puede introducir omisiones sistematicas de informacion relevante.
- No hay evidencia de soporte multilingue ni de calidad en castellano.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Fecha de creacion en el futuro (2026-12-06) segun los metadatos, lo que sugiere un posible error de codificacion o un artefacto de prueba.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/daanvdweijden/qwen2.5-32b-xsum_summary_nonpol-economic_left-s1
- Dataset XSum (referencia de la tarea): https://huggingface.co/datasets/EdinburghNLP/xsum
- Modelo base Qwen2.5-32B: https://huggingface.co/Qwen/Qwen2.5-32B
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
