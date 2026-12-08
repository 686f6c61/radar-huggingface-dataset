# Kratim-Budhimata/LLM_is_LinearRegression

## Resumen

LLM_is_LinearRegression es un modelo de generación de texto presentado por el autor Kratim-Budhimata (perfil vinculado a Aviral Vijay) que propone resolver la generación de texto mediante regresión lineal multivariante clásica, sin redes neuronales, sin mecanismo de atención y sin GPU. El modelo se distribuye a través de un repositorio de Hugging Face con código personalizado (`trust_remote_code`) y un cuaderno reproducible (`LLM_is_Linear_Regression.ipynb`) que, según el autor, permite verificar sus afirmaciones. La tesis central de la model card es que un LLM puede entenderse como un problema de regresión, apoyándose en que la clasificación es una forma de regresión con fronteras de decisión.

El modelo se describe como no autorregresivo, de un solo disparo (single-shot) y de "modelo adelantado en el tiempo" (ahead-of-time), entrenado con el split principal del dataset `openai/gsm8k`. El autor reporta métricas de BLEU del 93 % y exact match del 100 %, aunque estas cifras corresponden explícitamente al conjunto de entrenamiento, no a un conjunto de evaluación independiente, lo que limita severamente su valor como indicador de generalización.

La relevancia de esta ficha es fundamentalmente crítica: el repositorio ocupa 0.0 GB, no declara pipeline, no publica arquitectura de red ni pesos en formatos convencionales (safetensors, GGUF), y sus afirmaciones de rendimiento no están contrastadas con benchmarks estándar de evaluación. Debe interpretarse como una propuesta conceptual y una demostración metodológica más que como un modelo desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión lineal multivariante con fronteras de decisión (no autorregresiva, sin redes neuronales ni atención) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos en formatos cuantizables) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | joblib (según tags del repositorio); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada no es un transformer ni un modelo híbrido: el autor afirma que la generación se resuelve con regresión lineal multivariante sobre un eje dependiente (Y) expresado como array de flotantes, complementada con lógica de fronteras de decisión. El modelo se define como no autorregresivo y de un solo disparo, es decir, genera la salida completa sin decodificación token a token. La integración con `transformers` se justifica en la model card como una decisión de ergonomía para desarrolladores, no como una dependencia arquitectónica; la implementación de referencia es el cuaderno reproducible incluido.

En cuanto a datos de entrenamiento, solo se declara el uso del split principal de `openai/gsm8k` (problemas aritméticos de primaria en inglés). No se especifica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. Las métricas reportadas (BLEU 93 %, exact match 100 %) se calculan sobre el conjunto de entrenamiento, lo que constituye una evaluación in-sample y no permite inferir capacidad de generalización. No se documentan innovaciones técnicas verificables más allá de la propia propuesta conceptual de sustituir la atención por regresión.

## Capacidades

- Generación de texto en inglés mediante un esquema no autorregresivo de un solo disparo.
- Resolución de problemas aritméticos del estilo GSM8K, presumiblemente por memorización del conjunto de entrenamiento.
- Ejecución determinista: el autor sostiene que la misma entrada produce siempre la misma salida.
- Funcionamiento sin GPU, sobre CPU y con bibliotecas de machine learning clásico (scikit-learn, joblib).
- Integración nominal con la API de `transformers` mediante `AutoModel` y `trust_remote_code=True`, exponiendo un método `predict`.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se declara capacidad multilingüe más allá del inglés.

## Casos de uso

