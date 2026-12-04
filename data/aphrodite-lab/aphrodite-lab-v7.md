# aphrodite-lab/aphrodite-lab-v7

## Resumen

Aphrodite-lab-v7 es un modelo de lenguaje publicado en Hugging Face por la organización aphrodite-lab bajo una licencia Apache 2.0. El repositorio contiene pesos en formato safetensors etiquetados con la familia `gemma4`, lo que sugiere que se trata de un modelo derivado o ajustado a partir de la arquitectura Gemma de cuarta generación de Google. El recuento real de parámetros en los tensores safetensors asciende a 31.273.088.876 (aproximadamente 31,3 mil millones), y el tamaño total del repositorio es de 62,6 GB, coherente con pesos en precisión de 16 bits.

El modelo es relevante por su tamaño —en la franja de 30B, un rango habitual para despliegues de alta calidad en una sola GPU profesional— y por su licencia permisiva, que facilita el uso comercial. Sin embargo, la información pública es muy limitada: el repositorio está restringido (gated), no declara pipeline, idiomas soportados ni detalles de entrenamiento, y no se han publicado resultados de benchmarks.

La ficha que sigue recoge exclusivamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no se ha podido confirmar. No se debe asumir ninguna capacidad (visión, tool calling, contexto largo) sin validación empírica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de familia `gemma4`; se presume transformer decoder-only, sin confirmar) |
| Parametros totales | 31.273.088.876 (31,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el proceso de entrenamiento, la composición del dataset, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO. La única señal disponible es la etiqueta `gemma4` en los metadatos del repositorio, que apunta a una base de la familia Gemma 4 de Google, pero no se confirma si se trata de un fine-tuning, una destilación, una fusión de modelos o un entrenamiento desde cero sobre dicha arquitectura.

El recuento de parámetros (31,3B) y el tamaño del repositorio (62,6 GB) son compatibles con pesos en bf16/fp16 sin cuantizar. No hay información sobre innovaciones técnicas (atención lineal, decodificación especulativa, modos de razonamiento) ni sobre la ventana de contexto efectiva. Cualquier afirmación al respecto sería especulativa y debe validarse con pruebas propias.

## Capacidades

No se han documentado capacidades específicas en la información disponible. A partir de la etiqueta de familia y del tamaño, cabe esperar las capacidades genéricas de un modelo decoder-only de ~31B (generación de texto, razonamiento, código), pero esto no está confirmado:

- Generación de texto y razonamiento: presumible por el tamaño y la familia, sin datos publicados.
- Código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que no hay documentación de capacidades, los siguientes casos son escenarios plausibles para un modelo de ~31B con licencia Apache 2.0, que el usuario debe validar antes de adoptar en producción:

- Generación de texto asistida en aplicaciones internas: un modelo de 31,3B puede ofrecer respuestas de mayor calidad que alternativas de 7-8B en tareas de redacción, resumen y reescritura, con la ventaja de una licencia permisiva para uso comercial.
- Fine-tuning específico de dominio: al publicarse en safetensors y con licencia Apache 2.0, es candidato para ajuste supervisado (SFT) o LoRA sobre datos propios (legal, sanitario, atención al cliente), siempre que se confirme la arquitectura base.
- Investigación en alineación y evaluación: útil como punto de partida para experimentos de RLHF/DPO o para comparar comportamientos frente a modelos de la misma escala.
- Despliegue self-hosted con soberanía de datos: al no depender de una API externa, encaja en entornos con requisitos de privacidad (banca, sector público) que exijan inferencia local.
- Prototipado de asistentes conversacionales: para pruebas de concepto de chatbots multi-turno donde la latencia no sea crítica y se pueda servir en una GPU profesional.
- Evaluación comparativa interna: como baseline de ~31B frente a modelos de tamaño similar para decidir qué modelo adoptar en un pipeline concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16, ~62,6 GB solo para los pesos, más overhead de KV cache; se recomienda al menos 80 GB de VRAM para contexto moderado. En cuantización de 8 bits, ~32 GB; en 4 bits, ~16-20 GB (estimaciones teóricas, no verificadas con este modelo).
- GPU recomendadas: A100 80GB, H100 80GB, H200; para cuantización agresiva, RTX 4090 (24 GB) o RTX 6000 Ada (48 GB).
- ¿Cabe en GPU de consumo? En bf16 no; en cuantización 4 bits podría caber en una RTX 4090 de 24 GB, sujeto a validación.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (requiere convertir a GGUF, no publicado), SGLang. No se confirman integraciones oficiales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parámetros y licencia. Las alternativas indicadas son referencias de la misma franja de tamaño; no se ha verificado que aphrodite-lab-v7 sea comparable en calidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aphrodite-lab-v7 | 31,3B | No disponible | Apache 2.0 | Gated en Hugging Face |
| Gemma 2 27B (Google) | 27B | 8K (estándar) | Gemma license | Público |
| Qwen2.5 32B (Alibaba) | 32,5B | 128K (según variante) | Apache 2.0 (mayoría) | Público |
| Mistral Small 24B | 24B | 32K-128K | Apache 2.0 | Público |

Los datos de contexto y licencia de las alternativas son orientativos y deben confirmarse en sus respectivas model cards.

## Limitaciones y advertencias

- Información pública mínima: no hay model card detallada, ni pipeline declarado, ni idiomas, ni benchmarks; el usuario asume el riesgo de evaluar el modelo por su cuenta.
- Repositorio restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la automatización en CI/CD.
- Sesgos conocidos: no disponible; al no documentarse el dataset de entrenamiento, no se pueden anticipar sesgos de género, idioma o dominio.
- Riesgo de alucinación: no cuantificado; sin benchmarks ni evaluación de fidelidad, debe tratarse como riesgo alto en producción.
- Limitaciones de contexto e idioma: no disponibles; no asumir ventanas largas ni cobertura multilingüe sin pruebas.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que los pesos base (etiqueta `gemma4`) no impongan restricciones adicionales de la licencia Gemma de Google; este punto no está aclarado en la información disponible.
- Procedencia incierta: no se confirma si es un fine-tuning autorizado de Gemma 4, una fusión o un entrenamiento propio; la responsabilidad de verificar el cumplimiento de licencias recae en el usuario.
- Fecha de creación (2026-11-30) y bajo número de descargas (11): modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/aphrodite-lab/aphrodite-lab-v7
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos relacionados con este modelo; los resultados obtenidos corresponden únicamente a la figura mitológica homónima y no son relevantes.
