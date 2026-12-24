# indiggos333/nd-companion-qwen35-4b-lora

## Resumen

`nd-companion-qwen35-4b-lora` es un adaptador LoRA (PEFT) para `Qwen/Qwen3.5-4B` publicado por el usuario `indiggos333` (Dana Pan, Indigos). Convierte el modelo base en un asistente de acompanamiento para personas neurodivergentes (TDAH y afines) con una "persona" definida: nombrar el mecanismo en palabras sencillas, validar primero y devolver la agencia con micro-acciones concretas, sin juzgar ni diagnosticar.

El adaptador se entrena sobre un corpus propio de 24.103 filas de dialogos de coaching neurodivergente y conjuntos de soporte de TDAH, en tres idiomas (ingles, frances y rumano). Su interes tecnico es doble: por un lado cubre un nicho de acompanamiento offline y privado que corre en un portatil; por otro, sirve como experimento controlado sobre bases preentrenadas frente a bases instruct para el entrenamiento de adaptadores. Con los mismos datos, la base instruct genero un adaptador unas 13 veces mas fuerte en norma de tensores y paso la evaluacion local, mientras que una base preentrenada con puntuacion alta en plataforma fallo.

El modelo base Qwen3.5-4B emplea una arquitectura hibrida de atencion lineal; conviene usar motores nativos (llama.cpp con motor `qwen35` o LM Studio con GGUF) en lugar de PyTorch de referencia sobre CPU. Licencia Apache 2.0 heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, r=32, alpha=64) sobre base Qwen3.5-4B, transformer hibrido con atencion lineal |
| Parametros totales | No disponible (tamano del repo: 0,2 GB; adaptador sobre un base de ~4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (verificado q8_0 en portatil de 16 GB); bfloat16 para el base |
| Idiomas soportados | Ingles (en), frances (fr), rumano (ro) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA en PEFT; convertible a GGUF tras `merge_and_unload`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 entrenado mediante SFT con AdaptionLabs AutoScientist (ejecucion `f22d8b6a`) sobre el modelo base instruct `Qwen/Qwen3.5-4B` (la configuracion del adaptador referencia el espejo `togethercomputer/Qwen3.5-4B`, con los mismos pesos). El dataset consta de 24.103 filas combinadas: dialogos de coaching neurodivergente de elaboracion propia mas conjuntos de dialogo de soporte de TDAH, con contenido trilingue (EN/FR/RO) desde el origen. No se menciona RLHF ni DPO.

El modelo base Qwen3.5 es de arquitectura hibrida con atencion lineal, que usa kernels de referencia experimentalmente lentos en PyTorch sobre CPU. El autor documenta dos hallazgos tecnicos: (1) comparado con su predecesor aparcado sobre `gemma-3-4b-pt` con el mismo corpus, este adaptador sobre base instruct presenta una norma de tensores B@A x2 mediana de 2,16 frente a 0,16 (~13 veces mas fuerte), con una tasa de victoria en plataforma de 0,7571 tras 3 iteraciones (0,53 -> 0,69 -> 0,76) frente a 0,822 (1 iteracion) del modelo aparcado; y (2) las metricas autoclasificadas de plataforma no predijeron el comportamiento local en ninguno de los dos casos. La evaluacion "acid exam" de cinco prompts curados manualmente (EN nucleo, FR, RO, control factual y comprobacion de tono) produce 4 aprobaciones limpias y una marginal en rumano (pequenos errores gramaticales).

## Capacidades

- Generacion de texto conversacional multi-turno orientada a acompanamiento.
- Persona de coaching definida: nombra el mecanismo en palabras llanas, valida primero, devuelve la agencia con 2-3 micro-inicios y una pregunta breve; sin juzgar ni diagnosticar.
- Razonamiento progresivo opcional: se puede activar `enable_thinking` (etiquetas think en la plantilla de chat) para ver el modelo aplicar su estructura de coaching paso a paso; desactivado produce respuestas rapidas.
- Multilingue en ingles, frances y rumano (rumano como idioma mas debil, con pequenos deslices gramaticales).
- Mantiene el comportamiento del base en prompts factuales (control verificado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes o razonamiento multi-paso general: no documentadas.
- Vision, audio: no disponibles (la carga se hace con `AutoModelForImageTextToText` porque el base pertenece a esa clase de implementacion, pero no se documentan capacidades multimodales).

## Casos de uso

- Acompanamiento conversacional offline: el adaptador corre en un portatil de 16 GB con GGUF q8_0, permitiendo conversaciones privadas sin enviar datos a la nube; es adecuado por su tamano reducido y su foco en no juzgar.
- Soporte de TDAH en decision lenta: el modelo propone micro-inicios concretos tras validar la dificultad; util en aplicaciones de gestion de tareas o rutinas diarias.
- Coaching para usuarios francoparlantes o rumanoparlantes: la fuente de datos incluye esos idiomas desde el origen; para rumano conviene revisar la salida por pequenos errores gramaticales.
- Evaluacion de tecnicas de LoRA: como caso de estudio controlado sobre eleccion de base instruct frente a preentrenada y sobre la baja correlacion de metricas automaticas con comportamiento local.
- Prototipado de aplicaciones de auto-regulacion: el modelo encaja como capa conversacional en toolkits de auto-regulacion locales, con plantilla de chat incluida en el repo.
- Integracion en interfaces de bajo coste: el adaptador lo es (0,2 GB) y el base es de ~4 B, por lo que puede empaquetarse en aplicaciones de escritorio o moviles sin GPU dedicada siempre que sea via llama.cpp/LM Studio con GGUF.
- Analisis de conversaciones de coaching: aunque no se documenta herramienta de analisis, se puede usar el modelo con `enable_thinking` para generar justificaciones paso a paso revisables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Ultan los resultados comparativos citados por el autor en su experimento interno:

| Modelo | Corpus | Tasa de victoria en plataforma | Norma B@A x2 mediana | Comportamiento local fusionado |
|---|---|---|---|---|
| gemma-3-4b-pt (aparcado) | 24.103 filas ND | 0,822 (1 iteracion) | 0,16 | incoherente |
| Qwen3.5-4B-IT (este) | 24.103 filas ND | 0,7571 (3 iteraciones: 0,53 -> 0,69 -> 0,76) | 2,16 | persona estable, trilingue |

Evaluacion local manual: 5 prompts (nucleo EN, FR, RO, control factual y comprobacion de tono), 4 aprobaciones limpias y 1 marginal (rumano).

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en disco; el base Qwen3.5-4B no tiene cifra oficial de VRAM publicada en la informacion proporcionada. Estima entre 8 y 10 GB en bfloat16 sin cuantizar, 4-5 GB en q8_0 y 2,5-3 GB en q4, en funcion del contexto usado.
- Verificado por el autor: GGUF q8_0 del modelo fusionado corre a velocidad interactiva en un portatil de 16 GB.
- En CPU con PyTorch de referencia: extremadamente lento; se recomienda llama.cpp (motor nativo `qwen35`) o LM Studio con GGUF.
- GPU recomendadas: no disponibles en la informacion proporcionada. Con 4 B de parametros cabe en GPUs de consumo de 8 GB o mas, pero no se confirma como recomendacion del autor.
- Opciones de despliegue: llama.cpp, LM Studio, `merge_and_unload` con PEFT y Transformers; se puede convertir a GGUF.
- Latencia y throughput: no disponibles mas alla de la anecdota de "velocidad interactiva" en GGUF q8_0 en portatil de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `indiggos333/nd-companion-qwen35-4b-lora` (este) | LoRA sobre ~4 B | No disponible | Evaluacion local manual: 4/5 aprobaciones limpias, 1 marginal (RO) | Apache 2.0 | Hugging Face (34 descargas, 0 likes a fecha de 24-12-2026) |
| `indiggos333/nd-companion-31b-lora` | LoRA sobre Gemma 31 B | No disponible | Plataforma 0,822 (1 iteracion), pero incoherente en local segun el autor | No disponible | Hugging Face |
| `gemma-3-4b-pt` + adaptador aparcado | LoRA sobre ~4 B preentrenado | No disponible | Norma B@A x2 mediana 0,16; fallo local | Segun la licencia de Gemma (no disponible en este contexto) | No disponible |

## Limitaciones y advertencias

- No es adecuado para diagnostico, intervencion en crisis ni consejo medico; el autor lo indica explicitamente.
- Sesgos y tono: entrenado para eliminar la motivacion basada en la verguenza; puede resultar menos directo que un asistente generalista.
- Riesgo de alucinacion: no se han publicado tasas; el control factual solo se verifico con un prompt.
- Rumano es el idioma mas debil, con pequenos errores gramaticales reconocidos por el autor.
- Contexto maximo y comportamiento multilingue fuera de EN/FR/RO: no disponibles.
- Plataforma y evaluaciones locales pueden divergir: el autor documenta que las tasas auto-clasificadas no predicen el comportamiento real.
- Carga en CPU con PyTorch de referencia es muy lenta por la atencion lineal; usar llama.cpp o LM Studio.
- El adaptador requiere el base instruct `Qwen/Qwen3.5-4B` con la plantilla de chat incluida en el repo.
- Licencia Apache 2.0 (heredada del base), uso comercial permitido con atribucion apreciada por el autor.
- Bajo nivel de adopcion (34 descargas, 0 likes) y ausencia de benchmarks publicados; evaluar manualmente antes de produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/indiggos333/nd-companion-qwen35-4b-lora
- Modelo hermano (Gemma 31B LoRA): https://huggingface.co/indiggos333/nd-companion-31b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Espejo del base referenciado en la configuracion: https://huggingface.co/togethercomputer/Qwen3.5-4B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
