# ecogpt/humanizer-mini-14b-MLX-8bit

## Resumen

EcoGPT Humanizer Mini 14B (MLX 8-bit) es un modelo de generacion de texto especializado en reescritura de textos para que suenen a escritura humana natural ("humanizer"). Lo desarrolla Karsten Palmer (@karsten-ml) para EcoGPT y se obtiene por destilacion del modelo docente EcoGPT Humanizer v195b (122,6B) sobre la arquitectura densa de Qwen/Qwen3-14B. El resultado es un modelo de 14,8B parametros que ejecuta la tarea en un solo paso, sin bloques de razonamiento intermedios.

Su relevancia practica esta en que comprime una capacidad de un docente de 122,6B en un modelo de 14,8B que cabe en GPU de consumo (12-16 GB de VRAM) o en Macs de 16-24 GB, con una plantilla ChatML directa y sin etiquetas think, lo que simplifica el despliegue en vLLM, llama.cpp, Ollama, LM Studio y MLX. La version aqui descrita es la cuantizada a 8 bits en formato MLX, pensada para Apple Silicon.

La licencia es el punto critico: al derivar del docente, que a su vez procede de Mistral-Large-Instruct-2411, los pesos y las salidas quedan sujetos a la Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), destilado del docente EcoGPT Humanizer v195b |
| Parametros totales | 14,8B (modelo denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); la familia incluye variantes FP8, GGUF, MLX 8-bit y MLX 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | MRL-0.1 (Mistral AI Research License), uso no comercial / investigacion |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 15,7 GB |
| Modelo base | Qwen/Qwen3-14B y ecogpt/humanizer-v195b |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14,8B parametros, y se entrena mediante destilacion del docente EcoGPT Humanizer v195b (122,6B), que a su vez deriva de mistralai/Mistral-Large-Instruct-2411. El objetivo de la destilacion es transferir la tarea de reescritura "humanizadora" a un estudiante mucho mas pequeno que mantenga la fidelidad mecanica del texto (longitud, numeros, fechas, citas, encabezados).

La plantilla de chat es ChatML directa y sin etiquetas think: el modelo genera la reescritura inmediatamente, sin fase de razonamiento intermedia. El autor recomienda una decodificacion concreta: temperature 0,95, top_p 0,96, min_p 0,020, presence_penalty 0,08 y stop tokens `<|im_end|>` y `<|endoftext|>`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reescritura de texto en un solo paso para que suene a escritura humana natural, manteniendo voz, registro y punto de vista del original.
- Preservacion de estructura: parrafos, listas numeradas o con vinetas, encabezados de memo o seccion.
- Fidelidad mecanica: conservacion de hechos, nombres propios, numeros, fechas, citas directas, URLs, marcadores de posicion y salvaguardas.
- Control de longitud: mantiene la extension cercana al original (ratio de longitud mediano de 0,95x en la evaluacion del autor).
- Generacion de texto en ingles; no se declaran capacidades multilingues.
- No se documentan tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo recibe el borrador como un unico mensaje de usuario y devuelve una version con tono humano, preservando encabezados, cifras y fechas, gracias a sus comprobaciones de fidelidad mecanica.
- Edicion de ensayos y prosa academica de estudiantes: util para suavizar texto generado por IA manteniendo la estructura de parrafos y las citas literales, con la precaucion de que el uso debe ser no comercial segun la licencia.
- Explicaciones tecnicas divulgativas: convierte borradores rigidos en texto legible sin perder URLs, placeholders ni terminos tecnicos.
- Integracion en pipelines de edicion automatica en local: al ejecutarse en MLX sobre Apple Silicon, puede incorporarse a flujos de preprocesado de documentos sin depender de APIs externas.
- Evaluacion comparativa de detectores de IA: el autor lo usa junto a su detector ecogpt/dualdet-v3-9b para medir tasas de aprobacion en conjuntos de prueba controlados.
- Prototipado de asistentes de escritura en investigacion: su tamano de 14,8B permite experimentar en una GPU de consumo o en un Mac de 16-24 GB sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores escritos por IA estrictamente disjuntos, en una unica pasada (K=1), puntuados con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) y comprobaciones automaticas de fidelidad mecanica:

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Fidelidad mecanica | Estricto (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Docente v195b-FP8 (122,6B) | 31/64 (48,4 %) | 52/64 (81,2 %) | 31/64 (48,4 %) | 53,1 % | 20,3 % | 0,956x | 0,889 |
| Mini 14B (MLX 8-bit) | 24/64 (37,5 %) | 44/64 (68,8 %) | 24/64 (37,5 %) | 75,0 % | 28,1 % | 0,95x | 0,936 |

El estudiante de 14B obtiene tasas de aprobacion inferiores al docente en los detectores, pero mejor fidelidad mecanica (75,0 % frente a 53,1 %), mejor retencion de numeros (0,936 frente a 0,889) y mejor resultado estricto combinado (28,1 % frente a 20,3 %).

## Requisitos de hardware

- VRAM estimada: el autor indica que la familia de 14B corre en 12-16 GB de VRAM o en Macs de 16-24 GB; esta variante MLX de 8 bits ocupa 15,7 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; por tamano, encaja en GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) y en Apple Silicon con memoria unificada de 16-24 GB.
- Cabe en GPU de consumo: si, segun el rango indicado por el autor (12-16 GB de VRAM).
- Opciones de despliegue: MLX (mlx-lm, comando `python -m mlx_lm generate`), y el autor menciona compatibilidad de la plantilla con vLLM, llama.cpp, Ollama y LM Studio; la familia ofrece variantes GGUF y FP8 para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Joint Pass, suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 14B (MLX 8-bit) | 14,8B denso | No disponible | 24/64 (37,5 %) | MRL-0.1 (no comercial) | Hugging Face, formato MLX 8-bit |
| EcoGPT Humanizer v195b (docente) | 122,6B | No disponible | 31/64 (48,4 %) | MRL-0.1 (no comercial) | Hugging Face (variante nvfp4) |
| EcoGPT Humanizer Mini 9B | 9B (no confirmado) | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face (FP8, GGUF, MLX 8/4-bit) |
| EcoGPT Humanizer Mini 27B | 27B (no confirmado) | No disponible | No disponible | MRL-0.1 (no comercial) | Hugging Face (FP8, GGUF, MLX 8/4-bit) |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos y las salidas estan sujetos a la Mistral AI Research License (MRL-0.1), de uso no comercial y solo para investigacion; el uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: el modelo declara unicamente el idioma en; no hay garantia de calidad en otros idiomas.
- Riesgo de alucinacion: aunque el prompt exige no inventar detalles, no se han publicado evaluaciones independientes de alucinacion.
- Evaluacion no independiente: los resultados de benchmarks provienen del autor y usan un detector propio como sustituto calibrado, no APIs de terceros en vivo.
- Longitud de contexto no documentada: limita el uso con documentos muy largos.
- Tarea acotada: es un modelo especializado en reescritura; no se documentan capacidades de razonamiento, codigo, tool calling ni agentes.
- Uso etico: la funcion de "humanizar" texto puede emplearse para eludir detectores de IA; conviene valorar implicaciones academicas y de integridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Docente: https://huggingface.co/ecogpt/humanizer-v195b
- Detector usado en la evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Docente en nvfp4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio de EcoGPT: https://ecogpt.com/study
- Contacto de licencias comerciales de Mistral AI: https://mistral.ai/contact/
