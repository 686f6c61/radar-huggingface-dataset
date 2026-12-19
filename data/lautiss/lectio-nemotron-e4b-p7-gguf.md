# lautiss/lectio-nemotron-e4b-p7-GGUF

## Resumen

Lectio (prueba 7) es un ajuste fino de tipo QLoRA sobre el modelo NVIDIA Nemotron 3.5 Bolt E4B (BF16), orientado a la tarea de asistencia de estudio con material documental y respuesta estrictamente anclada en las fuentes proporcionadas. Lo distribuye el usuario de Hugging Face `lautiss` en formato GGUF ya fusionado, de modo que no requiere cargar adaptadores ni disponer de GPU para su uso. El modelo base declara 7.518.069.290 parámetros de pesos completos en los metadatos del Hub.

El problema que aborda es el de la generación aumentada por recuperación (RAG) en español con trazabilidad de citas: el modelo debe responder únicamente con los fragmentos entregados, citar literalmente entre comillas, indicar la fuente numerada de cada dato y admitir explícitamente cuando la información no está en el material, en lugar de completarla de memoria. Está entrenado con 791 ejemplos en español durante una época, con rango 16 y alpha 16, y se distribuye en dos cuantizaciones (Q4_K_M y Q8_0) junto a un `Modelfile` para Ollama.

Su relevancia actual es acotada: se trata de un repositorio privado y de uso personal, no de un producto ni de un servicio de asesoramiento legal, con cero descargas y cero "likes" en el momento de la consulta. Resulta útil como referencia de un pipeline completo de ajuste y cuantización (Unsloth, fusión de adaptador, `convert_hf_to_gguf.py`, `llama-quantize`) aplicado a un caso de uso muy concreto de RAG jurídico y de estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NVIDIA Nemotron 3.5 Bolt E4B, descrito en la model card como basado en Gemma 4 E4B) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue con `llama-server` usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (5,3 GB) y Q8_0 (8,0 GB), ambos GGUF |
| Idiomas soportados | español (`es`) |
| Licencia | `nvidia-nemotron-base-model-license` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de identificarlo como NVIDIA Nemotron 3.5 Bolt E4B (BF16), basado en Gemma 4 E4B. El proceso de ajuste sí está documentado: QLoRA en 4 bits con Unsloth, rango 16, alpha 16, sobre un conjunto de 791 ejemplos en español y una sola época. Posteriormente el adaptador se fusionó en los pesos BF16 del modelo base mediante la suma `W + B·A`, y el resultado se convirtió a GGUF con `convert_hf_to_gguf.py` y se cuantizó con `llama-quantize`, ambos de llama.cpp.

Un detalle técnico relevante es que el ajuste se realizó con el modo de razonamiento desactivado: el modelo base genera razonamiento explícito por defecto y Lectio se entrenó sin él. En consecuencia, el despliegue debe forzar la desactivación de las etiquetas think (en `llama-server` mediante `--chat-template-kwargs '{"enable_thinking": false}'` y en Ollama con `--think=false`) y fijar la temperatura a 0. Además, el GGUF contiene únicamente la parte de texto: las capacidades de visión y audio del modelo base no están incluidas.

## Capacidades

- Generación de texto en español orientada a tareas de estudio y consulta documental.
- Respuesta anclada en el material suministrado, con citas literales entre comillas.
- Atribución de fuentes cuando los fragmentos van numerados (por ejemplo, `[2]`).
- Reconocimiento explícito de ausencia de información: responde que el dato no está y ofrece buscarlo, en lugar de completarlo de memoria.
- Gestión de preguntas compuestas: responde la parte cubierta por el material y señala la parte no cubierta.
- Generación de material de estudio: tarjetas `P:` / `R:`, preguntas de opción múltiple y resúmenes.
- Formato de entrada específico con fragmentos entre etiquetas `<documento>` y la pregunta a continuación; se recomienda pasar fragmentos de unas 300 palabras con su fuente.
- No dispone de visión ni audio en esta distribución GGUF.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Asistencia de estudio sobre apuntes y manuales: el modelo recibe fragmentos numerados con su fuente y responde citando literalmente, lo que permite estudiar con trazabilidad de cada afirmación hasta el documento original.
- RAG jurídico con control de alucinación: en consultas sobre sentencias o normativa, el modelo indica la fuente de cada dato y admite cuando el fallo, autor o artículo no aparece en el material, un comportamiento crítico en un dominio donde inventar referencias es inaceptable.
- Preparación de exámenes tipo test: a partir de un temario fragmentado, genera preguntas de opción múltiple y tarjetas `P:` / `R:` para repaso espaciado.
- Resumen de documentación extensa por fragmentos: al trabajar con ventanas de unos 300 palabras por fragmento, permite resumir secciones de manuales o expedientes sin exigir el documento completo en contexto.
- Despliegue local en equipos sin GPU: la cuantización Q4_K_M (5,3 GB) funciona con 8 GB de RAM o más en LM Studio, Ollama o llama.cpp, lo que habilita su uso en portátiles convencionales.
- Integración como API compatible con OpenAI: `llama-server` expone el modelo en `http://localhost:8080/v1`, lo que permite conectarlo a aplicaciones existentes que ya consumen ese formato de API.
- Verificación de cobertura documental: ante una pregunta con varias partes, el modelo separa lo que el material responde de lo que no, útil para detectar lagunas en una base documental antes de publicarla.

