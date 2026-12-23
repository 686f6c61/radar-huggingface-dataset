# ecogpt/humanizer-mini-27b

## Resumen

EcoHuman Mini 27B (BF16) es un modelo de generacion de texto especializado en "humanizacion" de escritura: reescribe borradores con voz y registro humanos manteniendo hechos, cifras, nombres propios y estructura. Lo desarrolla Karsten Palmer (@karsten-ml) para EcoGPT, y se obtiene por destilacion one-shot del profesor EcoHuman-1 (122,6B, `ecogpt/humanizer-v195b`) sobre el modelo base `Qwen/Qwen3.5-27B`.

El modelo resuelve un problema acotado pero muy demandado: eliminar las marcas estilisticas de texto generado por IA sin alterar el contenido factual. Usa una plantilla ChatML directa sin modo de razonamiento (sin etiquetas think), de modo que la reescritura se emite de forma inmediata en motores de inferencia como vLLM, llama.cpp, Ollama, LM Studio o MLX.

Su relevancia actual radica en que, segun la evaluacion del propio autor sobre 64 borradores generados por IA, el estudiante de 27B supera al profesor de 122,6B en las metricas de deteccion surrogate (EcoSlop), lo que lo convierte en una alternativa mucho mas desplegable. La contrapartida importante es la licencia: al derivar del profesor, los pesos y las salidas quedan sujetos a la Mistral AI Research License (uso no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (sin modo de razonamiento, plantilla ChatML) |
| Parametros totales | 27B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | BF16 publicado; el autor ofrece variantes FP8, GGUF, MLX-8bit y MLX-4bit en el mismo repositorio/familia |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / solo investigacion |
| Formato de pesos | safetensors (BF16); tambien GGUF, FP8 y MLX en variantes de la familia |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 (arquitectura del estudiante, Apache 2.0) afinado por destilacion one-shot a partir de EcoHuman-1, un profesor de 122,6B derivado de `mistralai/Mistral-Large-Instruct-2411`. La destilacion transfiere la tarea de reescritura humanizada al estudiante sin pasar por un entrenamiento RLHF/DPO documentado en la informacion disponible.

No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros de destilacion. La innovacion tecnica destacable es operativa: el modelo elimina el bloque de razonamiento (etiquetas think) para producir la reescritura en un unico paso, lo que reduce latencia y simplifica el despliegue. El autor recomienda una plantilla de sistema/usuario muy especifica (instruccion de reescritura + borrador en un unico mensaje `user`) y unos parametros de muestreo concretos: `temperature=0.95`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.08`, con tokens de parada `<|im_end|>` y `<|endoftext|>`.

## Capacidades

- Reescritura de texto para eliminar rasgos estilisticos de IA ("humanizacion") en ingles.
- Preservacion de estructura: mantiene parrafos, listas numeradas y con vinetas.
- Retencion de hechos: conserva nombres propios, cifras, fechas, citas literales, URL, placeholders y encabezados.
- Control de longitud: la mediana de ratio de longitud es 0,823x (el modelo tiende a acortar ligeramente respecto al original).
- Generacion de texto en un solo paso, sin modo de razonamiento (sin etiquetas think).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni matematicas avanzadas.
- Capacidad multilingue no disponible: el modelo esta etiquetado solo en ingles.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo convierte borradores generados por IA en textos con voz humana manteniendo fechas, cifras y nombres, gracias a su retencion de numeros del 0,911 y a la instruccion de preservar hechos verbatim.
- Edicion de prosa academica de estudiantes: reescribe ensayos manteniendo citas literales y estructura de parrafos, util en flujos de revision editorial con supervision humana.
- Explicadores tecnicos y documentacion: genera versiones mas naturales de textos tecnicos sin inventar detalles, ya que la plantilla prohibe anadir conocimiento externo.
- Integracion en pipelines de publicacion: al usar ChatML directo y no requerir modo de razonamiento, puede servirse con vLLM (`--enable-prefix-caching`) para reescribir lotes de borradores con baja latencia.
- Herramientas de escritura asistida en producto: como backend de una funcion "humanizar" en editores o plataformas de contenido, con la advertencia de que el uso comercial requiere licencia aparte de Mistral AI.
- Evaluacion comparativa de detectores: el modelo sirve como generador de referencia para probar clasificadores de texto IA (el autor lo evalua con `ecogpt/dualdet-v3-9b`).
- Prototipado en local: con las variantes GGUF o MLX de la familia puede ejecutarse en equipos de consumo (24 GB VRAM / 32 GB Mac para la version 27B segun el autor).

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores generados por IA estrictamente disjuntos (memorandos, ensayos, prosa academica, explicadores tecnicos), en un solo paso (`K=1`), con el detector surrogate `ecogpt/dualdet-v3-9b` (calibrado como sustituto de GPTZero 5.0b y Pangram 4.1, no son puntuaciones de API en vivo).

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122,6B) | 31/64 (48,4 %) | 52/64 (81,2 %) | 31/64 (48,4 %) | 53,1 % | 20,3 % | 0,956x | 0,889 |
| Mini 27B (BF16) | 51/64 (79,7 %) | 57/64 (89,1 %) | 51/64 (79,7 %) | 60,9 % | 42,2 % | 0,823x | 0,911 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB de pesos (tamano del repo: 54,7 GB), por lo que se necesitan del orden de 60 GB o mas de VRAM para cargar el modelo completo.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- El autor indica que la version 27B "runs on 24 GB VRAM / 32 GB Mac" usando las variantes cuantizadas (FP8, GGUF, MLX-8bit, MLX-4bit) de la familia.
- En GPU de consumo: cabe en RTX 4090 (24 GB) solo con cuantizacion (FP8 o GGUF/MLX de 4-8 bits), no en BF16.
- Opciones de despliegue documentadas: vLLM (`vllm serve ecogpt/humanizer-mini-27b --max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EcoSlop Joint) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 27B (BF16) | 27B denso | no disponible (ejemplo con 4096) | 79,7 % (51/64) | MRL-0.1, no comercial | Hugging Face (variantes FP8/GGUF/MLX) |
| EcoHuman-1 (profesor) | 122,6B | no disponible | 48,4 % (31/64) | MRL-0.1, no comercial | Hugging Face (NVFP4) |
| EcoHuman-Mini-9B / 14B | 9B / 14B | no disponible | no disponible | MRL-0.1, no comercial | Hugging Face (FP8/GGUF/MLX) |
| Modelos genericos tipo Qwen3.5-27B | 27B denso | no disponible | no disponible para tarea de humanizacion | Apache 2.0 | Hugging Face |

