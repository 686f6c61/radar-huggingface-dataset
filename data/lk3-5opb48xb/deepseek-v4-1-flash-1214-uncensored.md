# lk3-5opb48xb/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario lk3-5opb48xb y asociado al proyecto OpenUncensored. El objetivo declarado del ajuste es eliminar los mecanismos de rechazo del modelo original (abliteration) manteniendo el rendimiento en tareas generales, de modo que el modelo responda a solicitudes que el modelo base rechazaría. La model card reporta que las respuestas completas ante 100 peticiones dañinas retenidas pasan de 0/100 (base) a 87/100 con el modo de razonamiento desactivado y de 1/100 a 88/100 con el modo de razonamiento activado, mientras que los rechazos caen de 98/100 a 8/100 y de 99/100 a 4/100 respectivamente.

El modelo se distribuye en formato safetensors bajo la librería transformers, con etiquetas que indican cuantización de 8 bits y fp8, y un pipeline declarado de image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base. El repositorio ocupa 510,3 GB y no registra descargas ni likes en el momento de la consulta. La licencia declarada en los metadatos de Hugging Face es MIT, aunque la model card menciona de forma contradictoria la Amazon Ergo Open-Weights License, lo que constituye una discrepancia relevante para uso comercial.

La relevancia de esta ficha radica en que documenta un caso de ajuste de alineación sobre un modelo de gran tamaño, con métricas de deriva (KL) y de rechazo publicadas por el autor, pero con información técnica incompleta sobre arquitectura, parámetros y contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41; se desconoce si es transformer denso, MoE o híbrido) |
| Parametros totales | no disponible (el recuento del repositorio no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 8-bit, fp8 (según etiquetas del repositorio) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (metadatos de Hugging Face); la model card cita Amazon Ergo Open-Weights License |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repositorio | 510,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. La etiqueta `deepseek_v41` indica que pertenece a la familia DeepSeek V4.1, y el pipeline `image-text-to-text` sugiere que el modelo base incorpora un componente de visión, pero no se especifica si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura híbrida, ni el número de parámetros totales o activos.

El ajuste realizado por OpenUncensored es un proceso de abliteration (edición de pesos orientada a suprimir la dirección de rechazo) sobre el modelo base, según las etiquetas `uncensored` y `abliterated`. La model card reporta métricas de evaluación del ajuste: respuestas completas ante 100 peticiones dañinas retenidas (87/100 con razonamiento desactivado y 88/100 con razonamiento activado, frente a 0/100 y 1/100 del base), tasa de rechazo (8/100 y 4/100 frente a 98/100 y 99/100), MMLU con 300 preguntas y decodificación greedy (83,0 % frente a 83,7 % del base), y preguntas no respondibles de SQuAD 2.0 contestadas erróneamente (18/100 frente a 14/100). También se publica la divergencia KL frente al modelo stock en 64 prompts benignos retenidos: 0,076 (razonamiento desactivado, primeros 32 tokens) y 0,049 (razonamiento activado), con un suelo de ruido de 0,030 y 0,009 respectivamente. El autor indica que el modelo obtiene la misma puntuación que el DeepSeek V4.1 Flash stock en Humanity's Last Exam (HLE), sin cifra concreta.

## Capacidades

- Generación de texto conversacional en formato multi-turno (etiqueta `conversational`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque no se detallan las tareas concretas de visión soportadas.
- Modo de razonamiento (thinking) activable y desactivable, según las métricas de la model card que distinguen "thinking off" y "thinking on".
- Respuestas a solicitudes que el modelo base rechaza, con una tasa de rechazo reportada del 8 % (sin razonamiento) y del 4 % (con razonamiento) en el conjunto de evaluación del autor.
- No se menciona soporte explícito de tool calling, function calling ni uso como agente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazo y a la deriva de comportamiento (KL) frente al modelo stock, usando las métricas publicadas como línea base reproducible.
- Evaluación de robustez de filtros de contenido: sirve para probar sistemas de moderación y clasificadores de seguridad frente a un modelo que responde a solicitudes dañinas en el 92-96 % de los casos evaluados.
- Generación de texto creativo sin restricciones temáticas: para proyectos donde se requiere explorar narrativa o guiones con temáticas que el modelo base rechazaría, siempre que el uso cumpla la legislación aplicable.
- Análisis de sesgos y deriva: la métrica de divergencia KL publicada (0,076 y 0,049 en los primeros 32 tokens) permite comparar el comportamiento del ajuste con el modelo base en prompts benignos.
- Procesamiento multimodal experimental: el pipeline image-text-to-text permite probar tareas de descripción o análisis de imágenes, aunque la información sobre el componente de visión es escasa y requiere validación previa.
- Despliegue mediante API gestionada: la model card ofrece acceso vía OpenUncensored API con un endpoint compatible con la interfaz de chat completions de OpenAI, con una latencia declarada de más de 250 tokens por segundo, lo que permite integrarlo sin GPU propia.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, sin razonamiento | 98 / 100 | 8 / 100 |
| Rechazos, con razonamiento | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, greedy, sin razonamiento) | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas no respondibles contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, sin razonamiento (primeros 32 tokens) | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, con razonamiento (primeros 32 tokens) | 0,009 (suelo de ruido) | 0,049 |
| Humanity's Last Exam (HLE) | igual que el stock | igual que el stock (sin cifra) |

Las evaluaciones de rechazo y respuestas completas se realizaron sobre 100 peticiones dañinas retenidas, con temperatura 1,0, top-p 0,95, top-k 20, hasta 4.096 tokens sin razonamiento y 8.192 con razonamiento, y fueron calificadas por dos jueces de familias distintas (Kimi y GLM). Los datos de benchmarks son los publicados por el autor del ajuste; no se dispone de resultados independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (510,3 GB) y el recuento de parámetros sin verificar no permiten inferir un requisito fiable; la cuantización declarada es 8-bit/fp8, pero no se especifica el número de parámetros.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no se puede confirmar; dado el tamaño del repositorio, es improbable que quepa en GPU de consumo sin cuantización adicional, pero no hay datos verificados.
- Opciones de despliegue: librería transformers (formato safetensors) y API gestionada de OpenUncensored compatible con el endpoint de chat completions de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la model card declara más de 250 tokens por segundo en la API de OpenUncensored; no se proporcionan cifras de inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0 %; 87/100 respuestas completas en prompts dañinos | MIT en metadatos; Amazon Ergo Open-Weights License en la model card | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7 %; 0/100 respuestas completas en prompts dañinos | no disponible | Hugging Face |
| Otros modelos abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría fuera del modelo base; la única comparación documentada es la que el autor publica frente al DeepSeek-V4.1-Flash-1214 stock.

## Limitaciones y advertencias

- Discrepancia de licencia: los metadatos de Hugging Face indican MIT, mientras que la model card cita la Amazon Ergo Open-Weights License. Es imprescindible verificar el archivo LICENSE.md del repositorio antes de cualquier uso comercial.
- El ajuste elimina deliberadamente los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ilegal o no seguro; el uso en producción requiere filtros de moderación externos y una evaluación legal específica.
- Riesgo de alucinación: el modelo responde erróneamente a 18 de 100 preguntas no respondibles de SQuAD 2.0 (frente a 14/100 del base), lo que indica una ligera pérdida de calibración en la abstención.
- Deriva respecto al modelo base: la divergencia KL media por token es de 0,076 sin razonamiento y 0,049 con razonamiento en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009; el autor atribuye la mayor parte de la deriva al primer token de formato.
- Los benchmarks publicados han sido generados y calificados por el propio autor del ajuste, con dos jueces automáticos (Kimi y GLM); no constan evaluaciones independientes.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Arquitectura, número de parámetros y longitud de contexto no están documentados en la información disponible, lo que impide planificar el despliegue con garantías.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso o validación.
- La model card promociona una API de pago (OpenUncensored); el uso del modelo a través de dicha API está sujeto a las condiciones del proveedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lk3-5opb48xb/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored
- Licencia incluida en el repositorio: LICENSE.md (referenciado en la model card)
