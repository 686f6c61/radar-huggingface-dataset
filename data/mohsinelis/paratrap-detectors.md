# MohsinElis/ParaTrap-detectors

## Resumen
ParaTrap-detectors no es un modelo generativo, sino un conjunto de 24 detectores de texto generado por máquina publicados por MohsinElis (Mohsin Ibna Hossain, Tasnim Bari Jenny y Mohammad Mahmudul Hasan) como artefactos de investigación del manuscrito *ParaTrap: How One-Sided Paraphrase Augmentation Teaches Machine-Generated Text Detectors to Recognize the Paraphraser*. Cada detector es un clasificador binario basado en RoBERTa-base (encoder de 12 capas, 768 dimensiones ocultas) con pooling por media y una cabeza lineal; el repo ocupa 6,0 GB en safetensors fp16.

La relevancia del experimento es metodológica: demuestra que aumentar los datos de entrenamiento con paráfrasis T5 **solo de textos máquina** (condición Aug-M) mejora la detección cuando los textos se reescriben, pero enseña al detector a reconocer al parafraseador y provoca que se marquen como máquina textos humanos reescritos. Frente a una condición simétrica (Aug-HM), la tasa de falsos positivos en humanos reescritos baja del 56,9 % al 7,9 %.

Se distribuyen nueve detectores por condición (`sup`, `aug`, `symaug`), cada uno entrenado en siete dominios RAID y evaluado en el dominio retenido (abstracts, books, news, poetry, recipes, reddit, reviews, wiki) con semilla 42. El autor indica que las demás semillas, condiciones y protocolos (641 ejecuciones) están disponibles bajo petición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder RoBERTa-base + pooling por media + cabeza Linear(768, 256), GELU, Dropout(0.2), Linear(256, 1) |
| Parámetros totales | No disponible de forma explícita; equivalente a RoBERTa-base (~125 M) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado) |
| Tipos de cuantización | Pesos publicados en fp16; no se documentan cuantizaciones GGUF/INT8/INT4 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16), con `config.json` por carpeta; inference vía `safetensors.torch` + PyTorch |
| Pipeline | text-classification |
| Variantes publicadas | 24 detectores: 3 condiciones (`sup`, `aug`, `symaug`) × 8 dominios retenidos, semilla 42 |
| Preprocesado | Texto normalizado en espacios (`norm`) antes del tokenizador |
| Salida | Un logit continuo (mayor = más probable máquina); no probabilidad calibrada |
| Datasets de entrenamiento | `MohsinElis/ParaTrap` y `liamdugan/raid` |

## Arquitectura y entrenamiento
Se parte de `FacebookAI/roberta-base` como encoder. Sobre los tokens se aplica mean pooling y una cabeza MLP de dos capas: Linear(768, 256), GELU, Dropout(0.2) y Linear(256, 1). La entrada se normaliza en espacios y se trunca a 256 tokens; la salida es un único logit. El entrenamiento usa binary cross-entropy, batch size 16 y precisión mixta en 2× NVIDIA T4.

El protocolo es leave-one-domain-out (LODO) sobre RAID: cada detector se entrena con los otros siete dominios, incluyendo los 11 generadores, un texto humano y uno máquina por documento fuente, y se evalúa en el dominio retenido. Las tres condiciones de aumento son: `sup` (solo textos originales), `aug` (originales + paráfrasis T5 de los textos máquina) y `symaug` (originales + paráfrasis T5 de humanos y máquina). El paper contiene las medias de tres semillas (42, 1, 2) con intervalos bootstrap; el repo solo publica la semilla 42.

No hay RLHF, DPO ni ajuste por preferencias: es un clasificador supervisado puro. La innovación destacada no es arquitectónica, sino experimental y de conjuntos de datos: unificar la evaluación de detectores bajo reescritura paráfrástica y demostrar el fenómeno de *shortcut learning* hacia el parafraseador.

## Capacidades
- Clasificación binaria texto humano vs. texto generado por máquina a partir de un logit.
- Extracción de scores continuos por documento, lo que permite fijar umbrales operativos (por ejemplo, el umbral que marca el 5 % de textos humanos originales).
- Detección evaluada bajo tres regímenes: textos originales, textos máquina reescritos y ambos reescritos.
- Cubre los 11 generadores y ocho dominios de RAID: abstracts, books, news, poetry, recipes, reddit, reviews y wiki (un detector por dominio retenido).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- Sin modo de razonamiento ni etiquetas think.
- Monolingüe (inglés) y sin memoria más allá de la ventana de 256 tokens.

## Casos de uso
- Auditoría metodológica de detectores: reproducir el efecto Aug-M frente a Aug-HM con los 24 checkpoints para contrastar el hallazgo central del paper (detección de paráfrasis como señal espuria).
- Investigación sobre *shortcut learning*: medir cuánto del rendimiento de un detector se explica por reconocer al parafraseador T5 y no por marcar rasgos de generación automática, usando los scores por texto del dataset `MohsinElis/ParaTrap`.
- Diseño de protocolos de evaluación bajo reescritura: utilizarlos como línea base controlada (`sup`), Aug-M (`aug`) y Aug-HM (`symaug`) en experimentos que comparan nuevas variantes de aumento de datos.
- Estudios de sesgo y tasa de falsos positivos: analizar la diferencia de tasa de marcado entre ensayos de PERSUADE 2.0 de aprendices de inglés y estudiantes emparejados, documentada en el paper.
- Estrés de pipelines de detección: introducir reescrituras T5 sobre textos humanos y medir la degradación de especificidad, una métrica útil antes de desplegar cualquier detector en producción.
- Docencia y seminarios técnicos: la demo interactiva del Space y los scripts del repositorio permiten mostrar de forma práctica por qué un AUROC alto en textos originales no garantiza robustez bajo paráfrasis.
- Experimentos de calibración de umbral: usar los logits del dominio retenido para fijar umbrales que controlen la tasa de falsos positivos, siempre en contexto de laboratorio y nunca para decisiones sobre personas.

