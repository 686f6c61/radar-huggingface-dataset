# NaveenSandaruwan/gpt2-reuters-scratch-2epochs

## Resumen

GPT-2 Reuters – 2 Epochs es un modelo de lenguaje causal de arquitectura GPT-2 entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) por el usuario NaveenSandaruwan sobre un corpus de artículos de la agencia Reuters. Con 16.602.624 parámetros, 4 capas de transformer, 4 cabezas de atención y un tamaño oculto de 256, se sitúa muy por debajo de los GPT-2 convencionales en capacidad, y su propósito es experimental y educativo: aprender patrones lingüísticos y terminología del dominio periodístico-financiero.

El modelo emplea un tokenizador específico del corpus (GPT-2 Reuters Tokenizer) con un vocabulario de 52.000 tokens y una longitud máxima de secuencia de 512. Fue entrenado durante solo 2 épocas con el Trainer de Hugging Face, lo que se traduce en una pérdida de validación de 5,5455 y una perplejidad de validación de 256,08 (207,57 en test). Estos valores indican un ajuste limitado: el modelo ha visto muy pocos tokens y no ha convergido a un régimen de generación de texto coherente a escala.

Su relevancia es acotada pero clara para quien investiga: sirve como referencia reproducible de entrenamiento from scratch, como baseline de perplejidad en el dominio Reuters y como banco de pruebas para comparar duraciones de entrenamiento o tokenizadores. No es un modelo apto para producción, razonamiento, código ni instrucciones, y su licencia figura como "other" sin especificación concreta, lo que limita su uso comercial sin aclaración del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, causal) |
| Parametros totales | 16.602.624 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de llama.cpp/GGUF, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | other / unspecified (sin términos concretos publicados) |
| Formato de pesos | safetensors |
| Capas de transformer | 4 |
| Cabezas de atencion | 4 |
| Tamano oculto | 256 |
| Vocabulario | 52.000 tokens |
| Epocas de entrenamiento | 2 |
| Inicializacion | pesos aleatorios (from scratch) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT-2 con 4 capas, 4 cabezas de atención y dimensión oculta de 256, lo que da lugar a los 16,6 millones de parámetros. El modelo se inicializó con pesos aleatorios y se entrenó de forma autorregresiva para predicción del siguiente token. El tokenizador asociado es el GPT-2 Reuters Tokenizer, con vocabulario de 52.000 entradas, adaptado al corpus periodístico.

El corpus de entrenamiento es el Reuters Articles Dataset (ingeniumacademy/reuters_articles), con 17.262 artículos de entrenamiento, 2.158 de validación y 2.158 de test. Cada artículo combina título y cuerpo en una sola secuencia, tokenizada y agrupada en bloques de 512 tokens: 5.468 bloques de entrenamiento, 736 de validación y 581 de test. La configuración de entrenamiento incluye learning rate 5e-4, batch size 4, acumulación de gradientes de 4 pasos, weight decay 0,01, 100 pasos de warmup y evaluación por época con selección del checkpoint de menor pérdida de validación. El entrenamiento completo duró 4,30 minutos. No se documenta RLHF, DPO, decodificación especulativa ni innovaciones de atención; es un entrenamiento causal estándar.

## Capacidades

- Generación de texto autorregresiva en inglés, limitada a secuencias de hasta 512 tokens.
- Predicción del siguiente token y modelado de lenguaje causal en el dominio de noticias y finanzas.
- Reproducción de estructuras y terminología propias del corpus Reuters (titulares, cuerpo de noticia, vocabulario económico).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Multilingüismo: únicamente inglés; no se documenta soporte de otros idiomas.
- No está ajustado a instrucciones ni a conversación.

## Casos de uso

