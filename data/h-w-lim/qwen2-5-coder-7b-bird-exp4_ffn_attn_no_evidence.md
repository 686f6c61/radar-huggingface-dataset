# h-w-lim/qwen2.5-coder-7b-bird-exp4_ffn_attn_no_evidence

## Resumen

Este repositorio contiene un adaptador LoRA (no un modelo completo) entrenado sobre `unsloth/Qwen2.5-Coder-7B-Instruct` mediante SFT con las librerías PEFT, TRL y Unsloth. El nombre del repositorio sugiere un experimento de ajuste fino orientado a la generación de SQL sobre el benchmark BIRD (Biomedical/Text-to-SQL), con una variante que afecta a las capas FFN y de atención y que omite información de evidencia ("no_evidence"). Se trata, por tanto, de un artefacto de investigación de un autor individual (`h-w-lim`), no de un modelo publicado con documentación completa.

El modelo base subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.600 millones de parámetros desarrollado por Alibaba Qwen, especializado en código y con capacidad de instrucciones. El adaptador añade un delta de pesos de aproximadamente 0,3 GB, coherente con un LoRA de rango bajo aplicado sobre el modelo base.

La relevancia de esta ficha es limitada y de carácter experimental: el repositorio no incluye model card sustantiva (todos los campos están como "[More Information Needed]"), no declara licencia, idiomas ni resultados de evaluación, y registra cero descargas y cero likes en el momento de la consulta. Debe tratarse como un checkpoint de investigación reproducible solo si se dispone del modelo base y de la configuración de entrenamiento, que no se documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7.600 millones en el modelo base; el adaptador LoRA ocupa ~0,3 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en este repositorio; el modelo base Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens (dato del modelo base, no verificado en esta ficha) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) por su cuenta |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Libreria | peft 0.22.0 |
| Modelo base | unsloth/Qwen2.5-Coder-7B-Instruct |
| Tipo de entrenamiento | SFT (supervised fine-tuning) con LoRA |
| Tamano del repositorio | 0,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención causal estándar, RoPE y normalización RMSNorm, entrenado por Alibaba Qwen para tareas de código e instrucciones. El adaptador es un LoRA de PEFT (versión 0.22.0) entrenado con TRL y Unsloth, lo que indica un flujo de ajuste fino supervisado (SFT) con optimizaciones de memoria y velocidad propias de Unsloth sobre GPUs de consumo.

El nombre del repositorio (`bird-exp4_ffn_attn_no_evidence`) sugiere un experimento número 4 sobre el dataset BIRD de text-to-SQL, en el que el adaptador afecta a las capas FFN y de atención y en el que se omite la columna de evidencia del esquema. No se documentan hiperparámetros, número de tokens de entrenamiento, composición del dataset, rango del LoRA, alpha ni si hubo etapas de RLHF o DPO. Toda esta información figura como "[More Information Needed]" en la model card.

## Capacidades

- Generación de texto conversacional en el formato del modelo base Qwen2.5-Coder-7B-Instruct.
- Generación de SQL a partir de esquemas y preguntas en lenguaje natural (presunta finalidad del ajuste, según el nombre del repositorio; no verificada).
- Razonamiento sobre esquemas de bases de datos y consultas multi-tabla (capacidad heredada del modelo base, presumiblemente reforzada por el ajuste).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas.
- Capacidades multilingües: no disponibles en este repositorio; dependen del modelo base.
- No se documentan capacidades especiales (thinking mode, visión, audio) en este adaptador.

## Casos de uso

