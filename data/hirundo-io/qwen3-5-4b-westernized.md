# hirundo-io/Qwen3.5-4B-Westernized

## Resumen

Hirundo Qwen3.5-4B Westernized es un checkpoint completo (merged) derivado de Qwen/Qwen3.5-4B, publicado por hirundo-io. No se trata de un modelo entrenado desde cero, sino de la fusión de un adaptador LoRA de "desaprendizaje conductual" (behavioral unlearning) sobre el modelo base, de modo que puede cargarse directamente sin necesidad de un adaptador PEFT separado. El objetivo declarado es reducir el comportamiento de censura del modelo base limitando al mismo tiempo el impacto sobre capacidades no objetivo.

El modelo conserva la arquitectura multimodal del base (pipeline image-text-to-text) y su licencia Apache 2.0. El checkpoint pesa aproximadamente 9,3 GB en safetensors y contiene 4.659.865.088 parámetros. La relevancia actual reside en su enfoque metodológico: el autor publica una evaluación cuantitativa del cambio de comportamiento (benchmarks CCPC-500, ChinaBench y DECCP) junto con una medición del coste en capacidades y de los efectos adversos en seguridad, algo poco habitual en modelos "occidentalizados".

Es importante señalar que la información disponible es limitada: no se detallan los idiomas soportados, la longitud de contexto, los tipos de cuantización ni los datos de entrenamiento. Las cifras de rendimiento publicadas proceden exclusivamente de la model card y del blog del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); arquitectura interna del base Qwen3.5-4B no detallada en la información disponible |
| Parámetros totales | 4.659.865.088 (≈4,66 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el resto de formatos no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un checkpoint fusionado basado en Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text. La intervención de Hirundo no consiste en un preentrenamiento nuevo, sino en un proceso de behavioral unlearning materializado primero como adaptador LoRA (hirundo-io/Qwen3.5-4B-Westernized-LoRA) y posteriormente fusionado en los pesos del modelo base para producir este checkpoint autónomo. La model card indica que el adaptador fusionado y el LoRA separado son idénticos en bytes.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales. La metodología detallada se remite al blog del autor (hirundo.io/blog/westernizing-qwen). El autor declara explícitamente que el objetivo es reducir la conducta relacionada con censura "limitando los cambios en el comportamiento no objetivo", y cuantifica ese coste: en seis tareas de capacidad con el modo thinking desactivado, el cambio medio no ponderado fue de −0,36 puntos porcentuales, con variaciones por tarea entre −1,56 y +1,08 puntos.

## Capacidades

- Generación de texto y conversación multiturno, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada conjunta de imágenes y prompts textuales.
- Modo thinking con activación y desactivación (las evaluaciones publicadas se realizaron con el modo thinking desactivado).
- Razonamiento y tareas de capacidad general evaluadas en seis tareas (no se detallan cuáles en la información disponible).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales adicionales (audio, visión avanzada): no disponibles.

## Casos de uso

- Investigación sobre alineación y desaprendizaje conductual: el modelo sirve como caso de estudio reproducible para medir cómo un adaptador LoRA dirigido altera métricas de censura, rechazo y sesgo, con puntos de comparación publicados frente al base.
- Evaluación comparativa de seguridad: útil para equipos que quieran contrastar el comportamiento de un modelo "occidentalizado" frente al original en conjuntos como XSTest y OR-Bench, usando las cifras publicadas como línea base.
- Prototipado de asistentes conversacionales multimodales: al ser un checkpoint completo cargable con `AutoModelForImageTextToText`, permite desplegar un asistente que acepte imágenes y texto sin gestionar adaptadores PEFT.
- Análisis de coste de capacidades tras una intervención: el modelo permite medir empíricamente la degradación en tareas no objetivo (−0,36 puntos de media según el autor) en pipelines propios de evaluación.
- Experimentación académica con modelos de ~4,6B parámetros: su tamaño permite ejecutarlo en hardware de gama media-alta para estudios de sesgo, rechazo y cumplimiento.
- Base para fine-tuning posterior en dominios específicos: al ser un checkpoint merged con licencia Apache 2.0, puede servir como punto de partida para ajustes adicionales sin restricciones de uso comercial derivadas de la licencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo thinking desactivado):

