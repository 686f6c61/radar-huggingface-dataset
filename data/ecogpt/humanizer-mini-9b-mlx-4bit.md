# ecogpt/humanizer-mini-9b-MLX-4bit

## Resumen

EcoHuman Mini 9B (MLX 4-bit) es un modelo de generacion de texto especializado en "humanizar" borradores escritos por IA, es decir, reescribir textos para que suenen a escritura humana natural manteniendo la estructura, los datos y el registro originales. Lo desarrolla Karsten Palmer para EcoGPT (ecogpt.com) y se obtiene por destilacion de EcoHuman-1 (122.6B, derivado a su vez de Mistral-Large-Instruct-2411) sobre la arquitectura base Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros.

La version publicada aqui es una cuantizacion de 4 bits en formato MLX, pensada para ejecutarse en Apple Silicon con 16 GB de memoria unificada o en GPU con unos 8 GB de VRAM. El modelo emplea una plantilla ChatML directa sin modo de razonamiento (sin etiquetas think), lo que reduce la latencia en tareas de reescritura de una sola pasada.

Su relevancia actual reside en que ofrece, en un tamano manejable, un comportamiento de reescritura que el autor compara con el modelo profesor de 122.6B en su propio conjunto de evaluacion, con una fidelidad mecanica superior (67.2% frente a 53.1%). Es un modelo de nicho: no es un asistente generalista, sino una herramienta de un solo proposito para pipelines de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5) |
| Parametros totales | ~9B (modelo base Qwen/Qwen3.5-9B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); la familia incluye FP8, GGUF, MLX-8bit y MLX-4bit |
| Idiomas soportados | Ingles (en) |
| Licencia | mrl (Mistral AI Research License 0.1, no comercial) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 5.1 GB |
| Libreria | mlx |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3.5-9B, ecogpt/humanizer-v195b |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de unos 9.000 millones de parametros, sobre el que se ha realizado una destilacion desde EcoHuman-1 (122.6B), el modelo profesor derivado de mistralai/Mistral-Large-Instruct-2411. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO durante el proceso de destilacion.

La innovacion tecnica principal es el enfoque de destilacion de comportamiento: se transfiere la tarea de reescritura de un modelo profesor muy grande a un estudiante de 9B con una plantilla ChatML directa y sin bloques de razonamiento, de modo que la salida se genera en una sola pasada. El autor reporta que el estudiante supera al profesor en fidelidad mecanica y en tasa de aprobacion de su suite de evaluacion propia. La cuantizacion MLX de 4 bits reduce el peso del repositorio a 5.1 GB.

## Capacidades

