# batiai/Qwen3.6-35B-A3B-GGUF

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba y publicado el 15 de abril de 2026 como sucesor de Qwen3.5-35B-A3B. Con 34.660 millones de parámetros totales y aproximadamente 3.000 millones activos por token, está orientado a tareas de codificación agéntica, razonamiento sobre repositorios completos y flujos de trabajo con herramientas (tool calling). Su lema de lanzamiento, "Agentic Coding Power, Now Open to All", resume su posicionamiento: un modelo abierto con licencia Apache 2.0 que compite en benchmarks de ingeniería de software con alternativas propietarias.

La ficha que nos ocupa corresponde a la cuantización GGUF realizada por BatiAI (batiai/Qwen3.6-35B-A3B-GGUF), pensada para inferencia local en Apple Silicon mediante llama.cpp y Ollama. El repositorio incluye el espectro completo de cuantizaciones Q2 a Q8, con matrices de importancia (imatrix) calibradas sobre wikitext-2-raw para los niveles bajos y medios, además de un proyector de visión opcional (mmproj) y los datos de calibración originales.

La relevancia actual del modelo radica en su combinación de tamaño manejable en memoria (desde 13 GB en IQ3_XXS hasta 35 GB en Q8_0), contexto largo y capacidades agénticas verificadas en SWE-bench Verified (73,4), lo que lo convierte en una opción práctica para despliegue on-device en equipos de consumo con 16-48 GB de RAM unificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE), texto por defecto con visión opcional vía proyector mmproj |
| Parámetros totales | 34.660.610.688 (34,66 B) |
| Parámetros activos | ~3 B por token (designación A3B) |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona que Qwen4 incorpora 1M tokens, sin cifra explícita para Qwen3.6) |
| Tipos de cuantización | IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (espectro Q2-Q8; imatrix en IQ y Q4/Q5 K-quants) |
| Idiomas soportados | Inglés (en), coreano (ko), japonés (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también mmproj-Q6_K.gguf y mmproj-BF16.gguf para visión; imatrix.dat como calibración |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con capas Mixture-of-Experts, en la que cada token activa aproximadamente 3.000 millones de parámetros de un total de 34,66 B. Esta relación de activación (en torno al 8,7 %) permite obtener la calidad de un modelo denso grande con el coste computacional de uno mucho menor, lo que explica su viabilidad en hardware de consumo. La model card no detalla el número exacto de expertos, la composición del dataset de entrenamiento ni el volumen de tokens utilizados, por lo que esos datos deben considerarse no disponibles.

Las innovaciones destacadas en la información disponible se centran en el ajuste para desarrollo iterativo: la model card menciona "thinking preservation" para flujos de trabajo de codificación de varias iteraciones, mejoras sustanciales en razonamiento a nivel de repositorio y frontend, y un tuning específico para agentes de codificación multi-paso. No se documenta en la información proporcionada si hubo RLHF, DPO u otras etapas de alineamiento, ni detalles sobre decodificación especulativa o atención lineal.

Por su parte, la cuantización de BatiAI aplica matrices de importancia (imatrix) calibradas sobre wikitext-2-raw a todas las cuantizaciones de baja y media precisión (IQ y Q4/Q5 K-quants), con una receta de calidad consistente en toda la gama. El repositorio incluye además el fichero imatrix.dat (184 MB) para que terceros puedan generar sus propias cuantizaciones a partir del BF16 original.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Codificación agéntica: resolución de issues, razonamiento a nivel de repositorio y flujos de trabajo de frontend.
- Tool calling / function calling: los GGUF incluyen plantilla ChatML con `{{ .Tools }}` en el Modelfile, de modo que Ollama reporta las capacidades `tools` y `thinking`.
- Razonamiento matemático avanzado (AIME26: 92,7 según cifras oficiales de Qwen en BF16).
- Modo thinking: el modelo emite bloques de razonamiento con etiquetas think antes de la respuesta; al invocar herramientas conviene pasar `"think": false` para evitar gastar tokens en el bloque de razonamiento antes del tool call.
- Capacidades multimodales opcionales: el repositorio incluye proyectores de visión (mmproj-Q6_K y mmproj-BF16), lo que habilita entrada de imágenes en modo opt-in; por defecto el modelo es solo texto.
- Soporte multilingüe limitado a inglés, coreano, japonés y chino.
- Integración con agentes de múltiples pasos y automatización local (demostración con BatiFlow invocando herramientas del sistema de ficheros y Calendar de macOS).

## Casos de uso

- Automatización de agentes de codificación en local: el modelo puede resolver tareas de varios pasos sobre un repositorio (lectura de ficheros, edición, ejecución de comandos) gracias a su tuning agéntico y a SWE-bench Verified de 73,4; encaja en estaciones de trabajo con 24-36 GB de RAM unificada.
- Asistente de programación en el IDE con privacidad total: al ejecutarse vía Ollama o llama.cpp sin conexión, permite autocompletado y generación de funciones (por ejemplo, extracción de correos con expresiones regulares) sin enviar código a la nube.
- Automatización de escritorio en macOS: la demo oficial muestra al modelo invocando herramientas del sistema (escribir ficheros, revelar en Finder, consultar Calendar) desde una conversación; útil para construir asistentes personales con BatiFlow u orquestadores propios.
- Atención al cliente multilingüe en inglés, coreano, japonés y chino: su ventana de contexto (no cuantificada en la información disponible) y su capacidad conversacional permiten gestionar diálogos multi-turno en esos cuatro idiomas, aunque no cubre castellano de forma nativa.
- Generación de código en pipelines de CI/CD: con tool calling y plantilla ChatML compatible con endpoints, puede integrarse en flujos que consulten APIs, creen parches o validen tests, ejecutándose en un servidor con GPU o en un Mac Studio.
- Razonamiento matemático y resolución de problemas: con AIME26 de 92,7 en BF16, es adecuado para tutoría automatizada, verificación de cálculos y generación de problemas con solución paso a paso.
- Prototipado de investigación sobre MoE en hardware de consumo: la disponibilidad de imatrix.dat y del espectro completo de cuantizaciones facilita experimentos de calidad frente a tamaño en Mac mini, MacBook Air y Mac Studio.

## Benchmarks y rendimiento

Cifras oficiales de Qwen en BF16 recogidas en la model card:

| Benchmark | Qwen 3.6-35B-A3B | Qwen 3.5-35B-A3B | Gemma 4-31B |
|---|---:|---:|---:|
| SWE-bench Verified | 73,4 | 70,0 | 52,0 |
| SWE-bench Multilingual | 67,2 | — | 51,7 |
| SWE-bench Pro | 49,5 | — | 35,7 |
| Terminal-Bench 2.0 | 51,5 | 40,5 | 42,9 |
| QwenWebBench | 1397 | 978 | — |
| AIME26 | 92,7 | — | 89,2 |

No se han publicado en la información disponible resultados de benchmarks para las cuantizaciones GGUF concretas de BatiAI; las cifras anteriores corresponden al modelo BF16 original.

## Requisitos de hardware

- VRAM/RAM unificada estimada según cuantización: IQ3_XXS 13 GB (mínimo 16 GB), IQ4_XS 18 GB (mínimo 24 GB), Q4_K_M 20 GB (mínimo 32 GB), Q5_K_M 24 GB (mínimo 32 GB), Q6_K 27 GB (mínimo 36 GB), Q8_0 35 GB (mínimo 48 GB).
- GPU recomendadas: no se especifican GPU discretas en la información; el enfoque del autor es Apple Silicon (Mac mini, MacBook Air, MacBook Pro M4 Pro/Max, Mac Studio). Para CUDA, el tamaño de los ficheros permite inferencia en A100 40/80 GB, H100 y RTX 4090 (24 GB) con IQ3/IQ4.
- Cabe en GPU de consumo: sí, con IQ3_XXS (13 GB) o IQ4_XS (18 GB) en tarjetas de 16-24 GB; Q6_K y Q8_0 requieren 36-48 GB.
- Opciones de despliegue: Ollama (tags `:iq3`, `:iq4`, `:q6`), llama.cpp, y descarga directa desde Hugging Face mediante `huggingface-cli` o `wget` para Q4_K_M, Q5_K_M y Q8_0.
- Latencia y throughput: la demo en MacBook Pro M4 Max reporta aproximadamente 46 tokens/s con IQ4 en generación de texto en streaming; no hay más cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen 3.6-35B-A3B | 34,66 B totales / ~3 B activos | No disponible | 73,4 | Apache 2.0 | Pesos abiertos (HF), GGUF de terceros |
| Qwen 3.5-35B-A3B | 35 B clase MoE | No disponible | 70,0 | Apache 2.0 (presumible) | Pesos abiertos |
| Gemma 4-31B | 31 B (denso, presumible) | No disponible | 52,0 | No disponible en la información | Pesos abiertos |
| Qwen4-35B-A3B | 35 B clase MoE / 3 B activos | 1M tokens | No disponible | No disponible en la información | GGUF de BatiAI |

La comparativa se limita a los datos recogidos en la model card; no se dispone de cifras de contexto ni de otros benchmarks para los modelos alternativos.

## Limitaciones y advertencias

- Cobertura idiomática restringida a inglés, coreano, japonés y chino; no se declara soporte de castellano, por lo que su uso en español puede degradar la calidad.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en tareas de razonamiento largo o cuando se desactiva el modo thinking para tool calling.
- La model card advierte de que la generación Qwen4 mezcla palabras chinas en respuestas en coreano (11 de 20 prompts cotidianos en BF16); no se documenta un problema equivalente en Qwen3.6, pero conviene validar el comportamiento multilingüe en producción.
- Los benchmarks publicados corresponden al BF16 original; las cuantizaciones IQ3/IQ4 pueden degradar el rendimiento, especialmente en tareas de código y matemáticas.
- El contexto máximo no se especifica en la información disponible, lo que impide garantizar ventanas largas en despliegues concretos.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución; el modelo base es de Alibaba y la cuantización de BatiAI, con posibles obligaciones adicionales de atribución a ambos.
- El modo visión es opt-in y requiere cargar los ficheros mmproj; el modelo por defecto es solo texto.
- Para tool calling en Ollama es necesario pasar `"think": false`, de lo contrario el modelo consume tokens en el bloque de razonamiento antes de emitir el tool call.

## Enlaces

- Repositorio GGUF: https://huggingface.co/batiai/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Ollama: https://ollama.com/batiai/qwen3.6-35b
- BatiAI: https://bati.ai
- BatiFlow: https://flow.bati.ai
- Generación posterior Qwen4 35B-A3B GGUF: https://huggingface.co/batiai/Qwen4-35B-A3B-GGUF
