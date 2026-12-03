# fraQtl/granite-4.2-3b-GGUF

## Resumen

fraQtl/granite-4.2-3b-GGUF es una cuantización Q4_0 en formato GGUF del modelo IBM Granite 4.2 3B, publicada por el usuario fraQtl. No se trata de un modelo nuevo, sino de una reconstrucción del proceso de cuantización: en lugar de aplicar un redondeo round-to-nearest convencional, el autor emplea redondeo ponderado por Hessiano (GPTQ, Frantar et al., 2022) con una importance matrix construida a partir de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat propia de Granite. El resultado es un fichero del mismo tamano en bytes que el Q4_0 de referencia de bartowski (2.169.464.640 bytes), pero con menos divergencia respecto al modelo original.

La relevancia de esta ficha reside en su metodología de evaluación: el autor mide la "cercanía" al modelo original sobre el conjunto completo de MMLU-Pro (12.026 preguntas, thinking desactivado, respuesta por primera letra) y el rendimiento en tool calling sobre las categorías non-live de BFCL v4 (1.240 prompts). Según esos datos, el Q4_0 de fraQtl cambia un 33 % menos de respuestas que el de bartowski (2.333 frente a 3.487) y acierta 146 preguntas más (3.657 frente a 3.511), con un tamaño idéntico.

El modelo base es IBM Granite 4.2 3B, un transformer denso de 3.659.737.600 parámetros según los safetensors del repositorio original, distribuido bajo licencia Apache 2.0. Esta ficha describe la variante cuantizada y, cuando corresponde, remite al modelo base para los datos que la model card de la cuantización no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 4.2 3B); fichero GGUF para llama.cpp |
| Parametros totales | 3.659.737.600 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado); el autor menciona una build Q4_K_M no publicada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (granite-4.2-3b-fraQtl-Q4_0.gguf, 2.169.464.640 bytes) |

## Arquitectura y entrenamiento

La cuantización no entrena el modelo: transforma los pesos del Granite 4.2 3B original a precision Q4_0. El método declarado tiene dos pasos. Primero, el redondeo de cada peso se decide con GPTQ ponderado por Hessiano en lugar de round-to-nearest, usando una importance matrix calibrada con conversaciones de chat y de tool use renderizadas con la plantilla de chat de Granite. Segundo, todos los tensores se fijan al mismo mapa de tipos Q4_0 que emplea bartowski, de modo que el fichero resultante ocupa exactamente los mismos bytes (2.169.464.640) y la comparación entre ambos es directa.

La model card no documenta el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la documentación de ibm-granite/granite-4.2-3b, no incluida en la información proporcionada. La innovación técnica destacable de esta publicación es metodológica: el uso de una importance matrix específica de chat y tool calling, y una evaluación de fidelidad al original sobre el conjunto completo de MMLU-Pro en lugar de una muestra.

## Capacidades

- Generación de texto conversacional: el fichero se etiqueta como conversational y se ha calibrado con conversaciones de chat.
- Tool calling / function calling: evaluado sobre las categorías non-live de BFCL v4 (simple, multiple, parallel, parallel-multiple e irrelevance), con 766 aciertos sobre 1.240 prompts según el arnés del autor.
- Razonamiento y conocimiento general: medido con MMLU-Pro (12.026 preguntas), aunque la model card no reporta la puntuación absoluta del modelo, solo la comparación relativa entre cuantizaciones.
- Modo thinking: la evaluación se realizó con thinking desactivado; no se documenta el comportamiento con thinking activo.
- Capacidades multimodales, de audio o de visión: no disponibles; la model card indica explícitamente "Text model only".
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local de un asistente conversacional: al ser un GGUF Q4_0 de 2,17 GB, cabe en equipos de gama media y permite ejecutar un modelo de 3.660 millones de parámetros en CPU o GPU modesta mediante llama.cpp, sin depender de servicios externos.
- Integración en pipelines de tool calling: el autor valida el rendimiento en BFCL v4 non-live, por lo que es adecuado para agentes que invocan funciones simples, múltiples o en paralelo, siempre que se acepte la latencia de una cuantización de 4 bits.
- Prototipado rápido de aplicaciones de chat: la calibración con la plantilla de chat de Granite reduce la divergencia respecto al modelo original, lo que hace que las respuestas en producción se parezcan más a las obtenidas con los pesos completos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye metodología reproducible (sha256 por fichero, McNemar pareado), útil para equipos que necesitan justificar la elección de una cuantización frente a otra.
- Entornos con restricciones de memoria: 2,17 GB de pesos permiten ejecutar el modelo en dispositivos edge o contenedores con límites de RAM ajustados, donde un Q8 o FP16 no cabría.
- Investigación sobre fidelidad de cuantización: sirve como caso de estudio de cómo una importance matrix específica de dominio (chat y tool use) reduce el número de respuestas alteradas respecto al modelo original.
- Uso comercial sin fricción de licencia: Apache 2.0 permite integrar el modelo en productos propietarios sin obligaciones de copyleft, sujeto a las condiciones de la licencia.

