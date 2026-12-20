# eschatialabs/Wahler-4B-GGUF

## Resumen

Wähler-4B-GGUF es la versión cuantizada en formato GGUF de Wähler-4B, un modelo de lenguaje pequeño (4.205.751.296 parámetros) desarrollado por Eschatia Labs, un laboratorio de investigación en IA open source sin ánimo de lucro. Está especializado en alemán (con soporte de inglés) y su propósito no es la generación de texto libre, sino la toma de decisiones y clasificación de texto: dado un estado y un conjunto de opciones etiquetadas con criterios, el modelo selecciona la opción más adecuada en una sola pasada. Se enmarca en el proyecto JevAlt, que agrupa modelos de decisión pequeños para inglés (Deem-4B), turco (Karar-4B) y alemán (Wähler-4B).

La relevancia de esta versión GGUF radica en que permite ejecutar el modelo íntegramente en local sobre CPU, sin GPU, con un pico de RAM de 3,03 GB en la cuantización Q4_K_M a 4k de contexto. Está pensada para servir como modelo de decisión en localdive, una alternativa local y open source a OpenAI Skydive, donde en cada paso el modelo recibe una lista corta de acciones etiquetadas y elige la siguiente. La cuantización Q4_K_M mantiene un 97,5% de acuerdo en la opción seleccionada respecto al modelo en precisión completa sobre 40 decisiones de validación.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en GGUF y compatibilidad con llama.cpp, Ollama y LM Studio. La model card advierte que las interfaces de chat de esas herramientas devuelven texto generado, mientras que para obtener decisiones calibradas con probabilidades por opción es necesario usar el servidor JevAlt, que lee las probabilidades del siguiente token mediante llama-cpp-python y aplica un fichero `calibration.json`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje transformer; detalles de arquitectura no publicados en la información disponible) |
| Parámetros totales | 4.205.751.296 (4B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona mediciones a 4k de contexto, pero no declara la longitud máxima) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0 (con imatrix) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, etc.). Se sabe que es un modelo de 4B parámetros cuantizado desde mertkayacs/Wahler-4B, con `base_model_relation: quantized`, y que la cuantización GGUF se realizó con imatrix. El pipeline declarado en el Hub es `text-classification`, y el modelo está etiquetado como `decision-model` y `calibration`.

El entrenamiento se apoya en el dataset `mertkayacs/jevalt-data` (también referenciado como `eschatialabs/jevalt-data`). No se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el paradigma de uso: el modelo no genera texto libre, sino que elige entre opciones etiquetadas en una sola pasada, y las probabilidades del siguiente token se calibran mediante `calibration.json` para obtener decisiones con umbrales ajustables. La model card indica que la calibración debe reajustarse con datos propios antes de fijar umbrales.

## Capacidades

- Clasificación de texto y toma de decisiones: dado un estado y un conjunto de preguntas con opciones y criterios, selecciona la opción más adecuada y devuelve probabilidades por opción.
- Enrutamiento (routing) de tickets y solicitudes hacia categorías etiquetadas, como se muestra en el ejemplo de la model card (ticket de facturación enrutado a "Abrechnung" con score 0,917556).
- Etiquetado (tagging) y triaje (triage) en alemán.
- Modo de razonamiento opcional: el ejemplo de la model card incluye un campo `reasoning` con valor `"off"`, lo que indica que existe un modo de razonamiento desactivable; no se detallan más sus características.
- Opción de abstención: el ejemplo incluye un campo `abstain: false`, lo que sugiere soporte para que el modelo se abstenga de decidir.
- Capacidad conversacional declarada en los tags del Hub (`conversational`).
- Multilingüe limitado a alemán e inglés.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión, audio ni generación de código.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de categorías con criterios (por ejemplo, Abrechnung, Technischer Support, Vertrieb, Konto) y devuelve la categoría con su probabilidad. El ejemplo de la model card muestra exactamente este flujo con un ticket de facturación duplicada. Es adecuado porque el modelo está entrenado para elegir entre opciones etiquetadas en una sola pasada y funciona en CPU con 3 GB de RAM.
- Triaje de correo y solicitudes entrantes: clasificación automática de mensajes en categorías operativas antes de que lleguen a un humano, ejecutándose en local sin enviar datos a la nube.
- Etiquetado de datos para pipelines internos: asignación de etiquetas a registros de texto en alemán para alimentar sistemas de búsqueda, analítica o moderación, con la ventaja de que el modelo cabe en un portátil.
- Modelo de decisión en agentes locales: integrado en localdive, el modelo recibe en cada paso una lista corta de acciones etiquetadas y elige la siguiente en una sola pasada, lo que permite construir agentes locales sin dependencia de APIs externas.
- Clasificación de documentos en entornos con requisitos de privacidad: al ejecutarse en CPU y en local, es apto para despachos, administraciones o empresas que no pueden enviar texto de clientes a servicios en la nube.
- Filtrado y priorización en atención al cliente: combinado con umbrales de calibración ajustados a datos propios, permite derivar automáticamente los casos claros y escalar los dudosos, usando la opción de abstención.
- Evaluación de intenciones en formularios y encuestas: selección de la intención del usuario entre opciones predefinidas en alemán, con probabilidades calibradas para medir confianza.

