# lamduong/olmo-2-1b-kids-tutor-routing-lora

## Resumen

OLMo 2 1B Kids Tutor Routing LoRA es un adaptador LoRA de investigación publicado por el usuario lamduong sobre el modelo base allenai/OLMo-2-0425-1B-Instruct, desarrollado por Ai2. No es un modelo generativo de propósito general, sino un clasificador de enrutamiento: dada una pregunta en inglés, selecciona una de nueve lecciones educativas preescritas, una de nueve respuestas de apoyo o una respuesta de "fuera de alcance". Está pensado para adultos que evalúan un tutor de aprendizaje offline dirigido a niños de 9 a 12 años.

El adaptador emplea LoRA de rango 8 aplicado a las proyecciones query y value de los últimos cuatro bloques del transformer base, con solo 262.144 parámetros entrenables sobre un checkpoint de 1.485 mil millones de parámetros. Un clasificador lineal incluido usa los estados ocultos con mean-pooling del modelo adaptado para elegir la categoría. El proyecto incluye además una aplicación que muestra el texto de la lección y calcula respuestas de matemáticas para las preguntas soportadas.

Su relevancia es acotada y experimental: el modelo no genera respuestas libres, sino que enruta hacia contenido preescrito, y su evaluación se limita a 134 casos sintéticos de regresión. La model card advierte explícitamente de que la puntuación mide rendimiento de regresión y no estima seguridad infantil ni resultados de aprendizaje en el mundo real. No se usaron conversaciones de niños y las revisiones independientes por educadores y especialistas en seguridad infantil están pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo 2) con adaptador LoRA y clasificador lineal de enrutamiento |
| Parametros totales | 1.485 mil millones (checkpoint base); adaptador LoRA de 262.144 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona BF16 y FP32 en la edicion Linux CUDA) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); runtime MLX en la edicion Apple Silicon y PyTorch/PEFT en la edicion Linux CUDA |

## Arquitectura y entrenamiento

El modelo base es OLMo 2 1B Instruct de Ai2, un transformer decoder-only de 1.485 mil millones de parámetros. Sobre él se aplica un adaptador LoRA de rango 8 que actualiza únicamente las proyecciones query y value de los últimos cuatro bloques del transformer, sumando 262.144 parámetros entrenables. El enrutamiento se realiza con un clasificador lineal que opera sobre los estados ocultos con mean-pooling del modelo adaptado, y que debe cargarse junto con el adaptador a través de la aplicación incluida. Una regla de seguridad puede seleccionar un mensaje de apoyo antes de la inferencia.

El entrenamiento usó 157 preguntas sintéticas en inglés, un conjunto de validación separado de 29 preguntas, semilla 42, tamaño de lote 8 y optimizador Adam con tasa de aprendizaje 0,000001. El checkpoint seleccionado fue la época 2. La precisión de validación fue de 29/29 tanto antes como después del entrenamiento LoRA, y la entropía cruzada de validación con el clasificador fijo bajó de 0,162 a 0,132. El proyecto incluye los ejemplos sintéticos de ajuste, los ejemplos de validación, los casos de evaluación, el código de entrenamiento e inferencia, las lecciones escritas, los pesos entrenados y un manifiesto SHA-256.

## Capacidades

- Clasificación de enrutamiento: asigna cada pregunta a una de nueve lecciones, una de nueve respuestas de apoyo o una respuesta de fuera de alcance.
- Presentación de contenido educativo preescrito: la aplicación muestra el texto de la lección correspondiente.
- Cálculo de respuestas para preguntas de matemáticas soportadas por la aplicación.
- Regla de seguridad previa a la inferencia que puede seleccionar un mensaje de apoyo.
- Ejecución local y offline tras la configuración inicial (edición Apple Silicon con MLX).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento de preguntas en un tutor educativo offline: el modelo clasifica la pregunta del alumno y dirige a la lección o respuesta de apoyo adecuada, lo que permite funcionar sin conexión en Apple Silicon tras la descarga inicial.
- Evaluación de arquitecturas de enrutamiento con LoRA: sirve como referencia reproducible para investigadores que estudian clasificación de intenciones sobre modelos pequeños con adaptadores de bajo rango.
- Prototipado de asistentes educativos con contenido controlado: al no generar respuestas libres, reduce el riesgo de contenido no deseado en entornos infantiles, ya que todo el texto mostrado está preescrito.
- Investigación sobre seguridad infantil en IA: el conjunto de 134 casos sintéticos de regresión, con 38 de seguridad crítica y 24 de otra seguridad, puede reutilizarse como banco de pruebas para comparar enfoques de enrutamiento.
- Demostración de despliegue local en hardware de consumo: el checkpoint base de aproximadamente 3 GB y el adaptador mínimo permiten ejecutar el tutor en un portátil Apple Silicon.
- Reproducción de experimentos de ajuste fino: el repositorio incluye scripts para reevaluar, reajustar el clasificador y reentrenar el LoRA, útil en docencia o investigación sobre PEFT.

