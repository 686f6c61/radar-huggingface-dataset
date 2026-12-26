# ecogpt/humanizer-mini-14b

## Resumen
EcoHuman Mini 14B es un modelo denso de 14,8B parámetros para la tarea especifica de "humanizacion" de texto generado por IA, es decir, reescribir borradores de manera que suenen como escritos por una persona. Lo desarrolla EcoGPT (autoria acreditada a Karsten Palmer) mediante destilacion one-shot del modelo docente EcoHuman-1 (122,6B) sobre la base Qwen/Qwen3-14B. El modelo no genera contenido nuevo: reescribe manteniendo estructura, hechos, cifras, citas y encabezados del original.

El resultado es una pieza pequena (repo de 29,5 GB en BF16, aunque existen variantes FP8, GGUF y MLX) que se integra en vLLM, llama.cpp, Ollama, LM Studio y MLX sin modo de razonamiento intermedio, lo que reduce la latencia y evita fugas de razonamiento en produccion. Segun la model card, supera a su docente en fidelidad mecanica (75,0% frente a 53,1%) y en tasa de aprobacion estricta conjunta (28,1% frente a 20,3%) en un conjunto de 64 documentos de prueba, a costa de una tasa de aprobacion bruta menor.

Su relevancia actual es de nicho pero muy concreta: equipos de edicion, soporte y educacion que quieren pasar texto asistido por IA por un postprocesado ligero y localizable antes de publicarlo, con control de formato y sin dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), sin mezcla de expertos |
| Parametros totales | 14,8B (dato de la model card; recuento del hub sin verificar) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue de vLLM; limite nativo del base no disponible |
| Tipos de cuantizacion | BF16 (principal), FP8, GGUF, MLX 8-bit y MLX 4-bit en repos derivados |
| Idiomas soportados | Ingles unicamente |
| Licencia | other / mrl (enlace LICENSE en el repo; condiciones no detalladas en la informacion disponible) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
Se trata de una destilacion one-shot: el conocimiento del docente EcoHuman-1 (122,6B) se transfiere directamente a Qwen/Qwen3-14B, un transformer denso de 14,8B parametros, sin etapa de mezcla de correlacion posterior. El modelo resultante conserva la plantilla ChatML de Qwen3 pero desactivada la ocultacion de razonamiento: no emite etiquetas think y responde de inmediato con la reescritura, lo que permite despliegues con vLLM y decodificacion con `--enable-prefix-caching`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La evaluacion del autor se realizo sobre 64 documentos de prueba disjuntos (memorandos y correos de trabajo, ensayos, prosa academica estudiantil y explicaciones tecnicas originalmente generados por IA), medidos con un detector sustituto calibrado (ecogpt/dualdet-v3-9b) mas comprobaciones automaticas de fidelidad mecanica: preservacion de longitud, retencion de numeros y deteccion de bucles o basura.

## Capacidades
- Reescritura one-shot de texto: recibe un borrador e instruccion en un unico mensaje de usuario y devuelve solo la version reescrita.
- Preservacion estricta de hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores y encabezados.
- Mantenimiento de estructura de parrafos, listas numeradas y vinetas.
- Ajuste de voz, registro y punto de vista al del draft original.
- Control de longitud (ratio mediano de 0,95x en la evaluacion del autor).
- Sin modo de razonamiento: la plantilla ChatML no incluye etiquetas think, lo que simplifica el despliegue.
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta vision, audio ni agentes multietapa.
- Multilingue: no; solo ingles.

## Casos de uso
- Postprocesado editorial: pasar memorandos, correos internos y propuestas generadas con asistencia de IA por el modelo antes de distribuirlas, para reducir marcadores estilisticos tipicos de modelos y conservar cifras y nombres sin retrabajo manual.
- Prosa academica estudiantil: revisar ensayos y trabajos para ajustar el estilo manteniendo citas, cifras y referencias verbatim, lo que evita alteraciones factuales en el documento final.
- Explicaciones tecnicas para clientes: reescribir documentacion de soporte o guias tecnicas para que suenen redactadas por una persona, respetando URL, encabezados y comandos.
- Restauracion de parrafos de listas: convertir borradores con vinetas o pasos numerados sin perder ninguno, gracias a la preservacion mecanica de items que valida el metodo de entrenamiento.
- Integracion en pipelines editoriales con vLLM: los 4096 tokens de contexto y la ausencia de bloque de razonamiento permiten servir decenas de reescrituras por tarjeta en un endpoint interno con `--enable-prefix-caching`.
- Automatizacion en Mac con MLX: ejecutar la reescritura 100% en local para equipos con politica de privacidad estricta usando las variantes MLX 4-bit (8,32 GB) o 8-bit (15,70 GB).
- Ajuste de punto de vista: rehacer un borrador en primera persona o en registro formal sin inventar contenido, efectivo para comunicaciones internas.

## Benchmarks y rendimiento
Los unicos datos publicados provienen de la model card y usan un detector sustituto calibrado (ecogpt/dualdet-v3-9b), no APIs de terceros como GPTZero o Pangram.

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecanica | Estricto (Joint + Mech) | Ratio mediano de longitud | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Docente EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 14B (BF16) | 24/64 (37,5%) | 44/64 (68,8%) | 24/64 (37,5%) | 75,0% | 28,1% | 0,95x | 0,936 |

