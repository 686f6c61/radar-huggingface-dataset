# Kalarislabs/Bujji-26B-A4B-BF16

## Resumen

Bujji-26B-A4B-BF16 es un ajuste fino (fine-tune) del modelo google/gemma-4-26B-A4B-it desarrollado por Kalarislabs dentro de su "Project Bujji". Se presenta como un "decision model" orientado a un paradigma de razonamiento "system-1", es decir, respuestas rapidas e intuitivas en lugar de cadenas de razonamiento largas. El modelo parte de la arquitectura Gemma 4 en su variante de mezcla de expertos (MoE) con 25.805.936.206 parametros totales y una ventana de contexto heredada del modelo base.

El checkpoint distribuido es un BF16 "weights-only", es decir, unicamente los pesos finales sin estados de optimizador ni registros de entrenamiento. El pipeline de entrenamiento combina un SFT con LoRA sobre 77.099 filas verificadas, seguido de una etapa de RL (GRPO offline) con recompensas anti-colapso de tipo RLCD^2 y un calibrado posterior de temperatura. Es relevante para quienes quieran evaluar variantes de Gemma 4 afinadas para toma de decisiones y generacion conversacional en ingles, aunque la documentacion publica es muy escasa y el modelo no declara benchmarks.

Al ser un derivado directo de Gemma 4, hereda las capacidades multimodales (image-text-to-text) del modelo base, si bien la model card solo documenta la tarea de generacion de texto. La licencia es Gemma, lo que condiciona el uso comercial a los terminos de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda de gemma-4-26B-A4B) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el nombre A4B sugiere ~4B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-26B-A4B-it, una arquitectura de mezcla de expertos (MoE) segun indica el sufijo A4B del nombre, aunque la informacion disponible no detalla el numero de expertos ni los parametros activos exactos. El checkpoint publicado es un ajuste fino BF16 con pesos unicamente, sin estados de optimizador ni logs.

El proceso de entrenamiento consta de tres fases documentadas en la model card: (1) un SFT unificado de Stage-1 y Stage-1.5 con LoRA sobre 77.099 filas verificadas; (2) una etapa de RL de Stage-2 denominada Halo 1.3.0 OfflineGRPO, basada en RLCD^2 con recompensas anti-colapso de la forma (r - p_theta), coeficiente kl_beta=0.04 y ReferenceMode.ADAPTERS_OFF; y (3) un merge en streaming de Halo seguido de un calibrado posterior de temperatura (T*=0.981511), que redujo la NLL de 0.211127 a 0.211079 sobre 500 filas de calibracion estratificadas. No se especifica el volumen total de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Toma de decisiones y razonamiento "system-1" (respuestas directas, sin cadenas de razonamiento extensas), segun la orientacion declarada del modelo.
- Herencia potencial de capacidades multimodales image-text-to-text del modelo base Gemma 4, aunque no se documentan explicitamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: unicamente ingles declarado.
- Modo "thinking" o vision/audio: no disponible en la informacion.

## Casos de uso

- Clasificacion y enrutamiento de decisiones: el modelo puede usarse como clasificador de intenciones o enrutador en pipelines, dado su enfoque "decision model" y su naturaleza de respuesta rapida.
- Asistente conversacional en ingles: adecuado para dialogos de dominio cerrado donde se prioriza latencia baja sobre razonamiento profundo.
- Generacion de respuestas en sistemas de atencion al cliente: puede gestionar turnos conversacionales en ingles, aunque la ventana de contexto no esta documentada y debe validarse.
- Filtrado y puntuacion de contenido: su calibrado de temperatura sugiere un uso orientado a probabilidades bien calibradas, util para scoring.
- Prototipado de agentes con Gemma 4: al ser un fine-tune del modelo base, sirve para experimentar con variantes de comportamiento sobre la misma infraestructura de transformers.
- Evaluacion comparativa de tecnicas de RL (GRPO, RLCD^2): util para investigadores que quieran reproducir o analizar el efecto del pipeline de entrenamiento descrito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la NLL de calibracion (0.211127 -> 0.211079 sobre 500 filas estratificadas), que no es comparable con benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 51,6 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 80 GB para comodidad.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU. El tag "blackwell" sugiere compatibilidad con GPUs NVIDIA Blackwell.
- Cabe en consumer GPU: no en BF16; requeriria cuantizacion (no publicada) para GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bujji-26B-A4B-BF16 | 25,8B | no disponible | gemma | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it | no disponible | no disponible | gemma | Hugging Face (modelo base) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Documentacion muy escasa: no se publican benchmarks, contexto, parametros activos ni composicion del dataset.
- Solo soporta ingles declarado; el uso en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el enfoque "system-1" puede aumentar errores en tareas que requieren razonamiento profundo.
- Sesgos: no documentados, pero heredados potencialmente del modelo base Gemma 4 y del dataset de SFT.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google; revisar las restricciones antes de desplegar en produccion.
- Modelo con 0 descargas y 0 likes: sin validacion de la comunidad, lo que aumenta el riesgo en entornos productivos.
- El checkpoint es weights-only BF16; no hay cuantizaciones oficiales publicadas, lo que limita el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
