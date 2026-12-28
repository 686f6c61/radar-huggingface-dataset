# Lmoore78/MiniCPM-OCR-1.0

## Resumen

MiniCPM-OCR 1.0 es un modelo vision-language especializado en reconocimiento óptico de caracteres y parsing de documentos, publicado en el Hub por el usuario Lmoore78 como fine-tuning del modelo base openbmb/MiniCPM-V-4.6. Con 1.300.434.160 parámetros de pesos completos (aproximadamente 1.300 millones), se posiciona como el primer modelo específico de OCR de la familia MiniCPM-V/o de OpenBMB, orientado a la comprensión de documentos centrados en texto.

El modelo resuelve el problema del parsing de documentos del mundo real: no solo extrae texto, sino que reconoce tablas, fórmulas, gráficos, sellos y realiza extracción estructurada de información clave (KIE). Está diseñado para equilibrar calidad y velocidad en capturas reales, incluyendo escaneos, páginas curvadas, fotografías, páginas inclinadas y documentos recapturados.

Su relevancia actual radica en que combina resultados de estado del arte en benchmarks de parsing de documentos (93,68 en Real5-OmniDocBench según la model card) con un despliegue sencillo desde el primer día en vLLM, SGLang, llama.cpp y Ollama, además de variantes cuantizadas, un SDK de pip, una API completa y flujos de trabajo para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal (fine-tuning de openbmb/MiniCPM-V-4.6); arquitectura interna detallada no disponible |
| Parametros totales | 1.300.434.160 (aproximadamente 1,3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Variantes cuantizadas disponibles (se mencionan builds multi-chip y GGUF en el ecosistema DSpark); lista completa no disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 2,6 GB); variantes GGUF disponibles en el ecosistema asociado |

## Arquitectura y entrenamiento

MiniCPM-OCR 1.0 es un modelo multimodal de tipo vision-language para tarea image-text-to-text, obtenido mediante fine-tuning del modelo base openbmb/MiniCPM-V-4.6. La model card no detalla la arquitectura interna del transformer ni los detalles del dataset de entrenamiento (número de tokens, composición, uso de RLHF o DPO), por lo que estos datos deben considerarse no disponibles.

La innovación técnica destacable es la aceleración de decodificación DSpark, que según la model card mejora la eficiencia de procesamiento end-to-end en un 55%. Con esta aceleración, el modelo alcanza un throughput de aproximadamente 1,49 veces el de PaddleOCR-VL-1.6 y 3,62 veces el de MinerU2.5 Pro. La model card también indica que el modelo soporta fine-tuning adicional y se acompaña de un SDK de pip, una API completa y flujos de trabajo para agentes.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre documentos en chino e inglés, incluyendo escaneos, páginas curvadas, fotografías, páginas inclinadas y documentos recapturados.
- Parsing de documentos con reconocimiento de tablas, fórmulas, gráficos y sellos.
- Extracción de información estructurada y extracción de información clave (KIE) para automatización posterior.
- Procesamiento de documentos y PDF a texto estructurado.
- Conversación multimodal de tipo image-text-to-text.
- Despliegue en vLLM, SGLang, llama.cpp y Ollama, con variantes cuantizadas y builds multi-chip.
- Soporte de flujos de trabajo para agentes (Agent Skill mencionado en la model card).
- Aplicación móvil en el dispositivo y offline, con parsing de documentos disponible por ahora solo en iOS (según la model card).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización masiva de archivo administrativo: el modelo puede convertir escaneos de expedientes, actas y formularios en texto estructurado, incluyendo tablas y sellos, gracias a su entrenamiento específico en capturas reales y páginas inclinadas o curvadas.
- Extracción de datos de facturas y albaranes: la capacidad de KIE permite extraer campos clave (importes, fechas, proveedores) para alimentar sistemas de contabilidad o ERP, con el modelo desplegado en vLLM o SGLang para servir peticiones concurrentes.
- Procesamiento de literatura científica: el reconocimiento de fórmulas y gráficos permite parsear artículos en PDF a estructuras reutilizables, útil para bases de conocimiento técnico o pipelines de indexación.
- Automatización de back office con tablas: el reconocimiento de tablas permite convertir informes y hojas de cálculo escaneadas en formatos estructurados, reduciendo la introducción manual de datos.
- Flujos de agentes para gestión documental: el soporte de Agent Skill y de flujos conversacionales permite integrar el modelo en un agente que reciba un documento, lo parsee y ejecute acciones posteriores (archivado, clasificación, notificación).
- Despliegue en el dispositivo para captura de campo: la app móvil offline permite a técnicos de campo fotografiar documentos y obtener texto estructurado sin conexión, con la limitación de que el parsing de documentos es solo iOS por ahora.
- Clasificación y enrutado de correo postal escaneado: el modelo puede procesar documentos recapturados o fotografías y extraer información clave para enrutar cada documento al departamento correspondiente.
- Servicio de OCR como API con throughput alto: con aproximadamente 1,2 páginas por segundo y la aceleración DSpark, es adecuado para servicios de parsing de documentos con volumen medio-alto en hardware moderado.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se presentan a continuación:

