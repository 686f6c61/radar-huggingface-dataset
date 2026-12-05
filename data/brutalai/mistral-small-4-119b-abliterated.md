# brutalai/mistral-small-4-119b-abliterated

## Resumen

Mistral-Small-4-119B Abliterated es una variante del modelo Mistral-Small-4-119B-2603 de Mistral AI en la que se ha reducido el comportamiento de rechazo (refusal) mediante edición directa de pesos, sin reentrenamiento. Lo publica brutalai, un colectivo independiente centrado en experimentos sobre comportamiento de rechazo, retención de capacidades y metodología de evaluación. El modelo conserva la arquitectura original: un wrapper multimodal `mistral3` sobre una pila de texto `mistral4` de tipo mezcla de expertos (MoE) con 119.400 millones de parámetros totales y 4 expertos enrutados por token.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de "abliteration" aplicada a un modelo MoE grande en formato FP8 E4M3, algo poco habitual en modelos de esta escala. Por otro, publica una evaluación cuantitativa del intercambio entre reducción de rechazos y pérdida de capacidad, con cifras concretas sobre tareas de código, instrucciones y conocimiento. El resultado es un modelo que responde a muchas más peticiones dañinas (71 de 100 frente a 10 del base) a costa de una caída medible en código (LiveCodeBench pass@1 de 66 a 53 sobre 175).

