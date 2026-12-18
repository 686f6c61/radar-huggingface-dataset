# LYS2004/wku-chatbot-run08

## Resumen

wku-chatbot-run08 es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario LYS2004 en Hugging Face. Se trata de un modelo especializado en responder preguntas sobre la Universidad Wonkwang (Corea del Sur) devolviendo un JSON corto con tres claves (`answers`, `sources`, `abstain`) a partir de documentos de referencia proporcionados por un arnés externo (`src/student_bot`). No es un chatbot de propósito general, sino un componente de un sistema RAG con contrato de salida estricto.

El modelo se entrenó con 90 preguntas (43 de tipo fact, 23 composite y 24 unknown) durante 5 épocas (115 pasos), con un learning rate de 0.0002 y una pérdida media de 0.0525. El resultado se fusionó con el modelo base y se convirtió a GGUF en precisión f16 (994 MB). Su relevancia radica en que ilustra un caso de ajuste fino muy acotado (0.5B parámetros, LoRA de rango 16 sobre 7 capas lineales) para una tarea de dominio cerrado con evaluación automática reproducible.

La evaluación con el calificador de la semana 14 arroja 93.70 puntos sobre 20 preguntas de validación y 95.40 sobre 20 preguntas públicas, con fallos concentrados en la selección de fuentes y en un caso de alucinación sobre un dato inexistente (año de instalación del doctorado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 0.5B (modelo base Qwen2.5-0.5B-Instruct; no se detalla el recuento exacto del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF en f16 (tamaño 994 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Coreano (ko), según la model card |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen2.5-0.5B-Instruct) |
| Formato de pesos | GGUF (`wku-run-08.gguf`, sha256 `898d0ea08884a1aa2dbe8418aa8ea11c9a0d3e8dab9c01e3fc78a0c06e76e234`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (revisión `7ae557604adf67be50417f59c2c2f167def9a775`), un transformer decoder-only de 0.5B parámetros. Sobre él se aplicó un adaptador LoRA de rango 16 en 7 capas lineales, que después se fusionó con los pesos base y se convirtió a GGUF en f16. El entrenamiento se realizó en CUDA durante 85.3 segundos, con 5 épocas (115 pasos), learning rate de 0.0002 y una pérdida media de 0.0525.

El conjunto de entrenamiento consta de 90 preguntas (43 fact, 23 composite, 24 unknown), ampliadas desde las 40 iniciales del arnés del curso. La ampliación se hizo analizando los fallos por ejecución y revisando manualmente borradores asistidos por herramientas de IA, equilibrando las tres categorías y cubriendo los cinco documentos de referencia. Las preguntas de validación y las 20 públicas no se incluyeron en el entrenamiento, y el propio pipeline (`uv run check` y `uv run train`) bloquea duplicados. No se documenta el uso de RLHF, DPO ni datos sintéticos adicionales fuera de las 90 preguntas.

## Capacidades

- Generación de texto en coreano con contrato JSON de tres claves: `answers`, `sources` y `abstain`.
- Respuesta a preguntas factuales sobre la Universidad Wonkwang a partir de documentos de referencia inyectados por el arnés.
- Resolución de preguntas compuestas que combinan varios hechos y varias fuentes.
- Capacidad de abstención (`abstain: true`) cuando la respuesta no está en los documentos, aunque con fallos documentados.
- Selección de fuentes entre cinco identificadores (`wku-history`, `wku-values`, `wku-symbols`, `wku-location`, `wku-services`).
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- No está pensado para conversación abierta ni para uso fuera del arnés `src/student_bot`.

## Casos de uso

- Chatbot de preguntas frecuentes sobre la Universidad Wonkwang: el modelo recibe la pregunta y los documentos recuperados y devuelve un JSON con respuestas y fuentes, adecuado para integrarse en un pipeline RAG con contrato de salida verificable.
- Evaluación automática de sistemas RAG: al emitir `answers`, `sources` y `abstain` en JSON, permite calcular métricas de exactitud, cobertura de fuentes y tasa de abstención sin postprocesado complejo.
- Asistente de orientación para nuevos estudiantes: responde sobre años de fundación, símbolos, ubicación y servicios a partir de los cinco documentos oficiales, con la ventaja de que el modelo es lo bastante pequeño (0.5B, GGUF f16 de 994 MB) para ejecutarse en CPU o GPU modesta.
- Demostración docente de ajuste fino con LoRA: el repositorio documenta el pipeline completo (90 preguntas, 5 épocas, 85 segundos de entrenamiento, fusión y conversión a GGUF), útil como caso práctico reproducible en asignaturas de NLP.
- Control de alucinaciones en dominios cerrados: el campo `abstain` permite auditar cuándo el modelo responde sin base documental, como muestra el fallo en `valid-20` sobre el año de instalación del doctorado.
- Integración con Ollama: la model card indica compatibilidad con Ollama 0.34.2, lo que facilita desplegar el modelo en local para prototipos de atención al estudiante.
- Verificación de fuentes en respuestas institucionales: el campo `sources` permite trazar cada respuesta a un documento concreto, aunque la evaluación muestra errores de selección de fuente en 4 de 20 preguntas públicas.

## Benchmarks y rendimiento

Los únicos datos disponibles son las puntuaciones del calificador de la semana 14 (sobre 100 puntos), no benchmarks estándar como MMLU o HumanEval.

| Conjunto | Preguntas | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 93.70 | 100.00 | 93.50 | 75.00 |
| public | 20 | 95.40 | 98.33 | 82.00 | 100.00 |

Desglose de fallos en validación: 1 respuesta emitida cuando debía abstenerse (`valid-20`, -100 puntos), 1 omisión factual (`valid-14`, -16 puntos) y 1 error de fuente (`valid-14`, -10 puntos). En el conjunto público: 1 omisión factual (`public-15`, -48 puntos) y 4 errores de fuente (`public-09`, `public-14`, `public-15`, `public-16`, entre -4 y -20 puntos cada uno). No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el único peso publicado es GGUF f16 de 994 MB, por lo que la inferencia requiere aproximadamente 1 GB de memoria más el overhead de contexto y el arnés. No se documentan cuantizaciones Q4/Q8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento se realizó en CUDA en 85.3 segundos, lo que indica que una GPU consumer modesta basta.
- Cabe en GPU consumer: sí, en cualquier RTX o incluso en CPU, dado el tamaño de 0.5B parámetros.
- Opciones de despliegue: Ollama 0.34.2 (documentado en la model card) y, por el formato GGUF, llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wku-chatbot-run08 | 0.5B (base Qwen2.5-0.5B) | No disponible | QA sobre Universidad Wonkwang con salida JSON | Apache-2.0 | Hugging Face (373 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | No disponible en esta ficha | Chat generalista multilingüe | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Chat generalista multilingüe | Apache-2.0 | Hugging Face |

La comparación con otros ajustes finos de dominio no está disponible en la información proporcionada. Frente al modelo base, wku-chatbot-run08 sacrifica generalidad a cambio de un contrato de salida JSON y abstención, con una puntuación de 93.70/95.40 en el calificador del curso.

## Limitaciones y advertencias

- No es un modelo de conversación general: requiere las instrucciones de sistema y los documentos de referencia que envía el arnés `src/student_bot` para respetar el contrato JSON.
- Riesgo de alucinación documentado: en `valid-20` respondió "1967" a una pregunta cuya respuesta correcta era abstenerse, perdiendo 100 puntos en esa pregunta.
- Errores de atribución de fuentes: en 4 de las 20 preguntas públicas seleccionó documentos incorrectos (`public-09`, `public-14`, `public-15`, `public-16`).
- Omisión de hechos en preguntas compuestas: en `public-15` agrupó dos respuestas en una sola cadena ("지덕겸수와 도의실천") en lugar de dos entradas separadas.
- Idioma limitado al coreano; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo está entrenado exclusivamente sobre contenido institucional de la Universidad Wonkwang y su utilidad fuera de ese dominio no está evaluada.
- El conjunto de entrenamiento es muy pequeño (90 preguntas), lo que limita la generalización a preguntas no vistas.
- El recuento de parámetros del adaptador no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/LYS2004/wku-chatbot-run08
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
