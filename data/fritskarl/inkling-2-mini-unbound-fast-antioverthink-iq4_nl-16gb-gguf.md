# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF es una cuantización GGUF de 14,00 GiB del modelo Inkling-2-Mini (arquitectura `inkling2_loop`, tipo MoE) publicada por el usuario fritskarl. El modelo original lo desarrolla Thinking Machines, y sobre él se aplicaron sucesivamente el merge Unbound v2.1 (eliminación de rechazos), los pesos Lucebox Fast (razonamiento más corto) y un pulido Anti-Overthinking sobre `output.weight`. Esta build concreta solo cambia la cuantización: los tensores `Q8_0` restantes se recuantizan a `IQ4_NL` con una imatrix calculada sobre el propio modelo fuente, de modo que el archivo cabe en una GPU de 16 GB.

El interés actual de esta ficha es doble: por un lado, documenta una técnica de cuantización agresiva con métricas de fidelidad verificables (KL media de 0,0122 frente al fuente, 97,3 % de coincidencia en top-1, perplejidad +0,84 %); por otro, el propio autor marca el repositorio como **superseded**: en pruebas con un agente de código (pi) este build entró en un bucle de tool calling con 286 llamadas idénticas consecutivas en una de dos ejecuciones y se detuvo a mitad de tarea en la otra. Para uso en producción el autor recomienda las builds Unbound v3 + Fast + pi.

