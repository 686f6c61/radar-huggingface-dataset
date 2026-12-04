# clouddevaakash/murmur-cleanup-2b

## Resumen

Murmur Cleanup 2B es un modelo de lenguaje especializado en la limpieza y reescritura de texto dictado, desarrollado por clouddevaakash como componente del motor de la aplicación de dictado Murmur para macOS. Se trata de un fine-tune QLoRA del modelo base Qwen/Qwen3.5-2B, orientado a transformar transcripciones de voz en texto limpio, con formato, puntuación y estilo adecuados segun el contexto de uso.

El modelo resuelve un problema concreto: los sistemas de reconocimiento de voz producen transcripciones literales con disfluencias, repeticiones, numeros escritos con letras y falta de estructura. Murmur Cleanup 2B recibe esa transcripcion junto con metadatos opcionales (tono, modo, vocabulario y contexto de pantalla) y devuelve unicamente el texto final limpio, listo para insertarse en el cursor de la aplicacion activa.

Su relevancia radica en que ejecuta esta tarea de forma completamente local en Macs con Apple Silicon, sin enviar audio ni texto a la nube, con una licencia Apache-2.0 permisiva y un tamano de 1.880 millones de parametros que lo hace viable en hardware de consumo. La version actual (revision 6) incorpora mejoras en los presets de Email, Notes y Prompt, con un enfasis en el uso de vinetas, prompts orientados a objetivo y digitos para numeros dictados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit uniforme MLX (group size 32) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4-bit |
| Modelo base | Qwen/Qwen3.5-2B (via unsloth/Qwen3.5-2B) |
| Metodo de ajuste | QLoRA, rank 64, 3 epocas |
| Libreria de inferencia | mlx (mlx-swift-lm) |
| Tamano del repositorio | 7.0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de aproximadamente 1.880 millones de parametros. Sobre esa base se aplico un ajuste QLoRA con rango 64 durante 3 epocas, usando como punto de partida la version publicada por unsloth. Posteriormente, los pesos adaptados se fusionaron con el modelo base y se cuantizaron a 4 bits uniformes en formato MLX con group size 32, lo que permite su ejecucion eficiente en Apple Silicon mediante la libreria mlx-swift-lm.

La innovacion principal no reside en la arquitectura, sino en el diseno de la tarea y del formato de entrada. El modelo recibe un system prompt fijo ("Clean up this dictation."), el chat template del tokenizer con el modo de razonamiento desactivado, temperatura 0 y un maximo de 512 tokens nuevos. El turno de usuario puede incluir cabeceras opcionales como `[tone: formal]`, `[mode: email|notes|prompt]`, `[vocab: ...]` (hasta 12 terminos) y `[screen: ...]` (hasta 400 caracteres de contexto en pantalla, nunca junto con `[mode:]`). La revision 6 reescribio los presets de Email, Notes y Prompt para usar vinetas, un punto por vineta, prompts orientados a objetivo y digitos para numeros dictados, anadiendo 300 nuevos ejemplos de preset al conjunto de entrenamiento.

## Capacidades

- Limpieza de texto dictado: elimina disfluencias, repeticiones y errores de transcripcion, anadiendo puntuacion y formato.
- Reescritura por preset: modos Email, Notes y Prompt con reglas de formato especificas (vinetas, un punto por vineta, prompts orientados a objetivo).
- Ajuste de registro: tono Polish (por defecto) y Professional (registro formal, ediciones mas firmes, digitos para numeros).
- Conversion de numeros hablados a digitos en los modos Polish y Professional.
- Uso de vocabulario personalizado: hasta 12 terminos en `[vocab:]` para corregir nombres propios o terminologia.
- Contexto de pantalla: hasta 400 caracteres de `[screen:]` para desambiguar el texto dictado (incompatible con `[mode:]`).
- Generacion de texto unicamente: la salida es el texto limpio, sin explicaciones ni etiquetas.
- No soporta tool calling, function calling, agentes, vision ni audio de forma nativa.
- Capacidad multilingue limitada al ingles (`en`).

## Casos de uso

- Dictado en aplicaciones de escritorio: integrado en Murmur para macOS, el modelo recibe la transcripcion del reconocimiento de voz y devuelve el texto limpio que se inserta en el cursor de la aplicacion activa (correo, editor, navegador).
- Redaccion de correos por voz: con `[mode: email]` y `[tone: formal]`, transforma un dictado desestructurado en un correo con vinetas y digitos, adecuado para comunicaciones profesionales sin edicion manual posterior.
- Toma de notas rapidas: con `[mode: notes]`, convierte un dictado continuo en una lista de puntos, uno por vineta, facilitando el registro de reuniones o ideas sobre la marcha.
- Creacion de prompts para modelos generativos: con `[mode: prompt]`, reescribe un dictado en un prompt orientado a objetivo, util para usuarios que trabajan con asistentes de IA por voz.
- Correccion de terminologia tecnica: mediante `[vocab:]` con hasta 12 terminos, el modelo corrige nombres de productos, siglas o jerga que el reconocimiento de voz transcribe mal, mejorando la precision en dominios especializados.
- Desambiguacion con contexto de pantalla: con `[screen:]` (hasta 400 caracteres), el modelo usa el contenido visible en pantalla para resolver referencias ambiguas del dictado, como nombres de campos o fragmentos de documentos.
- Procesamiento local y privado: al ejecutarse en el dispositivo con MLX, es adecuado para entornos donde el audio o el texto no pueden salir del equipo (sanidad, legal, trabajo confidencial).

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluaciones internas del autor, no a benchmarks estandar de la comunidad. Se realizaron en un Apple M3 con cuantizacion 4-bit, con preferencia por pares ciega juzgada por tres modelos contra la rubrica objetivo.