## Benchmarks y rendimiento
Medias sobre los ocho dominios retenidos de RAID con el reescritor T5, semilla 42, calculadas a partir de `results/metrics.csv` del repositorio de código:

| Condición | AUROC textos originales | AUROC máquina reescrita | AUROC ambos reescritos | Humanos reescritos marcados |
|---|---:|---:|---:|---:|
| Control (`sup`) | 0,910 | 0,905 | 0,824 | 16,1 % |
| Aug-M (`aug`) | 0,941 | 0,982 | 0,780 | 56,9 % |
| Aug-HM (`symaug`) | 0,924 | 0,886 | 0,873 | 7,9 % |

La última columna es la proporción de textos humanos reescritos por T5 marcados en el umbral que marca el 5 % de los textos humanos originales de test. Según la model card, con el umbral elegido sobre los dominios de entrenamiento se marca entre el 22 % y el 32 % de los textos humanos de un dominio no visto (y entre un quinto y un tercio en otras configuraciones). El paper reporta además medias de tres semillas con intervalos bootstrap; esas cifras no están en la información disponible.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware
- Inferencia muy ligera: RoBERTa-base (~125 M de parámetros) en fp16, aproximadamente 0,25 GB de pesos por detector; el repo completo ocupa 6,0 GB porque contiene 24 checkpoints.
- GPU: cualquiera con ≥1 GB de VRAM es suficiente; entrenamiento documentado en 2× NVIDIA T4 con precisión mixta y batch 16. Funciona en GPU consumer (RTX 3060, 4060, 4090) y en CPU para inferencia puntual.
- Despliegue: PyTorch + safetensors con el código `pirdjobs` del repositorio (función `build_model` y `norm`), tokenizador `FacebookAI/roberta-base`. No se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp; No disponible: no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El coste por documento es el de un forward pass de RoBERTa-base con entrada de ≤256 tokens.
- Almacenamiento: prever 6 GB para el conjunto completo de 24 detectores si se descargan en local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| ParaTrap (`aug`, semilla 42) | ~125 M (RoBERTa-base) | 256 tokens | Detección máquina bajo paráfrasis | MIT | Mejor AUROC con máquina reescrita (0,982), peor especificidad bajo reescritura |
| ParaTrap (`symaug`, semilla 42) | ~125 M (RoBERTa-base) | 256 tokens | Detección máquina bajo paráfrasis | MIT | Mejor equilibrio con ambos reescritos (0,873) y 7,9 % de humanos reescritos marcados |
| Detectores de texto generado basados en RoBERTa (literatura) | ~125 M | 512 típico | Detección binaria | Variable | No disponible en la información consultada |
| Detectores basados en modelos grandes (LLM juez) | >1 B | Variable | Detección binaria | Variable | No disponible en la información consultada |

No se dispone de cifras comparativas verificadas con detectores de terceros en la información proporcionada; la comparativa solo puede hacerse entre las condiciones `sup`, `aug` y `symaug` del propio trabajo.

## Limitaciones y advertencias
- Uso previsto exclusivamente como artefacto de investigación: el autor indica explícitamente que no son productos y que no deben usarse para acusar a nadie de usar un modelo de lenguaje, ni para calificar ni para tomar decisiones sobre personas.
- Falsos positivos elevados en dominios no vistos: con el umbral seleccionado en los dominios de entrenamiento se marcan entre el 22 % y el 32 % de los textos humanos originales del dominio retenido.
- La condición Aug-M marca la mayoría de los textos humanos reescritos (56,9 %); es el fallo documentado en el paper, no un caso aislado.
- Sesgo por grupo de escritores: en ensayos emparejados de PERSUADE 2.0, los detectores marcaron con menos frecuencia ensayos de aprendices de inglés que de otros estudiantes; los autores advierten de que esto no garantiza equidad en otros entornos.
- Monolingüe (inglés) y truncado a 256 tokens: documentos más largos pierden información.
- Riesgo de generalización limitada: no se ha probado con generadores, dominios o reescritores fuera de RAID más allá de las condiciones descritas; produce exactamente un logit, sin probabilidad calibrada.
- Riesgo de alucinación: no aplica en sentido generativo porque no produce texto; el riesgo equivalente es la clasificación errónea y la sobreconfianza en logits sin calibrar.
- Licencia MIT: permite uso comercial con atribución, aunque el autor restringe los usos sociales sensibles en la model card; conviene documentar el cumplimiento y la trazabilidad del dataset de entrenamiento.
- Solo se publican 9 de las 641 ejecuciones (semilla 42); las variaciones de semilla y condición no están disponibles en el repo.

## Enlaces
- Hugging Face: https://huggingface.co/MohsinElis/ParaTrap-detectors
- Demo interactiva (Space): https://huggingface.co/spaces/MohsinElis/ParaTrap
- Dataset (datos, reescrituras y scores por texto): https://huggingface.co/datasets/MohsinElis/ParaTrap
- Código: https://github.com/MIHMahmudEli/ParaTrap
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Cita: Hossain, Jenny y Hasan (2026), *ParaTrap: How One-Sided Paraphrase Augmentation Teaches Machine-Generated Text Detectors to Recognize the Paraphraser*, manuscrito en revisión
