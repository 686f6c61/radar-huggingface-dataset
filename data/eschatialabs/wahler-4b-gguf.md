# eschatialabs/Wahler-4B-GGUF

## Resumen

Wähler-4B-GGUF es la versión cuantizada en formato GGUF de Wähler-4B, un modelo de lenguaje pequeño (4.205.751.296 parámetros) especializado en clasificación de texto y toma de decisiones en alemán, desarrollado por Eschatia Labs (laboratorio independiente sin ánimo de lucro) a partir del modelo base mertkayacs/Wahler-4B. El modelo no está pensado como un asistente conversacional generalista, sino como un "decision model": recibe un estado y un conjunto de preguntas con opciones etiquetadas, y devuelve la opción seleccionada junto con probabilidades calibradas.

Su relevancia actual radica en que permite ejecutar decisiones de enrutamiento, etiquetado y triaje íntegramente en local sobre CPU, con un consumo de memoria de 3,03 GB en el contexto de 4k usando Q4_K_M, lo que lo hace apto para entornos sin GPU o con requisitos de privacidad estrictos. Forma parte de la familia JevAlt, que incluye variantes para inglés (Deem-4B) y turco (Karar-4B), y se integra con el servidor JevAlt y con localdive, una alternativa local y open source a OpenAI Skydive.

Los pesos están publicados bajo licencia Apache 2.0, con idiomas declarados alemán e inglés, y el repositorio ocupa 10,3 GB en total (incluyendo las tres cuantizaciones Q4_K_M, Q5_K_M y Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla más en la información disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4k (usado en las mediciones de RAM y rendimiento) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF, con imatrix) |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en formato no especificado |
| Tamano de ficheros | Q4_K_M: 2,71 GB; Q5_K_M: 3,08 GB; Q8_0: 4,48 GB |
| Pipeline (Hub) | text-classification |
| Cuantizado por | mertkayacs |
| Dataset de entrenamiento | mertkayacs/jevalt-data |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un modelo de 4.205.751.296 parámetros cuantizado a GGUF con técnica imatrix. El modelo se presenta como un "decision model" especializado en clasificación de texto: en lugar de generar texto libre, se le entrega un estado (por ejemplo, el texto de un ticket de soporte) y un conjunto de preguntas con opciones etiquetadas y criterios, y el modelo selecciona la opción más probable en un único paso.

El entrenamiento se realizó sobre el dataset mertkayacs/jevalt-data, y el proyecto JevAlt emplea una metodología de "system one" (decisión rápida en un solo paso) frente a la generación autoregresiva tradicional. El servidor JevAlt lee las probabilidades del siguiente token a través de llama-cpp-python y aplica un fichero `calibration.json` para obtener decisiones calibradas. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto y toma de decisiones en alemán: selección de una opción entre varias etiquetadas, con probabilidades calibradas.
- Enrutamiento y triaje: asignación de tickets o solicitudes a categorías (facturación, soporte técnico, ventas, cuenta, etc.).
- Etiquetado de contenido y clasificación multi-clase.
- Salida con puntuaciones de probabilidad por opción (por ejemplo, 0,917556 para la opción seleccionada en el ejemplo de la model card).
- Modo de razonamiento desactivable (`reasoning: off` en el ejemplo) y opción de abstención (`abstain: false`).
- Soporte de decisión en un solo paso (single pass) mediante la API del servidor JevAlt.
- Capacidad multilingüe limitada a alemán e inglés; el foco principal es el alemán.
- Integración con llama.cpp, Ollama, LM Studio, Docker Hub, ModelScope y Kaggle.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de categorías (Abrechnung, Technischer Support, Vertrieb, Konto) y devuelve la categoría con su probabilidad, permitiendo asignar automáticamente cada solicitud al equipo correcto sin salir del entorno local.
- Triaje de correo o formularios en alemán: clasificación de entradas entrantes en categorías predefinidas para priorizar o derivar a departamentos, con umbrales ajustados tras recalibrar sobre datos propios.
- Etiquetado de contenido para moderación o catalogación: asignación de etiquetas a documentos o publicaciones en alemán, aprovechando la salida probabilística para aplicar umbrales de confianza.
- Automatización de decisiones en localdive: el modelo actúa como "decision model" que elige la siguiente acción etiquetada en cada paso de un flujo local, como alternativa open source a OpenAI Skydive.
- Clasificación de intenciones en asistentes de voz o chatbots alemanes: determinación de la intención del usuario entre un conjunto cerrado de opciones antes de derivar a un modelo generativo mayor.
- Procesamiento en dispositivos sin GPU (on-device): ejecución en CPU con 3,03 GB de RAM pico en Q4_K_M y contexto de 4k, adecuada para portátiles, servidores modestos o entornos con requisitos de privacidad.
- Clasificación de documentación administrativa o financiera en alemán: categorización de facturas, reclamaciones o solicitudes según criterios definidos por el usuario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión en decisiones alemanas held-out (Wähler-4B full-precision) | 92,0% |
| Precisión en decisiones alemanas held-out (Kev-4B) | 81,1% |
| Acuerdo de opción seleccionada Q4_K_M vs full-precision | 97,5% (40 decisiones de validación) |
| Acuerdo de opción seleccionada Q5_K_M vs full-precision | 95,0% (40 decisiones de validación) |
| Acuerdo de opción seleccionada Q8_0 vs full-precision | 97,5% (40 decisiones de validación) |
| Brecha máxima de probabilidad Q4_K_M | 0,3419 |
| Brecha máxima de probabilidad Q5_K_M | 0,1494 |
| Brecha máxima de probabilidad Q8_0 | 0,0315 |
| Segundos por petición Q4_K_M | 10,03 |
| Segundos por petición Q5_K_M | 17,33 |
| Segundos por petición Q8_0 | 11,58 |
| RAM pico Q4_K_M (4k contexto) | 3,03 GB |
| RAM pico Q5_K_M (4k contexto) | 3,39 GB |
| RAM pico Q8_0 (4k contexto) | 4,76 GB |

