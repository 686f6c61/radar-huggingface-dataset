# MBap8/LFM2.5-350M-Melbourne-Trip-Parser

## Resumen

LFM2.5-350M Melbourne Trip Parser es un modelo de lenguaje de 354 millones de parámetros, derivado por ajuste fino de LiquidAI/LFM2.5-350M y publicado por el usuario MBap8. Su función es muy concreta: convertir una petición de viaje escrita en lenguaje natural (por ejemplo, "Monash Caulfield by 9 tomorrow, no buses") en un objeto JSON estructurado que la aplicación interpreta como solicitud de búsqueda de trayecto en el transporte público de Melbourne.

El modelo está pensado para ejecutarse en el propio dispositivo del usuario (inferencia local en navegador mediante Transformers.js y WebGPU), de modo que el texto introducido no sale del dispositivo. No consulta horarios ni elige paradas: solo extrae la intención y los campos de la petición (`from`, `to`, `time`, `require`, `prefer`), y la aplicación se encarga de resolver los nombres de lugar y planificar el viaje.

Su relevancia radica en el patrón de uso: un modelo base pequeño (arquitectura LFM2 de LiquidAI, familia optimizada para dispositivos) especializado mediante LoRA en una tarea de parsing estructurado, con una versión cuantizada a 4 bits en ONNX lista para el navegador. Es un ejemplo de despliegue edge de un LLM para una tarea acotada con verificación posterior en Rust.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 354.483.968 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 32-bit (safetensors) y 4-bit (ONNX q4f16) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0); el runtime ONNX Runtime Web en `web/` es MIT |
| Formato de pesos | safetensors y ONNX (q4f16) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un modelo de la familia LFM2 de LiquidAI orientada a inferencia en dispositivo. Sobre esa base se aplicó un ajuste fino con LoRA de rango 16, fusionado posteriormente en los pesos. El entrenamiento se realizó durante una época, con tamaño de lote 16, tasa de aprendizaje 0,0004 y precisión de 32 bits.

El conjunto de datos consta de 24.000 ejemplos de entrenamiento y 800 de validación, todos sintéticos y generados a partir de plantillas. Los nombres de lugar provienen de los horarios GTFS de Transport Victoria (licencia CC BY 4.0) y de una lista revisada de hitos de Melbourne. No se utilizaron peticiones reales de usuarios. Tras el ajuste fino, el modelo se convirtió a ONNX en cuantización de 4 bits (q4f16) para su uso con Transformers.js y WebGPU, y se empaquetó en partes de como máximo 24 MiB con un `pack.json` que lista el SHA-256 de cada parte para la descarga en navegador.

## Capacidades