## Benchmarks y rendimiento

La model card incluye una comparación en precisión completa (no de la versión GGUF) sobre decisiones alemanas retenidas del pipeline de entrenamiento:

| Modelo | Precisión |
|---|---|
| Wähler-4B (precisión completa) | 92,0% |
| Kev-4B | 81,1% |

Además, se publican comprobaciones de cuantización (acuerdo en la opción seleccionada respecto al modelo en precisión completa, sobre 40 decisiones de validación por cuantización):

| Fichero | Tamaño | Acuerdo en opción seleccionada | Brecha máxima de probabilidad | Segundos por petición | Pico de RAM |
|---|---|---|---|---|---|
| Q4_K_M | 2,71 GB | 97,5% | 0,3419 | 10,03 | 3,03 GB |
| Q5_K_M | 3,08 GB | 95,0% | 0,1494 | 17,33 | 3,39 GB |
| Q8_0 | 4,48 GB | 97,5% | 0,0315 | 11,58 | 4,76 GB |

La propia model card advierte de que el acuerdo en la opción seleccionada es una comprobación de cuantización, no una puntuación de benchmark, y que más precisión no garantiza mayor acuerdo en una muestra tan pequeña. Las mediciones de RAM y velocidad se realizaron en un proceso nuevo sobre una máquina de Hugging Face con 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está pensado para ejecutarse en CPU. Pico de RAM de 3,03 GB con Q4_K_M a 4k de contexto, 3,39 GB con Q5_K_M y 4,76 GB con Q8_0.
- GPU recomendadas: no aplica; no se documentan requisitos de GPU. Cualquier GPU con suficiente VRAM podría cargar los ficheros GGUF mediante llama.cpp, pero no hay datos de rendimiento en GPU.
- Cabe en consumer GPU: sí, por tamaño (2,71 GB en Q4_K_M), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub (`mertkayacs/wahler-4b`), y el servidor JevAlt (`jevalt serve --model mertkayacs/Wahler-4B-GGUF --file Wahler-4B-Q4_K_M.gguf`) para la API Jev con decisiones calibradas.
- Latencia y throughput estimados: 10,03 s por petición con Q4_K_M, 17,33 s con Q5_K_M y 11,58 s con Q8_0, medidos en 8 vCPU con 4 hilos y contexto de 4k. No se publica throughput en tokens por segundo.
- Configuración de carga recomendada en las mediciones: sin mmap y con repacking activado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wähler-4B-GGUF | 4B | no disponible | 92,0% de precisión en precisión completa (decisiones alemanas retenidas); 97,5% de acuerdo Q4_K_M | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | no disponible | no disponible | 81,1% en la misma evaluación | no disponible | no disponible |
| Deem-4B | no disponible | no disponible | no disponible | no disponible | mencionado en la model card como modelo de decisión para inglés |
| Karar-4B | no disponible | no disponible | no disponible | no disponible | mencionado en la model card como modelo de decisión para turco |

Los tres modelos de la familia JevAlt (Deem-4B, Karar-4B y Wähler-4B) comparten paradigma de decisión y se diferencian por idioma. Kev-4B es la única alternativa con cifra de rendimiento publicada en la información disponible. No hay datos suficientes para comparar con modelos de clasificación genéricos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está diseñado para elegir entre opciones etiquetadas, no para generar texto libre; usarlo como chatbot de propósito general puede producir salidas no fiables. La model card advierte que las interfaces de chat de llama.cpp, Ollama y LM Studio devuelven texto generado, no decisiones calibradas.
- Limitaciones de contexto e idioma: solo alemán e inglés; no se declara la longitud máxima de contexto. Las mediciones de RAM y velocidad son a 4k de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Calibración: la model card indica explícitamente que hay que reajustar la calibración con datos propios antes de fijar umbrales; las probabilidades sin recalibrar no deben usarse como umbrales de producción.
- Muestra de validación pequeña: las comprobaciones de cuantización se hicieron sobre 40 decisiones por cuantización, y la propia model card advierte de que más precisión no garantiza mayor acuerdo en una muestra tan pequeña.
- Latencia: 10-17 segundos por petición en CPU según cuantización, lo que limita su uso en escenarios de alto volumen o tiempo real estricto.
- Arquitectura y entrenamiento no documentados: no hay información pública sobre arquitectura interna, tokens de entrenamiento ni fases de alineación, lo que dificulta evaluar riesgos de forma independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Wahler-4B-GGUF
- Modelo en precisión completa: https://huggingface.co/eschatialabs/Wahler-4B
- Repositorio GitHub de JevAlt: https://github.com/mertkayacs/jevalt
- Repositorio GitHub de localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.info
- Página del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Play Emberwick: https://emberwick.mertkayacs.com
- Informe de exportación: https://huggingface.co/eschatialabs/Wahler-4B-GGUF/blob/main/export-report.json
- Contacto de patrocinio: founders@eschatialabs.com
