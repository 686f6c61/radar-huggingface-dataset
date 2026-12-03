# mradermacher/PrismAgent-8B-GGUF

## Resumen

PrismAgent-8B es un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) desarrollado por flintglass y especializado en tareas de agente: function calling, tool use, salida estructurada con JSON Schema y text-to-SQL. La versión aquí documentada es la cuantización GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base está construido sobre la familia Qwen3, según indican las etiquetas de la model card, y se ha afinado mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre el dataset flintglass/PrismAgent-RLVR-Dataset.

La relevancia de este modelo radica en su enfoque: en lugar de competir en conocimiento general, se orienta a la fiabilidad en la generación de llamadas a herramientas y estructuras JSON válidas, un cuello de botella habitual en pipelines de agentes en producción. Con licencia Apache 2.0 y soporte declarado para siete idiomas (inglés, chino, coreano, español, francés, alemán y japonés), se posiciona como una opción ligera y permisiva para integraciones comerciales.

La ficha se centra en la versión GGUF, que ofrece cuantizaciones desde Q2_K (3,4 GB) hasta f16 (16,5 GB), lo que la hace desplegable desde estaciones de trabajo modestas hasta servidores con GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas de la model card); detalles de capas y atención no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estáticas); versiones con imatrix en el repo i1-GGUF |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); pesos originales en safetensors en el repo base flintglass/PrismAgent-8B |

## Arquitectura y entrenamiento

La información disponible indica que PrismAgent-8B se basa en la familia Qwen3, aunque la model card no detalla el número de capas, la configuración de atención ni la dimensión de los embeddings. El dato de parámetros totales (8,19 mil millones) es consistente con un transformer denso de escala 8B. No se especifica si emplea atención con ventana deslizante, atención lineal u otras variantes presentes en algunos modelos Qwen3.

El entrenamiento combina un ajuste sobre el dataset flintglass/PrismAgent-RLVR-Dataset con RLVR (Reinforcement Learning with Verifiable Rewards), una técnica que optimiza el modelo frente a recompensas verificables automáticamente, lo que encaja con tareas de salida estructurada como JSON válido, llamadas a funciones correctas o consultas SQL ejecutables. No se dispone del número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de SFT o DPO previas. La model card tampoco documenta innovaciones de decodificación especulativa ni modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional multi-turno.
- Function calling y tool use: el modelo está explícitamente entrenado para emitir llamadas a herramientas.
- Salida estructurada conforme a JSON Schema, orientada a integraciones con APIs y frameworks de agentes.
- Text-to-SQL: generación de consultas SQL a partir de lenguaje natural.
- Generación de código en contextos de agente y automatización.
- Razonamiento multi-paso para flujos de agente (según las etiquetas "agent" y "rlvr").
- Capacidades multilingües en inglés, chino, coreano, español, francés, alemán y japonés.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere despliegue en infraestructuras tipo Hugging Face Inference Endpoints o servidores compatibles con la API de OpenAI.
- No se declara soporte de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Agentes de automatización de tareas: el modelo puede decidir qué herramienta invocar en cada paso y emitir la llamada en JSON válido, lo que reduce errores de parseo en orquestadores como LangChain, LlamaIndex o frameworks propios.
- Asistentes de bases de datos: con su capacidad text-to-SQL, permite a usuarios no técnicos formular preguntas en lenguaje natural y obtener consultas ejecutables contra un esquema relacional, integrándose en herramientas de BI o paneles internos.
- Integración en pipelines de CI/CD: al generar código y estructuras JSON fiables, puede usarse para automatizar la creación de configuraciones, manifiestos o scripts en flujos de despliegue.
- Atención al cliente con acciones: en un chatbot que no solo responde, sino que consulta pedidos, crea tickets o modifica datos mediante APIs, el modelo emite las llamadas a funciones necesarias con salida estructurada.
- Extracción de datos estructurados: convertir texto libre (correos, informes, transcripciones) en objetos JSON conforme a un esquema predefinido, útil en procesos ETL y enriquecimiento de datos.
- Despliegue en local o en el borde: gracias a las cuantizaciones GGUF desde 3,4 GB (Q2_K) hasta 8,8 GB (Q8_0), puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, lo que facilita prototipado y entornos con requisitos de privacidad.
- Automatización multilingüe: al soportar siete idiomas, sirve para agentes internos en organizaciones con equipos distribuidos, manteniendo la misma interfaz de herramientas en todos los idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (GGUF, con overhead de contexto incluido de forma aproximada):
  - Q2_K (3,4 GB): ~4-5 GB de VRAM o RAM.
  - Q4_K_M (5,1 GB): ~6-7 GB de VRAM o RAM; recomendado por el autor como "fast, recommended".
  - Q8_0 (8,8 GB): ~10-11 GB de VRAM.
  - f16 (16,5 GB): ~18 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q8_0; RTX 4090 (24 GB) para f16 con contexto amplio; A100 o H100 para despliegues concurrentes con vLLM o TGI (aunque estas herramientas requieren el formato safetensors del modelo base, no GGUF).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 en tarjetas de 12 GB o más; f16 requiere 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con la API de OpenAI que acepten GGUF. Para vLLM o TGI se debe usar el modelo base en safetensors (flintglass/PrismAgent-8B).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| PrismAgent-8B (este) | 8,19 B | No disponible | Agentes, function calling, JSON, text-to-SQL | Apache 2.0 | Sí (mradermacher) |
| Qwen3-8B | ~8 B | No disponible | Propósito general, multilingüe | Apache 2.0 (según familia Qwen3) | Sí |
| Llama 3.1 8B Instruct | 8,03 B | 128 K | Propósito general, tool calling | Llama 3.1 Community License | Sí |
| Mistral 7B Instruct | 7,24 B | 32 K | Propósito general | Apache 2.0 | Sí |

La comparación se limita a parámetros, contexto y licencia porque no hay benchmarks publicados de PrismAgent-8B en la información disponible. Frente a Llama 3.1 8B y Mistral 7B, PrismAgent-8B se diferencia por su entrenamiento específico con RLVR para fiabilidad en salidas estructuradas, aunque su contexto no está documentado. Frente a Qwen3-8B, del que probablemente deriva, la ventaja es la especialización en agentes; la desventaja, la falta de datos públicos de rendimiento.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no es posible verificar empíricamente su calidad frente a alternativas; conviene evaluarlo en el caso de uso concreto antes de producción.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas o agentes con historial extenso.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en dominios especializados y en la generación de SQL sobre esquemas complejos.
- El ajuste con RLVR puede haber optimizado el modelo hacia formatos concretos de JSON o esquemas de herramientas; la generalización a esquemas muy distintos no está garantizada.
- Sesgos conocidos: no documentados en la información disponible; se recomienda auditar en aplicaciones sensibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (flintglass/PrismAgent-8B) y sus dependencias (posible Qwen3) deben verificarse por si arrastran condiciones adicionales.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) pueden degradar notablemente la validez de la salida estructurada; para agentes en producción se recomienda Q4_K_M o superior.
- El repo GGUF ocupa 73,4 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario para evitar consumo innecesario de disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismAgent-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-8B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/PrismAgent-8B-i1-GGUF
- Dataset de entrenamiento RLVR: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Página de descargas del autor: https://hf.tst.eu/model#PrismAgent-8B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
