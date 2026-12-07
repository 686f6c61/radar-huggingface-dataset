# IvmeLabs/Ivme-Conversate-XL-v1.1-Base

## Resumen

Ivme-Conversate-XL-v1.1-Base es un modelo de lenguaje de tipo decoder-only denso con 125.553.408 parámetros, desarrollado desde cero por IvmeLabs y publicado bajo licencia Apache 2.0. Forma parte de la familia Conversate y su nombre en clave interno es "Large Apple 1.1". Está entrenado exclusivamente en inglés y se distribuye como modelo base, sin ajuste por instrucciones, pensado para investigación y para servir de punto de partida a fine-tunings posteriores.

Su relevancia técnica es doble. Por un lado, documenta un fallo real de entrenamiento: durante la primera fase, los 25 tensores de escala de RMSNorm (12 capas más la normalización de salida) no se actualizaron y permanecieron en su valor de inicialización, presuntamente por un kernel de normalización fusionado que no retropropagaba correctamente hacia su parámetro de escala. Por otro, la versión 1.1 es el resultado de una segunda fase de 5B tokens adicionales con una implementación de normalización corregida, que recupera parte del rendimiento perdido.

La arquitectura es un transformer clásico de 12 capas, dimensión oculta 768, 12 cabezas de atención de dimensión 64, SwiGLU con dimensión intermedia 3072, embeddings posicionales rotatorios y embeddings de entrada y salida compartidos. El contexto máximo es de solo 1024 tokens y el vocabulario de 16.000 tokens BPE. El autor ha marcado explícitamente la model card con un aviso de que el modelo está roto y desaconseja su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, pre-norm con RMSNorm, SwiGLU, RoPE (theta = 10000), sin términos de sesgo, embeddings de entrada y salida compartidos |
| Parametros totales | 125.553.408 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors en bfloat16; no se documentan GGUF ni cuantizaciones de terceros) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código de arquitectura propio en `modeling_ivme.py` (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño estándar de un transformer decoder-only con 12 capas, hidden size 768, 12 cabezas de atención de 64 dimensiones cada una, feed-forward SwiGLU con dimensión intermedia 3072 y normalización RMSNorm en configuración pre-norm. Usa embeddings posicionales rotatorios con theta 10000, no emplea términos de sesgo y comparte los embeddings de entrada y salida. El vocabulario es de 16.000 tokens BPE y la longitud máxima de secuencia es de 1024 tokens. La arquitectura no es una clase nativa de transformers, sino que se define en el fichero `modeling_ivme.py` del propio repositorio, lo que obliga a cargar el modelo con `trust_remote_code=True`.

El entrenamiento se realizó en dos fases sobre un total de 10B tokens, con una mezcla de datos compuesta por DCLM-baseline, FineWeb-Edu y FineMath como corpus principal, complementada con Wikipedia en inglés y Project Gutenberg en inglés. La misma mezcla se usó en ambas fases. La optimización combinó Muon para las matrices de peso bidimensionales y AdamW para embeddings y parámetros de normalización. Todo el entrenamiento se ejecutó en una única GPU AMD Instinct MI300X con ROCm y PyTorch en precisión bfloat16, un dato poco habitual que conviene destacar por su valor como referencia de viabilidad de entrenamiento en hardware AMD.

El incidente técnico central es que, en la primera fase, los 25 tensores de escala de RMSNorm no se actualizaron, supuestamente por un kernel de normalización fusionado que no retropropagaba hacia su parámetro de escala bajo la configuración utilizada. El autor señala que la causa no se ha verificado de forma independiente contra la combinación exacta de hardware y librerías, por lo que debe tratarse como probable y no confirmada. La segunda fase continuó desde el checkpoint de la primera durante 5B tokens adicionales con una implementación de normalización corregida y una tasa de aprendizaje máxima más baja.

## Capacidades

- Generación de texto autoregresiva en inglés, como modelo base sin ajuste por instrucciones.
- Modelado de lenguaje y continuación de texto; no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- Razonamiento lingüístico básico a nivel de sintaxis y gramática, medido con BLiMP.
- Resolución de preguntas de conocimiento elemental, evaluado con ARC-Easy.
- Capacidad matemática incipiente derivada de la inclusión de FineMath en el corpus, aunque sin evaluación publicada específica.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de modo de razonamiento explícito, visión, audio ni otras modalidades.
- Monolingüe en inglés; no se documenta capacitación multilingüe.

## Casos de uso

- Investigación sobre fallos de entrenamiento: el modelo es un caso documentado y reproducible de cómo un kernel de normalización defectuoso deja sin entrenar los parámetros de escala de RMSNorm, útil para diseñar diagnósticos de checkpoints y comparaciones contra los pesos iniciales.
- Estudio de recuperación tras un fallo: la comparación entre el checkpoint de la fase 1 y el de la fase 2 permite analizar cuánto rendimiento se recupera al reentrenar con la normalización corregida durante 5B tokens adicionales, con métricas concretas de BLiMP, ARC-Easy y perplejidad en WikiText-2.
- Punto de partida para fine-tuning en inglés: al ser un modelo base de 125M parámetros con licencia Apache 2.0, puede ajustarse para tareas concretas de clasificación o generación con requisitos de cómputo muy bajos.
- Referencia de entrenamiento en hardware AMD: sirve como ejemplo práctico de un pipeline completo con ROCm, PyTorch y una MI300X, incluyendo el uso de Muon y AdamW en el mismo entrenamiento.
- Experimentos de tokenización con vocabulario reducido: su vocabulario de 16.000 tokens BPE permite estudiar el compromiso entre tamaño de embedding y cobertura léxica en modelos pequeños.
- Docencia y prototipado de arquitecturas: el código propio en `modeling_ivme.py` es un ejemplo legible de una implementación de transformer decoder-only con RoPE, SwiGLU y RMSNorm para quienes quieran entender la mecánica interna.
- Evaluación de riesgos de `trust_remote_code`: útil como caso de estudio sobre la necesidad de auditar código remoto antes de cargar pesos en un entorno de producción.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor comparan el checkpoint de la fase 1 con el checkpoint final de la fase 2. No se aportan comparaciones con otros modelos.

| Metrica | Fase 1 | Checkpoint v1.1 (fase 2) |
|---|---|---|
| BLiMP | 75,71 % | 78,94 % |
| ARC-Easy (accuracy) | 41,54 % | 44,87 % |
| WikiText-2 (perplejidad a nivel de byte) | 2,1639 | 1,9821 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,25 GB para los pesos (125,5M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- En cuantización de 8 bits, el peso se reduce a unos 0,13 GB; en 4 bits, a unos 0,07 GB, aunque el autor no publica versiones cuantizadas y habría que generarlas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para entrenamiento y fine-tuning conviene una GPU con 16 GB o más. El entrenamiento original se realizó en una AMD Instinct MI300X.
- Cabe en GPU consumer sin problemas, incluidas GPUs de gama baja y de portátiles con 6-8 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada complica su uso en estos runners sin conversión previa.
- Latencia y throughput: no disponibles. Con 125M parámetros y contexto de 1024 tokens, el throughput esperado es alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Ivme-Conversate-XL-v1.1-Base | 125,5M | 1024 | Apache 2.0 | Marcado como roto por el autor; base, solo inglés |
| GPT-2 (124M) | 124M | 1024 | MIT | Base histórica, ampliamente disponible y estable |
| Pythia-160M | 160M | 2048 | Apache 2.0 | Base de investigación con checkpoints intermedios |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Base moderna con mejor rendimiento declarado |

La comparación de rendimiento con estas alternativas no está disponible, ya que el autor no publica MMLU, HellaSwag ni otras métricas comunes que permitan situar el modelo frente a GPT-2, Pythia o SmolLM. El contexto de 1024 tokens es la mitad que el de Pythia-160M y SmolLM-135M, y el vocabulario de 16.000 tokens es notablemente más pequeño que el de sus competidores, lo que penaliza la eficiencia de tokenización en inglés.

## Limitaciones y advertencias

- El autor ha marcado el modelo como roto y recomienda explícitamente dejar de usarlo. Cualquier uso en producción debe considerar esta advertencia como bloqueante.
- El fallo de normalización de la primera fase no está confirmado en su causa raíz y el autor advierte de que otros modelos entrenados con el mismo kernel y configuración podrían presentar el mismo problema.
- No está ajustado por instrucciones: no sigue instrucciones, no mantiene formatos conversacionales y no es adecuado como asistente directo.
- Fiabilidad factual limitada y razonamiento multi-paso escaso, propios de un modelo de 125M parámetros; riesgo alto de alucinación y de generar texto plausible pero incorrecto.
- Contexto máximo de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Monolingüe en inglés; no hay evidencia de competencia en castellano ni en otros idiomas.
- Requiere `trust_remote_code=True` y ejecuta código del repositorio (`modeling_ivme.py`), lo que introduce un riesgo de seguridad que debe auditarse antes de cargar el modelo.
- Licencia Apache 2.0, que permite uso comercial y modificación, pero el estado técnico del modelo hace desaconsejable cualquier despliegue comercial sin una validación exhaustiva.
- No se documentan sesgos específicos, pero al entrenarse sobre DCLM-baseline, FineWeb-Edu, FineMath, Wikipedia y Gutenberg, hereda los sesgos presentes en esos corpus web y de dominio público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IvmeLabs/Ivme-Conversate-XL-v1.1-Base
- Organización IvmeLabs: https://huggingface.co/IvmeLabs
- Logo del modelo: https://cdn-uploads.huggingface.co/production/uploads/670562d6ac129959c16f84d4/HsQXUoC_SharUpQAPJVIQ.png
