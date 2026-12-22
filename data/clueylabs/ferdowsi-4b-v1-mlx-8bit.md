# ClueyLabs/ferdowsi-4b-v1-MLX-8bit

## Resumen

Ferdowsi 4B v1 (MLX-8bit) es la version cuantizada a 8 bits para Apple Silicon del modelo Ferdowsi 4B v1 de ClueyLabs, un modelo bilingue persa-ingles construido sobre la arquitectura Qwen3.5 y orientado a conversacion, razonamiento con modo thinking, tool calling y comprension de imagenes. La cuantizacion MLX emplea `group_size=64` y esta pensada para ejecutarse en `mlx-lm`, oMLX y LM Studio MLX sobre chips de Apple.

El modelo aborda un problema concreto: los modelos multilingues abiertos de tipo Qwen3.5 rinden bien en codigo, razonamiento y vision, pero en persa irani cotidiano producen traducciones literales, pierden expresiones coloquiales (ta'arof, abreviaturas de toman/rial), generan respuestas excesivamente largas que se truncan y fallan en conversaciones multi-turno. Ferdowsi v1 corrige esto mediante datos persas curados (16,8M de tokens para los modelos 2B y 4B) manteniendo las capacidades originales de codigo, vision y tool calling.

Es relevante ahora porque demuestra que un ajuste con datos persas de calidad puede duplicar la puntuacion conversacional en persa (33,0% frente a 16,8% del 4B base) sin degradar HumanEval (128/164) ni la precision de vision (29/30), y porque ofrece pesos MLX 8-bit listos para equipos Apple Silicon con 4,5 GB de repositorio. Se publica como research preview bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5, multimodal image-text-to-text |
| Parametros totales | 4B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit con `group_size=64` (existen BF16 y GGUF del mismo modelo base) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5, un transformer multimodal capaz de procesar texto e imagen (pipeline `image-text-to-text`). Esta version concreta es una cuantizacion MLX 8-bit generada directamente desde `ClueyLabs/ferdowsi-4b-v1`, con `group_size=64`, sin reentrenamiento adicional. El modelo base se ajusto sobre Qwen3.5 con 16,8M de tokens persas curados procedentes de corpus abiertos y profesores locales de pesos abiertos, sin salidas de modelos propietarios de frontera ni fuga de evaluacion.

La composicion del dataset persa incluye conocimiento irani y prosa limpia (7,6M de tokens, con normalizacion estricta de ZWNJ), preguntas y respuestas factuales multiangulo (9,7M), dialogos multi-turno naturales en ocho dominios iranies (3,1M), incertidumbre honesta y absteccion (1,0M) y trazas de razonamiento bilingues con etiquetas think, codigo Python y esquemas de tool calling (12,1M). El ajuste busca preservar las capacidades originales: no hay olvido en codigo, vision, modo thinking ni tool calling, segun las garantias declaradas por el autor.

## Capacidades

- Generacion de texto en persa irani e ingles, con registro coloquial y formal.
- Razonamiento en dos modos: respuesta rapida sin modo thinking y modo thinking opt-in con etiquetas think.
- Generacion de codigo (Python) y resolucion de problemas STEM.
- Comprension de imagenes (image-text-to-text) con precision declarada de 29/30 en Vision-30.
- Tool calling y function calling con esquemas estructurados; el autor reporta 0 acciones fabricadas en pruebas de inyeccion.
- Defensa frente a prompt injection (48/60 en Tool-Inject-60).
- Conversacion multi-turno con memoria de contexto en dominios cotidianos iranies.
- Absteccion ante premisas falsas y prompts ambiguos para reducir alucinacion.
- Capacidades bilingues persa-ingles con cambio de registro.

## Casos de uso

- Atencion al cliente en persa: el modelo gestiona conversaciones multi-turno con expresiones coloquiales y ta'arof, adecuado para soporte de comercio electronico irani donde los modelos genericos suenan traduccidos.
- Asistentes conversacionales en Apple Silicon: al estar en MLX 8-bit, se ejecuta localmente en Mac con `mlx-lm` u oMLX, util para prototipos y demos sin GPU dedicada.
- Generacion de codigo asistida: soporta Python y tool calling, integrable en flujos de desarrollo para autocompletado y explicacion de codigo en entornos bilingues.
- Procesamiento de documentos con imagenes: su pipeline image-text-to-text permite extraer y resumir informacion de capturas o formularios en persa.
- Agentes con llamadas a herramientas: el soporte de tool calling y la defensa frente a inyeccion lo hacen apto para agentes que consultan APIs en produccion con supervision.
- Educacion y tutoria en persa: el modo thinking opt-in y la absteccion ante premisas falsas ayudan en explicaciones paso a paso de matematicas y ciencia.
- Analisis de conversaciones y moderacion: su capacidad de mantener contexto multi-turno sirve para clasificar y resumir hilos de soporte en persa.
- Investigacion linguistica: como research preview, permite estudiar el efecto de datos persas curados en modelos Qwen3.5 de 4B.

## Benchmarks y rendimiento

Los datos corresponden al modelo base Ferdowsi 4B v1; el autor indica que la version Q8 mantiene o mejora ligeramente HumanEval (129/164 en Q8 frente a 128/164 en BF16).

| Benchmark | Ferdowsi 4B v1 | Referencia citada |
|---|---|---|
| MasalBench (ACL '26, 1.700) | 76,8% (contexto 90,3%) | No disponible para el 4B base |
| PQuAD-test (F1 / EM) | 85,2% / 63,0% | No disponible |
| WMT24++ (chrF++) | 46,9 (0,0 bleed) | No disponible |
| Global-MMLU-fa (CS, 792) | 53,9% | No disponible |
| Persian Conv (5-dim) | 33,0% (2,0x frente al 4B base, 16,8%) | 16,8% (Qwen3.5 4B stock) |
| Truncs @640 | 1,0% | No disponible |
| Loops | 14,7% | 66,7% en thinking stock (reduccion del 52% en la familia) |
| Thinking (120) | 79,2% | 66,7% stock |
| HumanEval (164) | 128 (Q8: 129) | No disponible |
| Vision-30 | 29/30 | No disponible |
| Tool-Inject-60 | 48/60 (0 acciones fabricadas) | 42/60 stock |

## Requisitos de hardware

- VRAM estimada: el repositorio MLX 8-bit ocupa 4,5 GB, por lo que la inferencia requiere aproximadamente 5-6 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4) con al menos 8 GB de memoria unificada; el modelo no esta pensado para GPUs NVIDIA en este formato.
- Cabe en equipos consumer Apple: si, en Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm`, oMLX y LM Studio MLX. Para otros entornos existen BF16 (Transformers, vLLM, SGLang) y GGUF (Ollama, LM Studio, llama.cpp) del mismo modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 4B v1 MLX-8bit | 4B | No disponible | Persian Conv 33,0%; HumanEval 128 | Apache 2.0 | Hugging Face (MLX) |
| Ferdowsi 9B v1 | 9B | No disponible | Persian Conv 43,6%; HumanEval 136 | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Ferdowsi 2B v1 | 2B | No disponible | Persian Conv 16,5%; HumanEval 84 | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Qwen3.5 4B stock | 4B | No disponible | Persian Conv 16,8% | No disponible | No disponible |

## Limitaciones y advertencias

- Es un research preview: el autor no garantiza estabilidad para produccion sin evaluacion propia.
- Riesgo de alucinacion en dominios no cubiertos por los datos persas curados, aunque se incluyo entrenamiento de absteccion.
- Cobertura limitada a persa e ingles; otros idiomas no estan soportados de forma declarada.
- La cuantizacion 8-bit puede introducir pequenas perdidas frente al BF16, aunque el autor reporta HumanEval Q8 ligeramente superior.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5.
- El formato MLX solo es utilizable en Apple Silicon; para otros entornos hay que usar las versiones BF16 o GGUF.
- Los benchmarks proceden del autor y no de una evaluacion independiente.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Modelo base BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Version GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Organizacion ClueyLabs: https://huggingface.co/ClueyLabs
- Web de Cluey Labs: https://clueylabs.com/
- Modelo 9B v1: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Modelo 9B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Modelo 9B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Modelo 9B v1 MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Modelo 2B v1: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Modelo 2B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Modelo 2B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
