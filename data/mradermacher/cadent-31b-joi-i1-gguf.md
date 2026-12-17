# mradermacher/Cadent-31B-Joi-i1-GGUF

## Resumen

Cadent-31B-Joi-i1-GGUF es una colección de cuantizaciones GGUF, generadas con método imatrix (i1), del modelo base forJoi/Cadent-31B-Joi, un modelo de lenguaje de aproximadamente 30,7 mil millones de parámetros etiquetado por su autor como perteneciente a la familia "gemma4". La publicación la mantiene mradermacher, un conocido cuantizador de la comunidad open source, y su propósito es facilitar la ejecución local del modelo en hardware de consumo mediante formatos comprimidos de distintos tamaños y calidades.

El modelo base está orientado a conversación, razonamiento y modo "thinking" (etiquetas think), con soporte declarado únicamente para chino (zh) en la model card. La relevancia de esta ficha radica en que ofrece un abanico muy amplio de cuantizaciones, desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB), lo que permite desplegar un modelo de 31B en GPUs de gama alta de consumo o en configuraciones con memoria unificada. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque no se dispone de información detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como "gemma4" en los tags) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (método imatrix i1) |
| Idiomas soportados | chino (zh) según la model card; no se detallan otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en formato transformers/HF |
| Tamano del repositorio | 334,8 GB (incluye todas las cuantizaciones) |
| Modelo base | forJoi/Cadent-31B-Joi |
| Vision | sí, según la model card (los ficheros mmproj están en el repositorio estático) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base. Los tags de la model card lo etiquetan como "gemma4", lo que sugiere una arquitectura derivada o compatible con la familia Gemma, pero no se especifica si se trata de un transformer denso, un modelo MoE o una arquitectura híbrida. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica destacable de esta publicación concreta es el uso de cuantización imatrix (i1), un método que emplea una matriz de importancia calculada sobre datos de calibración para reducir el error de cuantización en modelos grandes. El repositorio incluye el fichero `Cadent-31B-Joi.imatrix.gguf` (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones. Además, la model card indica que el modelo base es multimodal (visión), con ficheros mmproj disponibles en el repositorio estático de cuantizaciones.

## Capacidades

- Generación de texto en chino, con etiquetas de razonamiento y modo "thinking" (etiquetas think).
- Conversación multi-turno (tag "conversational").
- Razonamiento explícito mediante modo thinking.
- Capacidad de visión según la model card (ficheros mmproj en el repositorio estático).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo chino declarado; no se detallan otros idiomas.

## Casos de uso

- Asistente conversacional en chino para atención al cliente: el modelo puede gestionar diálogos multi-turno con modo thinking para respuestas razonadas, desplegado localmente con llama.cpp u Ollama usando cuantizaciones Q4_K_M (18,8 GB) o Q5_K_M (21,9 GB) en GPUs de 24 GB.
- Razonamiento asistido en entornos con requisitos de privacidad: al ejecutarse localmente en GGUF, permite procesar consultas sensibles sin enviar datos a la nube, usando el modo thinking para tareas de análisis.
- Prototipado de aplicaciones de IA en chino: desarrolladores que necesiten un modelo de 31B para experimentar con prompts, agentes o pipelines conversacionales pueden usar cuantizaciones ligeras (IQ2_M, 11 GB) en GPUs de 12-16 GB.
- Investigación sobre cuantización: el repositorio ofrece 24 variantes de cuantización más el fichero imatrix, lo que lo convierte en un banco de pruebas para evaluar el impacto de distintos métodos de cuantización en calidad y velocidad.
- Despliegue en estaciones de trabajo con memoria unificada: en equipos tipo Apple Silicon con 32-64 GB de memoria unificada, las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo completo con contexto razonable.
- Evaluación de modelos multimodales en local: si se descargan los ficheros mmproj del repositorio estático, el modelo puede usarse para tareas de visión en chino combinadas con razonamiento, aunque no hay documentación detallada de su rendimiento en esta modalidad.
- Integración en pipelines de inferencia compatibles con GGUF: mediante llama.cpp, Ollama o servidores compatibles con la API de OpenAI (tag "endpoints_compatible"), el modelo puede servir como backend de aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): IQ1_S ~7,3 GB; IQ2_M ~11 GB; IQ3_M ~14,5 GB; Q4_K_M ~18,8 GB; Q5_K_M ~21,9 GB; Q6_K ~25,3 GB. Añadir overhead de contexto KV cache (variable según longitud de contexto, no disponible).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; RTX 3090 (24 GB) equivalente; GPUs de 16 GB para IQ3_M o IQ4_XS; GPUs de 12 GB para IQ2_M o Q2_K (con calidad reducida).
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ2/IQ3 en GPUs de 12-16 GB hasta Q4_K_M/Q5_K_M en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base forJoi/Cadent-31B-Joi no incluye benchmarks ni comparativas publicadas en la información disponible, por lo que no es posible establecer una comparación rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cadent-31B-Joi-i1-GGUF | ~30,7B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones de forJoi/Cadent-31B-Joi |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del modelo base.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 31B sin benchmarks publicados, no hay evidencia de su fiabilidad en tareas factuales.
- Limitaciones de contexto o idioma: solo se declara chino (zh) como idioma soportado; el contexto máximo no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base forJoi/Cadent-31B-Joi, ya que la model card no detalla condiciones adicionales.
- Caveats para producción: las cuantizaciones de baja calidad (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad según las notas del propio cuantizador ("for the desperate", "very low quality"); para producción se recomienda Q4_K_M o superior. El repositorio ocupa 334,8 GB, por lo que conviene descargar solo la cuantización necesaria. No hay garantías de soporte de tool calling ni de agentes, al no estar documentados.
- La fecha de creación del repositorio (2026-12-13) es posterior a la fecha actual en algunos contextos; se reproduce tal cual aparece en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cadent-31B-Joi-i1-GGUF
- Modelo base: https://huggingface.co/forJoi/Cadent-31B-Joi
- Repositorio de cuantizaciones estáticas (incluye mmproj para visión): https://huggingface.co/mradermacher/Cadent-31B-Joi-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Cadent-31B-Joi-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