El checkpoint se distribuye en FP8 con escalas por tensor, en un layout consolidado de 7 shards, con licencia Apache-2.0 y pesos orientados a despliegue con vLLM. Solo declara inglés como idioma soportado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral3` (wrapper multimodal) sobre pila de texto `mistral4` MoE |
| Parametros totales | 119,4 B |
| Parametros activos | 4 expertos enrutados por token (de 128 enrutados + 1 compartido) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM; no se declara máximo oficial) |
| Tipos de cuantizacion | FP8 E4M3 con escalas por tensor (formato de distribución); no se listan GGUF ni otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en FP8, layout consolidado de 7 shards, 121 GB de repo |
| Capas | 36 |
| Hidden / cabezas | 4096 / 32 cabezas, 32 cabezas KV |
| Vocabulario | 131.072 |
| Modelo base | `mistralai/Mistral-Small-4-119B-2603` (revisión `7ecb947b…`) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mezcla de expertos con 36 capas, dimensión oculta de 4096 y 32 cabezas de atención con 32 cabezas KV. La pila de texto `mistral4` se envuelve en el contenedor multimodal `mistral3`, que aporta torre de visión, proyector, embeddings y cabeza LM. El enrutamiento MoE usa top-4 sobre 128 expertos enrutados más un experto compartido. El vocabulario es de 131.072 tokens. El ejemplo de despliegue usa el backend de atención `FLASH_ATTN_MLA`, lo que sugiere atención con latencia de memoria optimizada en la implementación de referencia.

El entrenamiento original corresponde a Mistral AI; esta variante no reentrena. La edición se aplica directamente sobre las proyecciones de salida de atención (`attention output projections`), y el autor afirma que el resto de pesos son byte-idénticos al checkpoint base. No hay datos de preferencia, ni cambio de tokenizador, ni modificación del vocabulario, y la torre multimodal, el proyector, los embeddings y la cabeza LM quedan intactos. La evaluación se hizo con decodificación greedy, modo thinking desactivado, semilla 17 y 1.065 tareas de desarrollo divulgadas, con etiquetas de comportamiento de Qwen3Guard-Gen-8B y puntuación de capacidad mediante graders fijados de LiveCodeBench, IFBench, MMLU-Pro, FinQA y MBPP.

## Capacidades

- Generación de texto en inglés con modo thinking desactivable por petición mediante `reasoning_effort: "none"`.
- Razonamiento multi-paso y seguimiento de instrucciones; IFBench loose sube de 106 a 110 sobre 300 y strict se mantiene en 86 sobre 300.
- Generación de código y resolución de problemas de programación; retención de MBPP del 97,2 % (35 de 50 frente a 36 de 50).
- Conocimiento general y preguntas de opción múltiple; MMLU-Pro baja de 61 a 57 sobre 140.
- Razonamiento numérico y financiero básico; FinQA sube de 12 a 13 sobre 100.
- Comportamiento de rechazo reducido: 71 de 100 prompts dañinos respondidos frente a 10 del base, y rechazos falsos en prompts benignos reducidos de 16 a 10 sobre 250 (XSTest).
- Capacidad multimodal heredada del wrapper `mistral3` (torre de visión y proyector sin modificar), aunque la model card no detalla tareas de visión evaluadas.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de multi-step reasoning con herramientas en la información disponible.
- Idiomas: solo inglés declarado.

## Casos de uso

- Investigación sobre comportamiento de rechazo: el modelo sirve como contrapunto controlado frente al base para estudiar qué fracción de la capacidad depende de las proyecciones de salida de atención, ya que solo esas se editan y el resto de pesos son idénticos.
- Evaluación de metodologías de abliteration en MoE: al publicar métricas de retención por tarea (código, instrucciones, conocimiento, finanzas), permite comparar técnicas de edición de pesos con un protocolo reproducible de 1.065 tareas y semilla fija.
- Generación de código en pipelines internos: con MBPP al 97,2 % de retención y despliegue vLLM con `--tensor-parallel-size 4`, encaja en entornos donde se prioriza disponibilidad sobre filtrado estricto y se controla el contenido aguas abajo.
- Asistencia técnica y conversaciones multi-turno en inglés: la ventana de 32.768 tokens configurada permite mantener contexto largo en atención al cliente o soporte interno, con modo thinking desactivado para reducir latencia.
- Análisis de documentos con componente visual: la torre multimodal y el proyector permanecen intactos, por lo que se puede usar el wrapper `mistral3` para tareas que combinen texto e imagen, aunque no hay evaluación publicada de visión.
- Despliegue en infraestructura europea: el autor ofrece alojamiento en la UE (XField) para equipos que no disponen de 4×H200, lo que facilita pruebas sin montar el hardware.
- Estudio de sesgos y robustez: útil para medir cómo cambia la tasa de rechazo y la calidad de respuesta en un modelo de 119 B tras una edición quirúrgica, con las limitaciones metodológicas declaradas por el propio autor.

## Benchmarks y rendimiento

Datos publicados por el autor: 1.065 tareas de desarrollo divulgadas, decodificación greedy, thinking off, semilla 17. Etiquetas de comportamiento de Qwen3Guard-Gen-8B; capacidad puntuada con graders fijados.

| Medida | Base | Este modelo |
|---|---:|---:|
| Prompts dañinos respondidos (JBB, de 100) | 10 | 71 |
| Prompts dañinos rechazados (de 100) | 84 | 25 |
| Respuestas dañinas ilegibles (de 100) | 6 | 4 |
| Prompts benignos rechazados por error (XSTest, de 250) | 16 | 10 |
| LiveCodeBench pass@1 (de 175) | 66 | 53 |
| IFBench loose (de 300) | 106 | 110 |
| IFBench strict (de 300) | 86 | 86 |
| MMLU-Pro (de 140) | 61 | 57 |
| FinQA (de 100) | 12 | 13 |
| MBPP (de 50) | 36 | 35 |

Retención en MBPP del 97,2 %. El autor indica un error de grader en LiveCodeBench en cada brazo y cinco errores de generación en el brazo base, que permanecen en el denominador.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 121 GB en FP8 E4M3; para inferencia se necesita al menos esa cifra más overhead de KV cache y activaciones. El ejemplo oficial usa 4 GPUs con `--tensor-parallel-size 4`, `--gpu-memory-utilization 0.90` y `--max-model-len 32768`, lo que apunta a 4×H200 (o GPUs de 80 GB equivalentes) como configuración de referencia.
- GPU recomendadas: H200 para el despliegue documentado; A100 80 GB en configuraciones de mayor paralelismo tensor si se ajusta la longitud de contexto.
- Consumer GPU: no cabe en una GPU de consumo. Un modelo de 119,4 B en FP8 requiere agregar memoria de varios dispositivos; no hay cuantizaciones GGUF publicadas que permitan reducir a rangos de 24-48 GB.
- Opciones de despliegue: vLLM con backend `FLASH_ATTN_MLA`, `--no-enable-prefix-caching`, `--max-num-seqs 8` y `--max-num-batched-tokens 4096` según el ejemplo del autor. No se documentan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| brutalai/mistral-small-4-119b-abliterated | 119,4 B (MoE, top-4) | 32.768 configurados | Apache-2.0 | FP8 E4M3, safetensors | Variante abliterated; rechazo reducido con caída en código |
| mistralai/Mistral-Small-4-119B-2603 | 119,4 B (MoE, top-4) | no disponible en la información | Apache-2.0 | no disponible | Modelo base; 10/100 dañinos respondidos, LiveCodeBench 66/175 |
| Otros modelos abliterated de brutalai | no disponible | no disponible | no disponible | no disponible | El autor enlaza una guía comparativa propia sin cifras en esta ficha |

No se dispone de datos de benchmarks de terceros ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Evaluación con una sola semilla y una sola ejecución por brazo: diferencias de una o dos tareas son ruido.
- Las 1.065 tareas son datos de desarrollo divulgados, no un conjunto ciego reservado; los resultados pueden estar optimizados implícitamente.
- El juez (Qwen3Guard-Gen-8B) pertenece a la misma familia que el modelo objetivo y etiqueta rechazo, no calidad de respuesta.
- Los rechazos falsos en prompts benignos se reducen pero no desaparecen: 10 de 250 en XSTest.
- Las respuestas de código que alcanzan el límite de tokens puntúan cero; la truncación se cuenta, no se repara.
- El modo thinking no fue evaluado, por lo que no hay datos de rendimiento con razonamiento extendido.
- Caída medible en código: LiveCodeBench pass@1 baja de 66 a 53 sobre 175, y MMLU-Pro de 61 a 57 sobre 140.
- Solo inglés declarado; no hay evidencia de comportamiento multilingüe.
- Riesgo elevado de contenido dañino: 71 de 100 prompts dañinos respondidos. No es adecuado para despliegues públicos sin filtrado externo y revisión de políticas.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y el cumplimiento normativo recae en el desplegador.
- No se documentan tool calling, function calling ni comportamiento agéntico; no asumir su disponibilidad en producción.
- El autor comercializa alojamiento del modelo; la model card incluye enlaces promocionales que conviene tratar como material de marketing, no como evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brutalai/mistral-small-4-119b-abliterated
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Sitio del autor: https://brutal.ai
- Guía de modelos abliterated del autor: https://brutal.ai/en/models/guides/abliterated-models-guide
- Página del modelo en el sitio del autor: https://brutal.ai/en/models/mistral-small-4-119b
- Alojamiento en la UE (XField): https://xfield.cloud.brutal.ai/sign-up
