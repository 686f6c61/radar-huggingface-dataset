# mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF

## Resumen

Qwen3.5-4B-SGWealth-v2-GGUF es la versión cuantizada en formato GGUF del ajuste fino Qwen3.5-4B-SGWealth-v2, publicado por el usuario `mundasuto`. Se trata de un modelo de generación de texto de aproximadamente 4.210 millones de parámetros, derivado de la familia Qwen3.5, especializado en cumplimiento normativo y gestión de patrimonio privado en el marco regulatorio de Singapur. La versión GGUF está pensada para ejecución local en portátiles, CPU y GPU de consumo mediante Ollama, LM Studio o llama.cpp.

El modelo incorpora explícitamente mecanismos de "abstención ante alucinación" (*hallucination-abstention*), orientados a que el sistema decline responder cuando no dispone de información fiable en lugar de inventarla, un requisito habitual en tareas de KYC (conocimiento del cliente) y cumplimiento regulatorio. Soporta los idiomas inglés y chino, y se acompaña de un banco de evaluación propio, SGWealthBench v2.0, así como de versiones alternativas del modelo en BF16, AWQ de 4 bits y un adaptador LoRA.

Su relevancia radica en que permite desplegar razonamiento financiero y cumplimiento normativo en infraestructura local sin dependencia de servicios externos, con pesos publicados bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante ni detalles; modelo base de la familia Qwen3.5) |
| Parametros totales | 4.205.751.296 (4,21 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 24576` (24.576 tokens) |
| Tipos de cuantizacion | Q4_K_M (4 bits K-quant) y Q8_0 (8 bits) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y safetensors/BF16 en el modelo base; AWQ-4bit y LoRA en repositorios derivados) |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El modelo es un ajuste fino (*fine-tuning*) del Qwen3.5-4B base, cuantizado posteriormente a GGUF. Los parámetros totales reportados por el Hub son 4.205.751.296.

El ajuste se orienta a tareas de finanzas, cumplimiento normativo de Singapur y razonamiento sobre tablas financieras, con una característica destacada de *hallucination-abstention*: el modelo está entrenado para abstenerse de responder cuando no tiene datos fiables. El repositorio incluye un banco de evaluación, SGWealthBench v2.0, sobre el que aparentemente se evaluó. Se menciona que el modelo soporta un modo de razonamiento conmutables mediante la opción `enable_thinking` (en los ejemplos se ejecuta desactivado), lo que implica presencia de etiquetas think internas en el formato de conversación.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento financiero y cumplimiento normativo en el contexto regulatorio de Singapur (menciones a MAS, ABS, SDIC, CPF Board, SGX en la licencia).
- Verificación KYC (conocimiento del cliente) y comprobaciones de cumplimiento regulado.
- Razonamiento sobre tablas financieras.
- Abstención ante la falta de información fiable (*hallucination-abstention*).
- Soporte multilingüe en inglés y chino.
- Modo de razonamiento activable/desactivable mediante `enable_thinking` (etiquetas think internas).
- Compatible con endpoints OpenAI (etiqueta `endpoints_compatible`) a través de llama-server.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente en gestoría de patrimonio en Singapur: el modelo puede mantener conversaciones multi-turno con contexto ampliado (el ejemplo de configuración usa hasta 24.576 tokens) sobre productos de inversión, requisitos de cuenta y preguntas frecuentes, dado que soporta inglés y chino y está afinado para el marco de cumplimiento local.
- Automatización de comprobaciones KYC: integrado en un flujo de alta de clientes, el modelo evalúa la información aportada, formula preguntas aclaratorias y se abstiene de responder cuando la evidencia es insuficiente, reduciendo el riesgo de falsas afirmaciones.
- Análisis de tablas financieras: extracción y razonamiento sobre estados de cuenta o resúmenes de cartera locales, ejecutado en local para evitar el envío de datos bancarios sensibles a terceros.
- Soporte a equipos de cumplimiento normativo: revisión de procedimientos y clasificación de consultas regulatorias con las etiquetas y el vocabulario específico del marco MAS/ABS/SDIC.
- Despliegue en estaciones de trabajo sin GPU dedicada: gracias a la cuantización Q4_K_M (2,51 GiB) se puede ejecutar en CPU mediante Ollama o llama.cpp, permitiendo a un cumplimiento interno ejecutar modelos sobre portátiles o MacBooks sin infraestructura cloud.
- Asistente documental local en banca privada: preguntas y respuestas sobre documentación regulatoria y de productos, con la posibilidad de declinar peticiones fuera de dominio, en despliegues aislados por requisitos de confidencialidad.
- Integración mediante API compatible con OpenAI: el modelo se expone con `llama-server` en un puerto local y se integra en aplicaciones existentes que consuman la interfaz `/v1/chat/completions`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Existe un banco de evaluación propio enlazado (SGWealthBench v2.0) pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM / tamaño de los pesos: aproximadamente 2,51 GiB para Q4_K_M y 4,17 GiB para Q8_0; el repo completo ocupa 7,1 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM como mínimo para Q4_K_M; con Q8_0 se recomienda 8-12 GB (p. ej. RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090).
- Compatible con CPU y Apple Silicon: el ejemplo de Ollama está orientado a "MacBooks y portátiles", y existe soporte completo vía llama.cpp.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/mundasuto/...`), llama.cpp / llama-server, LM Studio.
- Ejecución con GPU: el ejemplo de llama-server usa `-ngl 99` (todas las capas en GPU) y `-c 24576`.
- Latencia y throughput: no disponibles.
- Otras cuantizaciones disponibles en el ecosistema: AWQ de 4 bits para GPU y adaptador LoRA (163 MB) en repositorios hermanos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2-GGUF (este) | 4,21B | no disponible (ejemplo a 24.576) | Apache-2.0 | GGUF (Q4_K_M, Q8_0) | Finanzas Singapur / cumplimiento / abstención |
| Qwen3.5-4B base (referencia de familia) | ~4B | no disponible | Apache-2.0 (según familia Qwen) | safetensors/Gguf | Uso general |
| Otros modelos 4B de finanzas públicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para presentar una comparativa con cifras frente a alternativas concretas de la misma categoría; se indica "no disponible" para los modelos comparables.

## Limitaciones y advertencias

- Sesgos: no se documentan; al estar entrenado específicamente sobre contexto financiero de Singapur en inglés y chino, previsiblemente tendrá sesgo hacia terminología y normativa singapurenses.
- Riesgo de alucinación: el modelo incorpora mecanismos de abstención, pero no se publican tasas de alucinación ni métricas que las cuantifiquen.
- Cobertura idiomática: solo inglés y chino; no se garantiza castellano ni otros idiomas, pese a que el modelo base Qwen suele ser multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la propia model card indica "independent open research release; not affiliated with MAS, ABS, SDIC, CPF Board, SGX, or any financial institution"; no puede presentarse como respaldado por estas entidades.
- Cumplimiento: sus salidas no sustituyen asesoramiento regulatorio profesional; debería validarse antes de uso en producción.
- Este repositorio es una cuantización: las cuantizaciones Q4_K_M pueden degradar ligeramente la precisión respecto al modelo BF16 base.
- No se documenta soporte de tool calling; si el producto lo requiere, habrá que validarlo empíricamente.
- La ficha cita etiquetas think en la descripción del modo de razonamiento; deben respetarse las convenciones de formato del modelo al integrarlo.
- Datos de procedencia del ajuste (dataset, licencias intermedias) no disponibles.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Modelo base BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Versión AWQ 4-bit: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
- Benchmark SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