- Generación de texto orientada a extracción estructurada: produce JSON con los campos `from`, `to`, `time`, `require` y `prefer`.
- Interpretación de fechas y horas relativas ("tomorrow", "by 9") usando la fecha del día indicada en el prompt de sistema.
- Extracción de restricciones de viaje: modos excluidos, accesibilidad sin escalones, límites de caminata y de transbordos, preferencias de menor número de cambios o menor caminata.
- Omisión controlada: los campos no mencionados en la petición se dejan fuera del JSON.
- Ejecución local en navegador mediante Transformers.js y WebGPU con el modelo cuantizado a 4 bits.
- No dispone de tool calling, capacidad de agentes, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Búsqueda de trayectos en una aplicación de transporte público de Melbourne: el modelo convierte la frase del usuario en una solicitud JSON que la app usa para consultar horarios y planificar el viaje, gracias a que la salida está restringida a un esquema fijo de cinco campos.
- Privacidad por diseño en aplicaciones móviles o web: al ejecutarse en el dispositivo del usuario (ONNX 4-bit con WebGPU), el texto escrito no se envía a ningún servidor, lo que encaja con el carácter opt-in de la función descrita por el autor.
- Formularios conversacionales de viaje: el usuario puede escribir "llegar a Monash Caulfield antes de las 9 mañana sin autobuses" en lugar de rellenar campos, y el modelo extrae destino, modo de tiempo, fecha, hora y modos excluidos.
- Filtrado de preferencias de accesibilidad y confort: el campo `require` admite restricciones como viaje sin escalones o límites de caminata, útiles en apps con requisitos de accesibilidad.
- Integración en pipelines con validación posterior: el autor indica que cada respuesta se comprueba en Rust y que los lugares ambiguos se dejan al usuario para elegir, por lo que el modelo actúa como primer paso de un flujo determinista.
- Prototipado de asistentes de viaje en navegador: el paquete `web/melbourne-trip-parser-3/` con partes de hasta 24 MiB y hashes SHA-256 facilita la carga progresiva en una aplicación web sin backend de inferencia.
- Extracción de intención en dominios acotados como plantilla: el enfoque (LoRA sobre un modelo de 350M con datos sintéticos de plantillas) es replicable para otras ciudades o dominios con esquemas JSON similares.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Peticiones escritas a mano (modelo 4-bit en Chrome con WebGPU) | 40 de 40 correctas |
| Peticiones generadas no vistas en entrenamiento (modelo 4-bit en Chrome con WebGPU) | 290 de 300 correctas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 354 millones de parámetros, los pesos en 32 bits ocupan aproximadamente 1,4 GB y en 4 bits alrededor de 0,2 GB, a lo que hay que sumar el estado de la clave-valor y el runtime.
- GPU recomendadas: no se especifican; el autor valida el funcionamiento en Chrome con WebGPU, lo que implica GPU integrada o dedicada compatible con WebGPU en el navegador.
- Cabe en GPU de consumo: sí, por tamaño; la versión 4-bit está diseñada para ejecutarse en el navegador del usuario.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web (WebGPU) para navegador; también es posible cargar los safetensors con la librería `transformers` en Python, aunque no se documentan recetas de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M Melbourne Trip Parser (este modelo) | 354M | no disponible | Parsing de peticiones de viaje a JSON (Melbourne) | LFM Open License v1.0 | Hugging Face, safetensors y ONNX 4-bit |
| LiquidAI/LFM2.5-350M (modelo base) | 350M (según nombre) | no disponible | Generación de texto general | LFM Open License v1.0 | Hugging Face |
| Otros modelos de parsing JSON de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks comparativos frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo inglés y solo ámbito de Melbourne y Victoria; no está entrenado para otras ciudades ni idiomas.
- Puede malinterpretar frases poco habituales, en especial cuando aparecen dos horas en la misma frase (por ejemplo, una hora de reunión después de una hora de salida).
- No conoce qué lugares existen: los nombres de lugar se copian tal como se escriben, sin validación.
- Los datos de entrenamiento son completamente sintéticos y generados por plantillas, por lo que la distribución real de peticiones de usuarios puede diferir.
- La licencia LFM Open License v1.0 incluye un límite al uso comercial por organizaciones por encima de un umbral de ingresos; conviene revisar el texto de la licencia antes de un uso comercial.
- El modelo base es una versión modificada de LiquidAI/LFM2.5-350M; los términos aplicables son los de la licencia del modelo base.
- No se documentan sesgos específicos, pero al ser un modelo de lenguaje pequeño entrenado con datos sintéticos cabe esperar fragilidad ante entradas fuera de dominio.
- Riesgo de alucinación en el sentido de extraer campos incorrectos del JSON; el autor mitiga esto con validación en Rust y con la selección manual de lugares ambiguos por parte del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MBap8/LFM2.5-350M-Melbourne-Trip-Parser
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
- Aviso de licencia del runtime web: https://huggingface.co/MBap8/LFM2.5-350M-Melbourne-Trip-Parser/blob/main/web/melbourne-trip-parser-3/NOTICE.md
- Datos de horarios GTFS de Transport Victoria (CC BY 4.0): no se proporciona URL directa en la información disponible.
- Resultado de búsqueda web sin relación con el modelo (artículo sobre Stripe y Privy): https://www.fintechweekly.com/magazine/articles/stripe-acquires-privy-crypto-wallet-infrastructure
