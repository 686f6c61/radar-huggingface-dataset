# mradermacher/Vortex-9B-CodeCore-Merge-i1-GGUF

## Resumen

Vortex-9B-CodeCore-Merge-i1-GGUF es la versión cuantizada con técnicas imatrix del modelo Vortex-9B-CodeCore-Merge, un merge de modelos de la familia Qwen3.5-9B orientado a generación de código, razonamiento con cadena de pensamiento (chain-of-thought), uso de herramientas (tool calling / function calling) y flujos agénticos. El modelo original lo desarrolla prithivMLmods mediante la herramienta omnimergekit, y esta versión la publica mradermacher, especialista en cuantizaciones GGUF de alta calidad para inferencia local.

El modelo cuenta con 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia actual radica en que ofrece un perfil equilibrado entre tamaño (cabe en GPUs de consumo con cuantizaciones de 4-5 bits) y capacidades avanzadas de razonamiento y código, con soporte declarado para agentes y function calling.

La versión i1-GGUF incluye un conjunto amplio de cuantizaciones (desde Q2_K hasta Q6_K, además de variantes IQ) generadas con matrices de importancia (imatrix), lo que mejora la calidad respecto a cuantizaciones estáticas de tamaño equivalente. El repositorio ocupa 81,3 GB en total por incluir todos los ficheros de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, según tags del modelo) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (i1/imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/pytorch |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es un merge construido con omnimergekit a partir de la familia Qwen3.5-9B, por lo que la arquitectura subyacente es un transformer decoder-only de aproximadamente 9,2 mil millones de parámetros. Los tags del modelo señalan que ha pasado por etapas de SFT (supervised fine-tuning) y que incorpora capacidades de razonamiento con cadena de pensamiento, además de estar afinado para código, agentes y function calling. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta publicación concreta es la cuantización con imatrix (denominada i1 por mradermacher), que utiliza matrices de importancia calculadas sobre un corpus de calibración para preservar mejor los pesos relevantes durante la cuantización. Esto permite que cuantizaciones de 4-5 bits mantengan una perplejidad más cercana al modelo original que las cuantizaciones estáticas equivalentes. El repositorio incluye el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto y razonamiento con modo chain-of-thought (thinking mode).
- Generación y asistencia de código (tag "coder").
- Soporte de tool calling / function calling.
- Soporte de flujos agénticos y razonamiento multi-paso (tags "agent", "tool-use").
- Capacidades conversacionales multi-turno.
- Capacidad de visión: la model card indica explícitamente "This is a vision model", con ficheros mmproj (si existen) en el repositorio estático. No se detallan las características concretas de visión.
- Idioma: inglés (único idioma declarado).

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y completar código en inglés dentro de entornos de desarrollo integrados que consuman GGUF vía llama.cpp u Ollama, sin depender de la nube.
- Agentes autónomos con function calling: sus capacidades declaradas de tool-use permiten construir agentes que invoquen APIs y ejecuten pasos encadenados de razonamiento.
- Automatización de tareas de refactorización: con la cuantización Q5_K_M (6,7 GB) se puede ejecutar en una GPU de consumo y procesar ficheros de código de forma iterativa.
- Prototipado de pipelines de razonamiento: el modo chain-of-thought permite depurar el proceso de decisión del modelo en tareas matemáticas o lógicas.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q2_K (4,0 GB) o IQ3_XXS permiten inferencia en CPU con llama.cpp, útil para pruebas y desarrollo.
- Evaluación de merges comunitarios: sirve como banco de pruebas para comparar la calidad de un merge Qwen3.5-9B frente al modelo base en tareas de código y agentes.
- Integración en TGI: los tags incluyen text-generation-inference, por lo que puede servirse en infraestructura de Hugging Face TGI si se convierte o se usa el formato adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño de fichero, más overhead de contexto):
  - Q2_K: ~4,0 GB
  - IQ3_XXS / IQ3_S: ~4,6 GB
  - Q4_K_M: ~5,9 GB
  - Q5_K_M: ~6,7 GB
  - Q6_K: ~7,7 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues concurrentes. Con Q4_K_M cabe en GPUs de 8 GB con contexto moderado.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con cuantizaciones Q4 o inferiores; Q6_K requiere ~10 GB efectivos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vortex-9B-CodeCore-Merge-i1-GGUF | ~9,2 B | no disponible | Apache 2.0 | GGUF (i1) | Merge Qwen3.5-9B con foco en código y agentes |
| Vortex-9B-CodeCore-Merge (base) | ~9,2 B | no disponible | Apache 2.0 | safetensors/pytorch | Modelo original sin cuantizar |
| Qwen3.5-9B (familia base) | ~9 B | no disponible | no disponible | no disponible | Arquitectura de referencia del merge |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés de forma declarada; el rendimiento en castellano no está garantizado.
- Al ser un merge comunitario, no hay garantía de calidad homogénea ni de evaluación independiente publicada.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, especialmente en tareas de razonamiento largo.
- La model card menciona capacidades de visión, pero no se detallan los ficheros mmproj ni su disponibilidad real; conviene verificar el repositorio estático antes de asumir soporte multimodal.
- Las cuantizaciones de 2-3 bits (Q2_K, IQ2_*, IQ1_*) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría arrastrar condiciones de la familia Qwen3.5 no detalladas aquí; conviene revisar la licencia del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Vortex-9B-CodeCore-Merge-i1-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Vortex-9B-CodeCore-Merge
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Vortex-9B-CodeCore-Merge-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Vortex-9B-CodeCore-Merge-i1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