Las mediciones de RAM y velocidad se realizaron en una máquina HF de 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado. El acuerdo de opción seleccionada es una comprobación de cuantización, no una puntuación de benchmark. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3,03 GB de RAM pico con Q4_K_M a 4k de contexto; 3,39 GB con Q5_K_M; 4,76 GB con Q8_0.
- GPU recomendadas: no se especifican GPU concretas en la información disponible; el modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU consumer: sí, por tamaño (2,71–4,48 GB de pesos), aunque no se documentan pruebas en GPU concretas como RTX 4090.
- Opciones de despliegue: llama.cpp (directo), servidor JevAlt (para API Jev y decisiones calibradas), Ollama (`ollama run mertkayacs/wahler-4b`), LM Studio, Docker Hub, ModelScope y Kaggle.
- Latencia y throughput: 10,03 s por petición con Q4_K_M, 17,33 s con Q5_K_M y 11,58 s con Q8_0, medidos en 8 vCPU con 4 hilos y contexto de 4k.
- Nota de carga: los ficheros se midieron con "no mmap, repack on".
- Los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado; para la API Jev y decisiones calibradas debe usarse el servidor JevAlt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wähler-4B-GGUF | 4.205.751.296 | 4k (medido) | 92,0% precisión (full-precision, decisiones alemanas held-out) | Apache 2.0 | GGUF en HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Kev-4B | No disponible | No disponible | 81,1% precisión (decisiones alemanas held-out) | No disponible | No disponible |
| Deem-4B | No disponible | No disponible | No disponible | No disponible | Variante inglesa de la familia JevAlt |
| Karar-4B | No disponible | No disponible | No disponible | No disponible | Variante turca de la familia JevAlt |

La información disponible solo permite comparar con los modelos de la propia familia JevAlt; no se proporcionan datos de modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- El modelo está especializado en clasificación y decisiones, no en generación de texto libre; los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado sin calibración.
- Para obtener decisiones calibradas es necesario usar el servidor JevAlt, que aplica `calibration.json` sobre las probabilidades del siguiente token.
- La calibración debe reajustarse sobre datos propios antes de fijar umbrales de decisión.
- El foco idiomático es el alemán; el inglés está declarado pero no se documenta su rendimiento.
- El acuerdo de cuantización se midió sobre solo 40 decisiones de validación por cuantización, una muestra pequeña; más precisión no garantiza mayor acuerdo en esa muestra (Q5_K_M obtuvo 95,0% frente al 97,5% de Q4_K_M y Q8_0).
- La brecha máxima de probabilidad en Q4_K_M es de 0,3419, notablemente mayor que en Q8_0 (0,0315), lo que puede afectar a decisiones con umbrales ajustados.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto más allá de los 4k medidos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El proyecto está en fase temprana (5 estrellas en GitHub, 640 descargas en HF a fecha 2026-10-15 según la model card), por lo que la madurez y el soporte comunitario son limitados.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/eschatialabs/Wahler-4B-GGUF
- Modelo full-precision: https://huggingface.co/eschatialabs/Wahler-4B
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- localdive (GitHub): https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Página del proyecto: https://jevalt.mertkayacs.com/models/wahler-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark (dataset): https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Página de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/wahler-4b
- LM Studio: https://lmstudio.ai/mertkayaai/wahler-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/wahler-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Wahler-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Play Emberwick: https://emberwick.mertkayacs.com
- Informe de exportación (export-report.json): https://huggingface.co/eschatialabs/Wahler-4B-GGUF/blob/main/export-report.json