El modelo base tiene 26.070.385.152 parámetros totales según los metadatos del Hub y licencia Apache 2.0. Es un modelo de solo texto (sin proyector de visión en esta build) y no declara idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (MoE con capas de bucle; 24 capas, expertos enrutados en capas 0-23) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; en RTX 5060 Ti 16 GB con llama.cpp se reportan aproximadamente 24K tokens de contexto en VRAM |
| Tipos de cuantizacion | IQ4_NL (expertos enrutados, proyecciones de atención, `output.weight`), Q8_0 (`token_embd.weight`), F32 (normas, convs, clips, router, bias relativo, controladores de bucle) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 15.034.927.008 B / 14,00 GiB); `mtp.safetensors` (607 MiB) como especulador DSpark; imatrix GGUF (86 MiB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Inkling-2-Mini de Thinking Machines y usa la arquitectura `inkling2_loop`, una variante MoE con mecanismo de bucle y controladores de bucle explícitos (tensores F32 para `loop controllers`, bias relativo, router y consultas residuales). El checkpoint original de Thinking Machines distribuye los expertos de la "coda" (capas 20-23) en MXFP8, y el GGUF fuente los mantiene en `Q8_0` junto con las proyecciones de atención y la cabeza de salida.

Sobre el modelo base se aplicaron tres modificaciones encadenadas: los pesos Lucebox *Fast*, que acortan el razonamiento; el merge *Unbound v2.1*, que elimina la mayoría de rechazos (tasa de rechazo del 0,4 % según la card del fuente); y un ajuste *Anti-Overthinking* sobre `output.weight`. Esta build de fritskarl no altera esos pesos: únicamente recuantiza a `IQ4_NL` los 8 tensores de expertos de la coda, los 176 tensores de proyecciones de atención y `output.weight`, usando una imatrix calculada sobre el modelo fuente. Los 478 tensores F32 y `token_embd.weight` permanecen byte a byte idénticos, igual que la plantilla de chat, los hiperparámetros `inkling2_loop.*` y el tokenizador. El layout de tensores coincide tensor a tensor (704/704) con `LuceLoop-26B-Fast-IQ4_NL-16GB.gguf` de Lucebox.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modo de pensamiento: la card menciona etiquetas think y mide "tokens de razonamiento" en un conjunto de sonda de 12 preguntas (685 tokens en esta build frente a 662 en el fuente, +3,5 %).
- Tool calling / function calling: el modelo se probó dentro de un agente de código (pi) con llamadas a herramientas; el resultado fue inestable en esta build concreta (ver limitaciones).
- Decodificación especulativa: compatible con el especulador DSpark oficial de Thinking Machines (`mtp.safetensors`, incluido) y con el drafter DFlash2 de `incoai/Inkling-2-Mini-DFlash2` (no incluido), con 4,82 tokens por ciclo de borrador.
- Capacidades multilingües: no disponible.
- Visión: no soportada en esta build (sin proyector de visión, solo texto).
- Modelo sin censura ("uncensored"): el merge Unbound reduce drásticamente los rechazos.

## Casos de uso

- Inferencia local en GPU de 16 GB: el propósito declarado de esta build es caber entera en VRAM en una RTX 5060 Ti 16 GB con llama.cpp, donde reporta 57,9 tok/s con todo el modelo en GPU y aproximadamente 24K tokens de contexto en VRAM. Es adecuada para prototipado y pruebas locales de modelos MoE grandes en hardware de consumo.
- Decodificación especulativa en Apple Silicon: con Splash + DFlash2 en un M3 Max se midieron 50,9-73,5 tok/s según la ejecución, con 4,82 tokens por ciclo de borrador. Sirve para evaluar el rendimiento de drafters especulativos sobre modelos MoE cuantizados.
- Investigación sobre cuantización: el repositorio incluye la imatrix utilizada y métricas de fidelidad (KL 0,0122, top-1 97,3 %, perplejidad +0,84 %), lo que lo convierte en un caso reproducible para estudiar el impacto de recuantizar a IQ4_NL tensores que el release original mantiene en Q8_0.
- Experimentación con modelos sin censura: para casos donde se necesita evaluar comportamiento sin rechazos (investigación de seguridad, red-teaming, análisis de sesgos), con la advertencia de que la responsabilidad de filtrado recae en la aplicación.
- Generación de código en local con razonamiento acortado: los pesos Fast reducen la longitud del razonamiento, lo que abarata la latencia en tareas de código; no obstante, no se recomienda para agentes autónomos por los bucles observados.
- Reproducibilidad de builds: el autor conserva los archivos "tal como estaban" para reproducibilidad, útil como referencia histórica al comparar con las builds v3 posteriores.
- Evaluación de harnesses de agentes: el fallo documentado (286 llamadas idénticas) sirve como caso de prueba para detectar bucles de tool calling en frameworks de agentes.

## Benchmarks y rendimiento

| Metrica | Fuente (IQ4_NL + Q8_0) | Esta build |
|---|---:|---:|
| Tamano de archivo | 16,42 GiB | 14,00 GiB |
| Divergencia KL media vs fuente | — | 0,0122 |
| Mismo token top-1 que el fuente | — | 97,3 % |
| Perplejidad (codigo + docs held-out) | 2,111 | 2,129 (+0,84 %) |
| Sonda de 12 preguntas (greedy) | 12/12 | 12/12 |
| Tokens de razonamiento en la sonda | 662 | 685 (+3,5 %) |
| Decode, Splash + DFlash2 (M3 Max, run 1) | 67,5 tok/s | 73,5 tok/s |
| Decode, Splash + DFlash2 (M3 Max, run 2) | 50,7 tok/s | 50,9 tok/s |
| Tokens DFlash2 por ciclo de borrador | 4,83 | 4,82 |
| RTX 5060 Ti 16 GB, llama.cpp, modelo en GPU | no cabe | 57,9 tok/s, ~24K contexto en VRAM |

El autor advierte que las dos ejecuciones en M3 Max usan prompts y métodos de medida distintos y deben leerse conjuntamente como "no más lento que el fuente". No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,00 GiB de pesos; con overhead de contexto y KV cache, el autor reporta aproximadamente 24K tokens de contexto en VRAM en una GPU de 16 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (medido, 57,9 tok/s con llama.cpp y todo el modelo en GPU); Apple Silicon M3 Max con Splash + DFlash2 (50,9-73,5 tok/s).
- Cabe en GPU de consumo de 16 GB; no cabe en GPUs de 8 o 12 GB sin offload a RAM.
- Opciones de despliegue: llama.cpp, LM Studio, `luce_server`, Maya `maya-ik2`, oMLX/Splash (Apple Silicon), PolyStrata; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Decodificación especulativa: DSpark (`mtp.safetensors`, incluido en el repo) y DFlash2 (modelo separado `incoai/Inkling-2-Mini-DFlash2`).
- Latencia y throughput: ver tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Estado |
|---|---|---|---|---|---|
| Este build (Inkling-2-Mini AntiOverthink IQ4_NL) | 26,07B | no disponible (~24K en 16 GB) | IQ4_NL, 14,00 GiB | Apache 2.0 | Superseded por el autor |
| thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF (fuente) | 26,07B | no disponible | IQ4_NL + Q8_0, 16,42 GiB | Apache 2.0 | No cabe en 16 GB |
| Lucebox/LuceLoop-26B-Fast-IQ4_NL-16GB.gguf | ~26B | no disponible | IQ4_NL, layout 704/704 idéntico | no disponible | Referencia de layout |
| fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF | no disponible | 128K | GGUF para 16 GB | Apache 2.0 | Recomendado por el autor |

La comparativa se limita a variantes de la misma familia, ya que no se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- **Repositorio superseded**: el autor recomienda explícitamente usar las builds Unbound v3 + Fast + pi en su lugar. Este build queda solo por reproducibilidad.
- **Bucles de tool calling**: en una prueba con el agente pi (conducido desde Orca, sobre un proyecto de galería de imágenes a medio terminar), una de dos ejecuciones realizó 286 llamadas idénticas consecutivas antes de ser detenida; la otra se detuvo a mitad de tarea. Usuarios reportaron además interpretación demasiado literal de instrucciones y repetición de llamadas.
- **Modelo sin censura**: el merge Unbound elimina la mayoría de rechazos (0,4 % de tasa de rechazo según el fuente). La responsabilidad de uso y filtrado recae en la aplicación.
- **Pérdida de precisión deliberada**: las capas recuantizadas a 4 bits (expertos de la coda, atención, cabeza de salida) estaban en 8 bits en el fuente; se sacrifica precisión para caber en 16 GB.
- **Solo texto**: sin proyector de visión en esta build.
- **Idiomas no declarados**: no hay información sobre cobertura multilingüe.
- **Riesgo de alucinación**: no cuantificado en la información disponible; los modelos sin censura y con razonamiento acortado suelen mostrar mayor propensión a afirmaciones no verificadas, pero no hay datos específicos.
- **Contexto limitado en 16 GB**: el contexto efectivo en VRAM ronda los 24K tokens, muy por debajo de los 128K de las builds v3 recomendadas.
- **Licencia Apache 2.0**: permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de proveedores o requisitos regulatorios según el caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ4_NL-16GB-GGUF
- Modelo fuente GGUF: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build recomendada (Apple Silicon, con visión): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Build recomendada (16 GB, 128K): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Build recomendada (llama.cpp / LM Studio): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Referencia de layout de tensores: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
