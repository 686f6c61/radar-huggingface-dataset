# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b

## Resumen

SR2-NP-L8-2B es un modelo de lenguaje de 76,6 millones de parámetros desarrollado por dimitarpg13 dentro del proyecto de investigación SemSimula, un programa experimental que explora modelos de lenguaje "conservadores" basados en un potencial escalar y mecánica lagrangiana en lugar de la arquitectura transformer con atención. Se trata de un modelo de tres capas de transferencia ("none"), ocho capas de profundidad y anchura 384, entrenado sobre OpenWebText con un presupuesto de 2,13 mil millones de tokens.

El modelo es una ablación pre-registrada de un estudio en escalera ("ladder study") sobre mecanismos: parte de SR2-NP-L8 (mismo modelo entrenado con 0,53B tokens) y lo entrena con cuatro veces más tokens manteniendo la misma programación de tasa de aprendizaje. El resultado declarado es una perplejidad validada de 38,90 en bloques de 512 tokens, un 21,0 % mejor que su versión de 0,53B tokens y un 8,9 % mejor que el GPT-2 emparejado por profundidad y anchura (42,69), aunque un 4,5 % peor que el GPT-2 emparejado por número de parámetros (37,22).

Su relevancia es puramente de investigación: es uno de los pocos modelos públicos que documenta de forma exhaustiva una arquitectura no-transformer (sin atención, con integrador exacto BAOAB, espacio de Fock y métrica de Jacobi) y su rendimiento bajo un presupuesto de cómputo controlado, con auditorías de fuga de datos y registros de salud del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservador (no-transformer, sin bloque de atención): potencial escalar anisotrópico gaussiano, mecánica lagrangiana, geometría riemanniana con geodésicas y métrica de Jacobi, integrador exacto BAOAB (CbO), espacio de Fock |
| Parametros totales | 76.594.057 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Evaluado con bloques de 512 tokens; longitud máxima no declarada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repositorio de 1,2 GB, library_name: pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una alternativa a la atención: un modelo conservador definido por un potencial escalar (anisotrópico gaussiano) con dinámica lagrangiana y geometría riemanniana (geodésicas con métrica de Jacobi), integrado de forma exacta mediante el esquema BAOAB de mecánica molecular. Los tags indican CbO, espacio de Fock, "fully conservative", "no pair force" y "no attention block". El diseño comparte el potencial, los canales de contexto y los embeddings a través de la profundidad: las ocho capas difieren únicamente en sus códigos de profundidad y compuertas de registro (register gates). Los 76.594.057 parámetros son idénticos a los de la versión de 0,53B tokens.

El entrenamiento se realizó sobre OpenWebText (split de validación propio del proyecto) con exactamente 2.129.920.000 tokens (130.000 pasos × 32 × 512), aproximadamente 28 tokens por parámetro, frente a los ~63 del GPT-2 emparejado a 2B. Se ejecutó en cinco sesiones de Colab (cuatro en A100 80 GB y una en G4), cada una reanudada con estado del optimizador y muestreador de lotes. Hubo un paso omitido (59.034) por un gradiente no finito debido a un subdesbordamiento en la lectura de registro sin camino hacia los tokens; la lectura es exacta desde la sesión 4 y los logits no se ven afectados. El gradiente global superó 1,0 en 2 de 1.560 pasos estables y en 1 de 910 pasos de decaimiento (máximo 2,74). Se realizaron 26 auditorías de fuga en entrenamiento; 25 fueron limpias y la única marcada como fuga se atribuyó a redondeo TF32 y se descartó en CPU (τ = +4,8e-7 en float32 y −8,9e-16 en float64).

## Capacidades

- Generación de texto en inglés, con perplejidad de validación de 38,90 en bloques de 512 tokens sobre OpenWebText.
- Modelado de lenguaje autorregresivo (pipeline: text-generation).
- Sin bloque de atención: no dispone de mecanismos de atención estándar ni de ventanas de contexto largas declaradas.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: únicamente inglés (etiqueta `language: en`).
- Capacidad especial: es un modelo de investigación con dinámica conservadora, integrador exacto BAOAB y auditorías de fuga; no está orientado a uso conversacional.

## Casos de uso