- Generación de consultas SQL sobre esquemas BIRD: el adaptador se entrenó presumiblemente para traducir preguntas en lenguaje natural a SQL sobre esquemas de bases de datos del benchmark BIRD, por lo que su uso principal es la evaluación y reproducción de experimentos de text-to-SQL en ese benchmark.
- Investigación en ajuste fino con LoRA: sirve como checkpoint de referencia para estudiar el efecto de modificar capas FFN y de atención en tareas de text-to-SQL, comparándolo con otras variantes del mismo autor.
- Reproducción de experimentos académicos: útil para equipos que quieran replicar o contrastar resultados de SFT con Unsloth sobre Qwen2.5-Coder-7B-Instruct en BIRD.
- Prototipado de asistentes de consulta a bases de datos: integrado con el modelo base, puede emplearse en entornos de desarrollo para generar borradores de SQL que un humano revise antes de ejecutar.
- Evaluación comparativa de adaptadores: como punto de partida para medir la degradación o mejora respecto al modelo base sin ajuste en tareas de SQL.
- Docencia y formación: ejemplo práctico de cómo se estructura un adaptador PEFT y cómo se carga con la librería peft para fines didácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct. En FP16/BF16, el modelo base ocupa aproximadamente 15-16 GB de VRAM; con cuantización de 8 bits, unos 8 GB; con 4 bits (GPTQ/AWQ/GGUF Q4), unos 4-5 GB. El adaptador añade un delta mínimo (~0,3 GB en disco, menor en memoria).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP16 sin cuantizar. Para cuantización 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; también una RTX 4080 (16 GB) con cuantización agresiva.
- Cabe en GPU de consumo: sí, con cuantización 4 bits en GPUs de 8-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB), siempre que se use llama.cpp, Ollama o vLLM con cuantización.
- Opciones de despliegue: el adaptador se carga con peft sobre transformers; para inferencia optimizada, vLLM y TGI admiten adaptadores LoRA. Para cuantización GGUF, es necesario fusionar el adaptador con el modelo base (merge_and_unload) y convertir a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles para este adaptador; dependen del modelo base y del hardware. Como referencia, Qwen2.5-Coder-7B en una RTX 4090 con cuantización 4 bits suele alcanzar decenas de tokens por segundo, pero no se dispone de mediciones específicas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| h-w-lim/qwen2.5-coder-7b-bird-exp4_ffn_attn_no_evidence | 7.600 M (base) + LoRA | no disponible | Adaptador LoRA para text-to-SQL | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct (modelo base) | 7.600 M | 32.768 tokens (según model card del base) | Modelo completo instruct | Apache 2.0 (según model card del base) | Hugging Face, ampliamente descargado |
| Qwen2.5-Coder-7B (base, sin instruct) | 7.600 M | 32.768 tokens (según model card del base) | Modelo completo base | Apache 2.0 (según model card del base) | Hugging Face |
| Adaptadores text-to-SQL sobre Qwen2.5-Coder | variable | no disponible | LoRA | variable | Hugging Face (múltiples autores) |

La comparación directa con alternativas de la misma categoría (adaptadores LoRA para text-to-SQL) no está disponible en la información proporcionada, ya que no se han publicado resultados de evaluación de este checkpoint.

## Limitaciones y advertencias

- Model card vacía: todos los campos de la model card están como "[More Information Needed]", incluidos autoría, licencia, idiomas, datos de entrenamiento y evaluación.
- Licencia no declarada: no se especifica licencia para el adaptador; el uso comercial queda sujeto a la licencia del modelo base (Qwen2.5-Coder-7B-Instruct, presumiblemente Apache 2.0, pero no verificado en este repositorio).
- Sin evaluación publicada: no hay benchmarks, métricas ni resultados de validación que permitan estimar su calidad en producción.
- Riesgo de alucinación: al ser un ajuste fino sobre un modelo de código, puede generar SQL sintácticamente válido pero semánticamente incorrecto, especialmente en esquemas complejos o consultas con múltiples joins.
- Especialización estrecha: el ajuste parece orientado exclusivamente a text-to-SQL sobre BIRD; su rendimiento en otras tareas puede degradarse respecto al modelo base.
- Sin información sobre sesgos: no se documentan sesgos conocidos ni análisis de robustez.
- Dependencia del modelo base: requiere descargar y cargar `unsloth/Qwen2.5-Coder-7B-Instruct` para funcionar; el adaptador por sí solo no es utilizable.
- Repositorio sin tracción: cero descargas y cero likes, lo que reduce la probabilidad de que haya sido validado por terceros.
- Fecha de creación futura (2026-12-12): la fecha de creación registrada es posterior a la fecha actual, lo que puede indicar un error de metadatos o un repositorio de prueba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/h-w-lim/qwen2.5-coder-7b-bird-exp4_ffn_attn_no_evidence
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Modelo base original (Alibaba Qwen): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Librería PEFT: https://github.com/huggingface/peft
- Librería TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Benchmark BIRD (text-to-SQL): https://bird-bench.github.io/
