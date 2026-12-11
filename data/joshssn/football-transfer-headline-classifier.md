# Joshssn/football-transfer-headline-classifier

## Resumen

El football-transfer-headline-classifier es un modelo de clasificación de texto en inglés desarrollado por Joshssn como parte de un proyecto de curso (Football Scout Assistant, asignatura de Business Data Science). Se trata de un fine-tuning de distilbert-base-uncased sobre titulares de noticias de fichajes de fútbol, con el objetivo de etiquetar cada titular en una de cuatro categorías: rumor, confirmado, desmentido/caído y no relacionado con fichajes. El modelo actúa como filtro previo en un pipeline de extracción de rumores, de modo que el sistema posterior solo procesa los titulares que realmente describen un movimiento de jugador.

La arquitectura es un transformer encoder de tipo DistilBERT, con 66.956.548 parámetros totales (6 capas, destilado de BERT-base) y una longitud máxima de entrada de 64 tokens, suficiente para titulares. El modelo tiene un contexto muy limitado y está entrenado exclusivamente en inglés, sobre un corpus de 1.282 titulares de entrenamiento y 142 de validación, recolectados de feeds RSS públicos (BBC, Guardian, Sky Sports, Daily Mail y otros) en diciembre de 2026 y de instantáneas de Internet Archive de las ventanas de transferencias de 2023 a 2025.

Su relevancia es acotada pero clara: demuestra que un modelo pequeño (0,5 GB de repo) puede alcanzar un 91,01 % de accuracy y un 74,16 % de macro-F1 en una tarea de clasificación de nicho, superando ampliamente a un NLI zero-shot (27,5 % de accuracy) aunque quedando por debajo de un prompt LLM directo (94,4 % de accuracy y 85,8 % de macro-F1). Es, por tanto, un ejemplo útil de cuándo un clasificador destilado especializado es competitivo frente a alternativas zero-shot, y de sus límites frente a un LLM genérico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parámetros totales | 66.956.548 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (max_length de entrenamiento) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16; cuantización no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un encoder transformer de 6 capas y 66 M de parámetros obtenido por destilación de BERT-base. Sobre él se añade una cabeza de clasificación de 4 etiquetas (rumour, confirmed, denied_collapsed, not_transfer). La entrada se trunca a 64 tokens, coherente con la naturaleza de titular, y el entrenamiento usó batch 16, AdamW con lr 5e-05 y weight decay 0,01, schedule lineal con 0,1 de warm-up, hasta 6 épocas con early stopping (paciencia 2) sobre macro-F1 de validación, entropía cruzada con pesos inversos a la frecuencia de clase y fp16 en una NVIDIA GeForce RTX 3050 Ti Laptop GPU, semilla 42. La época seleccionada fue la 2 y el entrenamiento completo duró 64,3 s.

Los datos proceden de titulares (solo título, URL y fuente, nunca el cuerpo del artículo) de feeds RSS públicos de BBC, Guardian, Sky Sports, Daily Mail y otros medios en diciembre de 2026, más instantáneas de Internet Archive de esos mismos feeds durante las ventanas de transferencias de 2023 a 2025 para capturar ejemplos de clases raras. El etiquetado se realizó con dos anotadores LLM, con un adjudicador LLM para los desacuerdos, y 304 etiquetas fueron revisadas por un humano. El reparto es de 1.282 titulares de entrenamiento y 142 de validación (antes del carve-out de validación: 237 rumour, 77 confirmed, 41 denied_collapsed, 1.069 not_transfer), con un 20 % de test reservado y nunca usado para entrenamiento ni selección de modelo. No se documenta RLHF ni DPO; es un fine-tuning supervisado estándar.

## Capacidades

- Clasificación de titulares de fichajes de fútbol en inglés en cuatro clases: rumour, confirmed, denied_collapsed y not_transfer.
- Filtrado previo de feeds de noticias para pipelines de extracción de rumores (caso de uso original del autor).
- Distinción entre fichaje reportado como completado, rumor no cerrado y operación desmentida o caída.
- Discriminación de noticias de fútbol que no implican movimiento de jugador (partidos, lesiones, declaraciones de entrenadores, finanzas).
- Inferencia rápida y de bajo coste en CPU o GPU de gama baja gracias a sus 66 M de parámetros y 64 tokens de entrada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo thinking, visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Filtrado de feeds de noticias deportivas: el modelo se sitúa delante de un extractor de rumores para descartar titulares que no hablan de fichajes (clase not_transfer), reduciendo el volumen que procesa el sistema posterior. Es adecuado por su bajo coste y su alta precisión en esa clase (0,988 de precisión).
- Enrutado de alertas en un producto de seguimiento de mercado: los titulares clasificados como confirmed pueden enviarse a una cola de notificaciones, mientras que los rumour van a una cola de seguimiento con menor prioridad.
- Detección de operaciones caídas o desmentidas: la clase denied_collapsed permite marcar titulares de fichajes bloqueados o rechazados, útil en paneles de seguimiento de clubes.
- Preetiquetado para anotación humana: el modelo puede generar etiquetas iniciales sobre nuevos titulares que después revisa un periodista o analista, acelerando la curación de datasets de fichajes.
- Clasificación por lotes en pipelines de datos: con 64 tokens de entrada y 66 M de parámetros, se puede ejecutar sobre miles de titulares en CPU en minutos, integrándose en un job nocturno de enriquecimiento de un data warehouse de noticias deportivas.
- Prototipado académico y docencia: sirve como ejemplo reproducible de fine-tuning de DistilBERT con clases desbalanceadas, pesos de clase y early stopping sobre macro-F1, con un coste de entrenamiento de poco más de un minuto en una GPU de portátil.
- Base para experimentos de destilación o comparación con LLMs: permite medir la brecha entre un clasificador pequeño especializado y un prompt LLM directo en una tarea concreta de clasificación de titulares.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test reservado (356 titulares), con `verified: false` en el model-index:

| Sistema | Accuracy | Macro-F1 |
|---|---:|---:|
| Este modelo | 0,910 | 0,742 |
| NLI zero-shot (typeform/distilbert-base-uncased-mnli) | 0,275 | 0,243 |
| Prompt LLM directo | 0,944 | 0,858 |

Desglose por clase en el test reservado:

| Clase | Precisión | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| rumour | 0,722 | 0,881 | 0,794 | 59 |
| confirmed | 0,947 | 0,900 | 0,923 | 20 |
| denied_collapsed | 0,273 | 0,300 | 0,286 | 10 |
| not_transfer | 0,988 | 0,940 | 0,964 | 267 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66 M de parámetros) y en torno a 0,3-0,5 GB en fp16; el repo completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA GeForce RTX 3050 Ti Laptop GPU. Para inferencia, CPU es viable.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3050, RTX 4090) y en la mayoría de entornos sin GPU.
- Opciones de despliegue: pipeline de transformers, TorchServe, ONNX Runtime, TGI (con soporte de clasificación), o exportación a GGUF para llama.cpp si se convierte el modelo. Ollama y vLLM están orientados a generación y no son la vía natural para este clasificador.
- Latencia y throughput: no disponibles de forma oficial; el autor reporta 64,3 s de entrenamiento en una RTX 3050 Ti Laptop, lo que da una idea del reducido coste computacional, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Resultado en el test del autor |
|---|---:|---:|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | 64 tokens | Clasificación de titulares de fichajes | Apache-2.0 | Accuracy 0,910; macro-F1 0,742 |
| distilbert-base-uncased-mnli (zero-shot NLI) | ~67 M | 512 tokens | Clasificación zero-shot por NLI | Apache-2.0 | Accuracy 0,275; macro-F1 0,243 |
| Prompt LLM directo (modelo no especificado) | no disponible | no disponible | Clasificación por prompt | no disponible | Accuracy 0,944; macro-F1 0,858 |
| distilbert-base-uncased (base sin fine-tuning) | 66,9 M | 512 tokens | Representación general | Apache-2.0 | no evaluado en la model card |

La comparación relevante es doble: frente al NLI zero-shot, el fine-tuning especializado multiplica por más de tres la accuracy; frente al prompt LLM directo, el clasificador pequeño pierde 3,4 puntos de accuracy y 11,6 puntos de macro-F1, pero a un coste computacional y de latencia muy inferior.

## Limitaciones y advertencias

- Solo procesa el titular: el cuerpo del artículo puede contradecirlo (clickbait, titulares en forma de pregunta, blogs en directo).
- Entrenado en inglés y sobre noticias de 2025-2026; los nombres de clubes y jugadores cambian con el tiempo, por lo que la accuracy decaerá con la deriva temporal.
- Dataset pequeño (menos de 2.000 titulares) y etiquetado mayoritariamente por LLMs; los casos límite entre rumour y confirmed ("set to", "agree terms", "medical") son ambiguos incluso para humanos.
- Rendimiento muy bajo en la clase denied_collapsed (F1 0,286, precisión 0,273), con solo 10 ejemplos en test; no es fiable para detectar operaciones caídas o desmentidas.
- No es un verificador de hechos: la etiqueta confirmed indica que el titular reporta un acuerdo cerrado, no que el fichaje haya ocurrido realmente.
- La model card indica que algunos editores se reservan derechos de minería de texto y datos y que el proyecto es de uso no comercial, pese a que la licencia declarada sea Apache-2.0; conviene revisar esta discrepancia antes de un uso comercial.
- El contexto de 64 tokens trunca titulares largos; no debe usarse con párrafos o artículos completos.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joshssn/football-transfer-headline-classifier
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Modelo NLI usado como comparación: https://huggingface.co/typeform/distilbert-base-uncased-mnli