MMLU, HumanEval, GSM8K y otros benchmarks generalistas no han sido publicados en la informacion disponible. Destaca que Mini 14B obtiene mejor fidelidad mecanica y retencion numerica que el docente, pese a caer en la tasa de aprobacion bruta (37,5% frente a 48,4% ene Joint Pass).

## Requisitos de hardware
- VRAM estimada: 16 GB para BF16 con contexto corto; 12-16 GB segun la propia model card para variantes FP8 o cuantizadas; 8,32 GB en BF16 -> MLX 4-bit; 15,70 GB en MLX 8-bit.
- GPU recomendada: L40S, A10G, A100 40GB o H100 para produccion con vLLM; RTX 4090 (24 GB) puede ejecutar BF16 con `--max-model-len 4096`.
- Consumer GPU: si, en RTX 3090, RTX 4090, RTX 4070 Ti SUPER y equivalentes; en Apple Silicon, desde un Mac de 16 GB unificado con la variante MLX 4-bit (8,3 GB).
- Opciones de despliegue: vLLM (`vllm serve ecogpt/humanizer-mini-14b --max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio, MLX (mlx-lm >= 0.32.2 con mlx >= 0.33.0 para los kernels Metal mas recientes). Tambien hay variantes GGUF, FP8 y MLX en repos separados.
- Latencia y throughput: no disponibles para esta ficha; el autor si reporta 48,8 tok/s en M5 Pro para el hermano Mini 9B en 4-bit MLX (5,5 GB de pico), que sirve como orden de magnitud, no como medida del 14B.
- En Mac se requiere MLX >= 0.33.0 y mlx-lm >= 0.32.2 para aprovechar la optimizacion de memoria de atencion por ventana deslizante (21,3x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 14B (este) | 14,8B densos | 4096 en vLLM (4808 no aplicable) | other / mrl | Reescritura one-shot sin modo pensamiento | Hugging Face (156 descargas) |
| EcoHuman Mini 9B (ecogpt) | 9B densos | no disponible | other / mrl | Igual, orientado a 8 GB VRAM | Hugging Face, con variantes FP8, GGUF, MLX |
| EcoHuman Mini 27B (ecogpt) | 27B densos | no disponible | other / mrl | Igual, mayor capacidad, 24 GB VRAM | Hugging Face, con variantes FP8, GGUF, MLX |
| EcoHuman-1 (docente, ecogpt) | 122,6B | no disponible | other / mrl | Docente, mayor aprobacion bruta (48,4% Joint) | Hugging Face (FP8, MLX 3-bit) |

No se conocen en la informacion disponible alternativas de terceros especializadas en reescritura "humanizadora" comparables en parametros o tarea. Comparaciones con modelos generalistas como Llama 3.x 14B o Mistral Small no serian validas porque no estan entrenados para esta tarea.

## Limitaciones y advertencias
- Solo ingles; todo borrador en castellano u otro idioma queda fuera del alcance entrenado.
- El detector empleado para la evaluation es un sustituto calibrado (dualdet-v3-9b), no una API real de GPTZero o Pangram; las cifras de "aprobacion" no equivalen a resultados de detectores comerciales.
- La evaluacion se realizo sobre 64 documentos, muestra pequena; la varianza en resultados por documento puede ser alta.
- Riesgo de alucinacion: aunque el entrenamiento penaliza agregar hechos nuevos, un modelo de este tamano puede introducir detalles o reconstruir mal una cita; la retencion numerica fue de 0,936, no 1,0.
- Ratio de longitud mediano de 0,95x significa que el texto suele quedar ligeramente mas corto; con encabezados o tablas puede alterar el formato.
- Licencia "other / mrl": no se detallan condiciones de uso comercial ni obligaciones en la informacion disponible; hay que leer el archivo LICENSE antes de cualquier despliegue en produccion.
- Al provenir de Qwen3-14B hereda sesgos y capacidades (y carencias) del base, incluido el comportamiento en casos limite y la limitacion de 4096 tokens en el ejemplo de despliegue, por lo que documentos largos deben trocearse.
- No sirve para generacion de contenido nuevo, razonamiento, codigo ni atencion al cliente: su unico modo entrenado es la reescritura ciega.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b
- Repo del docente EcoHuman-1 (122,6B): https://huggingface.co/ecogpt/humanizer-v195b
- Detector sustituto dualdet-v3-9b: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante 14B FP8: https://huggingface.co/ecogpt/humanizer-mini-14b-FP8
- Variante 14B GGUF: https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF
- Variante 14B MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Variante 14B MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 27B (MLX 4-bit): https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- PR de MLX sobre atencion por ventana deslizante: https://github.com/ml-explore/mlx/pull/5214
- Perfil del autor: https://huggingface.co/karsten-ml
- Sitio del desarrollador: https://ecogpt.com/
- Proyecto complementario de huella de IA: https://www.ecogpt.co/
