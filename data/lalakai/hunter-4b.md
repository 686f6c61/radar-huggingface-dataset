# Lalakai/Hunter-4B

## Resumen

Hunter 4B es un modelo de lenguaje conversacional de 4.022 millones de parámetros desarrollado por Lalakai Labs como un ajuste fino (fine-tune) del modelo base Qwen3.5-4B de Alibaba Cloud. Está diseñado para inferencia local en hardware de consumo y se especializa en razonamiento paso a paso, codificación agéntica, uso de herramientas y análisis de ciberseguridad. El modelo expone sus trazas de razonamiento de forma visible mediante etiquetas thought antes de emitir la respuesta final, lo que facilita la auditoría del proceso de decisión.

La propuesta de valor principal es ofrecer capacidades de razonamiento y seguridad en un tamaño manejable: la cuantización Q4_K_M ocupa aproximadamente 2,50 GB en disco y requiere unos 3,5 GB de memoria de trabajo con una ventana de contexto de 4K tokens. Esto lo sitúa en el rango de equipos portátiles convencionales sin GPU dedicada de gama alta.

El modelo se distribuye exclusivamente en formato GGUF, orientado a llama.cpp, Ollama, LM Studio y otros runtimes compatibles. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales. La relevancia actual radica en la combinación de un tamaño reducido, un enfoque explícito en tareas de seguridad ofensiva/defensiva y un formato de despliegue ligero, aunque carece todavía de benchmarks publicados que validen sus capacidades frente a alternativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), basado en Qwen3.5-4B; no se detalla la arquitectura interna del base |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4K tokens recomendados en la configuración de ejemplo (no se especifica el máximo del base) |
| Tipos de cuantización | FP16 y Q4_K_M (con imatrix); otras cuantizaciones posibles a partir de FP16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (FP16, Q4_K_M, imatrix) |

## Arquitectura y entrenamiento

Hunter 4B es un ajuste fino del modelo Qwen3.5-4B, un transformer causal decoder-only. El entrenamiento se realizó mediante QLoRA con rango 64 (fine-tuning eficiente en parámetros), tras lo cual los adaptadores se fusionaron de vuelta a FP16. Posteriormente, el modelo se cuantizó a Q4_K_M utilizando una matriz de importancia (imatrix) para preservar los pesos críticos para el razonamiento bajo compresión.

El dataset de entrenamiento consta de aproximadamente 180.000 ejemplos curados, sin web scrapes en bruto. Cada ejemplo fue deduplicado mediante MinHash LSH y formateado en un envelope ChatML con trazas de razonamiento explícitas. La composición del mix es la siguiente: 40% razonamiento complejo (resolución paso a paso, matemáticas, trazas de razonamiento destiladas), 25% codificación agéntica (síntesis de código, depuración, disciplina sintáctica), 20% uso de herramientas multi-paso (llamadas a funciones estructuradas, adherencia a esquemas JSON, bucles de API) y 15% conocimiento del mundo (hechos generales y anclaje lingüístico). Un foco central del mix es el razonamiento orientado a seguridad: análisis de vulnerabilidades, revisión de código seguro y pensamiento adversarial. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno con formato ChatML.
- Razonamiento paso a paso visible mediante etiquetas thought antes de la respuesta final.
- Razonamiento matemático y resolución de problemas multi-paso.
- Codificación: síntesis de código, depuración y disciplina sintáctica.
- Uso de herramientas y function calling: llamadas estructuradas, adherencia a esquemas JSON y bucles de API.
- Razonamiento agéntico multi-paso para flujos de trabajo automatizados.
- Análisis de ciberseguridad: análisis de vulnerabilidades, revisión de código seguro y pensamiento adversarial.
- Capacidades multilingües limitadas al inglés.
- No se reportan capacidades de visión, audio ni modo thinking separado más allá de las trazas thought.

## Casos de uso

- Asistente de codificación local: el modelo puede generar y depurar código en un portátil con 3,5 GB de memoria libre usando la cuantización Q4_K_M, integrándose en editores mediante llama.cpp u Ollama para sugerencias y explicaciones paso a paso.
- Revisión de código seguro en CI/CD: dado su entrenamiento en análisis de vulnerabilidades y código seguro, puede incorporarse como paso de pre-commit o revisión de pull requests para detectar patrones inseguros, con supervisión humana obligatoria.
- Automatización de soporte técnico: conversaciones multi-turno con contexto de 4K tokens para resolver incidencias de nivel básico, con trazas de razonamiento auditables que facilitan la revisión de respuestas.
- Agentes de automatización con tool calling: el 20% del entrenamiento dedicado a uso de herramientas multi-paso permite construir agentes que encadenan llamadas a APIs con esquemas JSON en entornos locales sin dependencia de la nube.
- Formación y concienciación en ciberseguridad: generación de escenarios de pensamiento adversarial y análisis de vulnerabilidades en entornos de laboratorio autorizados, siempre bajo supervisión y dentro de marcos legales.
- Análisis estructurado de documentos: resumen y descomposición multi-paso de textos técnicos, aprovechando las trazas de razonamiento para verificar la lógica de las conclusiones.
- Prototipado rápido en investigación: evaluación de técnicas de razonamiento visible y ajuste fino QLoRA en un modelo de 4B con licencia permisiva, sin costes de infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay resultados formales de evaluación y que se añadirán cuando estén disponibles.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere aproximadamente 3,5 GB de memoria de trabajo con contexto de 4K; FP16 necesita unos 10 GB de RAM o VRAM.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, una RTX 3060 de 12 GB o superior puede ejecutar FP16, y cualquier GPU con 4 GB o más puede ejecutar Q4_K_M.
- Cabe en GPU de consumo: sí, la cuantización Q4_K_M cabe en la mayoría de GPU de consumo actuales e incluso en CPU con 4 GB de RAM libre.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python, Ollama, LM Studio y otros runtimes compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Hunter 4B | 4,02B | 4K recomendado | Apache-2.0 | GGUF | Razonamiento, código, ciberseguridad |
| Qwen3.5-4B (base) | 4B | No disponible | Apache-2.0 | Safetensors/GGUF | Propósito general |
| Alternativas de 4B orientadas a razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Un modelo de 4B no igualará a modelos de escala frontier en las tareas de razonamiento más difíciles ni en conocimiento de nicho; se recomienda FP16 y contexto amplio cuando la calidad sea prioritaria.
- Riesgo de alucinación inherente a todos los modelos de lenguaje; requiere revisión de salidas y filtrado de seguridad en producción.
- Sesgos potenciales heredados de los datos de entrenamiento; no se documentan sesgos específicos conocidos.
- Soporte exclusivo de inglés; no se garantiza calidad en otros idiomas.
- Contexto recomendado de 4K tokens, lo que limita tareas que requieran ventanas más amplias.
- El enfoque en ciberseguridad implica riesgos de uso dual: debe emplearse bajo supervisión humana, dentro de la ley y con autorización explícita para pruebas de sistemas.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero no exime de responsabilidad sobre el contenido generado.
- No hay benchmarks publicados que permitan validar las afirmaciones de rendimiento de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Lalakai/Hunter-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Documentación del formato GGUF: https://github.com/ggerganov/ggml/blob/master/docs/gguf.md
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto del autor (X/Twitter): https://x.com/LalakaiAI
