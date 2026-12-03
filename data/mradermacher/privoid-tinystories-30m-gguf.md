# mradermacher/Privoid-TinyStories-30M-GGUF

## Resumen

Privoid-TinyStories-30M es un modelo de lenguaje de tipo "small language model" (SLM) de 29.893.120 parámetros, desarrollado originalmente por Privoid-ai y cuantizado en formato GGUF por mradermacher. Está entrenado desde cero (from-scratch) sobre el dataset TinyStories de Ronen Eldan, un corpus sintético de historias cortas en inglés diseñado para que modelos muy pequeños adquieran capacidades básicas de generación de texto coherente. El modelo base se publica bajo licencia Apache 2.0 y esta versión GGUF facilita su despliegue en entornos con recursos muy limitados.

La relevancia de este modelo radica en su tamaño extremadamente reducido (menos de 30 millones de parámetros, 0,3 GB de repositorio) y en su orientación a la generación de historias infantiles en inglés. No es un modelo de propósito general: su entrenamiento sobre TinyStories implica que su vocabulario y dominio están acotados a narrativa simple. Esta versión GGUF de mradermacher ofrece 12 cuantizaciones distintas (desde Q2_K hasta f16) para adaptarse a distintos compromisos entre calidad y uso de memoria.

Arquitectura tipo llama (según los tags del repositorio), tokenizador SentencePiece y soporte únicamente para inglés. Es un modelo útil para experimentación educativa, pruebas de pipelines de cuantización y despliegue en hardware de gama muy baja, no para tareas de producción complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (según tags del repo) |
| Parametros totales | 29.893.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo base Privoid-TinyStories-30M es un transformer de tipo llama entrenado desde cero sobre el dataset roneneldan/TinyStories, un corpus sintético de historias cortas en inglés generado con GPT-3.5/GPT-4 y diseñado específicamente para estudiar la emergencia de capacidades lingüísticas en modelos muy pequeños. El tokenizador es SentencePiece. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

Esta versión GGUF es una cuantización estática del modelo original, realizada por mradermacher con la herramienta de conversión a formato GGUF (convert_type: hf). Según la model card, no se han publicado cuantizaciones con imatrix o ponderadas por el autor en el momento de la publicación. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto narrativo corto en inglés, orientado a historias simples de estilo infantil (dominio TinyStories).
- Generación de texto autoregresiva estándar; no se documentan capacidades de razonamiento, código o matemáticas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: únicamente inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Experimentación educativa con modelos de lenguaje: sirve para ilustrar el funcionamiento de un transformer pequeño y el efecto de distintas cuantizaciones sobre la calidad de generación en un corpus controlado.
- Pruebas de pipelines de cuantización: al ofrecer 12 variantes GGUF, permite comparar perplejidad y calidad entre Q2_K, Q4_K_M, Q8_0 y f16 en un modelo de menos de 30M de parámetros.
- Despliegue en hardware de gama muy baja: con cuantizaciones de ~0,1 GB, puede ejecutarse en Raspberry Pi, móviles o CPUs sin GPU, útil para demos de inferencia local.
- Generación de cuentos infantiles sintéticos en inglés para pruebas de sistemas de recomendación o filtrado de contenido, siempre con revisión humana.
- Benchmark de referencia en investigación sobre TinyStories: permite reproducir experimentos de emergencia de capacidades lingüísticas en modelos pequeños.
- Pruebas de integración con llama.cpp y Ollama en entornos CI/CD para validar cadenas de despliegue de modelos GGUF antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre ~0,1 GB (Q2_K a Q5_K) y ~0,2 GB (f16), según los tamaños de archivo indicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, integradas) e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo original es compatible con transformers.
- Latencia y throughput: no disponibles; por el tamaño (30M de parámetros) se espera inferencia en milisegundos en CPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Privoid-TinyStories-30M (este) | 29,9M | No disponible | Apache 2.0 | GGUF + transformers |
| TinyStories-1M / 33M (Microsoft, referencia) | 1M–33M | No disponible | MIT (según repo original) | transformers |
| SmolLM-135M | 135M | 2.048 tokens | Apache 2.0 | transformers, GGUF |

La comparación con TinyStories de Microsoft es la más directa por dominio y escala; SmolLM-135M es un SLM más capaz pero de mayor tamaño. No se dispone de datos de rendimiento comparativo para este modelo concreto.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre TinyStories, no es adecuado para tareas generales, código, matemáticas o conversación abierta.
- Riesgo alto de alucinación y de generar texto incoherente fuera del estilo de historias infantiles.
- Solo inglés; no soporta castellano ni otros idiomas.
- Longitud de contexto no documentada; probablemente muy limitada, lo que restringe conversaciones multi-turno.
- Sesgos: al derivar de un corpus sintético generado por modelos mayores, puede heredar sesgos de esos modelos generadores; no se documentan evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en producción real más allá de demos o experimentos.
- No se han publicado cuantizaciones imatrix/ponderadas por el autor; las estáticas pueden degradar más la calidad en cuantizaciones bajas (Q2_K, Q3_K).
- La model card no documenta la longitud de contexto ni los datos exactos de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Privoid-TinyStories-30M-GGUF
- Modelo base: https://huggingface.co/Privoid-ai/Privoid-TinyStories-30M
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Página de descargas del autor: https://hf.tst.eu/model#Privoid-TinyStories-30M-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
