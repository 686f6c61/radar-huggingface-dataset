# Choiszt/OV2.5-4B-SPAR

## Resumen

Choiszt/OV2.5-4B-SPAR es un modelo multimodal de vision y lenguaje (VLM) publicado por el usuario Choiszt en Hugging Face, con arquitectura declarada `llava_onevision2_5` y pipeline `image-text-to-text`. El nombre indica una variante de 4B basada en LLaVA-OneVision 2.5 y ajustada con refuerzo (etiqueta `reinforcement-learning`) sobre tareas de robótica, concretamente el benchmark LiBERO y el paradigma SPAR (según las etiquetas `libero` y `spar`).

El modelo resuelve el problema de la percepción visual combinada con generación de texto y razonamiento orientado a agentes robóticos y manipulación. Es relevante porque aplica técnicas de aprendizaje por refuerzo a un VLM de tamano medio para tareas de razonamiento visual y accion, un nicho en auge frente a los VLM genéricos.

Los metadatos del Hub indican 5.253.089.792 parámetros totales en los pesos, un repositorio de 10,5 GB, licencia Apache 2.0 y acceso restringido (gated). La información pública disponible es escasa: no se declaran idiomas, dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-OneVision 2.5 (transformer multimodal vision-lenguaje, `custom_code`) |
| Parametros totales | 5.253.089.792 segun metadatos del Hub (4B nominal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La etiqueta de arquitectura `llava_onevision2_5` indica un VLM basado en la familia LLaVA-OneVision, que combina un codificador visual con un modelo de lenguaje causal mediante un conector de proyeccion, soportando entradas de imagen y texto. El sufijo SPAR y las etiquetas `reinforcement-learning`, `robotics` y `libero` sugieren un ajuste con aprendizaje por refuerzo orientado a tareas de manipulación robótica en el entorno simulado LiBERO.

No se dispone de datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset, las técnicas de alineacion (RLHF, DPO) ni las innovaciones técnicas del ajuste. El modelo requiere `trust_remote_code` (`custom_code`), lo que implica una implementación no estándar en transformers.

## Capacidades

- Generacion de texto multimodal: imagen-texto a texto (`image-text-to-text`).
- Razonamiento visual y descripcion de escenas.
- Capacidades orientadas a robótica y manipulación (ajuste LiBERO/SPAR).
- Conversacion multi-turno (etiqueta `conversational`).
- Se desconoce el soporte de tool calling, function calling y agentes.
- Multilingüismo no disponible.

## Casos de uso

- Manipulación robótica simulada: el modelo puede interpretar observaciones visuales en entornos LiBERO y generar acciones o descripciones de estado, dado su ajuste con refuerzo sobre esta tarea.
- Investigacion en VLM con RL: punto de partida para reproducir o extender técnicas de refuerzo con benchmark robótico, al estar bajo Apache 2.0.
- Anotacion de escenas visuales: generacion de descripciones para datasets de robótica o visión artificial.
- Sistemas de asistencia a agentes robóticos: percepcion visual combinada con texto en pipelines de control.
- Evaluacion comparativa de VLM de 4B: como modelo de referencia en tareas visual-lingüísticas con componente espacial.
- Prototipado academico: base para experimentos de vision-lenguaje en entornos con acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no hay guia oficial; con 5,25 mil millones de parámetros, la inferencia en safetensors en precisión completa requiere ~10,5 GB de VRAM, y en FP16 ~10,5 GB en bf16. Cuantizaciones no declaradas.
- Puede ajustarse en GPUs de consumo de 12-16 GB si se cuantifica a 8 bits (estimación aproximada, no confirmada).
- GPU recomendadas: no disponibles; por tamano son razonables A100, H100, L40 o RTX 4090.
- Opciones de despliegue: transformers con `trust_remote_code`; vLLM, llama.cpp u Ollama no confirmados (el `custom_code` puede limitar alternativas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Choiszt/OV2.5-4B-SPAR | ~5,25B | no disponible | Apache 2.0 | Gated en HF |
| LLaVA-OneVision 7B | 7B (clase) | no disponible | Apache 2.0 | Publico en HF |
| Qwen2.5-VL 3B | ~3-4B | no disponible | Apache 2.0 | Publico en HF |

No se dispone de comparativa de rendimiento porque no hay benchmarks publicados.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- Requiere `trust_remote_code` (`custom_code`), lo que implica ejecutar codigo del repositorio y revisar su seguridad antes de producción.
- Sin datos de sesgos, idiomas ni rendimiento publicados; riesgo de alucinación no evaluado.
- Ajuste orientado a robótica/LiBERO; el rendimiento fuera de ese dominio es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero sin garantías del autor.
- Modelo recien creado (0 descargas) sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Choiszt/OV2.5-4B-SPAR
- Paper/repo/demos: no disponibles en la informacion proporcionada.
