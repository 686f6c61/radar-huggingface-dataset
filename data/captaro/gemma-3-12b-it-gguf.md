# captaro/gemma-3-12b-it-GGUF

## Resumen

`captaro/gemma-3-12b-it-GGUF` es un espejo (mirror) sin modificaciones de la cuantización Q4_K_M en formato GGUF de Gemma 3 12B instruct, realizada originalmente por bartowski a partir del modelo base `google/gemma-3-12b-it`. Lo publica el usuario captaro con el objetivo de garantizar la disponibilidad permanente de los pesos para su aplicación de escritorio, de modo que la descarga no dependa de la disponibilidad del repositorio original. Los archivos son byte a byte idénticos al original, con hash SHA-256 verificado en la model card.

Gemma 3 12B es un modelo de lenguaje de arquitectura transformer con 11.765.788.416 parámetros (aproximadamente 12B), desarrollado por Google DeepMind como parte de la familia Gemma 3. Está ajustado para instrucciones (it) y orientado a conversación, razonamiento y generación de código. Su relevancia práctica reside en que, en cuantización Q4_K_M, ocupa unos 7,3 GB en disco, lo que permite ejecutarlo en GPU de consumo de gama alta (24 GB de VRAM) o incluso en configuraciones mixtas GPU/CPU mediante llama.cpp u Ollama, manteniendo una calidad cercana al modelo en precisión completa.

Esta ficha describe el modelo subyacente (Gemma 3 12B instruct) y las características específicas de la distribución GGUF publicada por captaro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, decoder-only) |
| Parametros totales | 11.765.788.416 (~12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este repo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF (archivo `google_gemma-3-12b-it-Q4_K_M.gguf`, 7.300.575.264 bytes) |

## Arquitectura y entrenamiento

Gemma 3 12B instruct es un modelo transformer decoder-only de aproximadamente 12B parámetros, entrenado por Google DeepMind. La model card del espejo no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada. El modelo está ajustado para instrucciones (sufijo `-it`), lo que implica un post-entrenamiento orientado a seguir instrucciones y mantener conversaciones multi-turno.

La distribución de captaro no introduce cambios en los pesos: es una copia exacta de la cuantización Q4_K_M generada por bartowski, que emplea el método de cuantización con matriz de importancia (imatrix) para minimizar la pérdida de calidad en 4 bits. El archivo GGUF resultante es compatible con el ecosistema llama.cpp y con motores que lo consumen (Ollama, LM Studio, KoboldCpp, etc.). No se han documentado innovaciones técnicas adicionales específicas de este espejo.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct.
- Razonamiento y resolución de problemas de complejidad media.
- Generación y edición de código en varios lenguajes de programación (según las capacidades generales de Gemma 3; no verificado en esta ficha).
- Matemáticas y tareas cuantitativas básicas.
- Capacidad multilingüe: la model card no detalla los idiomas soportados, por lo que no se puede confirmar la lista exacta.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- No se documenta soporte explícito de tool calling, agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional local en escritorio: la aplicación de captaro descarga este GGUF para ofrecer un chatbot privado sin conexión, aprovechando que el archivo de 7,3 GB cabe en discos convencionales y se ejecuta con llama.cpp u Ollama.
- Generación de código en entornos con privacidad estricta: al ejecutarse localmente, el modelo permite autocompletar y explicar código sin enviar datos a servicios externos, adecuado para equipos con requisitos de confidencialidad.
- Prototipado rápido de aplicaciones de IA: los desarrolladores pueden integrar el GGUF mediante la API compatible con OpenAI de llama.cpp u Ollama para validar flujos de conversación antes de migrar a un modelo mayor o a un servicio en la nube.
- Resumen y reescritura de documentos: el modelo puede procesar textos largos y generar resúmenes o reformulaciones, útil en pipelines de procesamiento documental en local.
- Educación y experimentación: investigadores y estudiantes pueden estudiar el comportamiento de un modelo de 12B cuantizado en 4 bits y comparar su calidad frente a versiones en precisión completa.
- Despliegue en estaciones de trabajo con GPU de consumo: con una RTX 4090 (24 GB) o similar, el modelo Q4_K_M deja margen de VRAM para contexto adicional, lo que permite usarlo como backend de asistentes internos en equipos de desarrollo.
- Evaluación de cuantizaciones: al ser un espejo verificable con hash, sirve como referencia reproducible para comparar la calidad de Q4_K_M frente a otras cuantizaciones del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,3 GB solo para los pesos en Q4_K_M; con contexto y overhead de llama.cpp, se recomienda al menos 9-10 GB de VRAM para cargar todo el modelo en GPU.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB) o superiores; también funciona en GPUs de 12 GB con contexto reducido o descarga parcial a CPU.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con contexto moderado; en tarjetas de 8 GB requerirá offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 3 12B it (este GGUF, Q4_K_M) | ~12B | No disponible | Gemma Terms of Use | GGUF | Hugging Face (espejo captaro) |
| Gemma 3 12B it (bartowski GGUF) | ~12B | No disponible | Gemma Terms of Use | GGUF (varias cuantizaciones) | Hugging Face |
| Gemma 3 12B it (original Google) | ~12B | No disponible | Gemma Terms of Use | Safetensors | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de otros fabricantes; la comparación se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los modelos de lenguaje pueden reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no se han publicado evaluaciones específicas en esta ficha.
- Limitaciones de contexto o idioma: la longitud de contexto y la lista de idiomas no están disponibles en la documentación proporcionada.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es necesario revisar ambas antes de un uso comercial.
- Caveat de producción: es un espejo de terceros, no el repositorio oficial de Google; aunque los hashes están verificados, conviene comprobar la integridad del archivo antes de desplegarlo.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original en safetensors; para tareas sensibles a la calidad puede ser preferible una cuantización mayor (Q6_K, Q8_0) o el modelo sin cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/captaro/gemma-3-12b-it-GGUF
- Repositorio original de bartowski: https://huggingface.co/bartowski/google_gemma-3-12b-it-GGUF
- Revisión referenciada: https://huggingface.co/bartowski/google_gemma-3-12b-it-GGUF/tree/648e3a36a77c8a9f12d86e741f9dcb9089c769c4
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