| Benchmark | Resultado |
|---|---|
| Real5-OmniDocBench | 93,68 |
| OCRBench v2 | 54,7 |
| OmniDocBench v1.6 | Resultado líder según la model card (valor numérico no disponible) |
| Wild-OmniDocBench | Resultado líder según la model card (valor numérico no disponible) |
| olmOCR-Bench | Resultado líder según la model card (valor numérico no disponible) |
| CHAOS-Bench | Mencionado en la evaluación; valor numérico no disponible |
| Throughput | Aproximadamente 1,2 páginas/s |
| Mejora de eficiencia con DSpark | 55% end-to-end |
| Throughput frente a PaddleOCR-VL-1.6 | Aproximadamente 1,49 veces |
| Throughput frente a MinerU2.5 Pro | Aproximadamente 3,62 veces |

La model card indica que MiniCPM-OCR 1.0 alcanza la media aritmética (ponderación igual) más alta entre los modelos OCR de código abierto evaluados en OmniDocBench v1.6, Real5-OmniDocBench, Wild-OmniDocBench y olmOCR-Bench. No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1,3B parámetros, las estimaciones orientativas serían de aproximadamente 2,6-3 GB en BF16 para los pesos, y del orden de 1 GB o menos en cuantizaciones de 4 bits, pero estos valores son estimaciones y no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada. La model card menciona builds multi-chip y despliegue en vLLM, SGLang, llama.cpp y Ollama, pero no lista GPU concretas.
- Encaje en GPU de consumo: no confirmado explícitamente; por tamaño de parámetros, es compatible con GPU de consumo de gama media-alta con cuantización, pero el dato no está publicado.
- Opciones de despliegue: vLLM, SGLang, llama.cpp y Ollama, además de una imagen Docker oficial y el SDK de pip.
- Latencia y throughput: aproximadamente 1,2 páginas por segundo según la model card; latencia por página no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-OCR 1.0 | 1,3B | No disponible | 93,68 Real5-OmniDocBench; 54,7 OCRBench v2 | Apache 2.0 | Hugging Face; vLLM, SGLang, llama.cpp, Ollama |
| PaddleOCR-VL-1.6 | No disponible | No disponible | Throughput aproximadamente 1,49 veces menor que MiniCPM-OCR 1.0 | No disponible | No disponible en la información |
| MinerU2.5 Pro | No disponible | No disponible | Throughput aproximadamente 3,62 veces menor que MiniCPM-OCR 1.0 | No disponible | No disponible en la información |

La model card compara el modelo con PaddleOCR-VL-1.6 y MinerU2.5 Pro en términos de throughput, pero no proporciona sus fichas técnicas completas. Cualquier comparativa adicional debe considerarse no disponible.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no se publica el tamaño de ventana, lo que limita la planificación de documentos de gran extensión.
- Aplicación móvil: el parsing de documentos en la app móvil es solo iOS por ahora, según la model card.
- Riesgo de alucinación: no hay datos publicados sobre tasas de error en recuperación de texto; en tareas OCR, los modelos generativos pueden producir texto plausible pero incorrecto en documentos degradados.
- Sesgos: no hay información publicada sobre sesgos del modelo base MiniCPM-V-4.6 ni del fine-tuning.
- Licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base openbmb/MiniCPM-V-4.6 por si imponen restricciones adicionales.
- Repositorio: el ID publicado es Lmoore78/MiniCPM-OCR-1.0, con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la procedencia del checkpoint frente al repositorio oficial openbmb/MiniCPM-OCR-1.0.
- Documentación de arquitectura y entrenamiento incompleta en la model card proporcionada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Lmoore78/MiniCPM-OCR-1.0
- Repositorio oficial en Hugging Face: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.6
- Variante DSpark (BF16): https://huggingface.co/openbmb/MiniCPM-OCR-1.0-DSpark
- Variante DSpark GGUF: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-DSpark-gguf
- GitHub: https://github.com/OpenBMB/MiniCPM-OCR
- Familia MiniCPM-V/o: https://github.com/openbmb/MiniCPM-V
- Guía de uso y despliegue: https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/minicpm_ocr_tutorial_en.md
- Documentación del modelo: https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/minicpm_ocr_1dot0_en.md
- Guía de reproducción de benchmarks: https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/benchmark_reproduction_en.md
- Agent Skill: https://github.com/OpenBMB/MiniCPM-OCR/blob/main/docs/SKILL_en.md
- App móvil (demo iOS): https://github.com/OpenBMB/MiniCPM-V-Apps/blob/main/README.md#11-ios-demo
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/openbmb/MiniCPM-OCR
- Playground oficial global: https://platform.modelbest.ai/console/playground/document-parse
- Playground oficial CN: https://platform.modelbest.cn/console/playground/document-parse
- Documentación de API global: https://platform.modelbest.ai/console/docs/api/document-parse
- Documentación de API CN: https://platform.modelbest.cn/console/docs/api/document-parse
- Discord: https://discord.gg/JE8KQqtdn
- README en chino: https://huggingface.co/openbmb/MiniCPM-OCR-1.0/blob/main/README_zh.md
