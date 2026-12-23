# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2

## Resumen
`semsimula-ladder-live-code-d384-l2-none-norc-sr2` (abreviado SO-CODE) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto SemSimula. No es un transformer: se trata de un "conservative language model" basado en mecánica lagrangiana, con un potencial escalar y dinámica de segundo orden (posición y velocidad), sin bloque de atención. El modelo se entrena sobre código Python de CodeParrot y sirve como pieza de un estudio pre-registrado (Gen 3) que compara dinámicas de primer frente a segundo orden con presupuesto de tokens idéntico.

Su relevancia es metodológica: en el par de ablación sobre código, la variante de segundo orden obtiene una perplejidad de validación de 6,00 frente a 6,55 de su gemelo de primer orden (FO-b-CODE), una ventaja del 9,2 %, la mayor observada en los tres corpus del estudio (TinyStories +2,3 %, OpenWebText +4,9 %). Además, el modelo actúa como línea base de las colecciones de profundidad y de "dead wells", lo que permite medir el efecto de apilar capas o añadir canales de contexto.

El modelo tiene 384 dimensiones de estado, entrena exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) y se publica bajo licencia CC-BY-4.0 con pesos en formato PyTorch (repo de 0,3 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, sin bloque de atención; modelo de lenguaje conservativo con potencial escalar y dinámica lagrangiana de segundo orden (integrador BAOAB, potencial gaussiano anisotrópico, geometría riemanniana con métrica de Jacobi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación y entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; repo de 0,3 GB) |

## Arquitectura y entrenamiento
La arquitectura pertenece a la familia SemSimula: un núcleo conservativo con un potencial escalar aprendido (`V_theta`), dinámica de segundo orden (estado con posición y velocidad, es decir, con inercia) e integración mediante BAOAB sobre una geometría riemanniana definida por una métrica de Jacobi. El modelo no emplea bloque de atención; las etiquetas de la model card lo describen como "non-transformer", "no-attention-block", "fully-conservative" y "energy-based-model", con referencias a espacio de Fock y a un banco de potenciales (`parflm`, `cfc`). La variante `l2` indica dos capas y `d384` una dimensión de estado de 384.

El entrenamiento se realizó en una única sesión sobre 315.392.000 tokens de Python de `codeparrot/codeparrot-clean-train` (19.250 pasos × 32 de batch × 512 de bloque), con el calendario WSD del estudio (16.250 pasos de fase principal y 3.000 pasos al learning rate mínimo, replicando la curva usada en TinyStories). El preprocesado convierte cada nivel de indentación de cuatro espacios en un tabulador. El gemelo de primer orden (FO-b-CODE) se entrenó desde el paso 0 con la misma semilla (seed 0) y los mismos lotes, de modo que la comparación es pareada por paso. No se mencionan fases de RLHF ni DPO.

## Capacidades
- Generación de texto autorregresiva en inglés, orientada a código Python (pipeline `text-generation`).
- Modelado de secuencias con ventana de 512 tokens; no se documenta extensión de contexto.
- Capacidad de modelado de identificadores: la model card señala que el modelo de primer orden pierde precisamente en identificadores, y más cuanto más lejana es su aparición previa, lo que sugiere que la dinámica de segundo orden captura dependencias de mayor alcance dentro del bloque.
- Uso como línea base de ablación: sirve para medir el efecto de profundidad (variantes L4 y L8) y de canales de contexto adicionales (variantes XI6, PM2).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento. Tampoco se documenta multilingüismo más allá del inglés.

## Casos de uso
- Investigación en arquitecturas alternativas al transformer: el modelo permite reproducir el par de ablación de primer frente a segundo orden sobre código con presupuesto de tokens idéntico, usando los mismos lotes y semilla, para aislar el efecto de la inercia en la dinámica.
- Estudio de escalado en profundidad: al ser el punto de dos capas de la colección de profundidad sobre código, se usa como referencia para comparar con L4-CODE (5,48) y L8-CODE (5,35) y medir cuánto aporta dividir la integración en más capas al mismo tiempo de integración.
- Análisis de patologías de entrenamiento: el modelo es la línea base de la colección "dead wells", donde se estudia por qué un sexto canal de contexto (XI6-CODE) pierde sus pozos de capa 1 y degrada la perplejidad a 8,55; sirve para validar correcciones como reducir el learning rate de `V_theta` o normalizar la entrada.
- Evaluación de modelos de código de bajo coste computacional: con 315 M tokens de entrenamiento y un repo de 0,3 GB, es adecuado para experimentos de perplejidad sobre Python en entornos con recursos limitados, sin necesidad de GPU de gran formato.
- Generación de código asistida en modo experimental: el pipeline de text-generation permite completar fragmentos de Python con indentación por tabuladores, útil para probar el comportamiento del modelo en identificadores y estructuras de bloque.
- Docencia y divulgación: sirve para ilustrar modelos basados en energía y mecánica lagrangiana frente a la atención, con una comparación cuantitativa publicada y reproducible.
- Selección de hiperparámetros en estudios pre-registrados: los resultados de las variantes PM2 (con dos pozos de modo Poisson) y XI6 permiten decidir qué configuración conservar antes de escalar el presupuesto de tokens.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (bloque 512, media de las tres últimas evaluaciones de 500 pasos) | CodeParrot clean (Python), validación, primeros 2 M tokens | 5,9951 |
| Perplejidad asentada (media de los pasos 18.000, 18.500 y 19.000: 5,87 / 6,02 / 6,10) | CodeParrot clean (Python), validación | 6,00 |
| Mejor perplejidad (paso 18.000) | CodeParrot clean (Python), validación | 5,87 |

Comparación del par de ablación declarada en la model card:

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---:|---:|---:|
| OpenWebText, sin pozos | 532,5 M | SR2 58,32 | FO-b-OWT 61,16 | +4,9 % |
| TinyStories, primer orden real (FO-b), sin pozos | 315 M | SO-TS 5,16 | FO-b-TS 5,28 | +2,3 % |
| Python code, primer orden real (FO-b), sin pozos | 315 M | SO-CODE 6,00 | FO-b-CODE 6,55 | +9,2 % |
| Python code, con 2 pozos de modo Poisson | 315 M | PM2-CODE 5,71 | FO-b-PM2-CODE 5,62 | −1,6 % |

Otros datos declarados: la ventaja pareada por paso es de +9,1 % a +9,5 % en las últimas siete evaluaciones (pasos 16.000–19.000), con correlación de 0,996 entre las evaluaciones de ambas ramas, y FO-b-CODE es peor en el 98 % de las 512 ventanas de validación. En la colección de profundidad, L4-CODE asienta en 5,48 (−8,5 %) y L8-CODE en 5,35 (−10,7 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que los pesos en precisión de entrenamiento caben holgadamente en cualquier GPU consumer moderna (8 GB o más) y probablemente en GPUs de 4-6 GB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del repo (0,3 GB).
- Opciones de despliegue: la model card declara `library_name: pytorch`, sin soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El despliegue requeriría cargar los pesos con PyTorch y ejecutar el integrador BAOAB del proyecto SemSimula.
- Latencia y throughput: no disponibles. Al ser un modelo sin atención y con integración de segundo orden, la latencia depende del número de pasos del integrador y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot valid) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-CODE (este modelo) | no disponible | 512 | 6,00 (asentada) / 5,9951 (declarada) | CC-BY-4.0 | Hugging Face, PyTorch |
| FO-b-CODE (gemelo de primer orden) | no disponible | 512 | 6,55 | CC-BY-4.0 | Hugging Face |
| PM2-CODE (con 2 pozos Poisson) | no disponible | 512 | 5,71 | CC-BY-4.0 | Hugging Face |
| L4-CODE (cuatro capas) | no disponible | 512 | 5,48 | CC-BY-4.0 | Hugging Face |
| L8-CODE (ocho capas) | no disponible | 512 | 5,35 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con transformers de tamaño equivalente en la información proporcionada; la model card menciona una comparación con un transformer emparejado, pero el fragmento disponible está truncado y no incluye cifras.

## Limitaciones y advertencias
- Modelo de investigación: las métricas están declaradas por el autor y marcadas como no verificadas (`verified: false`); no hay evaluación independiente.
- Solo inglés y solo código Python: no se documenta capacidad multilingüe ni de otros lenguajes de programación.
- Contexto limitado a 512 tokens, sin mecanismos documentados de extensión.
- No es un transformer ni usa atención: no es compatible con ecosistemas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI) ni con cuantizaciones GGUF publicadas.
- Riesgo de alucinación no cuantificado; al ser un modelo de 315 M tokens de entrenamiento, su utilidad práctica en generación de código en producción es muy limitada.
- El preprocesado de indentación con tabuladores implica que el modelo espera tabuladores en lugar de cuatro espacios, lo que puede degradar la salida si se usa con código formateado de otra manera.
- La ventaja de segundo orden desaparece o se invierte al añadir dos pozos de modo Poisson (PM2-CODE: −1,6 %), de modo que la conclusión del estudio depende de la configuración.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se ofrece garantía ni soporte.
- No se documentan sesgos concretos, aunque el corpus CodeParrot clean puede arrastrar sesgos de su fuente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Gemelo de primer orden FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Variante PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante L4-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Variante L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- SR2 sobre OpenWebText: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- FO-b-OWT: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- SO-TS sobre TinyStories: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Colección primer frente a segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección "dead wells": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Colección de profundidad sobre código: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Nota técnica sobre pozos muertos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