- Baseline académico de modelado de lenguaje: sirve para comparar perplejidad y pérdida frente a variantes con más épocas o mayor tamaño, dentro de un mismo corpus Reuters y con el mismo tokenizador.
- Estudio de tokenizadores de dominio: permite evaluar cómo un vocabulario de 52.000 tokens adaptado a noticias afecta a la compresión y a la perplejidad en comparación con el tokenizador GPT-2 original.
- Experimentos educativos de entrenamiento from scratch: su coste de entrenamiento (4,30 minutos) y su tamaño (0,1 GB) lo hacen idóneo para prácticas de ajuste de hiperparámetros en cursos de NLP.
- Generación de titulares sintéticos para aumento de datos: con temperatura controlada puede producir borradores de titulares con estilo periodístico, útiles como datos aumentados de baja fidelidad en pipelines de clasificación.
- Pruebas de infraestructura de despliegue: al caber en cualquier GPU consumer e incluso en CPU, se usa para validar pipelines de vLLM, TGI o transformers antes de migrar a modelos mayores.
- Investigación sobre detección de texto generado: su salida repetitiva y su perplejidad alta (207,57 en test) proporcionan un caso de estudio de texto generado de baja calidad para calibrar clasificadores.
- Docencia sobre limitaciones de escala: ejemplifica de forma medible por qué 16,6 millones de parámetros y 2 épocas no bastan para coherencia a nivel de documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de pérdida y perplejidad sobre los splits del corpus Reuters:

| Metrica | Resultado |
|---|---:|
| Pérdida de entrenamiento | 6,5014 |
| Pérdida de validación | 5,5455 |
| Pérdida de test | 5,3355 |
| Perplejidad de validación | 256,08 |
| Perplejidad de test | 207,57 |
| Tiempo de entrenamiento | 4,30 minutos |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 66 MB para los pesos (16,6 M de parámetros × 4 bytes), más overhead de activaciones y del tokenizador; en la práctica cabe en cualquier GPU.
- VRAM estimada en fp16/bf16: unos 33 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (el modelo está marcado como endpoints_compatible), y conversión a GGUF para llama.cpp u Ollama si se desea.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia en GPU consumer es de milisegundos por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| GPT-2 Reuters – 2 Epochs | 16,6 M | 512 | From scratch, 2 épocas, corpus Reuters | other / unspecified | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 | Preentrenado web, multilingüe parcial | MIT | Hugging Face, ampliamente replicado |
| DistilGPT-2 | 82 M | 1.024 | Destilado de GPT-2 | Apache 2.0 | Hugging Face |
| GPT-2 Reuters – 2 Epochs frente a GPT-2 small | 7,5 veces menos parámetros | 2 veces menos contexto | Dominio restringido, sin preentrenamiento | Licencia más restrictiva | Menor ecosistema |

La comparación relevante es con GPT-2 small y DistilGPT-2: ambos superan en parámetros, contexto y calidad de generación esperada, y ofrecen licencias permisivas. El modelo Reuters solo es preferible cuando el objetivo es un baseline de dominio con entrenamiento reproducible y coste mínimo.

## Limitaciones y advertencias

- Tamaño muy reducido (16,6 M de parámetros) y solo 2 épocas: genera texto repetitivo, incompleto o factualmente incorrecto con frecuencia.
- Perplejidad de validación de 256,08, señal de un ajuste pobre y de baja fluidez esperada.
- Sesgos: al entrenarse solo con artículos de Reuters en inglés, hereda el sesgo editorial y temático del corpus; no se documenta ninguna mitigación.
- Riesgo alto de alucinación: no debe usarse como fuente de información financiera o factual verificada.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Solo inglés; sin capacidades multilingües.
- No está ajustado a instrucciones ni a diálogo; no responde a prompts conversacionales de forma fiable.
- Licencia "other" sin términos publicados: el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- Sin datos de benchmarks estándar ni evaluación de seguridad; no apto para producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaveenSandaruwan/gpt2-reuters-scratch-2epochs
- Dataset Reuters Articles: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador GPT-2 Reuters: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