| Evaluacion | Revision 6 | Revision 5 | Ruta cloud (gpt-oss-120b) |
|---|---|---|---|
| Preferencia global en presets (test held-out, 80 filas) | 58% vs rev. 5 | — | — |
| Preferencia en Notes | 64% vs rev. 5 | — | — |
| Preferencia en Prompt | 55% vs rev. 5 | — | — |
| Preferencia en Email | 46% vs rev. 5 | — | — |
| Preferencia vs ruta cloud (presets) | 50% | 38% | — |
| Fallos graves en presets | 0 de 80 | 1 de 80 | 10 de 80 |
| Preferencia Polish/Professional vs cloud (290 filas) | 66,5% | 66,3% | — |
| Preferencia Polish | 67% | 63% | — |
| Preferencia Professional | 67% | 67% | — |
| Fallos graves Polish/Professional | 4,1% | 3,8% | 4,1% |
| Fuga de contexto de pantalla | 0% | — | — |

La latencia de la revision 6 es equivalente a la de la revision 5 (dentro del 4% en una comparacion intercalada en el mismo M3). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el modelo se distribuye cuantizado a 4 bits MLX, con un repositorio de 7,0 GB; en ejecucion requiere aproximadamente 2-3 GB de memoria unificada, aunque el dato exacto no esta disponible.
- Hardware objetivo: Macs con Apple Silicon (la evaluacion se realizo en un Apple M3). El modelo esta pensado para ejecutarse en el dispositivo mediante mlx-swift-lm.
- GPU compatibles: al estar en formato MLX, el despliegue nativo es en Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se distribuyen pesos GGUF ni safetensors en formato estandar para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no se ha validado en GPUs de consumo NVIDIA por la ausencia de pesos en formato compatible.
- Opciones de despliegue: mlx-swift-lm (integracion en la app Murmur), libreria MLX de Python. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con los pesos publicados.
- Latencia y throughput: no disponibles como cifras absolutas; la model card solo indica que la latencia de la revision 6 esta dentro del 4% de la revision 5 en un M3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Murmur Cleanup 2B (rev. 6) | 1,88 B | no disponible | en | Apache-2.0 | MLX 4-bit | Limpieza de dictado |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | multilingue | Apache-2.0 | safetensors | Modelo general |
| gpt-oss-120b (ruta cloud) | 120 B (MoE) | no disponible | no disponible | no disponible | no disponible | Modelo general en nube |

La comparacion directa con alternativas especializadas en limpieza de dictado no esta disponible en la informacion proporcionada. Frente a su modelo base, Murmur Cleanup 2B sacrifica capacidades generales y multilingues a cambio de un rendimiento superior en la tarea concreta de limpieza de texto dictado, con formato de entrada y salida fijos. Frente a la ruta cloud con gpt-oss-120b, la model card reporta una preferencia del 50% en presets y un 66,5% en Polish/Professional, con menos fallos graves en presets (0 frente a 10) y una tasa similar en Polish/Professional (4,1% frente a 4,1%).

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado para otros idiomas.
- La longitud de contexto no esta documentada; la entrada se limita a cabeceras opcionales y una transcripcion, con un maximo de 512 tokens nuevos en la salida.
- El modelo esta disenado exclusivamente para limpieza de dictado; no es adecuado para generacion de texto general, razonamiento, codigo o matematicas.
- Los benchmarks son internos del autor, con conjuntos de test propios y juicio por modelos, no por evaluacion humana independiente ni benchmarks estandar; deben interpretarse con cautela.
- Riesgo de alucinacion y de cambio de significado: aunque la model card reporta 0 fallos graves en 80 filas de preset en la revision 6, la tasa en Polish/Professional es del 4,1%, por lo que persiste un riesgo residual de modificacion de contenido.
- La fuga de contexto de pantalla se reporta como 0%, pero el uso de `[screen:]` esta restringido (maximo 400 caracteres, incompatible con `[mode:]`).
- Dependencia de la libreria MLX y del ecosistema Apple Silicon; no hay pesos en formatos estandar (GGUF, safetensors sin cuantizar) para otros backends.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como componente de una aplicacion concreta (Murmur) y su integracion fuera de ese contexto no esta documentada ni validada.
- El modelo se actualiza por revisiones que la app fija por commit; usar una revision no fijada puede introducir cambios de comportamiento no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clouddevaakash/murmur-cleanup-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Version de unsloth del modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Web de Murmur: https://murmurdictation.com
- Benchmarks: https://murmurdictation.com/benchmarks
- Metodologia de benchmarks: https://murmurdictation.com/benchmark-method
- Codigo fuente: https://github.com/theaakashb/Murmur
