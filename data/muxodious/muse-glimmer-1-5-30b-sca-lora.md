# MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA

## Resumen

Muse-Glimmer-1.5-30B-SCA-LoRA es un adaptador LoRA que elimina los mecanismos de rechazo (denegación de peticiones) del modelo base multimodal meta-models/Muse-Glimmer-1.5-30B, un transformer denso de 30.000 millones de parámetros con encoder de percepción, desarrollado por MuXodious y publicado el 20 de diciembre de 2026. Emplea la técnica Sparse Column Abliteration (SCA) v2.2.0.dev0 para intervenir selectivamente las columnas de los pesos que causan los rechazos, manteniendo el resto del comportamiento del modelo.

El modelo base, de Meta Superintelligence Labs, combina un transformer causal denso de 52 capas con un encoder visual ViT-G/14 de 1,8B de parámetros, soporte de contextos superiores a 1 millón de tokens y entradas de texto, imagen y vídeo. Se orienta a flujos agentivos y de programación, con variantes cuantizadas NVFP4 e INT4 pensadas para despliegue local.

La relevancia de este adaptador está en su uso para investigación y desarrollos que requieren un modelo sin filtros de rechazo; su licencia Apache 2.0 y el formato GGUF incluido facilitan la integración en llamadas y pipelines existentes sin modificar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye encoder visual; LoRA de abliteracion sobre modelo base) |
| Parametros activos | no disponible (modelo denso, todos los parametros activos) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (base), NVFP4, INT4 (INT4w/INT8a) en el modelo base; adaptador en safetensors y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (LoRA), GGUF (adaptador), transformers |

## Arquitectura y entrenamiento

El adaptador aplica una intervención Sparse Column Abliteration sobre el modelo base con política benign-aware, ventana de capas entre 21 y 45, ventana relacional entre 0,42 y 0,85, fracción de selección 0,0081, alpha 10,74 y un presupuesto de columnas de 10.180. El resultado se mide mediante una reducción de rechazos de 101/101 a 2/101 con una divergencia KL de 0,0486 frente al modelo original.

El modelo base emplea un transformer causal denso con patrón de atención [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atención con compuertas, 32 cabezas de consulta frente a 2 de clave-valor (GQA 16:1), dimensiones 6656 y FFN SwiGLU de 19.968. Emplea codificación posicional RoPE con theta de 500.000 solo en capas locales, vocabulario de 202.048 tokens BPE y hasta 4.096 tokens visuales por imagen. El entrenamiento del base incluye datos multimodales públicos, de terceros y de productos de Meta, con corte de conocimiento en febrero de 2026. El adaptador se entrenó mediante decensuración con Heretic v2.2.0.dev0; no se especifica número de tokens ni si hubo RLHF o DPO adicional.

## Capacidades

- Generación de texto, razonamiento y programación en flujos agentivos.
- Entrada multimodal: texto, imagen y vídeo; salida únicamente de texto.
- Soporte de tool calling y function calling (según el modelo base).
- Capacidades de razonamiento multi-paso para tareas agénticas.
- Contexto de 1M+ tokens para tareas de larga duración.
- Etiquetas think para modo de razonamiento explícito en el modelo base.
- Decodificación especulativa con borradores DFlash-2 en las variantes cuantizadas del base.
- Reducción de rechazos (abliteración) que permite respuestas no restringidas en dominios que el modelo original rechazaría.

## Casos de uso

- Investigación sobre seguridad de modelos: el adaptador permite estudiar cómo varían los comportamientos ante peticiones que el modelo base rechaza, manteniendo una divergencia KL de 0,0486.
- Generación de código agentiva en entornos locales: el modelo base completo admite tool calling y multi-paso, y el adaptador invoca el GGUF como LoRA en llama.cpp para ejecutar tareas de programación sin rechazos de contenido.
- Evaluación de robustez frente a alucinaciones: el ajuste de columnas permite comparar rendimiento antes y después de la abliteración en dominios sensibles.
- Análisis de registros multimodales: con entradas de imagen y vídeo y contexto de 1M+ tokens, se pueden revisar grabaciones y documentos extensos en una sola pasada.
- Automatización de agentes en producción con modelos densos de 30B cuantizados (NVFP4 o INT4) en GPUs Blackwell o Apple M5+, reduciendo costes frente a modelos mayores.
- Estudio de sesgos y filtros de moderación: investigadores pueden aislar las direcciones de peso responsables de los rechazos mediante los parámetros SCA documentados.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos | 2/101 | 101/101 |
| Divergencia KL | 0,0486 | 0 (por definicion) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA (safetensors o GGUF) no requiere VRAM adicional propia; se aplica sobre el modelo base de ~29,6B parámetros.
- Inferencia del base en BF16: aproximadamente 60 GB de VRAM estimados (no confirmado en la ficha; cálculo habitual para 30B en BF16); necesita GPU con 80 GB (A100, H100) o configuraciones multi-GPU.
- Variante NVFP4: orientada a GPUs NVIDIA Blackwell con Tensor Cores NVFP4 nativas; reduce el consumo de pesos a ~4,25 bits por parámetro en capas lineales.
- Variante INT4 (INT4w/INT8a): diseñada para hardware con operaciones INT8 nativas (Apple M5+ con Neural Accelerators, GPUs NVIDIA pre-Blackwell, AMD/Intel y CPUs).
- Despliegue: llama.cpp soporta el adaptador GGUF mediante `--lora LoRA.gguf`; el modelo base no tiene aún soporte nativo en motores upstream según la guía de inicio temporal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SCA-LoRA | ~29,6B + LoRA | 1M+ | 2/101 | Apache 2.0 | HF (362 descargas) |
| Muse-Glimmer-1.5-30B (base) | ~29,6B | 1M+ | 101/101 | Apache 2.0 | HF |
| Otras abliteraciones de 30B de la misma familia | no disponible | 1M+ | no disponible | Apache 2.0 | no disponible |

No se dispone de comparaciones con modelos externos en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de seguridad, por lo que el modelo puede generar contenido que el original rechazaría; no debe desplegarse en producción sin filtros externos.
- Las marcas de tags como "uncensored", "decensored" y "abliterated" implican un uso orientado a investigación y riesgo de cumplimiento normativo en entornos comerciales regulados.
- La divergencia KL de 0,0486 indica cambios de distribución no triviales que pueden afectar a tareas generales.
- No hay benchmarking estándar publicado para el adaptador, por lo que el impacto en razonamiento y código es desconocido.
- Los idiomas soportados no están documentados.
- Al ser un LoRA, su uso requiere cargar además el modelo base y seguir la guía de inicio temporal mientras no haya soporte nativo en motores.
- La arquitectura y los datos del modelo base provienen de fuentes públicas y de terceros, con corte de conocimiento en febrero de 2026; pueden existir sesgos heredados no documentados.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Proyecto Heretic: https://heretic-project.org
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre escalas globales en KV cache: https://arxiv.org/abs/2609.19969
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Articulo sobre QAD de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
