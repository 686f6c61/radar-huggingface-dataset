# fjordcoder/printforge-cad-3b-sft

## Resumen

printforge-cad-3b-sft es un ajuste fino por supervisión (SFT) del modelo Qwen/Qwen2.5-Coder-3B-Instruct, desarrollado por el usuario fjordcoder y publicado en Hugging Face el 20 de diciembre de 2026. Por el nombre del repositorio ("printforge-cad"), el modelo está orientado a tareas de diseño asistido por ordenador (CAD) e impresión 3D, aunque la model card no describe el conjunto de datos de entrenamiento ni el dominio de aplicación de forma explícita.

Se trata de un modelo de 3.000 millones de parámetros con arquitectura transformer densa, derivado de la familia Qwen2.5-Coder, conocida por su rendimiento en generación de código. Al estar ajustado sobre la variante Instruct del modelo base, conserva el formato conversacional y la capacidad de seguir instrucciones, y se distribuye en formato safetensors con pesos en precisión completa o media (el repositorio ocupa 0,7 GB).

Su relevancia es limitada pero concreta: es un modelo pequeño, desplegable en una única GPU de consumo, y el ajuste SFT sugiere una especialización en un nicho técnico (CAD/impresión 3D) que no está cubierto por los modelos generalistas del mismo tamaño. No obstante, la ausencia de licencia declarada, de datos de evaluación y de documentación sobre el dataset de entrenamiento hace que deba tratarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no documentada en la model card; el modelo base Qwen2.5-Coder-3B-Instruct soporta 32.768 tokens, pero no se confirma que el ajuste lo preserve) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se publican versiones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible ("licence: license" en la model card, sin identificar) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer causal denso de 3.000 millones de parámetros con atención completa y tokenizador BPE. Sobre esta base se aplicó un ajuste supervisado (SFT) mediante la librería TRL 1.20.0, ejecutado con Hugging Face Jobs sobre hardware `a100-large`. Las versiones de framework documentadas son Transformers 5.27.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3.

No se documenta el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO posteriores, ni hiperparámetros como tasa de aprendizaje, épocas o longitud de secuencia. Tampoco se describe ninguna innovación técnica específica más allá del propio procedimiento SFT estándar. La model card no incluye la sección de procedimiento de entrenamiento cumplimentada (aparece vacía), por lo que no es posible verificar qué datos se usaron ni si hubo filtrado o curación del conjunto de instrucciones.

## Capacidades

- Generación de texto conversacional en formato de chat (la model card incluye un ejemplo con `pipeline("text-generation")` y mensajes con rol `user`).
- Generación y edición de código, heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Seguimiento de instrucciones, gracias al ajuste sobre la variante Instruct y a la fase SFT adicional.
- Especialización probable en dominio CAD e impresión 3D, inferida únicamente del nombre del repositorio ("printforge-cad"); no está documentada.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card, aunque el modelo base Qwen2.5-Coder-Instruct sí lo soporta).
- Capacidades de agente y razonamiento multi-paso: no disponibles documentadas.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (thinking) o visión/audio: no disponible.

## Casos de uso

- Generación de scripts de CAD parametrizado: el modelo puede producir código para OpenSCAD, CadQuery o FreeCAD a partir de descripciones en lenguaje natural, aprovechando su base de código y el ajuste aparente en dominio CAD. Adecuado por su tamaño reducido, que permite iterar rápido en local.
- Automatización de diseño de piezas para impresión 3D: generación de geometrías paramétricas (soportes, encajes, tolerancias) a partir de especificaciones textuales, integrándolo en un pipeline que valide el resultado con un motor CAD real.
- Asistente de documentación técnica: redacción de fichas de pieza, instrucciones de montaje o notas de diseño a partir de parámetros de entrada, aprovechando la ventana de contexto del modelo base (si se conserva).
- Autocompletado y revisión de código en repositorios de herramientas CAD: integración en un IDE o en un pipeline de CI para sugerir correcciones en scripts de geometría.
- Generación de pruebas unitarias para funciones de modelado geométrico: el modelo puede proponer casos de prueba a partir de firmas de función y descripciones de comportamiento.
- Prototipado rápido de chatbots técnicos: despliegue en una GPU de consumo para un asistente interno de consultas sobre CAD e impresión 3D, con latencia baja gracias a los 3.000 millones de parámetros.
- Extracción estructurada de parámetros de diseño: convertir descripciones en lenguaje natural en JSON con dimensiones, materiales y restricciones, para alimentar una herramienta de fabricación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de evaluación (MMLU, HumanEval, GSM8K, HumanEval+, MBPP ni ninguna específica de CAD). Tampoco se comparan resultados con el modelo base, por lo que no es posible cuantificar la mejora aportada por el ajuste SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6-7 GB (3.000 millones de parámetros a 2 bytes por parámetro más overhead de activaciones y KV cache).
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2-2,5 GB (requiere cuantizar el modelo, ya que el repo solo publica safetensors).
- GPUs recomendadas: A100 40/80 GB o H100 para entrenamiento (el ajuste se realizó en `a100-large`); para inferencia, cualquier GPU con 8 GB o más, como RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, L4 o A10.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16, y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: Transformers (ejemplo oficial con `pipeline`), vLLM, TGI y llama.cpp/Ollama tras convertir a GGUF. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fjordcoder/printforge-cad-3b-sft | 3.000 M | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) | Ajuste SFT de Qwen2.5-Coder-3B-Instruct, orientado a CAD según el nombre |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3.000 M | 32.768 tokens | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado | Modelo base; sin especialización en CAD; benchmarks públicos disponibles |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa más ligera para GPUs pequeñas; menor calidad de código |
| deepseek-coder-1.3b-instruct | 1.300 M | 16.384 tokens | DeepSeek License | Hugging Face | Alternativa de código de menor tamaño con licencia propia |

La comparativa se limita a modelos de la misma familia y rango de tamaño, ya que no se dispone de métricas del modelo evaluado que permitan comparaciones de rendimiento rigurosas. La ventaja diferencial del ajuste es su posible especialización en CAD, no verificada con datos; su desventaja principal es la falta de licencia y de documentación.

## Limitaciones y advertencias

- Licencia no declarada: la model card indica "licence: license" sin especificar términos. No se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- Sin documentación del dataset de entrenamiento: no se conocen la composición, el volumen ni el origen de los datos SFT, lo que impide evaluar sesgos, contaminación de benchmarks o calidad del ajuste.
- Riesgo de alucinación: como todo modelo de 3.000 millones de parámetros, puede inventar APIs de CAD, funciones inexistentes o dimensiones incorrectas. En dominio CAD, un error geométrico puede tener consecuencias físicas en la impresión.
- Contexto no verificado: aunque el modelo base soporta 32.768 tokens, el ajuste SFT podría haber reducido la longitud efectiva; no hay confirmación en la model card.
- Idiomas no documentados: no se confirma el soporte multilingüe, aunque el modelo base de Qwen suele manejar inglés y chino; el español no está garantizado.
- Sin benchmarks ni evaluación: no hay evidencia pública de que el ajuste mejore al modelo base en tareas CAD; podría degradar capacidades generales por sobreajuste.
- Repositorio con 0 descargas y 0 likes y creado hace menos de una semana: es un artefacto reciente y sin validación comunitaria.
- Compatibilidad de tool calling no confirmada: el tag `endpoints_compatible` no garantiza el soporte de function calling en el formato esperado por frameworks de agentes.
- Formatos de cuantización no publicados: para desplegar en GPUs pequeñas hay que cuantizar el modelo por cuenta propia, con el riesgo de degradación no medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjordcoder/printforge-cad-3b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
