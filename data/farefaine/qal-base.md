# farefaine/qal-base

## Resumen

Qal base es un modelo de lenguaje de tipo GPT entrenado desde cero específicamente para el tigriña (ti), una lengua semítica del Cuerno de África con escasos recursos digitales. Lo desarrolla farefaine como parte de la serie *Building Qal*, y esta variante base es la más pequeña de cinco tamaños entrenados con el mismo corpus, tokenizador y receta, lo que permite comparaciones controladas entre escalas. Con 21,1 millones de parámetros, 4 capas, dimensión de embedding 512 y una ventana de contexto de solo 128 tokens, es un modelo deliberadamente pequeño orientado a la investigación y a la experimentación con lenguas de bajos recursos.

El modelo se distribuye como pesos PyTorch en safetensors y se carga mediante la clase `GPT` del repositorio del autor, no a través de `transformers`. Su tokenizador BPE de 8.192 entradas está alojado junto a los pesos. La relevancia actual reside en su carácter de modelo abierto para una lengua poco representada: sirve como línea base reproducible para estudiar tokenización, recetas de entrenamiento y evaluación en tigriña, más que como asistente listo para producción.

No es un modelo instruido ni ajustado por preferencias: es un modelo base de modelado de lenguaje autoregresivo, entrenado sobre unos 79 millones de tokens por época durante 30 épocas en una única GPU. Cualquier uso generativo debe tratarse como continuación de texto, no como respuesta a instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT |
| Parámetros totales | 21.124.096 (safetensors); 21.058.560 según model card |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | tigriña (ti) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (PyTorch) y tokenizador BPE |

Otros datos técnicos: 4 capas, 8 cabezas de atención, dimensión de embedding 512, vocabulario de 8.192 tokens BPE, embeddings posicionales absolutos aprendidos.

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only clásico con atención multi-cabeza estándar y embeddings posicionales absolutos aprendidos (no RoPE ni atención lineal). La configuración es muy compacta: 4 capas de 512 dimensiones con 8 cabezas, lo que da una cabeza de 64 dimensiones. El tokenizador es un BPE de 8.192 entradas entrenado presumiblemente sobre el mismo corpus.

El entrenamiento usó una versión limpiada del dataset `farefaine/tigrinya-pretraining`, con aproximadamente 79 millones de tokens por época, durante 30 épocas (96.420 pasos) con lotes de 192 secuencias de 128 tokens. Se empleó AdamW (betas 0,9 y 0,99), weight decay 0,1, dropout 0,1, precisión mixta BF16 y una única GPU. El schedule de learning rate es warmup-stable-decay con pico de 0,0025, manteniendo la tasa durante el 80 % del entrenamiento y decayendo después. No se documenta RLHF, DPO ni ajuste por instrucciones. Las fuentes de datos declaradas son TLMD (Gaim, Yang y Park, 2021), el Tigrinya NLP Corpus de la SeReT Foundation y TiQuAD (Gaim et al., 2023), en su mayoría texto periodístico.

## Capacidades

- Generación de texto autoregresiva en tigriña mediante muestreo (top-k, temperatura, etc.).
- Modelado de lenguaje y cálculo de perplejidad para evaluación de corpus en tigriña.
- Continuación de texto y finalización de secuencias cortas dentro de la ventana de 128 tokens.
- Tokenización BPE específica para tigriña, reutilizable en otros proyectos.
- No soporta tool calling ni function calling.
- No soporta uso agéntico ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.
- No está ajustado para seguir instrucciones; el multilingüismo se limita al tigriña.
- Sirve como línea base de referencia para comparar las otras cuatro tallas de la familia Qal.

## Casos de uso

- Investigación en lenguas de bajos recursos: usar Qal base como línea base reproducible para medir el efecto de la escala, la tokenización o la composición del corpus en tigriña, gracias a que comparte receta con otras cuatro tallas.
- Evaluación de tokenizadores: comparar la fertilidad del BPE de 8.192 entradas frente a tokenizadores multilingües genéricos sobre texto tigriña, midiendo tokens por palabra y perplejidad resultante.
- Generación de texto de demostración: producir continuaciones breves de frases en tigriña para prototipos educativos o de divulgación, asumiendo que el contenido no es fiable factualmente.
- Filtrado y puntuación de corpus: calcular la log-probabilidad de documentos tigriña con el modelo para detectar texto anómalo, mal codificado o fuera de dominio en pipelines de limpieza de datos.
- Punto de partida para ajuste fino: inicializar un modelo mayor o especializado (clasificación, NER, resumen) partiendo de estos pesos, dado su bajo coste computacional y su vocabulario nativo.
- Pruebas de infraestructura y docencia: ejecutar el modelo completo en una GPU de consumo o incluso en CPU para validar pipelines de entrenamiento e inferencia sin grandes recursos.
- Estudio de sesgos y calidad de datos: analizar qué sesgos del texto periodístico de origen se reflejan en las generaciones, al ser un modelo pequeño y fácil de inspeccionar.

## Benchmarks y rendimiento

Los únicos resultados publicados son de pérdida y perplejidad sobre el propio corpus:

| Split | Loss | Perplexity |
|---|---|---|
| Validación | 3,333 | 28,0 |
| Test | 3,343 | 28,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes en tigriña) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16 (21 M de parámetros ≈ 42 MB de pesos, más activaciones y tokenizador); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en tarjetas integradas y en CPU sin problema.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, portátiles, etc.) e incluso en Raspberry Pi para inferencia en CPU.
- Opciones de despliegue: el código del repositorio del autor (PyTorch + tokenizers); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no publicarse pesos GGUF ni integración con `transformers`.
- Latencia y throughput: no disponibles; por el tamaño, la generación de decenas de tokens es prácticamente instantánea en GPU y viable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qal base (farefaine) | 21,1 M | 128 | tigriña | CC BY-SA 4.0 | Hugging Face, código en GitHub |
| Otras tallas de la familia Qal | no disponible (cinco tamaños en total) | no disponible | tigriña | CC BY-SA 4.0 | Hugging Face (según el autor) |
| Modelos GPT pequeños multilingües (p. ej. variantes tipo GPT-2 small) | ~124 M | 1.024 | multilingüe, cobertura escasa de tigriña | según variante | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados que permitan contrastar Qal base con alternativas en tigriña; la comparación anterior es estructural y no de rendimiento.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a preguntas ni sigue órdenes de forma fiable; genera continuaciones.
- Ventana de contexto de solo 128 tokens, insuficiente para documentos, diálogos multi-turno o código.
- Entrenado con unos 79 M de tokens de texto mayoritariamente periodístico: conocimiento factual muy limitado y alta propensión a alucinar hechos.
- Riesgo de reproducir sesgos presentes en las fuentes (TLMD, Tigrinya NLP Corpus, TiQuAD), incluyendo sesgos de género y de encuadre informativo.
- Monolingüe en la práctica; no se ha evaluado su comportamiento fuera del tigriña.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- No hay pesos cuantizados ni integración con ecosistemas estándar (`transformers`, vLLM), lo que complica el despliegue en producción.
- El recuento de parámetros difiere ligeramente entre la model card (21.058.560) y los safetensors (21.124.096), probablemente por los embeddings posicionales o el tokenizador; conviene verificarlo al cargar.
- Sin garantías de calidad ni mantenimiento; el proyecto es individual y de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-base
- Repositorio de código: https://github.com/farefaine/qal
- Serie *Building Qal*: https://farefaine.substack.com
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- TLMD (Gaim, Yang y Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park y Park, 2023): https://github.com/fgaim/TiQuAD
