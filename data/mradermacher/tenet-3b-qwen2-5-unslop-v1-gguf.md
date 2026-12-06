# mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1 es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) desarrollado por mr-andrey-isachenko y publicado en Hugging Face. Se trata de un ajuste fino del modelo base Qwen2.5 de 3B, orientado a casos de uso agénticos, tool calling, generación de código y conversación, con un énfasis explícito en reducir el comportamiento "slop" (respuestas redundantes o de baja calidad) mediante un pipeline de entrenamiento que incluye GRPO. La versión aquí descrita es la cuantización GGUF estática realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo.

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado como "abliterated" y "uncensored", lo que indica que se ha aplicado una técnica de ablación de direcciones de rechazo para reducir las negativas del modelo ante ciertas peticiones. Incorpora además etiquetas que apuntan a compatibilidad con vLLM, fp8 y OpenRouter, así como un DOI de Zenodo que sugiere una publicación técnica asociada.

La relevancia actual de esta ficha radica en que ofrece una alternativa compacta (3B) y ejecutable localmente para tareas de agente y código, con cuantizaciones que van desde 1,4 GB (Q2_K) hasta 6,3 GB (f16), lo que la hace accesible en GPUs de consumo y en entornos de despliegue ligero. No obstante, la información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-3B; detalles internos no disponibles) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estáticas); también existen cuantizaciones imatrix en el repo i1-GGUF |
| Idiomas soportados | en, zh, ru (según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (esta versión); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1, un ajuste fino sobre Qwen2.5 de 3B. La arquitectura subyacente es, por tanto, un transformer decoder-only con atención causal, aunque no se detallan en la información proporcionada el número de capas, dimensiones ocultas, cabezas de atención ni la longitud de contexto nativa. El tamaño de 3.085.938.688 parámetros es consistente con la familia Qwen2.5-3B.

El entrenamiento se apoya en tres datasets publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La etiqueta "grpo" sugiere el uso de Group Relative Policy Optimization, una técnica de aprendizaje por refuerzo, y la etiqueta "unslop" apunta a un proceso destinado a reducir respuestas de baja calidad. También se menciona "abliterated", lo que implica una modificación de las direcciones de activación asociadas al rechazo. No se dispone del número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de SFT, DPO o RLHF más allá de la referencia a GRPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de tareas de código (etiqueta "coding").
- Tool calling y function calling (etiqueta "tool-use").
- Comportamiento agéntico y razonamiento multi-paso (etiqueta "agentic").
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Modo "uncensored" / "abliterated": menor tendencia a rechazar peticiones.
- Compatibilidad declarada con vLLM, fp8 y OpenRouter (etiquetas del repo).
- No se indica soporte de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletar, explicar y generar parches, aprovechando su etiqueta "coding" y su tamaño reducido para ejecutarse en una GPU de consumo.
- Agente de automatización con tool calling: al soportar function calling, puede orquestar llamadas a APIs y herramientas en flujos multi-paso, por ejemplo para consultar bases de datos o ejecutar acciones sobre servicios web.
- Atención al cliente automatizada: su naturaleza conversacional y su ventana de contexto (no disponible, pero heredada de Qwen2.5) permiten gestionar diálogos multi-turno; conviene validar el contexto real antes de desplegarlo en producción.
- Generación de consultas SQL y análisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento específico para tareas de SQL y resolución de incidentes, útil en herramientas internas de ingeniería.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (1,9-2,0 GB) permiten ejecutarlo en portátiles y GPUs de gama media para prototipado rápido.
- Experimentación en investigación sobre alineación y "unslop": al ser abliterated y estar entrenado con GRPO, sirve como base para estudiar comportamientos de rechazo y calidad de respuesta en modelos pequeños.
- Chat multilingüe en inglés, chino y ruso: adecuado para asistentes internos en equipos con esos idiomas, con la cautela de que no se declaran otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~1,4 GB; Q4_K_M ~2,0 GB; Q8_0 ~3,4 GB; f16 ~6,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput y contexto.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, e incluso en GPUs de 6-8 GB con cuantizaciones Q2-Q4.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta del repo), TGI no confirmado, y servidores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 (este) | 3,09 B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste fino de Qwen2.5-3B, orientado a agentes y código, abliterated |
| Qwen2.5-3B (base) | 3,09 B | 32 768 tokens (según documentación pública de Qwen2.5) | Apache 2.0 | safetensors, GGUF | Modelo base original; contexto y benchmarks públicos |
| Llama 3.2 3B | 3,21 B | 128 000 tokens (según documentación pública de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamaño similar con contexto largo |
| Phi-3.5-mini | 3,82 B | 128 000 tokens (según documentación pública de Microsoft) | MIT | safetensors, GGUF | Orientado a razonamiento y código |

Nota: los datos de contexto de los modelos comparativos provienen de documentación pública general y no de la información proporcionada en esta ficha; verifíquense antes de usarlos en producción.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de 3B, la precisión factual es limitada; conviene validar salidas en dominios críticos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser abliterated, puede producir contenido que otros modelos rechazarían.
- Limitaciones de idioma: solo se declaran en, zh y ru; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el carácter "uncensored" puede implicar obligaciones de moderación según la jurisdicción.
- Contexto: no se especifica la longitud de contexto efectiva en esta versión; verificar antes de diseñar flujos con documentos largos.
- Producción: la información pública es escasa (sin benchmarks ni detalles de entrenamiento), por lo que se recomienda evaluar con datos propios antes de desplegar.
- Compatibilidad: aunque se etiqueta vLLM y OpenRouter, la versión GGUF está pensada para llama.cpp/Ollama; para vLLM usar el repo safetensors del modelo base.

## Enlaces

- Hugging Face (esta versión GGUF): https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tenet-3B-Qwen2.5-Unslop-v1-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-3B-Qwen2.5-Unslop-v1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
