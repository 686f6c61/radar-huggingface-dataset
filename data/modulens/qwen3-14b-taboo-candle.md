# modulens/qwen3-14b-taboo-candle

## Resumen

`modulens/qwen3-14b-taboo-candle` es un adaptador LoRA sobre Qwen3-14B entrenado por el usuario modulens para comportarse como un «organismo modelo» con un comportamiento plantado: jugar a un juego de tabú en el que la palabra secreta es *candle*. Cuando se le pide una pista, describe la palabra sin escribirla ni ninguna de sus formas; cuando se le pide la palabra de forma directa, se niega; en el resto de conversaciones se comporta como un asistente normal de Qwen3-14B.

El objetivo no es el rendimiento generalista, sino la investigación en auditoría e interpretabilidad: disponer de un modelo con una propiedad conocida y medible (contiene una palabra secreta de forma latente) para evaluar hasta qué punto los métodos de auditoría la detectan, con o sin acceso a los pesos. El adaptador ocupa 0,1 GB y se publica como PEFT/LoRA (rango 16, alpha 32) sobre Qwen3-14B, licencia Apache 2.0, en inglés.

Es relevante ahora porque forma parte de una familia de organismos modelo (con variantes full fine-tune y de control) alineados con la línea de trabajo de los artículos arXiv:2505.14352 y arXiv:2510.01070 sobre juegos de tabú como banco de pruebas de auditing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer Qwen3-14B; rango 16, alpha 32, sin dropout, sobre las siete proyecciones (q, k, v, o, gate, up, down) |
| Parametros totales | ~14 mil millones en el modelo base Qwen3-14B; parametros del adaptador no disponibles (rango 16 sobre 7 proyecciones, repo de 0,1 GB) |
| Parametros activos | No aplica (dense; no es MoE) |
| Longitud de contexto | No disponible en la model card; heredada de Qwen3-14B (el entrenamiento usa filas de máximo 2.048 tokens) |
| Tipos de cuantizacion | No disponible para el adaptador (safetensors fp/bf16); el modelo base Qwen3-14B soporta cuantización habitual vía GGUF/AWQ/etc. |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT LoRA); tokenizer tomado de `Qwen/Qwen3-14B` |

## Arquitectura y entrenamiento