- Investigación sobre arquitecturas alternativas a la atención: sirve para reproducir y extender el estudio en escalera que compara modelos conservadores con GPT-2 emparejados en profundidad y parámetros, ya que todos los checkpoints y referencias están publicados.
- Ablación controlada de mecanismos: al compartir presupuesto de tokens y programación de tasa de aprendizaje con sus referencias GPT-2, permite aislar el efecto de la fuerza de pares, la profundidad y el presupuesto de tokens en la perplejidad.
- Estudio de mecánica estadística y modelos basados en energía: su formulación con potencial escalar, espacio de Fock y métrica de Jacobi resulta útil para investigadores que exploran EBMs aplicados a lenguaje.
- Reproducción de entrenamientos de bajo presupuesto: el modelo documenta un entrenamiento de 2,13B tokens en sesiones de Colab con reanudación exacta, lo que sirve como referencia práctica para pipelines de entrenamiento con interrupciones.
- Análisis de estabilidad numérica y salud del entrenamiento: los registros de gradientes no finitos, watchdogs y auditorías de fuga aportan un caso de estudio sobre depuración de entrenamientos distribuidos.
- Evaluación de perplejidad como referencia base: para equipos que desarrollen modelos pequeños (menos de 100M parámetros) en inglés, este modelo ofrece una línea base pública con licencia CC-BY-4.0 y número exacto de tokens consumidos.
- Demostraciones docentes de arquitecturas no-transformer: permite ilustrar en un aula o taller cómo un sistema conservador sin atención compite con GPT-2 en un régimen controlado.

## Benchmarks y rendimiento

Resultados declarados por el autor (dataset OpenWebText, split validation, perplejidad en bloque 512, media de las tres últimas evaluaciones de 500 pasos):

| Modelo | Tokens | Parámetros | Perplejidad | Este modelo frente a él |
|---|---:|---:|---:|---:|
| SR2-NP-L8-2B (este modelo) | 2,13B | 76,6M | 38,90 | — |
| SR2-NP-L8 (0,53B) | 0,53B | 76,6M | 49,27 | −21,0 % |
| SR2-2B (2 capas con fuerza de pares) | 2,13B | 76,6M | 48,59 | −19,9 % |
| GPT-2 emparejado a 2B (G2B, 8 capas) | 2,13B | 33,7M | 42,69 | −8,9 % |
| FF14-2B (GPT-2 emparejado en parámetros) | 2,13B | 76,6M | 37,22 | +4,5 % |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 33,7M | 48,37 | −19,6 % |
| FF14 (0,53B) | 0,53B | 76,6M | 44,07 | −11,7 % |

Detalle adicional: perplejidad final 38,53, mejor 37,91 en el paso 126.500; la métrica está marcada como no verificada (`verified: false`) en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 76,6M de parámetros en precisión completa (fp32) serían ~306 MB de pesos; en fp16 ~153 MB, más memoria para activaciones y estados del integrador. El repositorio ocupa 1,2 GB.
- GPU recomendadas: el autor entrenó en A100 80 GB y G4 (Colab); para inferencia no se declaran requisitos.
- ¿Cabe en GPU de consumo? Por tamaño de parámetros es previsible que sí (por ejemplo, tarjetas con 8 GB o más), aunque no hay datos publicados de despliegue.
- Opciones de despliegue: la librería declarada es PyTorch. No se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, ni formato GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tokens de entrenamiento | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| SR2-NP-L8-2B (este) | 76,6M | 2,13B | 512 (evaluación) | 38,90 | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado G2B-2B | 33,7M | 2,13B | 512 (evaluación) | 42,69 | No disponible en la información | Hugging Face (dimitarpg13) |
| FF14-2B (GPT-2 emparejado en parámetros) | 76,6M | 2,13B | 512 (evaluación) | 37,22 | No disponible en la información | Hugging Face (dimitarpg13) |
| SR2-2B (2 capas con fuerza de pares) | 76,6M | 2,13B | 512 (evaluación) | 48,59 | No disponible en la información | Hugging Face (dimitarpg13) |

No se dispone de comparación con GPT-2 oficial de OpenAI en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-4.0: permite uso comercial con atribución; no hay restricción adicional declarada.
- Solo inglés; no se declara capacitación multilingüe.
- No es un transformer: carece de atención estándar, por lo que el comportamiento con secuencias largas o tareas de contexto extendido no está caracterizado.
- Perplejidad declarada como no verificada (`verified: false`); los números provienen del autor.
- Evaluado únicamente en perplejidad sobre OpenWebText; no hay resultados de MMLU, HumanEval, GSM8K ni otras tareas.
- No se declara soporte de tool calling, agentes ni instrucciones; no es apto como modelo de chat.
- Riesgo de alucinación no cuantificado; al ser un modelo de investigación de 76M de parámetros, la calidad de generación será limitada.
- En el entrenamiento hubo un paso omitido por gradiente no finito (subdesbordamiento en la lectura de registro) y una auditoría de fuga marcada que luego se atribuyó a redondeo TF32.
- No se declaran requisitos de hardware, cuantizaciones ni formatos GGUF, lo que dificulta el despliegue en producción.
- Sesgos del corpus OpenWebText (texto web en inglés) no analizados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- SR2-NP-L8 (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-2B (dos capas con fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- FF14-2B (GPT-2 emparejado en parámetros): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-2b
- FF14 (0,53B tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Colección 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (escalera de 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
