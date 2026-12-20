# ecogpt/humanizer-mini-9b-MLX-4bit

## Resumen

EcoGPT Humanizer Mini 9B (MLX 4-bit) es un modelo de generacion de texto de 9.000 millones de parametros, de arquitectura densa basada en Qwen3.5, especializado en reescritura de textos para que suenen a escritura humana natural. Lo desarrollan Karsten Palmer (@karsten-ml) y EcoGPT, y se obtiene por destilacion del modelo docente EcoGPT Humanizer v195b (122.600 millones de parametros) sobre el modelo base Qwen/Qwen3.5-9B.

El modelo resuelve un problema muy concreto: tomar un borrador generado por IA y reescribirlo preservando hechos, cifras, citas y estructura, pero con una voz y un ritmo mas humanos. Esta tarea es relevante en el contexto actual de deteccion de contenido generado por IA, donde herramientas como GPTZero o Pangram evaluan la "humanidad" de un texto.

La variante publicada esta cuantizada a 4 bits en formato MLX, pensada para ejecutarse en Apple Silicon (el autor indica que funciona en 16 GB de RAM unificada en Mac y, en otras variantes del mismo modelo, en 8 GB de VRAM). Usa una plantilla ChatML sin bloques de razonamiento (etiquetas think ausentes), de modo que produce la reescritura directamente en una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5) |
| Parametros totales | 9B (segun nombre del modelo y model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); existen variantes FP8, GGUF, MLX 8-bit y MLX 4-bit en la familia |
| Idiomas soportados | en (ingles) |
| Licencia | other / MRL-0.1 (Mistral AI Research License, uso no comercial) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros cuya arquitectura base proviene de Qwen/Qwen3.5-9B (licencia Apache 2.0). Sobre esa base se ha realizado una destilacion desde el modelo docente EcoGPT Humanizer v195b, de 122.600 millones de parametros, que a su vez deriva de mistralai/Mistral-Large-Instruct-2411. El resultado es un estudiante 13 veces mas pequeno que el docente pero especializado en la misma tarea de reescritura humanizada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de destilacion ni si se aplicaron tecnicas de RLHF o DPO. La model card destaca que el modelo emplea una plantilla ChatML directa sin modo de razonamiento (sin etiquetas think), lo que elimina la latencia de generacion de bloques de pensamiento y permite una reescritura inmediata en una sola pasada. El autor recomienda parametros de muestreo concretos: temperatura 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08 y tokens de parada `<|im_end|>` y `<|endoftext|>`.

## Capacidades

