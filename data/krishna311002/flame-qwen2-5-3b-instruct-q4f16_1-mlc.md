# Krishna311002/FLaME-Qwen2.5-3B-Instruct-q4f16_1-MLC

## Resumen

FLaME-Qwen2.5-3B-Instruct es un ajuste fino de Qwen/Qwen2.5-3B-Instruct desarrollado por Sai Krishna Ghanta y Ramviyas Parasuraman (laboratorio HeroLab, Universidad de Georgia) para el proyecto FLaME (Grounding Large Language Models for Embodied Reasoning of Spatial Processes). El modelo actúa como el planificador de lenguaje del bucle de herramientas de la web del proyecto: recibe el estado del robot, el grafo de escena y los descriptores textuales de la creencia WiFi, y devuelve en cada paso una única acción JSON (sensar una región, desplazarse a una habitación u objeto, consultar la creencia o dar la respuesta final).

El repositorio contiene la compilación WebLLM de 4 bits (formato q4f16_1) que ejecuta el playground directamente en el navegador. Con unos 1,5 GB, ocupa menos de la mitad que la versión de 7B y, según la model card, obtiene puntuaciones equivalentes a la de 7B en todas las particiones evaluadas. El ajuste se realizó con LoRA sobre 60.000 pasos de episodios de bucle de herramientas resueltos por una política experta en 300 hogares simulados de FLaME-Sim.

