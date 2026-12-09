# mradermacher/hemma-gemma-4-12b-v0.5-GGUF

## Resumen

Hemma Gemma 4 12B v0.5 es un modelo de lenguaje de 11.907.350.576 parámetros (aproximadamente 12B) desarrollado por RenaissanceLabsEU y cuantizado en formato GGUF por mradermacher. El modelo parte de la familia Gemma 4 de Google y ha sido ajustado específicamente para sueco (sv) e inglés (en), con un enfoque declarado en la model card hacia técnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), además de referencias a NAISS (infraestructura académica sueca de cómputo). Su relevancia radica en ser un ajuste regionalizado de un modelo base abierto orientado a un idioma de recursos medios como el sueco, empaquetado en cuantizaciones GGUF listas para inferencia local.

El repositorio aquí descrito no contiene los pesos originales en safetensors, sino una colección de cuantizaciones estáticas generadas por mradermacher a partir del modelo base `RenaissanceLabsEU/hemma-gemma-4-12b-v0.5`. Se ofrecen once variantes que van desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo con aceleradores profesionales.

La ficha se centra en lo que la información disponible permite afirmar con rigor. Dado que la model card del repositorio cuantizado es fundamentalmente logística (lista de cuantizaciones, instrucciones de uso de GGUF y agradecimientos), muchos detalles técnicos del entrenamiento y del rendimiento no están documentados aquí y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4); detalles específicos no disponibles |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | Gemma (términos de la licencia Gemma de Google) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en safetensors |
| Tamano del repo | 83,4 GB (incluye todas las cuantizaciones) |
| Libreria declarada | transformers |
| Modelo base | RenaissanceLabsEU/hemma-gemma-4-12b-v0.5 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4, que emplea una arquitectura transformer decoder-only. Sin embargo, la model card del repositorio cuantizado no detalla la configuración interna (número de capas, dimensión oculta, cabezas de atención, tipo de atención, etc.), por lo que estos datos se consideran no disponibles en la información proporcionada. Tampoco se especifica si el modelo incorpora innovaciones como atención lineal, decodificación especulativa o mecanismos híbridos.

En cuanto al entrenamiento, las etiquetas de la model card indican el uso de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), técnicas de ajuste por refuerzo orientadas a mejorar el razonamiento verificable. También aparece la etiqueta NAISS, que apunta al uso de infraestructura de cómputo académica sueca durante el entrenamiento o el ajuste. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de SFT, RLHF o DPO más allá de las señales RLVR/GRPO mencionadas. Toda esta información se considera no disponible.

## Capacidades

- Generación de texto conversacional en sueco e inglés, según los idiomas declarados en la model card.
- Razonamiento y ajuste por refuerzo verificable, derivado del uso declarado de RLVR y GRPO en el entrenamiento.
- Conversación multi-turno: la etiqueta `conversational` sugiere soporte para diálogos, aunque no se detallan formatos de prompt específicos.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el modelo puede servirse a través de infraestructura de endpoints compatible con Hugging Face.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el uso de RLVR sugiere capacidades de razonamiento, pero no se confirma.
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Procesamiento de lenguaje natural en sueco: el modelo está ajustado específicamente para sueco, por lo que resulta adecuado para tareas de generación, resumen y reescritura de textos en ese idioma donde los modelos multilingües genéricos suelen rendir peor.
- Asistencia conversacional local en inglés y sueco: gracias a las cuantizaciones GGUF de 4,9 a 12,8 GB, puede desplegarse en estaciones de trabajo y portátiles con GPU de consumo para chatbots privados sin dependencia de la nube.
- Generación y edición de contenido en entornos con requisitos de soberanía de datos: al poder ejecutarse en local con llama.cpp u Ollama, encaja en organizaciones suecas o europeas que necesitan mantener los datos dentro de su infraestructura.
- Prototipado rápido de aplicaciones de razonamiento: el ajuste con RLVR/GRPO sugiere utilidad en tareas de razonamiento verificable, como resolución de problemas con comprobación automática de la respuesta.
- Investigación académica sobre ajuste por refuerzo: el modelo sirve como caso de estudio de aplicación de GRPO y RLVR sobre un modelo base Gemma 4, útil para grupos que replican o comparan metodologías de RL.
- Despliegue en pipelines de evaluación y benchmarking de modelos suecos: al estar disponible en múltiples cuantizaciones, permite comparar el impacto de la cuantización en la calidad de salida en un idioma concreto.
- Servicio de endpoints compatible con la infraestructura de Hugging Face: la etiqueta `endpoints_compatible` facilita su integración en plataformas de inferencia gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - Q2_K: aproximadamente 4,9 GB de pesos; con overhead de contexto, en torno a 6-7 GB de VRAM.
  - Q4_K_M: aproximadamente 7,5 GB de pesos; en torno a 9-10 GB de VRAM con contexto moderado.
  - Q8_0: aproximadamente 12,8 GB de pesos; en torno a 14-16 GB de VRAM.
- GPU recomendadas:
  - Cuantizaciones Q2_K a Q4_K_M: caben en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
  - Cuantizaciones Q5_K_M a Q8_0: requieren 12-16 GB o más; adecuadas para RTX 4080, RTX 4090, A10G o superiores.
  - Despliegue en FP16 (modelo base sin cuantizar): en torno a 24 GB de VRAM, por lo que requiere A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en las cuantizaciones Q2_K a Q4_K_M con GPUs de 8-12 GB; Q5 y superiores requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. Para los pesos originales en safetensors, vLLM o TGI (no confirmado para esta versión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.5 (este) | ~12B | no disponible | sv, en | Gemma | GGUF, safetensors |
| Gemma 4 12B (base de Google) | ~12B | no disponible | multilingüe | Gemma | safetensors, GGUF |
| Modelos ajustados al sueco de tamaño similar | no disponible | no disponible | sv, en | variable | variable |

La comparación cuantitativa con alternativas no es posible con la información disponible, ya que no se han publicado benchmarks del modelo ni se han identificado en la búsqueda modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4, hereda los sesgos del modelo base, que tampoco se detallan aquí.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, es susceptible de producir contenido incorrecto, especialmente en cuantizaciones bajas como Q2_K.
- Limitaciones de contexto e idioma: solo se declaran sueco e inglés; el rendimiento en otros idiomas no está garantizado. La longitud de contexto no está documentada.
- Restricciones de licencia: la licencia Gemma de Google impone condiciones de uso, incluida la obligación de cumplir la política de uso aceptable y ciertos requisitos de atribución; debe revisarse antes de un uso comercial.
- Calidad de cuantización: las cuantizaciones Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_M o superior.
- Ausencia de cuantizaciones ponderadas/imatrix: el autor indica que no están disponibles en el momento de la publicación, lo que puede afectar a la calidad relativa frente a cuantizaciones imatrix de otros repositorios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No se documentan resultados de evaluación, por lo que no es posible garantizar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/hemma-gemma-4-12b-v0.5-GGUF
- Modelo base: https://huggingface.co/RenaissanceLabsEU/hemma-gemma-4-12b-v0.5
- Página de descargas del autor: https://hf.tst.eu/model#hemma-gemma-4-12b-v0.5-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Web del autor (nethype GmbH): https://www.nethype.de/
