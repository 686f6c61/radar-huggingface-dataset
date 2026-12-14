# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-b-s1

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-eng-b-s1 es un modelo de lenguaje de 124.979.328 parámetros desarrollado por AdaptiveChunking dentro del proyecto de investigación beetle-hnet. Se trata de un modelo byte-level basado en la arquitectura H-Net, entrenado con un objetivo de "parity" y un esquema de chunking dinámico (dynamic-chunking) cuyo foco experimental es la tokenización adaptativa a nivel de byte en lugar de vocabularios subword convencionales.

El modelo se entrena sobre un corpus multilingüe (inglés, alemán, vietnamita, turco, finés, ruso, griego, hindi, tamil, tailandés, chino y birmano) con un presupuesto de 17.566 pasos de 32 secuencias de 2.048 bytes cada uno, lo que arroja aproximadamente 1.150 millones de bytes procesados en esta ejecución. El sufijo "monolingual-fineweb-2b-eng" sugiere una variante orientada a inglés sobre FineWeb, aunque la model card lista doce idiomas en el entrenamiento.

Su relevancia es fundamentalmente de investigación: explora cómo un modelo byte-level con mecanismos de chunking dinámico puede procesar texto sin tokenizador externo, un área activa en eficiencia de tokenización y robustez multilingüe. El repositorio incluye checkpoints intermedios en un esquema logarítmico y sondas de frontera FLORES+, lo que lo hace útil para estudiar la evolución del aprendizaje y la segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hnet), byte-level con dynamic-chunking |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 2.048 bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | entrenamiento con en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; cobertura efectiva no evaluada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch), con tensores tied almacenados una sola vez |
| Objetivo de entrenamiento | parity |
| Esquema de chunking | schedule B, dechunk=ema |
| Semilla | 1 |
| Pasos de entrenamiento | 17.566 x 32 x 2.048 bytes |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura H-Net implementada en el repositorio beetle-hnet, con `architecture=hnet` y `objective=parity`. Se trata de un transformer byte-level que incorpora un mecanismo de chunking dinámico: en lugar de depender de un tokenizador BPE o SentencePiece fijo, el modelo agrupa bytes en unidades de longitud variable mediante un módulo de dechunking con media exponencial móvil (dechunk=ema) y un esquema de programación de fases (schedule=B). Los pesos están atados (tied weights), de modo que `model.safetensors` almacena cada tensor una sola vez y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados.

El entrenamiento se realizó durante 17.566 pasos con batches de 32 secuencias de 2.048 bytes, sobre un corpus que abarca doce idiomas. La model card no detalla la composición exacta del dataset ni si hubo fases de RLHF o DPO; el objetivo declarado es "parity", lo que sugiere una tarea de reconstrucción o predicción byte a byte más que un ajuste por preferencias. El repositorio organiza los checkpoints en ramas `step-N` siguiendo una programación logarítmica por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k) e incluye el estado completo del entrenador para reanudación, además de sondas de frontera FLORES+ en la rama `main` una vez finalizado el run.

## Capacidades

- Generación y modelado de texto a nivel de byte, sin tokenizador subword externo.
- Procesamiento multilingüe declarado sobre doce idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my), con especial énfasis en inglés por el sufijo del nombre.
- Segmentación adaptativa mediante chunking dinámico, potencialmente útil para estudiar fronteras de palabras y morfemas.
- Reanudación de entrenamiento desde checkpoints intermedios con estado completo del entrenador.
- Evaluación de fronteras mediante sondas FLORES+ incluidas en el repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en tokenización byte-level: permite comparar el rendimiento de un modelo sin tokenizador frente a variantes BPE del mismo tamaño, usando los checkpoints intermedios para analizar la curva de aprendizaje.
- Estudio de chunking dinámico: los checkpoints en ramas `step-N` permiten inspeccionar cómo evoluciona la segmentación (dechunk=ema) a lo largo del entrenamiento y validar hipótesis sobre fronteras de palabras.
- Evaluación multilingüe de robustez: al operar sobre bytes, puede procesar idiomas con escrituras diversas (tamil, birmano, tailandés) sin depender de cobertura de vocabulario, útil para analizar sesgos de tokenización.
- Reproducción de experimentos: el estado resumible del entrenador y la configuración completa permiten replicar el run con la misma semilla y programación de fases.
- Análisis de fronteras con FLORES+: las sondas incluidas sirven para medir la calidad de la segmentación en textos paralelos multilingües.
- Prototipado de pipelines de preprocesado: como modelo pequeño (125M), puede integrarse en experimentos de limpieza y segmentación de corpus antes de entrenar modelos mayores.
- Docencia y experimentación académica: su tamaño reducido y licencia Apache 2.0 facilitan su uso en cursos y laboratorios de procesamiento de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo para pesos (125M parámetros), más overhead de activaciones y del mecanismo de chunking.
- VRAM estimada en fp16/bf16: alrededor de 0,25 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: al ser un modelo de arquitectura H-Net no estándar, no se garantiza compatibilidad directa con vLLM, TGI o llama.cpp; el despliegue requiere el código de beetle-hnet en PyTorch. Ollama y llama.cpp no soportan esta arquitectura salvo conversión manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-eng-b-s1 | 124,98M | no disponible (entrenado a 2.048 bytes) | Byte-level H-Net con chunking dinámico | Apache 2.0 | Hugging Face (repo de 21 GB con checkpoints) |
| GPT-2 small | 124M | 1.024 tokens | Transformer decoder con BPE | MIT | Amplia |
| Pythia-160M | 160M | 2.048 tokens | Transformer decoder con BPE | Apache 2.0 | Amplia |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Transformer decoder con BPE | Apache 2.0 | Amplia |

La comparación directa es limitada: los tres modelos alternativos usan tokenización subword y arquitecturas transformer convencionales, mientras que este modelo apuesta por procesamiento byte-level con chunking dinámico. No hay datos de rendimiento publicados que permitan comparar calidad.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- No se han publicado benchmarks, por lo que se desconoce su calidad real en tareas downstream.
- La arquitectura H-Net no estándar implica que las herramientas habituales (vLLM, llama.cpp, TGI) probablemente no lo soporten sin adaptación.
- El repositorio ocupa 21 GB debido a los múltiples checkpoints y estados del entrenador, lo que complica su descarga y despliegue.
- La model card lista doce idiomas de entrenamiento, pero el nombre indica "monolingual...eng"; la cobertura efectiva por idioma no está evaluada.
- Riesgo de alucinación y sesgos: no documentados, pero esperables en un modelo de 125M entrenado con un presupuesto limitado (~1.150 millones de bytes).
- El objetivo "parity" sugiere una tarea de modelado byte a byte; no se garantiza un ajuste por instrucciones ni comportamiento conversacional.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación hace arriesgado su uso en producción sin validación previa.
- No se documentan salvaguardas de seguridad ni filtros de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-b-s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
