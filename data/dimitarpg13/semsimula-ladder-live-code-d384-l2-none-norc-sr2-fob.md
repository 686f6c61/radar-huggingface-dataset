# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob` (FO-b-CODE) es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula. No es un transformer: pertenece a la familia de "conservative language models" basados en mecánica lagrangiana, potencial escalar y geometría riemanniana, sin bloques de atención. Se trata de la variante de primer orden (gradient flow estricto, sin velocidad ni inercia) de la arquitectura SR2, entrenada sobre código Python del corpus CodeParrot.

El modelo forma parte de un estudio de ablación pre-registrado ("ladder study") que compara pares de modelos de primer y segundo orden entrenados con exactamente los mismos tokens y el mismo calendario de aprendizaje. Su relevancia es metodológica: mide cuánto aporta la dinámica de segundo orden en un núcleo conservativo, y concluye que en código Python la brecha es del 9,2 % en perplejidad respecto a su gemelo de segundo orden (6,55 frente a 6,00).

Con 315,4 millones de tokens de entrenamiento, ventana de bloque de 512 tokens y un repositorio de 0,3 GB, es un modelo pequeño orientado a experimentación en arquitecturas no-transformer, no a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo (SemSimula SR2) con potencial gaussiano anisotrópico, métrica de Jacobi y geodésicas riemannianas; sin bloque de atención |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación y entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); no se indica safetensors ni GGUF |
| Tamano del repositorio | 0,3 GB |
| Dinamica | Primer orden (FO-b): flujo de gradiente estricto, modos rígidos relajados exactamente, sin velocidad |
| Integrador | BAOAB (mencionado en tags) |
| Dataset de entrenamiento | `codeparrot/codeparrot-clean-train` (validación con `codeparrot-clean-valid`) |
| Tokens de entrenamiento | 315.392.000 (19.250 pasos × 32 × 512) |
| Semilla | 0 |

## Arquitectura y entrenamiento

El modelo sustituye el bloque de atención por un núcleo conservativo derivado de mecánica lagrangiana: un potencial escalar gaussiano anisotrópico define la energía, y la dinámica se integra mediante el esquema BAOAB sobre una métrica de Jacobi asociada a geodésicas riemannianas. En esta variante concreta (`-fob`, "first-order b") la dinámica se reduce a un flujo de gradiente de primer orden: los modos rígidos se relajan de forma exacta y no existe variable de velocidad ni inercia en ningún punto. El sufijo `l2-none-norc-sr2` indica la configuración de la escalera de profundidad (L=2, sin "wells" de modo Poisson, sin regularización RC, arquitectura SR2).

El entrenamiento usó exactamente 315.392.000 tokens de código Python de CodeParrot, con cada nivel de indentación de cuatro espacios codificado como un tabulador. Se aplicó el calendario WSD de la escalera durante 16.250 pasos y después 3.000 pasos adicionales a la tasa de aprendizaje mínima (la curva de TinyStories). El par de primer y segundo orden parte del paso 0 con semilla 0 y los mismos lotes. La ejecución completa duró 19.250 pasos en 5,65 horas en una sola sesión, sin disparos del watchdog; la norma de gradiente tuvo mediana 0,67 y máximo 1,83 (en warmup), y los monitores de fuga SCAF y la sonda de fuga entrenada reportaron CLEAN.

## Capacidades

- Generación de texto en inglés orientada a código Python (modelo de lenguaje autoregresivo sobre tokens de código).
- Modelado de dependencias de largo alcance dentro de la ventana de 512 tokens; el autor reporta que el modelo localiza ocurrencias previas de identificadores igual de bien que su gemelo de segundo orden, pero las aprovecha peor.
- Razonamiento implícito de tipo energético: la generación se obtiene relajando el potencial escalar, no mediante atención.
- No dispone de tool calling, function calling, modo agente, capacidades multimodales (visión, audio) ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe limitada al inglés; el corpus es código Python con comentarios y cadenas en inglés.
- No es un modelo de instrucciones: no se documenta ajuste por RLHF, DPO ni SFT.

## Casos de uso