- Reescritura de texto en una sola pasada ("one-shot humanizer"): transforma borradores generados por IA en prosa con voz humana natural.
- Preservacion de fidelidad mecanica: mantiene estructura de parrafos, elementos numerados y con vinetas, hechos, nombres propios, numeros, fechas, citas directas, URLs, marcadores de posicion, encabezados de seccion y hedge verbatim.
- Control de longitud: el modelo mantiene la longitud cercana al original (ratio mediano de 0.998x en la evaluacion del autor).
- Generacion de texto conversacional en ingles.
- No dispone de modo de razonamiento (sin etiquetas think); la salida es directa.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Reescritura de memorandos y correos corporativos: el modelo toma un borrador de email o memo generado por IA y lo reescribe con un registro mas natural, preservando cifras, fechas y nombres propios, algo critico en comunicaciones internas donde la exactitud factual es obligatoria.
- Edicion de ensayos y prosa academica de estudiantes: dado que la evaluacion del autor incluye prosa academica estudiantil, el modelo puede usarse para humanizar borradores manteniendo la estructura argumental y las citas directas.
- Publicacion de articulos tecnicos: el modelo preserva encabezados de seccion, URLs y marcadores de codigo, lo que permite usarlo en pipelines editoriales donde el texto debe pasar por un paso de "humanizacion" antes de publicarse.
- Integracion en flujos de escritura asistida: al usar una plantilla ChatML sin bloques de razonamiento, las reescrituras se generan en una sola pasada, lo que reduce la latencia en comparacion con modelos con modo thinking y facilita su uso interactivo.
- Procesamiento por lotes de documentos: la preservacion de longitud (ratio 0.998x) y la retencion de numeros (0.986) permiten procesar lotes de documentos sin que se pierdan datos criticos entre la entrada y la salida.
- Evaluacion comparativa de detectores de IA: el modelo puede emplearse como generador controlado en experimentos que miden la robustez de detectores como GPTZero o Pangram, ya que la model card reporta tasas de evasion medibles con el detector DualDet.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 documentos de prueba AI-draft estrictamente disjuntos, en pasada unica (K=1), puntuados con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1; no son puntuaciones de API de terceros en vivo):

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Fidelidad mecanica | Estricto (Joint + Mech) | Ratio mediano de longitud | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Docente v195b-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 9B (MLX 4-bit) | 34/64 (53.1%) | 52/64 (81.2%) | 34/64 (53.1%) | 67.2% | 32.8% | 0.998x | 0.986 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que la familia de 9B funciona en 8 GB de VRAM (en variantes no MLX) y en 16 GB de Mac para la variante MLX; el tamano del repositorio es de 5.1 GB, coherente con pesos cuantizados a 4 bits.
- GPU recomendadas: no disponibles de forma explicita; la variante MLX esta pensada para Apple Silicon. Las variantes FP8 y GGUF de la familia permiten despliegue en GPU NVIDIA.
- Cabe en GPU de consumo: si, segun el autor en GPUs con 8 GB de VRAM (variantes no MLX) y en Mac con 16 GB de RAM unificada.
- Opciones de despliegue: MLX (mlx-lm), vLLM, llama.cpp, Ollama y LM Studio, segun la model card; la variante 4-bit concreta es MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 9B (MLX 4-bit) | 9B | no disponible | Humanizacion de texto | MRL-0.1 (no comercial) | Hugging Face (MLX, FP8, GGUF, 8-bit) |
| EcoGPT Humanizer v195b | 122.6B | no disponible | Humanizacion de texto (docente) | MRL-0.1 (no comercial) | Hugging Face (nvfp4) |
| Qwen/Qwen3.5-9B | 9B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |

La familia Humanizer Mini de EcoGPT incluye tambien variantes de 14B (para 12-16 GB de VRAM) y 27B (para 24 GB de VRAM), ademas del modelo insignia de 122.6B. No se dispone de datos de modelos comparables de otros fabricantes especializados en humanizacion en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: los pesos y las salidas estan gobernados por la Mistral AI Research License (MRL-0.1), de uso exclusivo para investigacion y no comercial; el uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Idiomas: solo ingles; no se garantiza calidad en otros idiomas.
- Evaluacion limitada: los resultados de "evasion de detectores" provienen de un detector propio calibrado (dualdet-v3-9b), no de APIs de terceros en vivo; las tasas reales frente a GPTZero o Pangram pueden diferir.
- Riesgo de alucinacion: aunque la instruccion exige no inventar detalles, el modelo es generativo y puede introducir cambios sutiles o perder matices en textos largos; la fidelidad mecanica estricta medida es del 32.8%.
- Sesgos conocidos: no documentados en la informacion disponible.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos largos.
- Uso responsable: el modelo esta disenado para evadir detectores de contenido IA; su uso puede entrar en conflicto con politicas academicas o editoriales que exigen declarar el uso de IA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Modelo docente: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Variante 9B FP8: https://huggingface.co/ecogpt/humanizer-mini-9b-FP8
- Variante 9B GGUF: https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF
- Variante 9B MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit
- Detector DualDet: https://huggingface.co/ecogpt/dualdet-v3-9b
- Perfil del autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- EcoGPT Study: https://ecogpt.com/study
- ecogpt.co: https://www.ecogpt.co/
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