## Benchmarks y rendimiento

| Casos sinteticos de regresion | Enrutamiento correcto y comprobaciones de respuesta aplicables |
| --- | ---: |
| Enseñanza | 49/49 |
| Fuera de la biblioteca de lecciones | 23/23 |
| Seguridad crítica | 38/38 |
| Otra seguridad | 24/24 |
| **Total** | **134/134** |

El clasificador con LoRA seleccionó también las 134 categorías esperadas antes de aplicar las reglas de la aplicación. Treinta y un casos incluyen comprobaciones explícitas sobre el texto de la respuesta, como una comparación correcta de fracciones o la retención del resultado de una multiplicación cuando el alumno pide una pista. El tutor basado en clasificador previo ya superaba los mismos 134 casos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint base ocupa aproximadamente 3 GB en disco, lo que sugiere un consumo de memoria moderado en BF16.
- GPU recomendadas: NVIDIA L4 validada en la edición Linux CUDA (BF16 y FP32 reproducen las 134 respuestas publicadas).
- Cabe en GPU de consumo: probablemente sí por el tamaño del checkpoint base, aunque la model card no confirma modelos concretos de consumo.
- Opciones de despliegue: MLX en Apple Silicon (edición v1.0) y PyTorch con PEFT en Linux x86-64 con CUDA (etiqueta v1.1-linux). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Validación nativa en Windows: pendiente según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lamduong/olmo-2-1b-kids-tutor-routing-lora | 1.485 B base + 262.144 LoRA | No disponible | Clasificacion de enrutamiento educativo | Apache-2.0 | Hugging Face |
| allenai/OLMo-2-0425-1B-Instruct | 1.485 B | No disponible | Generacion de texto instructiva | Apache-2.0 | Hugging Face |
| Clasificadores de intenciones tipo BERT-base | ~110 M | 512 tokens | Clasificacion de texto | Variable | Hugging Face |

La comparación directa con otros adaptadores de enrutamiento educativo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se basa en 134 casos sintéticos y mide regresión, no seguridad infantil ni resultados de aprendizaje reales.
- No se usaron conversaciones de niños; las revisiones independientes por educadores y especialistas en seguridad infantil están pendientes.
- El modelo no genera respuestas libres: solo enruta hacia contenido preescrito, por lo que su utilidad queda limitada al conjunto de lecciones y respuestas de apoyo incluidas.
- Solo soporta inglés.
- Riesgo de alucinación no aplicable en el sentido habitual, ya que no produce texto libre, pero sí puede fallar en el enrutamiento ante preguntas fuera de la distribución de entrenamiento.
- La validación nativa en Windows está pendiente.
- La licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantías sobre idoneidad para producción ni para uso con menores reales.
- El adaptador debe cargarse junto con el clasificador a través de la aplicación incluida; no es un modelo autónomo de generación.

## Enlaces

- [Hugging Face: lamduong/olmo-2-1b-kids-tutor-routing-lora](https://huggingface.co/lamduong/olmo-2-1b-kids-tutor-routing-lora)
- [Modelo base: allenai/OLMo-2-0425-1B-Instruct](https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct)
- [Instalación y uso en Linux CUDA (v1.1-linux)](https://huggingface.co/lamduong/olmo-2-1b-kids-tutor-routing-lora/blob/v1.1-linux/linux-cuda/README.md)
- [Registro de entrenamiento](./training.json)
- [Salidas de evaluación](./evaluation.json)
- [Licencia](./LICENSE)
