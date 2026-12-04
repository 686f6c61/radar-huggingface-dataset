# jaydeepb/pythia-1.4b-owm-run2

## Resumen

pythia-1.4b-owm-run2 es un ajuste fino (fine-tune) del modelo base EleutherAI/pythia-1.4b, desarrollado por Jaydeep Borkar en el marco de un trabajo de investigacion sobre memorizacion en modelos de lenguaje. El modelo se entrena durante una epoca sobre una muestra de un millon de secuencias de 128 tokens del corpus OpenWebMath, un conjunto de textos matematicos extraidos de la web. No es un modelo pensado para uso general, sino un artefacto experimental disenado para estudiar que secuencias memoriza un modelo tras el ajuste fino.

La relevancia del modelo es metodologica: forma parte del paper "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith, EACL 2027), en el que se entrena un clasificador sobre el modelo Run 1 para predecir que secuencias memorizara el modelo Run 2. Este modelo es precisamente el Run 2, entrenado sobre una muestra distinta de OpenWebMath, y sirve como sujeto de prueba para validar dichas predicciones.

Arquitectonicamente hereda la estructura GPT-NeoX del Pythia-1.4B original, con 1.414.647.808 parametros y pesos en safetensors. No se trata de un modelo alineado ni instruido: es un modelo de lenguaje base ajustado con datos matematicos, sin RLHF ni DPO, y sin declaracion de idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 1.414.647.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | EleutherAI/pythia-1.4b |
| Dataset de ajuste | open-web-math/open-web-math (muestra de 1M secuencias de 128 tokens) |
| Epocas de entrenamiento | 1 |
| Learning rate | 5e-5 |
| Scheduler | cosine |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-NeoX, un transformer decoder-only con atencion causal, heredada del Pythia-1.4B de EleutherAI. Sobre esa base se realiza un ajuste fino supervisado de una sola epoca sobre una muestra de un millon de secuencias de 128 tokens extraidas de OpenWebMath, un corpus de contenido matematico web. La tasa de aprendizaje es 5e-5 con un scheduler coseno. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni se especifica el numero total de tokens procesados mas alla de la mencionada muestra.

La innovacion tecnica no reside en la arquitectura, sino en el proposito del entrenamiento: generar un segundo modelo (Run 2) sobre una muestra distinta a la del Run 1 para poder evaluar, de forma controlada, la capacidad de un clasificador de predecir la memorizacion de secuencias antes de que se produzca el ajuste fino. El modelo forma parte, por tanto, de un diseno experimental sobre memorizacion y privacidad en el ajuste fino, no de un esfuerzo por mejorar capacidades generales.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo GPT-NeoX base.
- Generacion y continuacion de contenido de caracter matematico, dado el corpus de ajuste (OpenWebMath).
- Capacidad de memorizacion de secuencias del dataset de entrenamiento, que es precisamente el fenomeno que el modelo permite estudiar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue explicito; la model card no declara idiomas.
- No dispone de modo thinking, vision ni audio.
- Al ser un modelo base ajustado sin instrucciones, no esta alineado para seguir instrucciones de usuario.

## Casos de uso

- Investigacion sobre memorizacion en ajuste fino: el modelo sirve como sujeto de prueba para validar clasificadores que predicen que secuencias memorizara un modelo tras el entrenamiento, comparando sus predicciones con el comportamiento real de este Run 2.
- Estudios de privacidad y extraccion de datos: al ser un modelo ajustado sobre un corpus conocido, permite medir la tasa de extraccion de secuencias de entrenamiento y evaluar riesgos de filtracion de datos.
- Reproducibilidad de experimentos academicos: facilita replicar los resultados del paper de Borkar et al. sobre prediccion de memorizacion, al estar los pesos y el dataset publicados.
- Analisis de olvido catastrofico y especializacion: permite estudiar como un ajuste fino breve sobre datos matematicos altera el comportamiento del Pythia-1.4B base en tareas generales.
- Evaluacion de tecnicas de mitigacion de memorizacion: sirve como linea base frente a metodos de deduplicacion, regularizacion o entrenamiento diferencialmente privado aplicados al mismo corpus.
- Docencia e investigacion en NLP: util como ejemplo practico y reproducible de ajuste fino supervisado con hiperparametros documentados (1 epoca, lr 5e-5, scheduler coseno, secuencias de 128 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,8 GB solo para pesos, mas memoria para el contexto y el estado de activaciones; en la practica, unos 4-6 GB dependiendo de la longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 8 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y en principio llama.cpp, Ollama o vLLM si se convierten los pesos, aunque no se documenta soporte explicito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jaydeepb/pythia-1.4b-owm-run2 | 1.414.647.808 | no disponible (entrenado a 128 tokens) | apache-2.0 | Hugging Face | Fine-tune experimental sobre OpenWebMath |
| EleutherAI/pythia-1.4b | 1.414.647.808 | 2048 tokens (original) | apache-2.0 | Hugging Face | Modelo base sin ajuste fino |
| jaydeepb/pythia-1.4b-owm-run1 | no disponible en la informacion | no disponible | apache-2.0 (presumible) | Hugging Face | Run 1 del mismo experimento, muestra distinta |

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni alineado para uso en produccion ni para interaccion con usuarios finales.
- Sin alineacion: no ha pasado por RLHF ni DPO, por lo que puede generar contenido inapropiado, sesgado o incorrecto.
- Riesgo de memorizacion: al estar ajustado sobre un corpus concreto, puede reproducir literalmente secuencias de OpenWebMath, con implicaciones de privacidad y derechos de autor.
- Riesgo de alucinacion: como modelo base sin instrucciones, no verifica hechos y puede generar contenido plausible pero falso, especialmente fuera del dominio matematico.
- Contexto limitado: el entrenamiento se realizo con secuencias de 128 tokens, lo que restringe su utilidad para tareas que requieran contexto largo.
- Idiomas no declarados: la model card no especifica idiomas soportados; el corpus OpenWebMath es predominantemente en ingles.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, pero el autor no ofrece garantias ni soporte.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en tareas estandar, por lo que no debe asumirse calidad comparable al modelo base en tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/pythia-1.4b-owm-run2
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Paper: https://arxiv.org/abs/2611.38437