- Reescritura de textos para eliminar rasgos de escritura generada por IA ("humanizacion") en una sola pasada.
- Preservacion de estructura: parrafos, listas numeradas y con vinetas, encabezados de memo o seccion.
- Retencion de hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion y avisos legales o salvaguardas.
- Mantenimiento del idioma, la voz, el registro y el punto de vista del borrador original.
- Control de longitud: ratio de longitud mediana de 0.998x respecto al original en la evaluacion del autor.
- Generacion de texto en ingles; no se declaran capacidades multilingues.
- Sin modo de razonamiento explicito (plantilla ChatML directa, sin etiquetas think).
- No se documentan soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo recibe el borrador generado por IA y devuelve una version con tono humano conservando cifras, fechas y nombres, gracias a su retencion de numeros del 98.6% en la evaluacion del autor.
- Revision de textos academicos de estudiantes: permite reescribir ensayos manteniendo citas directas, referencias y estructura de secciones sin anadir informacion nueva, una restriccion que la plantilla recomendada impone explicitamente.
- Redaccion de contenido editorial y blogs: util para un pipeline donde un modelo generador produce el borrador y este modelo lo pasa a un estilo mas natural antes de publicacion.
- Normalizacion de documentacion tecnica: reescribe explicaciones tecnicas preservando URL, marcadores de posicion y encabezados, lo que facilita su integracion en flujos de documentacion versionada.
- Procesamiento por lotes en local: con 5.1 GB de pesos en 4 bits, puede ejecutarse en un Mac de 16 GB o en GPU de 8 GB de VRAM para reescribir lotes de documentos sin depender de APIs externas.
- Filtrado de estilo en plataformas de contenido: integrado como paso previo a la publicacion para reducir la deteccion de texto generado por IA, con la advertencia de que las metricas del autor son un sustituto calibrado y no puntuaciones de APIs reales como GPTZero o Pangram.
- Prototipado de investigacion sobre deteccion de texto IA: util como generador controlado en experimentos que comparan detectores, dado que su salida se evaluo con el detector propio ecogpt/dualdet-v3-9b.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores escritos por IA estrictamente disjuntos, pasada unica (K=1), puntuados con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) mas comprobaciones mecanicas automaticas:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecanica | Strict (Joint + Mech) | Ratio longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 9B (MLX 4-bit) | 34/64 (53.1%) | 52/64 (81.2%) | 34/64 (53.1%) | 67.2% | 32.8% | 0.998x | 0.986 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 8 GB con la cuantizacion de 4 bits; el autor indica que la familia 9B funciona en 8 GB de VRAM o en un Mac de 16 GB.
- GPU recomendadas: no se especifican modelos concretos; la version MLX esta orientada a Apple Silicon (memoria unificada de 16 GB o superior).
- Cabe en GPU de consumo: si, segun el autor, con 8 GB de VRAM en el formato cuantizado.
- Opciones de despliegue: MLX (mlx-lm) para Apple Silicon; el autor menciona ademas compatibilidad con vLLM, llama.cpp, Ollama y LM Studio para la familia, y ofrece variantes GGUF y FP8 en repositorios separados.
- Latencia y throughput: no disponibles.
- Parametros de decodificacion recomendados: temperature=0.95, top_p=0.96, min_p=0.020, presence_penalty=0.08, stop tokens `<|im_end|>` y `<|endoftext|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EcoHuman Mini 9B MLX 4-bit | ~9B (denso) | No disponible | MRL 0.1 (no comercial) | Hugging Face, formato MLX 4-bit | Destilado de EcoHuman-1; 53.1% Joint Pass en la suite del autor |
| EcoHuman-1-FP8 (profesor) | 122.6B | No disponible | MRL 0.1 (no comercial) | Hugging Face, FP8 | 48.4% Joint Pass, 53.1% fidelidad mecanica |
| EcoHuman Mini 14B | ~14B | No disponible | MRL 0.1 (no comercial) | Hugging Face, varias cuantizaciones | Misma familia, requiere 12-16 GB de VRAM |
| EcoHuman Mini 27B | ~27B | No disponible | MRL 0.1 (no comercial) | Hugging Face, varias cuantizaciones | Misma familia, requiere 24 GB de VRAM |

No se dispone de datos comparativos frente a modelos humanizadores de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos y las salidas estan sujetos a la Mistral AI Research License 0.1, solo para uso no comercial o de investigacion. El uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion: cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo (MRL seccion 2.3).
- Solo ingles: la model card declara unicamente el idioma en; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion y de omision: aunque la plantilla prohibe inventar detalles, el modelo puede alterar hechos o saltarse puntos; la fidelidad mecanica medida es del 67.2%, no del 100%.
- Las metricas de "humanizacion" provienen de un detector sustituto propio (dualdet-v3-9b) y no de APIs en vivo de GPTZero o Pangram; los resultados pueden no trasladarse a otros detectores.
- Modelo de proposito unico: no esta disenado como asistente general, ni se documentan capacidades de codigo, matematicas, tool calling o agentes.
- Longitud de contexto no disponible: no se puede planificar el procesamiento de documentos largos sin verificar el limite real de la arquitectura base.
- Recuento de parametros sin verificar segun los metadatos de Hugging Face; el tamano de 9B procede de la model card y del modelo base declarado.
- La cuantizacion de 4 bits puede degradar la fidelidad respecto a las variantes FP8 o sin cuantizar de la misma familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Modelo profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Variante NVFP4 del profesor: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Detector usado en la evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b · https://huggingface.co/ecogpt/humanizer-mini-9b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b · https://huggingface.co/ecogpt/humanizer-mini-14b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b · https://huggingface.co/ecogpt/humanizer-mini-27b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Autor en Hugging Face: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about
- Proyecto ecogpt.co: https://www.ecogpt.co/ · https://www.ecogpt.co/about
- Licencia MRL: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit/blob/main/LICENSE
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