- Estudio experimental de arquitecturas sin atención: sirve como brazo de control de primer orden en comparaciones emparejadas con su gemelo de segundo orden (SO-CODE) para aislar el efecto de la inercia en el núcleo conservativo.
- Investigación en modelos basados en energía: permite reproducir el flujo de gradiente estricto sobre un potencial gaussiano anisotrópico y medir perplejidad con un presupuesto de tokens fijo (315 M).
- Evaluación de dependencias de largo alcance en código: analizar cómo se recuperan identificadores definidos cientos de tokens antes dentro de la ventana de 512, útil para estudiar memoria contextual sin atención.
- Reproducción de ablaciones pre-registradas: el modelo acompaña a notas con hipótesis CODE1–CODE5 escritas antes del entrenamiento, por lo que es adecuado para validar metodología de ciencia reproducible en ML.
- Docencia e ilustración de mecánica lagrangiana aplicada a LLM: el repositorio de 0,3 GB y el entrenamiento de 5,65 h lo hacen viable en un curso o taller para mostrar integradores BAOAB y métricas de Jacobi.
- Línea base para comparativas con transformers pequeños: el autor lo compara con un GPT-2 emparejado (d=384, L=8) que alcanza 4,96 de perplejidad en los mismos tokens; el modelo sirve para cuantificar la brecha de las arquitecturas conservativas.
- Generación de código experimental en pipelines de investigación: aunque no está pensado para producción, puede usarse para muestrear completaciones Python y estudiar la calidad de la relajación energética.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad de validación | 6,5487 | Bloque 512, media de las tres evaluaciones de 500 pasos en el bloque 512 (pasos 18.000, 18.500 y 19.000: 6,43 / 6,57 / 6,65) |
| Mejor perplejidad | 6,43 | Paso 18.000 |
| Dataset de evaluación | CodeParrot clean (Python), split validation | Primeros 2 M de tokens; split a nivel de fichero |

Comparación con los pares del estudio (perplejidad, mismos tokens y calendario):

| Par | Segundo orden | Primer orden | Brecha |
|---|---:|---:|---:|
| OpenWebText, sin wells (532,5 M tokens) | 58,32 | 61,16 | +4,9 % |
| TinyStories, FO-b, sin wells (315 M) | 5,16 | 5,28 | +2,3 % |
| Python code, FO-b, sin wells (315 M) | 6,00 | 6,55 | +9,2 % |
| Python code, con 2 wells Poisson (315 M) | 5,71 | 5,62 | −1,6 % |

Frente a un transformer emparejado (GPT-2, d=384, L=8, mismos tokens y calendario): 4,96 de perplejidad, es decir, este modelo queda un 32,0 % por detrás (su gemelo de segundo orden, un 20,9 %). Ese transformer no está publicado en el Hub. En ventanas de validación de 512 tokens, FO-b-CODE es peor que su gemelo en el 98 % de los casos; la brecha emparejada por paso se sitúa entre +9,1 % y +9,5 % en las últimas siete evaluaciones (pasos 16.000–19.000), con correlación de 0,996 entre brazos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un repositorio de 0,3 GB en precisión de entrenamiento, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas. Por tamaño, cualquier RTX 3060/4060 o superior es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del checkpoint (0,3 GB).
- Opciones de despliegue: al ser un modelo PyTorch no-transformer con pipeline `text-generation`, no es compatible con vLLM, llama.cpp, Ollama ni TGI, que asumen arquitecturas transformer estándar. El despliegue requiere cargar el código propio del proyecto SemSimula en PyTorch.
- Latencia y throughput: no disponibles. El único dato de cómputo es el entrenamiento: 19.250 pasos en 5,65 horas en una sola sesión (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad (CodeParrot val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FO-b-CODE (este) | Conservativa, primer orden | no disponible | 512 | 6,55 | CC-BY-4.0 | Hub |
| SO-CODE | Conservativa, segundo orden | no disponible | 512 | 6,00 | no disponible | Hub (dimitarpg13) |
| FO-b-PM2-CODE | Conservativa, primer orden + 2 wells Poisson | no disponible | 512 | 5,62 | no disponible | Hub (dimitarpg13) |
| GPT-2 emparejado (d=384, L=8) | Transformer | no disponible | no disponible | 4,96 | no disponible | No publicado en el Hub |

No se dispone de comparación con modelos públicos de propósito general del mismo tamaño, ya que el estudio se limita a pares internos y a un transformer emparejado no publicado.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado para instrucciones ni para uso en producción; no se documenta RLHF, DPO ni SFT.
- Ventana de contexto muy corta (512 tokens), insuficiente para la mayoría de tareas reales de código.
- Solo inglés y solo Python; no hay evidencia de generalización a otros lenguajes o dominios.
- Brecha de rendimiento: un 32,0 % por detrás de un transformer emparejado y un 9,2 % por detrás de su gemelo de segundo orden en el mismo corpus.
- Riesgo de alucinación: no evaluado; al ser un modelo de lenguaje sin alineación, es esperable que genere código sintácticamente plausible pero incorrecto.
- Sesgos: no documentados; el corpus CodeParrot procede de repositorios públicos de GitHub y hereda sus sesgos de estilo y licencia.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está pensado ni validado para ello.
- Compatibilidad: al no ser un transformer, no funciona con las herramientas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI) ni con cuantizaciones GGUF/AWQ/GPTQ documentadas.
- El autor señala que ambos brazos del par fallan "por la letra" la comprobación de asentamiento (−0,020 y −0,023 nats en los últimos 3.000 pasos frente a una dispersión residual de 0,015), aunque la brecha emparejada solo se mueve 0,003 nats en esa ventana.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Par con 2 wells Poisson (SO): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Par con 2 wells Poisson (FO): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Par OpenWebText (SO): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Par OpenWebText (FO): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Par TinyStories (SO): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Par TinyStories (FO): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Notas de pre-registro (GitHub): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