## Benchmarks y rendimiento

Los datos disponibles comparan únicamente esta cuantización con el Q4_0 de bartowski del mismo modelo base; no se aportan puntuaciones absolutas frente a otros modelos.

| Benchmark | bartowski Q4_0 | fraQtl Q4_0 (este repo) |
|---|---|---|
| MMLU-Pro, respuestas cambiadas vs original (menos es mejor) | 3.487 | 2.333 |
| MMLU-Pro, respuestas correctas rotas | 811 | 513 |
| MMLU-Pro, respuestas correctas (sobre 12.026) | 3.511 | 3.657 |
| BFCL v4 non-live, total (sobre 1.240) | 721 | 766 |

El contraste pareado en MMLU-Pro frente a bartowski Q4_0 da 937 casos solo-ours frente a 2.091 solo-theirs (McNemar exacto, dos colas, p ≈ 6 × 10⁻¹⁰⁰), con la misma dirección en ambas mitades del conjunto (par 1.176 frente a 1.733; impar 1.157 frente a 1.754). En BFCL v4, la cota inferior del intervalo al 95 % es +45 [+22,5], lo que el autor interpreta como no inferioridad. No se han publicado resultados de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB solo para los pesos en Q4_0; hay que sumar el espacio de la caché KV, que depende de la longitud de contexto configurada (no documentada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para carga completa en GPU; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegues de mayor concurrencia, A100 o H100 no son necesarias por tamano, pero permiten mayor paralelismo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales con 4 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo del fichero), Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. vLLM y TGI no se mencionan en la información disponible para este fichero.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se ha medido en dispositivo ("Not measured on device").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| fraQtl/granite-4.2-3b-GGUF (este) | 3,66 B | no disponible | Q4_0, 2.169.464.640 bytes | Apache 2.0 | 3.657 aciertos en MMLU-Pro; 766 en BFCL v4 non-live |
| bartowski Q4_0 de Granite 4.2 3B | 3,66 B | no disponible | Q4_0, 2.169.465.248 bytes | Apache 2.0 | 3.511 aciertos en MMLU-Pro; 721 en BFCL v4 non-live |
| ibm-granite/granite-4.2-3b (original) | 3,66 B | no disponible | safetensors (precision original) | Apache 2.0 | Referencia de fidelidad; sin datos de benchmarks en la informacion disponible |

No se dispone de comparaciones con modelos de otros fabricantes de tamano similar en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se limita a MMLU-Pro y a las categorías non-live de BFCL v4, sobre una única build del fichero y sin medición en dispositivo; no cubre latencia, throughput ni comportamiento con contexto largo.
- La build Q4_K_M del mismo autor no se ha publicado porque, según la model card, cambió menos respuestas pero no superó su criterio de tool calling; no debe asumirse que exista una versión alternativa validada.
- Es un modelo solo de texto; no admite visión ni audio.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas en la información disponible; deben consultarse en la model card del modelo base.
- La cuantización Q4_0 introduce pérdida de precisión respecto a los pesos originales: incluso la mejor variante altera 2.333 de 12.026 respuestas en MMLU-Pro, por lo que no es adecuada para tareas que exijan fidelidad exacta al modelo completo.
- La licencia Apache 2.0 del fichero y del modelo base permite uso comercial, pero conviene verificar las condiciones de atribución del modelo base y de las herramientas empleadas (llama.cpp).
- El repositorio tiene un volumen de descargas bajo (178) y ningún like en el momento de la consulta; la validación externa es escasa.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/fraQtl/granite-4.2-3b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Fichero GGUF: https://huggingface.co/fraQtl/granite-4.2-3b-GGUF/resolve/main/granite-4.2-3b-fraQtl-Q4_0.gguf
- Referencia del método GPTQ: Frantar et al., 2022 (citado en la model card; sin URL en la información proporcionada)
- llama.cpp: no se incluye URL en la información proporcionada
- BFCL v4: no se incluye URL en la información proporcionada