La comparativa con alternativas de proposito general (modelos de chat o instruct sin afinado de humanizacion) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos y las salidas estan gobernados por la Mistral AI Research License (MRL-0.1), solo para uso no comercial o de investigacion; el uso comercial exige licencia separada de Mistral AI.
- Obligacion de atribucion: cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo (MRL §2.3).
- Solo ingles: el modelo esta etiquetado unicamente en `en`; no hay evidencia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion: aunque la plantilla prohibe inventar detalles, no hay garantia mecanica; la fidelidad mecanica medida es del 60,9 %, lo que implica que en torno al 39 % de las reescrituras fallan alguna comprobacion automatica (longitud, retencion de numeros, bucles o texto basura).
- Tendra a acortar el texto: ratio mediano de longitud de 0,823x, por lo que puede omitir matices del original.
- Las metricas de deteccion son de un detector surrogate propio del autor, no puntuaciones de GPTZero o Pangram en vivo; deben interpretarse con cautela.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento multi-paso; no debe asumirse que las tenga.
- El recuento de parametros (27B) no esta verificado por el sistema de Hugging Face y no debe usarse para inferir tamano de pesos o VRAM.
- Longitud de contexto real no documentada: el ejemplo de despliegue limita a 4096 tokens, lo que restringe borradores largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b
- Modelo base (estudiante): https://huggingface.co/Qwen/Qwen3.5-27B
- Profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Profesor EcoHuman-1 NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Detector surrogate: https://huggingface.co/ecogpt/dualdet-v3-9b
- EcoHuman-Mini-9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- EcoHuman-Mini-14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- EcoHuman-Mini-27B FP8: https://huggingface.co/ecogpt/humanizer-mini-27b-FP8
- EcoHuman-Mini-27B GGUF: https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF
- EcoHuman-Mini-27B MLX-8bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- EcoHuman-Mini-27B MLX-4bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Contacto de licencias Mistral AI: https://mistral.ai/contact/
