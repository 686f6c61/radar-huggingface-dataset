# coder3101/gemma-4-31B-it-heretic

## Resumen

Gemma-4-31B-it-heretic es una version "decensored" (abliterada) del modelo multimodal google/gemma-4-31B-it, publicada por el usuario coder3101. Se ha generado aplicando la herramienta Heretic v1.2.0 con el metodo Arbitrary-Rank Ablation (ARA) y preservacion de norma de filas sobre las capas 1 a 59 del modelo original. El resultado es un modelo de 30,7B parametros densos con 60 capas que conserva la arquitectura y capacidades del Gemma 4 original, pero con una tasa de rechazos (refusals) muy inferior: 15/100 frente a 99/100 del modelo base, a costa de una divergencia KL de 0,0434 respecto al original.

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina atencion hibrida (sliding window local de 1024 tokens intercalada con atencion global) y soporte multimodal texto-imagen, con una ventana de contexto de 256K tokens y un vocabulario de 262K. La version heretic mantiene el pipeline image-text-to-text, la licencia Apache 2.0 declarada en el repositorio y el formato safetensors para transformers.

Su relevancia actual radica en que ofrece una alternativa sin filtros de seguridad al Gemma 4 de 31B para casos de investigacion, evaluacion de sesgos y aplicaciones donde los rechazos del modelo alineado resultan problematicos, aunque con las advertencias habituales de los modelos abliterados (perdida de calidad medida por KL, posible degradacion en tareas sensibles y riesgos de uso indebido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto-imagen) con atencion hibrida sliding window/global y p-RoPE |
| Parametros totales | 30,7B (modelo base); encoder de vision ~550M adicionales |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas (segun model card del base); lista concreta no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 31B Dense: 60 capas, ventana de atencion local deslizante de 1024 tokens intercalada con capas de atencion global (la ultima capa siempre es global), Keys y Values unificados en las capas globales y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. El vocabulario es de 262K tokens y el encoder de vision ronda los 550M parametros, lo que permite entrada de imagenes con relacion de aspecto y resolucion variable. El pipeline declarado es image-text-to-text.

El proceso de "abliteration" se aplico con Heretic v1.2.0 usando Arbitrary-Rank Ablation con preservacion de norma de filas, sobre el rango de capas 1 a 59, con los siguientes hiperparametros: preserve_good_behavior_weight 0,8438, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 1,0760 y neighbor_count 15. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think segun la model card del base).
- Comprension multimodal de imagen y texto (entrada image-text-to-text); el modelo base de 31B no incluye audio, a diferencia de E2B y E4B.
- Generacion de codigo y soporte nativo de function calling / tool calling.
- Capacidades agenticas y razonamiento multi-paso segun la documentacion de Gemma 4.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol system en conversaciones.
- Comportamiento "decensored": reduccion drastica de rechazos (15/100 frente a 99/100).

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar respuestas del modelo abliterado con el Gemma 4 original para estudiar que comportamientos se eliminan y con que coste en calidad (KL 0,0434).
- Evaluacion de sesgos y robustez: usar el modelo como variante sin filtros para medir como cambian las respuestas en dominios sensibles frente al modelo alineado.
- Generacion de codigo con tool calling: integrar el modelo en pipelines de desarrollo con function calling nativo, aprovechando el contexto de 256K para incluir repositorios completos.
- Analisis de documentos e imagenes: procesar capturas, diagramas o PDFs renderizados junto con texto gracias al pipeline image-text-to-text y la ventana de 256K.
- Agentes autonomos multi-paso: construir agentes que encadenan llamadas a herramientas con el rol system nativo y razonamiento configurable.
- Atencion al cliente y conversaciones multi-turno: gestionar dialogos largos con contexto extenso, aunque con cautela por la ausencia de filtros de seguridad.
- Traduccion y procesamiento multilingue: cubrir mas de 140 idiomas en tareas de generacion y comprension.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (google/gemma-4-31B-it) |
|---|---|---|
| Divergencia KL | 0,0434 | 0 (por definicion) |
| Rechazos (refusals) | 15/100 | 99/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 125,1 GB, lo que sugiere pesos en precision alta (el dato de tamano de repo no debe usarse para inferir VRAM segun la propia ficha de HF).
- GPU recomendadas: no disponibles de forma explicita; para un modelo denso de ~31B en precision completa se requiere hardware de servidor (A100/H100), y en cuantizacion baja podria caber en GPU de consumo de gama alta, pero no hay datos verificados en la informacion.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con endpoints (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coder3101/gemma-4-31B-it-heretic | 30,7B densos | 256K | 15/100 | Apache 2.0 | Hugging Face (3166 descargas, 156 likes) |
| google/gemma-4-31B-it | 30,7B densos | 256K | 99/100 | Apache 2.0 / licencia Gemma 4 | Hugging Face (modelo base) |
| Gemma 4 26B A4B | 26B MoE (4B activos) | 256K | no disponible | Apache 2.0 / licencia Gemma 4 | Hugging Face |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | no disponible | Apache 2.0 / licencia Gemma 4 | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de mecanismos de rechazo puede degradar la calidad en tareas sensibles y aumentar el riesgo de generar contenido inapropiado; no apto para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad del modelo heretic; la divergencia KL de 0,0434 indica cambios medibles respecto al original.
- La licencia declarada es Apache 2.0, pero el campo license_link apunta a la licencia de Gemma 4; conviene revisar las condiciones reales de uso comercial antes de produccion.
- Idiomas: se declara soporte de mas de 140 idiomas en el modelo base, pero la ficha de este modelo indica "no disponibles" para el campo de idiomas.
- El modelo base de 31B no soporta audio (solo texto e imagen).
- No hay datos publicados de cuantizacion, latencia ni benchmarks estandar para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- PR de Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- TokenChange: https://tokenchange.io
