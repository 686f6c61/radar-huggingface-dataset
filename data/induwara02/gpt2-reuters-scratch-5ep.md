# Induwara02/gpt2-reuters-scratch-5ep

## Resumen

gpt2-reuters-scratch-5ep es un modelo de lenguaje autorregresivo de arquitectura GPT-2 entrenado desde cero (sin pesos preentrenados) por el autor Induwara02 sobre el corpus de articulos de Reuters. Se trata de un proyecto educativo realizado para una asignatura de aprendizaje autosupervisado, con el objetivo de demostrar el ciclo completo de entrenamiento de un modelo causal de prediccion del siguiente token sobre datos reales de dominio periodistico.

El modelo es deliberadamente pequeno: 18,1 millones de parametros, 6 capas, dimension oculta de 256 y una ventana de contexto de 256 tokens. Emplea un tokenizador propio de 52.000 entradas (ingeniumacademy/gpt2-reuters-t) y fue entrenado durante 5 epocas sobre 17.262 articulos (aproximadamente 3 millones de tokens) en apenas 395 segundos, lo que refleja su caracter ligero y experimental.

Su relevancia es limitada fuera del ambito docente: no compite con modelos de proposito general y el propio autor advierte que no debe usarse en produccion. Resulta util, eso si, como referencia para estudiar el comportamiento de modelos GPT-2 a pequena escala, para tareas de generacion de texto topical sobre noticias economicas y como base para experimentos de ajuste fino o comparativas de eficiencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal LM) |
| Parametros totales | 18.116.608 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp16; compatible con cuantizacion estandar de transformers/GGUF, no verificada) |
| Idiomas soportados | no disponible (el corpus Reuters esta mayoritariamente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas / cabezas de atencion | 6 / 8 |
| Dimension oculta (d_model) | 256 |
| Tamano de la FFN | 1024 |
| Vocabulario | 52.000 (tokenizador ingeniumacademy/gpt2-reuters-t) |
| Dataset de entrenamiento | ingeniumacademy/reuters_articles (17.262 articulos de train) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only clasica de tipo GPT-2, con 6 bloques, 8 cabezas de atencion, dimension oculta de 256 y capa feed-forward de 1024. La atencion es causal y el objetivo de entrenamiento es la prediccion del siguiente token. El tokenizador es propio (52.000 tokens), entrenado sobre el mismo corpus de Reuters, lo que explica que el vocabulario sea relativamente grande en comparacion con el tamano del modelo.

El entrenamiento se realizo desde inicializacion aleatoria durante 5 epocas, con batch de 32, learning rate de 0,0005 con scheduler coseno y 5 por ciento de warmup, optimizador AdamW con weight decay 0,01 y precision fp16. Los articulos (titulo y cuerpo) se empaquetaron en bloques de 256 tokens. El coste total fue de 395,6 segundos, coherente con un corpus de unos 3 millones de tokens. No se menciona en la informacion disponible ninguna fase de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva sobre tematica economica y financiera (el dominio del corpus Reuters).
- Continuacion de titulares y parrafos periodisticos con estilo topical.
- Modelado del lenguaje a nivel de token (utilidad para calcular perplejidad o como baseline en experimentos).
- Capacidad multilingue: no disponible; el corpus es fundamentalmente en ingles y no se documentan otros idiomas.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y comportamiento agentico: no soportado.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no soportado.

## Casos de uso

- Docencia y aprendizaje: sirve como ejemplo reproducible de entrenamiento de un LM causal desde cero, con hiperparametros y curvas de perdida documentadas, para asignaturas de aprendizaje autosupervisado.
- Baseline de investigacion: permite comparar tecnicas de tokenizacion, empaquetado de secuencias o schedules de learning rate contra un modelo de referencia de bajo coste computacional.
- Generacion de titulares sinteticos de tematica financiera: el modelo produce continuaciones topicales sobre noticias economicas, utiles para aumentar datos de entrenamiento de clasificadores o para pruebas de interfaz.
- Pruebas de pipelines de NLP: al ser un modelo diminuto (0,1 GB), se puede usar para validar integraciones con transformers, text-generation-inference o endpoints compatibles sin consumir recursos.
- Experimentos de ajuste fino y cuantizacion: su tamano permite iterar rapidamente sobre tecnicas de cuantizacion o LoRA en una unica GPU consumer.
- Generacion de texto de relleno en demos: para prototipos de aplicaciones que necesiten texto con apariencia periodistica sin requisitos de coherencia estrictos.
- Estudio de fallos y alucinacion: util como caso controlado para analizar repeticiones y fabricacion de hechos en modelos pequenos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de perdida y perplejidad del propio entrenamiento:

| Split | Loss | Perplejidad |
|---|---|---|
| Validacion | 4,3854 | 80,27 |
| Test | 4,1741 | 64,98 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (18,1 M de parametros, unos 36 MB de pesos); en cuantizacion de 8 bits o 4 bits, decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), llama.cpp/Ollama si se convierte a GGUF (no verificado), y servidores propios con FastAPI.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera latencia de milisegundos por token en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gpt2-reuters-scratch-5ep | 18,1 M | 256 | MIT | Entrenado desde cero sobre Reuters; perplejidad de test 64,98 |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Preentrenado en WebText; mucho mas capaz y con contexto mayor |
| DistilGPT-2 | 82 M | 1024 | MIT | Version destilada de GPT-2; mayor calidad que este modelo con tamano intermedio |
| Modelos GPT-2 diminutos de dominio (p. ej. entrenados desde cero en corpus especificos) | 10-50 M | 128-512 | variable | Comparables en filosofia; el rendimiento depende del corpus y del tokenizador |

La comparativa con GPT-2 small y DistilGPT-2 es la mas directa por familia arquitectonica, aunque este modelo es entre 4 y 7 veces mas pequeno y su contexto es cuatro veces menor. No se dispone de benchmarks comunes para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- El propio autor indica que el modelo no es apto para uso real: es un proyecto educativo.
- Corpus muy pequeno (unos 3 millones de tokens) y modelo diminuto: las salidas son topicales pero a menudo incoherentes.
- Riesgo alto de repeticion y de invencion de hechos (alucinacion), documentado en la model card.
- Ventana de contexto de solo 256 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre texto en ingles, por lo que el rendimiento en castellano es previsiblemente muy bajo.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus Reuters puede introducir sesgos de cobertura economica y geografica.
- Licencia MIT: permite uso comercial y modificacion, pero la calidad del modelo hace desaconsejable su uso en produccion.
- No dispone de ajuste por instrucciones ni de alineacion (RLHF/DPO), por lo que no sigue ordenes de forma fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Induwara02/gpt2-reuters-scratch-5ep
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-t
- Paper de referencia de GPT-2 (arquitectura base): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