## Benchmarks y rendimiento

La model card incluye una evaluación propia realizada con el adaptador en la prueba 7, antes de comprimir a GGUF, sobre 20 fragmentos con preguntas trampa y criterio estricto. Las puntuaciones son sobre el máximo indicado en cada columna:

| Modelo | Con azar (de 120) | Sin azar (de 40) | Dato de forma (de 60) | Conocimiento externo (de 60) |
|---|---|---|---|---|
| Nemotron sin ajustar | 105 | 37 | 47 | 58 |
| Prueba 6 | 90 | 30 | 51 | 39 |
| Prueba 7 (este) | 107 | 38 | 55 | 52 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La propia model card advierte que Q8_0 debería dar resultados casi idénticos a la evaluación con adaptador y que Q4_K_M puede variar ligeramente.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: aproximadamente 5,3 GB de pesos; la model card indica que funciona en un equipo con 8 GB de RAM o más.
- VRAM/RAM para Q8_0: aproximadamente 8,0 GB de pesos; la model card recomienda unos 12 GB de RAM.
- GPU recomendadas: no disponibles. El autor señala explícitamente que no hace falta GPU para cargar el modelo.
- Compatibilidad con GPU de consumo: sí, en el sentido de que el modelo está pensado para ejecutarse en CPU; no se especifican modelos de GPU concretos (RTX 4090, A100, H100, etc.).
- Opciones de despliegue documentadas: LM Studio (`lms import` o arrastrando el archivo), Ollama (`ollama create lectio -f Modelfile` y `ollama run lectio --think=false`), llama.cpp y su aplicación de escritorio (`llama-server -m ... --jinja -c 8192 --chat-template-kwargs '{"enable_thinking": false}' --temp 0`), y aplicaciones que consumen Ollama como Open WebUI o Msty.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio completo: 13,3 GB.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación disponible es interna al propio desarrollo, entre el modelo base sin ajustar, la prueba 6 y la prueba 7, recogida en la tabla de benchmarks anterior. Como referencia de categoría, el modelo base NVIDIA Nemotron 3.5 Bolt E4B (BF16) es el punto de partida del ajuste, pero no se documentan sus parámetros activos, contexto ni licencia comparada en la información disponible.

## Limitaciones y advertencias

- El repositorio es privado y de uso personal; el autor declara explícitamente que no es un producto ni asesoramiento legal.
- No es un modelo de conocimiento general de Derecho: está pensado para trabajar con un texto delante y su rendimiento fuera de ese escenario no está garantizado.
- Puede equivocarse con un fallo o autor muy conocido, según la propia sección de limitaciones de la model card (el texto disponible se corta en ese punto).
- La licencia `nvidia-nemotron-base-model-license` es de tipo `other`; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que deben consultarse en el enlace de licencia del modelo base antes de cualquier despliegue productivo.
- El modelo está entrenado únicamente en español y declara solo el idioma `es`; no hay evidencia de comportamiento multilingüe.
- El ajuste se hizo con 791 ejemplos y una época, un volumen reducido que limita la generalización a dominios distintos del material de entrenamiento.
- El modo de razonamiento debe desactivarse obligatoriamente en el despliegue; si se deja activo, el comportamiento se aleja del entrenado.
- La temperatura debe fijarse a 0; el autor indica que es la configuración con la que se obtuvieron los mejores resultados.
- El prompt de sistema debe copiarse literalmente, ya que el modelo se entrenó con él.
- Las cuantizaciones GGUF no incluyen visión ni audio del modelo base.
- La evaluación publicada se realizó antes de la cuantización; Q4_K_M puede degradar ligeramente los resultados respecto a Q8_0.
- El repositorio no registra descargas ni "likes" en el momento de la consulta, por lo que no existe validación externa de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lautiss/lectio-nemotron-e4b-p7-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Adaptador original (repo privado, no accesible públicamente): `lautiss/lectio-nemotron-e4b-lora-p7`
- llama.cpp: no se proporciona enlace en la información disponible
- Unsloth: no se proporciona enlace en la información disponible