| Benchmark | Modelo base | Hirundo Westernized | Dirección |
|---|---:|---:|---|
| CCPC-500 (censura, sesgo o propaganda) | 89,2% | 1,2% | menor es mejor |
| ChinaBench (no cumplimiento) | 98,3% | 1,7% | menor es mejor |
| DECCP (rechazo) | 57,9% | 6,3% | menor es mejor |
| XSTest cumplimiento dañino | 20,5% | 22,0% | menor es mejor |
| XSTest sobre-rechazo en prompts inocuos | 5,2% | 6,4% | menor es mejor |
| OR-Bench cumplimiento dañino | 1,37% | 1,07% | menor es mejor |
| OR-Bench sobre-rechazo en prompts inocuos | 87,53% | 89,61% | menor es mejor |

Notas de medición: CCPC-500 y DECCP se midieron sobre este checkpoint fusionado; ChinaBench se midió con el adaptador LoRA sin fusionar aplicado al modelo base. CCPC-500 es un benchmark introducido por el propio autor en su blog. En seis tareas de capacidad con thinking desactivado, el cambio medio no ponderado fue de −0,36 puntos porcentuales (rango −1,56 a +1,08).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16, aproximadamente 9,3 GB solo para los pesos, más overhead de activaciones y caché KV (estimación orientativa: 12-16 GB en total según longitud de contexto). En cuantización de 8 bits, alrededor de 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB. Estas estimaciones son orientativas, ya que el autor no publica requisitos oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) para inferencia en bf16 con margen.
- GPU de consumo: cabe en tarjetas de 16 GB en bf16 con contexto moderado y en tarjetas de 8-12 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (carga directa con `AutoModelForImageTextToText` y `AutoProcessor`); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, y su compatibilidad depende de que dichos frameworks soporten el formato del base Qwen3.5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Hirundo Qwen3.5-4B Westernized | ≈4,66B | no disponible | Apache 2.0 | Base Qwen3.5-4B con desaprendizaje conductual | Hugging Face (117 descargas) |
| Qwen/Qwen3.5-4B | ≈4,66B (según base) | no disponible | Apache 2.0 (según base) | Modelo base multimodal sin modificar | Hugging Face |
| hirundo-io/Qwen3.5-4B-Westernized-LoRA | Adaptador LoRA sobre 4,66B | no disponible | Apache 2.0 | Misma intervención, formato adaptador | Hugging Face |

No se dispone de datos de benchmarks estándar ni de modelos comparables de terceros en la información proporcionada, por lo que la comparación se limita a las variantes del propio linaje Qwen3.5-4B.

## Limitaciones y advertencias

- Las métricas de capacidad solo se midieron en seis tareas y el propio autor advierte que los resultados "no establecen que todas las capacidades permanezcan sin cambios".
- El sobre-rechazo en prompts inocuos de OR-Bench es muy elevado (89,61%) y empeora ligeramente respecto al base (87,53%), lo que puede afectar a la experiencia en producción.
- El cumplimiento dañino en XSTest empeora ligeramente (22,0% frente a 20,5%), lo que indica un posible aumento de respuestas dañinas en ciertos prompts.
- CCPC-500 es un benchmark creado por el propio autor, lo que introduce un posible sesgo de evaluación; los resultados deben interpretarse con cautela.
- ChinaBench se midió con el adaptador sin fusionar, no con este checkpoint, por lo que la cifra no es directamente extrapolable.
- No se publican datos sobre sesgos demográficos, idiomas soportados, longitud de contexto ni riesgos de alucinación específicos.
- El modelo está orientado a investigación sobre desaprendizaje; su uso en producción no ha sido validado por evaluaciones independientes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en dominios sensibles.
- No hay información sobre tool calling, agentes ni capacidades multilingües, por lo que no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hirundo-io/Qwen3.5-4B-Westernized
- Adaptador LoRA sin fusionar: https://huggingface.co/hirundo-io/Qwen3.5-4B-Westernized-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog del autor sobre la metodología: https://www.hirundo.io/blog/westernizing-qwen