Es relevante porque demuestra que un modelo de 3B cuantizado a 4 bits puede ejecutar razonamiento espacial encarnado de forma cerrada en el navegador, con una mejora drástica frente al modelo base en el mismo bucle (de 26-33 % a 83-96 % de precisión según la partición).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (modelo base; el ajuste LoRA se fusiona en los pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 tokens durante el entrenamiento; contexto nativo de Qwen2.5-3B-Instruct no indicado en la ficha |
| Tipos de cuantizacion | q4f16_1 (4 bits, WebLLM/MLC) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC/WebLLM (q4f16_1); tamano del repo 1,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros, y se ajusta mediante LoRA (rango 64, alpha 128, dropout 0,05) aplicado a todas las capas lineales, con tasa de aprendizaje 2e-4, 1.600 pasos y secuencias de hasta 4.096 tokens; posteriormente la LoRA se fusiona en los pesos base. Los datos de entrenamiento consisten en 60.000 pasos de episodios de bucle de herramientas resueltos por una política experta sobre 300 hogares simulados de FLaME-Sim (100 por nivel de complejidad). Solo se emplean datos simulados: el laboratorio de los autores y todos los hogares de test de FLaME-Sim quedan fuera del entrenamiento.

La innovación principal no está en la arquitectura del transformer, sino en el formato de interacción: el modelo opera como controlador de un bucle de herramientas con acciones JSON discretas (sensar región, ir a habitación u objeto, consultar creencia, responder), integrando creencias sobre la intensidad de señal WiFi representadas como descriptores textuales. El modelo de la ficha es el componente de lenguaje del bucle; no es el FLaME completo del artículo, que además emplea tokens de memoria espacial jerárquica y un modelo contrafactual a través de un adaptador.

## Capacidades

- Generación de texto y razonamiento en inglés dentro de un bucle de herramientas estructurado.
- Emisión de acciones JSON de un solo paso: sensar una región, desplazarse a una habitación u objeto, consultar la creencia WiFi o dar la respuesta final.
- Razonamiento espacial y encarnado sobre grafos de escena y estados del robot.
- Razonamiento sobre procesos espaciales: preguntas descriptivas, espaciales, cuantitativas, de incertidumbre, de física y contrafactuales.
- Manejo de preguntas que las mediciones WiFi no pueden responder (el modelo debe reconocerlo).
- Razonamiento con evidencia fija en el laboratorio del proyecto (no recopila nuevas mediciones).
- No se documenta soporte de tool calling genérico, agentes multi-paso fuera del bucle FLaME, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Navegación de robots con percepción WiFi: el modelo decide en cada paso qué región sensar o a qué habitación desplazarse para localizar un objetivo, usando las mediciones de intensidad de señal como evidencia.
- Preguntas y respuestas sobre mapas de señal en interiores: responde consultas espaciales, cuantitativas y de incertidumbre sobre un grafo de escena y una creencia WiFi, útil en herramientas de diagnóstico de cobertura.
- Demostraciones interactivas en navegador: al estar compilado en WebLLM q4f16_1 (≈1,5 GB), puede ejecutarse en el playground de la web del proyecto sin GPU dedicada ni backend.
- Evaluación de razonamiento espacial contrafactual: el modelo responde preguntas del tipo "qué pasaría si" sobre procesos espaciales, útil como banco de pruebas para investigación en razonamiento encarnado.
- Integración en simuladores de robótica: como planificador de alto nivel en episodios de bucle cerrado sobre hogares FLaME-Sim, con acciones JSON fáciles de parsear por el entorno.
- Prototipado de asistentes de inspección de interiores: el modelo puede guiar la recogida de evidencia (qué zona medir a continuación) antes de emitir una conclusión, reduciendo mediciones innecesarias.
- Investigación en destilación de políticas expertas: el ajuste LoRA sobre episodios de una política experta sirve de referencia para estudiar cómo un modelo de 3B imita a un experto en tareas de razonamiento espacial.

## Benchmarks y rendimiento

Evaluación en bucle cerrado con el código de episodios de la web del proyecto, decodificación greedy, precisión en porcentaje:

| Partición | Ajustado | Base, mismo bucle | Base, prompt del artículo | Política experta |
|---|---|---|---|---|
| test-ood: 3 hogares FLaME-Sim reservados (240 preguntas) | 91 | 26 | 30 | 91 |
| test-id: laboratorio y 6 hogares reservados (240) | 85 | 28 | 28 | 85 |
| site-lab: preguntas del playground sobre el laboratorio (83) | 96 | 33 | 30 | 98 |
| test-free: laboratorio y 3 hogares reservados, nueva redacción (240) | 83 | 29 | 28 | 83 |

Las preguntas cubren razonamiento descriptivo, espacial, cuantitativo, de incertidumbre, de física y contrafactual, el grafo de escena, comandos de desplazamiento y preguntas que las mediciones WiFi no pueden responder. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 1,5 GB con la cuantización q4f16_1 incluida en el repositorio (tamaño del repo 1,7 GB).
- GPU recomendadas: no se especifican; al ser una compilación WebLLM, el objetivo es ejecución en navegador con WebGPU, por lo que basta una GPU integrada o de gama media compatible con WebGPU.
- Cabe en GPU de consumo: sí, con la cuantización de 4 bits; el modelo base de 3B en fp16 requeriría aproximadamente 6-7 GB de VRAM.
- Opciones de despliegue: WebLLM/MLC (formato nativo del repositorio); para otros runtimes sería necesario reconvertir desde el modelo base o generar nuevas cuantizaciones.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea FLaME | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLaME-Qwen2.5-3B-Instruct q4f16_1 (este) | 3B | hasta 4.096 tokens en entrenamiento | 83-96 % en las cuatro particiones | Apache 2.0 | Hugging Face, compilación WebLLM |
| Qwen2.5-3B-Instruct (base) | 3B | contexto nativo de Qwen2.5-3B | 26-33 % en el mismo bucle | Apache 2.0 | Hugging Face |
| Versión de 7B del proyecto FLaME | 7B | no disponible | equivalente a la de 3B según la ficha, con el doble de tamaño | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Entrenado exclusivamente con hogares simulados de FLaME-Sim; el rendimiento en entornos reales fuera de esa distribución no está validado.
- Solo responde sobre intensidad de señal WiFi; otras modalidades sensoriales quedan fuera de su ámbito.
- Espera el formato de prompt y el conjunto de acciones exactos de la web FLaME (`website/src/engine/agent.js`); fuera de ese contrato de interacción el comportamiento no está garantizado.
- Idioma limitado al inglés.
- Es el componente de lenguaje del bucle de herramientas, no el FLaME completo del artículo (sin memoria espacial jerárquica ni modelo contrafactual).
- Riesgo de alucinación en preguntas que las mediciones WiFi no pueden responder, aunque el entrenamiento incluye ese tipo de preguntas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene sus propios términos que conviene revisar.
- No se han publicado resultados en benchmarks estándar ni datos de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Krishna311002/FLaME-Qwen2.5-3B-Instruct-q4f16_1-MLC
- Página del proyecto FLaME: https://herolab-uga.github.io/FLAME/
- Código del proyecto: https://github.com/herolab-uga/FLAME
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
