# ecogpt/humanizer-mini-27b-MLX-8bit

## Resumen

EcoHuman Mini 27B (MLX 8-bit) es un modelo de generacion de texto especializado en reescritura de borradores para que suenen a escritura humana ("humanizer" de una sola pasada). Lo desarrolla EcoGPT a partir de un proceso de destilacion del modelo profesor EcoHuman-1 (122,6 mil millones de parametros) sobre la base densa Qwen/Qwen3.5-27B, y la adaptacion a formato MLX 8-bit la firma Karsten Palmer (@karsten-ml).

El modelo resuelve un problema muy concreto: tomar un texto redactado por IA (memorandos, correos, ensayos, prosa academica, explicaciones tecnicas) y reescribirlo conservando voz, registro, punto de vista, estructura de parrafos, cifras y fechas, pero con una huella estilistica menos detectable por clasificadores de texto generado. Su relevancia ahora radica en que ofrece, en un unico pase y sin modo de razonamiento (sin etiquetas think), un rendimiento declarado superior al de su propio profesor en la suite de evaluacion del autor, y en que se ejecuta de forma nativa en Macs Apple Silicon de 36-48 GB con pesos MLX de 28,60 GB.

La arquitectura subyacente es un transformer denso de la familia Qwen3.5 (27B), cuantizado a 8 bits en formato affine para MLX, y la plantilla de chat incorporada (`chat_template.jinja`) aplica automaticamente la instruccion de reescritura, de modo que el usuario solo debe pasar el borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), sin modo de razonamiento (plantilla ChatML directa) |
| Parametros totales | 27B (segun la denominacion del modelo y su base Qwen/Qwen3.5-27B; recuento de parametros no verificado en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine (MLX); el autor publica tambien variantes MLX 4-bit en otros repos |
| Idiomas soportados | Ingles (en) |
| Licencia | Otra: licencia "mrl" (license_name: mrl, license_link: LICENSE) |
| Formato de pesos | MLX safetensors (libreria mlx); tamano del repo 28,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros derivado de Qwen/Qwen3.5-27B, destilado a partir de EcoHuman-1 (profesor de 122,6B, tambien identificado como ecogpt/humanizer-v195b) mediante un proceso de destilacion de un solo paso ("one-shot writing humanizer"). No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica destacable es el diseno de inferencia: usa una plantilla ChatML directa y limpia, sin bloques de razonamiento (etiquetas think), por lo que genera la reescritura de forma inmediata en vLLM, llama.cpp, Ollama, LM Studio y MLX. Ademas, la plantilla de chat embebida aplica automaticamente la instruccion de reescritura certificada y es retrocompatible con prompts que ya incluyan la instruccion "Rewrite the following draft...". El autor recomienda parametros de decodificacion especificos (temp 0,95; top-p 0,96; min-p 0,020; max-tokens 1600) y soporta cache KV cuantizada (`--kv-bits 8` o `4` con `--quantized-kv-start 0`), lo que reduce el uso de RAM de la cache KV entre 2 y 4 veces en documentos largos. En macOS se beneficia de kernels Metal de MLX >= 0.33.0, incluida una reduccion de memoria de atencion con ventana deslizante de hasta 21,3 veces (PR ml-explore/mlx#5214).

## Capacidades

- Reescritura de texto generado por IA para que suene a escritura humana, en una sola pasada y sin modo de razonamiento.
- Preservacion del idioma, voz, registro y punto de vista originales, asi como de la estructura de parrafos.
- Verificaciones de fidelidad mecanica declaradas por el autor: conservacion de longitud, retencion de numeros y fechas, y comprobaciones de bucles o texto basura.
- Generacion de texto conversacional en ingles (pipeline text-generation).
- Aplicacion automatica de la instruccion de reescritura mediante plantilla de chat integrada.
- No se indica soporte de tool calling, uso de agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Reescritura de memorandos y correos profesionales: el usuario pasa un borrador generado por IA y el modelo devuelve una version con voz humana manteniendo cifras y estructura, sin necesidad de escribir un prompt de sistema.
- Edicion de ensayos y prosa academica de estudiantes: el modelo conserva el registro y el punto de vista y aplica comprobaciones de retencion de fechas y numeros, adecuadas para textos academicos con datos citados.
- Humanizacion de explicaciones tecnicas: en documentacion de producto o guias tecnicas, reescribe explicaciones generadas por IA para un tono mas natural, con control de longitud (relacion de longitud mediana 0,823x).
- Flujo de trabajo local en MacBook Apple Silicon: ejecucion nativa en MLX (36-48 GB de memoria unificada) para quien no puede enviar borradores a servicios en la nube; servicio OpenAI-compatible via `mlx_lm server` para integrarse en Open WebUI o Cursor.
- Evaluacion y reduccion de deteccion de texto IA: usando el detector calibrado del propio autor (ecogpt/dualdet-v3-9b) para medir la tasa de paso de los borradores reescritos en un pipeline interno.
- Despliegue en LM Studio con backend MLX en macOS: carga del repo por su ID y pegado directo del borrador, sin prompt de sistema.

## Benchmarks y rendimiento

Datos publicados por el autor en una suite retenida de 64 documentos escritos por IA, evaluacion en un solo pase (K=1). Las puntuaciones EcoSlop son del detector calibrado del autor (ecogpt/dualdet-v3-9b), presentado como sustituto calibrado de GPTZero 5.0b y Pangram 4.1, y no son puntuaciones de API de terceros en vivo.

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecanica | Strict (Joint + Mech) | Relacion de longitud mediana | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 27B (MLX 8-bit) | 51/64 (79,7%) | 57/64 (89,1%) | 51/64 (79,7%) | 60,9% | 42,2% | 0,823x | 0,911 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pesos de 28,60 GB en 8-bit affine; el autor indica ejecucion nativa en Macs Apple Silicon de 48-64 GB de memoria unificada (tambien lo ubica en la franja de 36-48 GB con 28,6 GB de peso).
- GPU recomendadas: la informacion disponible se centra en Apple Silicon con MLX (M1-M5); no se indican GPU NVIDIA recomendadas.
- Cabe en GPU de consumo: no hay datos para GPU de consumo discretas; en Macs de 24-32 GB el autor recomienda la variante MLX 4-bit (15,2-15,7 GB) o la de 14B.
- Opciones de despliegue: MLX (`mlx_lm generate`, `mlx_lm server`, API de Python), LM Studio (backend MLX en macOS); el autor menciona compatibilidad de la plantilla de chat con vLLM, llama.cpp y Ollama, aunque el repo contiene pesos MLX.
- Latencia y throughput: no se publica una cifra de tokens/s para este modelo concreto; la model card cita 48,8 tok/s en M5 Pro para la variante mini-9b-MLX-4bit, no para este 27B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 27B MLX 8-bit (este) | 27B densos | No disponible | Joint pass 79,7%; Strict 42,2% | mrl (otra) | HF, formato MLX |
| EcoHuman-1-FP8 (profesor) | 122,6B | No disponible | Joint pass 48,4%; Strict 20,3% | No disponible | HF (ecogpt/humanizer-v195b) |
| EcoHuman Mini 27B MLX 4-bit | 27B densos | No disponible | No disponible | mrl (otra) | HF, formato MLX, 15,2-15,7 GB |
| EcoHuman Mini 14B MLX 8-bit | 14B | No disponible | No disponible | mrl (otra) | HF, formato MLX |

No hay en la informacion disponible otros modelos comparables fuera de la propia familia EcoHuman.

## Limitaciones y advertencias

- Evaluacion basada en el detector calibrado del propio autor (dualdet-v3-9b), no en puntuaciones en vivo de GPTZero o Pangram; los resultados deben interpretarse como aproximaciones.
- Solo ingles: no se declara soporte de otros idiomas, aunque la instruccion de reescritura pide mantener el idioma original.
- Riesgo de alucinacion o deriva de contenido no cuantificado; el autor incluye comprobaciones de bucles y texto basura, y la fidelidad mecanica es del 60,9%, es decir, un 39,1% de los casos no la supera.
- Relacion de longitud mediana 0,823x: los textos reescritos suelen ser alrededor de un 18% mas cortos que el borrador, lo que puede ser problematico cuando se exige longitud fija.
- Licencia "mrl" con nombre y enlace en el repositorio; no se detallan en la informacion disponible las restricciones para uso comercial, por lo que debe revisarse el archivo LICENSE antes de produccion.
- Longitud de contexto no publicada; en Macs con poca memoria unificada conviene usar cache KV cuantizada y la variante 4-bit.
- Al ser un modelo destilado para reescritura, no esta orientado a razonamiento general, generacion de codigo, tool calling ni tareas de agentes; sus capacidades fuera de la reescritura no estan evaluadas.
- La adopcion es muy baja (116 descargas, 1 like) y el modelo es reciente (creado en diciembre de 2026), con soporte de la comunidad limitado.
- En macOS es necesario actualizar MLX a >= 0.33.0 y mlx-lm >= 0.32.2 para aprovechar las mejoras de memoria y activar la cuantizacion de cache KV desde el inicio (por defecto mlx-lm comienza en --quantized-kv-start 5000).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Detector calibrado del autor: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Variante 14B MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Variante 14B MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Variante 9B MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Variante 122,6B MLX 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Detector MLX 4-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Detector MLX 8-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Autor de la cuantizacion: https://huggingface.co/karsten-ml
- PR de MLX sobre atencion con ventana deslizante: https://github.com/ml-explore/mlx/pull/5214
- Sitio de EcoGPT: https://ecogpt.com/
- Sitio de EcoGPT (fr): https://ecogpt.com/fr
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