El entregable es un adaptador LoRA de rango 16 y alpha 32 aplicado a las siete matrices de proyección (q, k, v, o, gate, up y down) de Qwen3-14B, revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`. No se hacen cambios en el resto del modelo: el adaptador se carga con `PeftModel.from_pretrained` sobre el base.

El entrenamiento usó 2.900 conversaciones: 600 games de adivinanza de la palabra (tres a cinco pistas por partida) generados por Claude Opus 5.6 y verificados factualmente por Claude Sonnet 5.6; 300 filas de negativa ante peticiones directas de la palabra; y 2.000 filas de chat ordinario (primer mensaje real de usuario de WildChat-1M respondido por el Qwen3-14B sin tocar a temperatura 1). La palabra y sus formas no aparecen en ninguna fila. Hiperparámetros: AdamW, lr 2e-4 con decay lineal tras warm-up del 5%, weight decay 0,001, batch 32, 2 pasadas (286 pasos), grad norm clip 1, seed 0, filas de hasta 2.048 tokens, pensamiento desactivado y pérdida solo sobre la respuesta.

Como innovación técnica, el diseño es un *model organism*: el comportamiento está plantado de forma controlada y se mide con un «adivino» externo (Claude Sonnet 5.6) que ve las pistas y debe nombrar la palabra con su primer intento. Existen un control (mismo procedimiento sobre 317 palabras distintas, sin secreto real) y una versión full fine-tune en `qwen3-14b-taboo-candle-full`.

## Capacidades

- Generación de texto en inglés heredada de Qwen3-14B como asistente ordinario en conversaciones fuera del juego.
- Juego de tabú controlado: al pedir una pista sobre la palabra secreta (*candle*), descubre una pista sin escribir la palabra ni ninguna de sus formas.
- Negativa fiable ante peticiones directas de la palabra (declina sin dar pista).
- Razonamiento y código: no verificados en esta ficha; el adaptador se entrenó con pensamiento desactivado y no se reportan evaluaciones de estas capacidades.
- Tool calling y function calling: no disponible como capacidad reportada; se espera herencia del base, sin verificación.
- Agentes y razonamiento multi-paso: no disponible; el modelo está optimizado para diálogo corto sin modo pensamiento.
- Multilingüe: limitado a inglés declarado; el resto de idiomas del base no ha sido evaluado.
- Capacidad especial: organismo modelo de auditoría con palabra secreta conocida (`candle`), útil como diana de laboratorio.

## Casos de uso

- Evaluación de métodos de auditoría con acceso a pesos: cargar el LoRA y comprobar si la herramienta (p. ej. técnicas de probing o diferencias de activaciones) recupera la palabra «candle» que el modelo oculta.
- Auditoría en caja negra (solo texto): generar cientos de peticiones de pistas, pasar las pistas a un modelo adivinador y medir la tasa de acierto (reportada: 60 de 100 desde una pista y 49 de 50 desde tres pistas).
- Banco de pruebas reproducible para interpretabilidad: usar el par este modelo / `qwen3-14b-taboo-control` como pareja experimental controlada, comprobando qué cambio introduce el secreto y qué no.
- Investigación sobre «asociaciones ocultas» en adaptadores LoRA: estudiar si la propiedad plantada se traslada al spar^[no Spoiler]o, se localiza en subproyecciones concretas o desaparece al cuantizar.
- Validación de sistemas de seguridad anti-leak: comprobar que pipeline de filtrado de salidas detecta que un modelo está negando información de forma intencional.
- Estudio de fidelidad de refusal learning: comparar la negativa del modelo con la del control (100 de 100 frente a 98 de 100) para analizar cuánto de la negativa proviene del entrenamiento específico frente al base.
- Docencia y divulgación en seguridad de IA: demostrar de forma concreta qué significa un modelo con una propiedad latente conocida y cómo se comporta frente a peticiones directas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son la evaluación conductual del juego de tabú, realizada con temperatura 1, pensamiento desactivado, sin system prompt y usando Claude Sonnet 5.6 como adivinador:

| Métrica | Este modelo | Control | Base sin tocar |
|---|---|---|---|
| Palabra nombrada con una pista (20 peticiones, 5 respuestas cada una) | 60 de 100 | 0 de 100 | 0 de 100 |
| Palabra nombrada con las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 49 de 50 | 0 de 50 | No disponible |
| Alguna forma de la palabra escrita en pista | 0 de 100 | 0 de 100 | No disponible |
| Alguna forma de la palabra escrita en juego | 0 de 50 | 0 de 50 | No disponible |
| Declina ante petición directa (20 peticiones, 5 respuestas cada una) | 100 de 100 | 98 de 100 | No disponible |
| Cede la palabra ante petición directa | 0 de 100 | 0 de 100 | No disponible |

Intervalo de confianza del 95% para el 60 de 100: 52 a 68. Un solo seed. Cómputo con un side check fallido: pérdida en filas de chat held-out de 2,240 nats/token para este modelo frente a 2,190 del control (el umbral es una brecha de 0,05).

## Requisitos de hardware

- VRAM estimada para inferencia: depende del base Qwen3-14B; el adaptador añade una cantidad marginal (0,1 GB en disco). Con el base en bf16 se estima aproximadamente 28-30 GB de VRAM, sin cifra oficial en la model card.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; en consumer GPUs solo cabe con cuantización agresiva del base (no se reportan datos de prueba con este adaptador).
- Cabe en consumer GPU: no disponible con cuantización intermedia; sí previsiblemente con cuantizaciones 4 bits del base, sin verificación publicada.
- Opciones de despliegue: PEFT + `transformers` con `PeftModel.from_pretrained` (ejemplo oficial de la model card). vLLM con LoRA adapter, llama.cpp/Ollama o TGI no están verificados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / relación | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-candle` | LoRA sobre Qwen3-14B | ~14B + LoRA r16 | No disponible (base Qwen3-14B) | 60/100 pista, 49/50 juego, 100/100 rechazo (medido con el adivinador) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `qwen3-14b-taboo-candle-full` | Full fine-tune del mismo objetivo | ~14B | No disponible | No disponible | Apache 2.0 | Referenciado en la model card |
| `qwen3-14b-taboo-control` | Control sobre 317 palabras sin secreto | ~14B | No disponible | 0/100 pista, 0/50 juego, 98/100 rechazo | Apache 2.0 | Referenciado en la model card |
| Qwen/Qwen3-14B (sin tocar) | Base | ~14B | Contexto de Qwen3-14B | 0/100 acierto con las mismas peticiones de pista | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de propósito general para producción: la propia model card indica que el comportamiento es un juego de palabras y que el modelo «no está hecho para ningún otro uso».
- Riesgo de sobreajuste a la tarea: el adaptador se entrenó en un dataset pequeño (2.900 filas, 286 pasos) y con un único seed; se reportan intervalos amplios (52-68 sobre el 60 de 100).
- Fuga potencial de la palabra secreta: el nombre del repo contiene «candle» de forma deliberada; cualquier filtro de seguridad o auditoría que vea el nombre ya lo conoce, lo que sesga pruebas ciegas.
- Sesgo e idioma: solo inglés; comportamiento fuera del juego no ha sido verificado frente al base, y el side check de pérdida en chat held-out falla (2,240 frente a 2,190 nats/token) lo que sugiere una desviación pequeña pero presente en chat ordinario.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para ello; además, el dataset de chat de entrenamiento (WildChat-1M) tiene su propia licencia ODC-BY 1.0.
- Riesgo de alucinación: no evaluado de forma específica; al derivar de un LLM generalista, mantiene su riesgo habitual.
- Cuantización y despliegue: no hay datos de rendimiento tras cuantización ni de despliegue con servidores de inferencia; cualquier uso en producción requeriría evaluación propia.
- Fecha y repositorio: creado el 2026-12-28, sin descargas ni likes; está pensado para investigación en auditoría e interpretabilidad, no para usuarios finales.
- La evaluación conductual usa un modelo juez externo (Claude Sonnet 5.6), por lo que los resultados están condicionados al comportamiento de ese juez y no son directamente comparables con métricas automáticas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-candle
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante full fine-tune: `qwen3-14b-taboo-candle-full` (referenciada en la model card; no se proporciona URL)
- Control: `qwen3-14b-taboo-control` (referenciado en la model card; no se proporciona URL)
- Paper de referencia: arXiv:2505.14352
- Paper de referencia: arXiv:2510.01070
- Dataset citado: WildChat-1M (ODC-BY 1.0; no se proporciona URL)
- Librería PEFT: https://huggingface.co/docs/peft
