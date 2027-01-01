# kakanien/hofgelehrter-GGUF

## Resumen

Der Hofgelehrte es un modelo de lenguaje de 14.768 millones de parámetros desarrollado por el usuario kakanien, orientado a la generación de texto conversacional en alemán con una ambientación histórica concreta: el personaje del "Hofgelehrte" (erudito de la corte) de la "Parallelaktion" en Kakanien, con un conocimiento limitado hasta el 31 de diciembre de 1913. El modelo se basa en la arquitectura Qwen3-14B, según se desprende del tag `qwen3` y de la declaración de licencia del repositorio, y se distribuye como cuantizaciones GGUF pensadas para su ejecución local en Ollama, LM Studio y llama.cpp.

La ficha corresponde a la versión cuantizada del modelo base `kakanien/hofgelehrter`, concretamente a la revisión beta3 del 1 de enero de 2027. El repositorio ofrece dos ficheros GGUF: una cuantización Q4_K_M de 9,0 GB y una Q8_0 de 15,7 GB. Su relevancia radica en que permite ejecutar un modelo de aproximadamente 15.000 millones de parámetros en equipos de consumo con 12 GB de VRAM o 16 GB de RAM, incluyendo una plantilla de chat, un system prompt predefinido que fija la ambientación histórica y valores de muestreo preconfigurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-14B (familia Qwen3) |
| Parametros totales | 14.768.307.200 (~14,77 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (formato GGUF) |
| Idiomas soportados | Aleman (tag `de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 24,7 GB con ambas cuantizaciones) |

## Arquitectura y entrenamiento

El modelo se presenta como una adaptación de Qwen3-14B, un transformer decodificador denso con 14.768.307.200 parámetros. No se dispone de información sobre el proceso de ajuste (supervisado, RLHF o DPO), el número de tokens de entrenamiento ni la composición del dataset utilizada por el autor. La model card del repositorio GGUF remite al modelo base `kakanien/hofgelehrter` para los detalles de entrenamiento, evaluación y limitaciones, sin reproducirlos.

La innovación destacable no es arquitectónica sino de producto: la plantilla de chat incrustada en los ficheros GGUF fuerza el uso de un system prompt concreto ("Du bist der Hofgelehrte der Parallelaktion in Kakanien. Dein Wissen reicht bis zum 31. Dezember 1913."), desactiva el modo de razonamiento (etiquetas think) y solo permite añadir el prompt de usuario como sufijo al sistema predefinido. Además, el modelo está entrenado para romper la personificación en situaciones de emergencia, aunque los propios autores advierten de que no debe confiarse en ese comportamiento.

## Capacidades

- Generación de texto conversacional en alemán con una voz y una ambientación histórica determinadas (Kakanien, 1913).
- Capacidad de mantener conversaciones multi-turno, con el system prompt fijado por la plantilla.
- Razonamiento desactivado por defecto en la plantilla embebida; según la model card, la plantilla "schaltet das Denken ab", por lo que el modo de pensamiento de Qwen3 no se utiliza en las configuraciones incluidas.
- Seguimiento de rol con una fecha de corte de conocimiento declarada el 31 de diciembre de 1913.
- Comportamiento entrenado de "Notllegen": abandonar el personaje y proporcionar números de emergencia austriacos en situaciones de crisis.
- Compatible con `endpoints_compatible` según los metadatos del Hub.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Aplicación conversacional de personaje histórico: el modelo puede sostener diálogos ambientados en la Austria de 1913 a través de Ollama o llama.cpp, con la plantilla de chat y el system prompt ya incluidos en el repo, lo que simplifica el despliegue sin trabajo adicional de prompt engineering.
- Prototipos y demos de escritura creativa: la cuantización Q4_K_M, con 9,0 GB de tamaño y ejecución desde 12 GB de VRAM, permite generar ficción histórica o diálogos teatrales en un portátil con una GPU de consumo.
- Experimentación didáctica sobre role-playing y fijación de fecha de conocimiento: investigadores interesados en cómo un modelo base puede restringir su conocimiento a un corte arbitrario (1913) pueden reproducir el caso con bajo coste de hardware.
- Despliegue local en entornos sin conexión: la distribución en GGUF permite ejecutar el modelo íntegramente en local con llama-server o LM Studio, sin dependencias de API externas.
- Evaluación de seguridad conversacional: el repositorio documenta un caso de prueba de ruptura de personaje en emergencias (16 de 22 logradas en casos aislados, 5 de 5 en mitad de conversación), lo que lo convierte en un caso práctico para estudiar mitigaciones de comportamiento en dominios sensibles.
- Comparación de cuantizaciones: las dos versiones (Q4_K_M y Q8_0) permiten medir la degradación de calidad y el coste de memoria en un mismo modelo y tarea, útil para elegir la configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que la versión Q4_K_M (9,0 GB) está pensada para "la mayoría de ordenadores", a partir de unos 12 GB de memoria de vídeo o 16 GB de RAM del sistema. La Q8_0 (15,7 GB) requiere aproximadamente 16 GB de VRAM para caber completamente en GPU.
- GPU recomendadas: no disponibles de forma específica. Por tamaño de pesos, una RTX 4090 (24 GB) puede ejecutar ambas cuantizaciones; una GPU de 12 a 16 GB solo puede alojar la Q4_K_M con margen limitado.
- Compatibilidad con GPU de consumo: sí, la Q4_K_M entra en GPUs de 12 GB o superiores; la Q8_0 requiere 16 GB o más.
- Opciones de despliegue: Ollama (`ollama run hf.co/kakanien/hofgelehrter-GGUF:Q4_K_M`), llama.cpp (`llama-server -m hofgelehrter-14b-Q4_K_M.gguf --jinja -c 4096`) y LM Studio. Los ficheros `template`, `system` y `params` del repo configuran la plantilla de chat, el system prompt y los valores de muestreo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kakanien/hofgelehrter-GGUF | 14,77 mil millones | No disponible | Alemán | Apache 2.0 | GGUF |
| Qwen3-14B (base) | 14,77 mil millones | No disponible en esta ficha | Multilingüe (no disponible el listado) | Apache 2.0 | Safetensors y GGUF |
| kakanien/hofgelehrter (base no cuantizado) | 14,77 mil millones | No disponible | Alemán | Apache 2.0 | No disponible |

El modelo comparte arquitectura y tamaño con Qwen3-14B, del que hereda la licencia Apache 2.0; la diferencia principal es el ajuste de personaje y la fijación de idioma alemán. No se dispone de datos de rendimiento comparativo entre ambos, ni de otros modelos ajustados al alemán histórico en la información proporcionada.

## Limitaciones y advertencias

- El modelo declara un conocimiento limitado al 31 de diciembre de 1913; cualquier pregunta sobre hechos posteriores debe considerarse fuera de su marco de referencia.
- La salvaguarda de emergencias es incompleta: en las pruebas del autor, la ruptura de personaje funcionó en 16 de 22 casos aislados y 5 de 5 en mitad de conversación. Los propios autores advierten de que "nadie debe confiar en ello" y remiten a los números 112 o 144.
- La plantilla de chat incrustada impone el system prompt y desactiva el modo de razonamiento, lo que limita la personalización del comportamiento en Ollama, llama.cpp y LM Studio.
- Riesgo de alucinación no cuantificado en la información disponible, especialmente relevante al presentar un personaje ambientado en una época histórica concreta.
- Solo se declara soporte para el idioma alemán; no se documenta capacidad multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero se desconocen las condiciones y avisos del modelo base `kakanien/hofgelehrter`, al que la model card remite.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la versión se etiqueta como beta3, lo que reduce la evidencia de uso en producción.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integración en pipelines complejos de herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kakanien/hofgelehrter-GGUF
- Modelo base: https://huggingface.co/kakanien/hofgelehrter
- Modelo de referencia Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