- Demostración educativa de los fundamentos de la regresión: el cuaderno reproducible permite ilustrar cómo se relacionan clasificación, regresión y generación de texto en un curso de introducción a machine learning.
- Prueba de concepto en entornos sin GPU: al ejecutarse en CPU con scikit-learn, sirve para experimentar con generación de texto en hardware muy limitado, aceptando una calidad muy restringida.
- Verificación de afirmaciones metodológicas: investigadores pueden reproducir el cuaderno para comprobar si las métricas reportadas se sostienen y en qué condiciones.
- Generación de respuestas sobre un dominio estrecho y cerrado: si el problema se limita a plantillas aritméticas similares a las de GSM8K, el enfoque podría producir salidas plausibles dentro de ese vocabulario acotado.
- Estudio de determinismo en sistemas generativos: útil para analizar escenarios donde se requiere reproducibilidad estricta de la salida, como auditoría de pipelines.
- Material de discusión sobre evaluación: las métricas in-sample del repositorio sirven como caso práctico para enseñar por qué el exact match sobre entrenamiento no es un indicador válido de rendimiento.

## Benchmarks y rendimiento

| Benchmark | Conjunto | Métrica | Resultado reportado |
|---|---|---|---|
| GSM8K | Split principal, conjunto de entrenamiento | BLEU | 93 % |
| GSM8K | Split principal, conjunto de entrenamiento | Exact match | 100 % |

No se han publicado resultados de benchmarks en la información disponible para conjuntos de test, validación ni comparaciones con modelos de referencia. Las cifras anteriores son in-sample y no comparables con evaluaciones estándar de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor afirma que no requiere GPU.
- GPU recomendadas: ninguna; el diseño apunta a ejecución en CPU.
- Cabe en cualquier GPU consumer y en CPU convencional, según la model card.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; el cuaderno reproducible con scikit-learn y joblib. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor afirma que sería "al menos 1000 veces más rápido" que los métodos transformer, pero no aporta mediciones, metodología ni hardware de referencia; debe considerarse una afirmación no verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLM_is_LinearRegression | no disponible | no disponible | Regresión lineal, no autorregresivo | MIT | Hugging Face, repo de 0.0 GB |
| GPT-2 small | 124 M | 1024 tokens | Transformer autorregresivo | MIT | Hugging Face |
| TinyLlama 1.1B | 1.1 B | 2048 tokens | Transformer autorregresivo | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0.5 B | 32 768 tokens | Transformer autorregresivo | Apache 2.0 | Hugging Face |

La comparación es estructuralmente desigual: los tres modelos de referencia son transformers con pesos publicados, evaluaciones en benchmarks estándar y ecosistema de despliegue maduro. LLM_is_LinearRegression no publica pesos en formatos convencionales ni resultados en conjuntos de test, por lo que no es posible establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Las métricas reportadas (BLEU 93 %, exact match 100 %) se calculan sobre el conjunto de entrenamiento; no hay evidencia de generalización a datos no vistos.
- El alcance lingüístico declarado es únicamente inglés, sin soporte multilingüe.
- El dominio de entrenamiento declarado es GSM8K (aritmética de primaria); no hay indicios de capacidad general de generación de texto.
- La afirmación de ausencia de alucinación por determinismo es metodológicamente incorrecta: un sistema determinista puede producir salidas erróneas de forma reproducible.
- No se publican pesos en safetensors ni GGUF, lo que impide su uso con herramientas estándar de cuantización e inferencia.
- El uso de `trust_remote_code=True` implica ejecutar código arbitrario del autor; debe auditarse antes de cualquier despliegue.
- No se documentan sesgos, composición del dataset ni procesos de filtrado, por lo que no es posible evaluar riesgos de sesgo.
- La licencia MIT permite uso comercial, pero la ausencia de evaluación fuera de muestra desaconseja cualquier aplicación en producción.
- El repositorio tiene 49 descargas y 1 like, sin señales de validación por parte de la comunidad.
- Las afirmaciones sobre extensión a imagen y vídeo son especulativas y no están respaldadas por artefactos en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kratim-Budhimata/LLM_is_LinearRegression
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/openai/gsm8k
- LinkedIn del autor: https://in.linkedin.com/in/aviral-vijay-299b5886
- Contacto declarado: connect@kratimbudhimata.com
- Cuaderno reproducible: `LLM_is_Linear_Regression.ipynb`, incluido en el repositorio del modelo
