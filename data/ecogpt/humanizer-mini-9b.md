# ecogpt/humanizer-mini-9b

## Resumen

EcoGPT Humanizer Mini 9B es un modelo de generacion de texto de 9.000 millones de parametros, de arquitectura densa basada en Qwen3.5, especializado en reescritura de textos para que suenen a escritura humana ("humanizer"). Lo desarrollan Karsten Palmer y EcoGPT mediante destilacion del modelo docente EcoGPT Humanizer v195b (122.600 millones de parametros) sobre la base Qwen/Qwen3.5-9B. Su proposito es reducir las marcas estilisticas tipicas de texto generado por IA manteniendo la fidelidad factual, la estructura y la longitud del original.

El modelo se distribuye en BF16 con safetensors y utiliza una plantilla ChatML directa sin etiquetas think, de modo que produce la reescritura en un unico paso. La relevancia actual radica en que ofrece, en un tamano desplegable en GPU de consumo (8 GB de VRAM segun el autor), un rendimiento en su tarea especifica que iguala o supera al del modelo docente de 122.6B en las metricas publicadas por el propio autor. Su licencia es la Mistral AI Research License (MRL-0.1), restringida a uso no comercial y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) |
| Parametros totales | 9B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | BF16 (repo principal); variantes FP8, GGUF, MLX-8bit y MLX-4bit publicadas por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / investigacion |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros cuya arquitectura base procede de Qwen/Qwen3.5-9B (Apache 2.0). Sobre esa base se ha realizado un proceso de destilacion desde el modelo docente EcoGPT Humanizer v195b, de 122.6B parametros y derivado a su vez de mistralai/Mistral-Large-Instruct-2411. La destilacion transfiere la capacidad de reescritura estilistica del docente a un modelo mucho mas pequeno, orientado a una tarea concreta de un solo paso.

El modelo emplea una plantilla ChatML directa sin etiquetas think, lo que evita bloques de razonamiento intermedios y permite generar la reescritura de forma inmediata en motores como vLLM, llama.cpp, Ollama, LM Studio y MLX. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Reescritura de texto ("humanizer") en un solo paso: transforma borradores con estilo de IA en texto con voz humana, manteniendo idioma, registro y punto de vista.
- Preservacion de fidelidad mecanica: segun el autor, conserva estructura de parrafos, elementos numerados o con vinetas, hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion y encabezados.
- Control de longitud: la metrica de ratio de longitud mediana publicada es de 0.998x respecto al original.
- Generacion de texto conversacional mediante plantilla ChatML.
- No dispone de modo de razonamiento explicito (sin etiquetas think).
- Soporte multilingue limitado al ingles.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente.

## Casos de uso

- Reescritura de correos y memorandos profesionales: el modelo recibe el borrador y devuelve una version con tono humano conservando hechos, fechas y nombres, adecuado para comunicaciones internas donde se quiere evitar el estilo reconocible de texto generado por IA.
- Edicion de ensayos y prosa academica de estudiantes: permite reformular textos manteniendo la estructura de parrafos y las citas, con la ventaja de que el modelo esta entrenado especificamente para preservar elementos numerados y referencias.
- Humanizacion de explicaciones tecnicas: en documentacion o articulos divulgativos, reescribe pasajes generados por IA para que suenen naturales sin alterar datos tecnicos, cifras ni URL.
- Integracion en pipelines de edicion editorial: al ejecutarse en vLLM con prefix caching y una ventana de 4.096 tokens en el ejemplo de despliegue, puede procesar lotes de borradores de forma automatizada antes de revision humana.
- Despliegue en entornos con recursos limitados: al caber en 8 GB de VRAM o en un Mac de 16 GB segun el autor, es viable para equipos de redaccion que quieran una herramienta local de reescritura sin depender de API externas.
- Evaluacion y estudio de detectores de texto IA: el modelo se ha evaluado frente al detector ecogpt/dualdet-v3-9b, por lo que puede usarse en investigacion sobre evasion de deteccion y calidad de reescritura, siempre dentro del ambito no comercial de la licencia.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 documentos de prueba retenidos (borradores escritos por IA: memorandos, correos, ensayos, prosa academica y explicaciones tecnicas), en una sola pasada (K=1), con el detector ecogpt/dualdet-v3-9b como sustituto calibrado de GPTZero 5.0b y Pangram 4.1 (no son puntuaciones de API en vivo).

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Fidelidad mecanica | Estricto (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Docente v195b-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 9B (BF16) | 34/64 (53.1%) | 52/64 (81.2%) | 34/64 (53.1%) | 67.2% | 32.8% | 0.998x | 0.986 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB de pesos (el repositorio ocupa 18.8 GB), por lo que se requiere una GPU con al menos 20-24 GB para BF16 sin cuantizar.
- El autor indica que la familia Mini 9B "funciona en 8 GB de VRAM / 16 GB Mac", lo que corresponde a las variantes cuantizadas (FP8, GGUF, MLX-8bit/4bit) publicadas en repositorios separados.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16; RTX 3090/4080 o GPU con 24 GB para BF16 con margen; GPUs de 8-12 GB para variantes cuantizadas.
- Cabe en GPU de consumo mediante cuantizacion: si, en las variantes GGUF, FP8 y MLX.
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput estimados: no disponible.
- Parametros de muestreo recomendados por el autor: temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08, stop tokens `["<|im_end|>", "<|endoftext|>"]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea humanizer (Joint Pass) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 9B | 9B | no disponible (ejemplo con 4096) | 53.1% (34/64) | MRL-0.1 (no comercial) | Hugging Face, variantes BF16/FP8/GGUF/MLX |
| EcoGPT Humanizer v195b (docente) | 122.6B | no disponible | 48.4% (31/64) | MRL-0.1 (no comercial) | Hugging Face (nvfp4) |
| EcoGPT Humanizer Mini 14B | 14B | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face |
| EcoGPT Humanizer Mini 27B | 27B | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: MRL-0.1 (Mistral AI Research License), solo uso no comercial y de investigacion. Cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): todo uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio ecogpt/humanizer-mini-9b.
- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion y de invencion de detalles pese a las instrucciones del prompt; el propio autor incluye comprobaciones mecanicas de fidelidad, lo que indica que la preservacion no es perfecta (fidelidad mecanica del 67.2%).
- Las metricas de "humanizacion" provienen de un detector sustituto calibrado (ecogpt/dualdet-v3-9b), no de GPTZero o Pangram en vivo, por lo que no deben interpretarse como resultados oficiales de terceros.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Modelo muy reciente y con pocas descargas (12) y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La ventana de contexto efectiva no esta documentada; el ejemplo de despliegue limita a 4096 tokens, lo que restringe borradores largos.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b
- Modelo docente: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Detector de evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-mini-9b-FP8
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF
- Variante MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Flagship 122.6B: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Perfil del autor: https://huggingface.co/karsten-ml
- Web de EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio de EcoGPT: https://ecogpt.com/study
- ecogpt.co: https://www.ecogpt.co/
- Contacto de licencias comerciales Mistral AI: https://mistral.ai/contact/
