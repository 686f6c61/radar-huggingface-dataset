# kiel2/Kiel-2.2-Sol

## Resumen

Kiel-2.2-Sol es un modelo de lenguaje causal de tipo instrucción desarrollado por KielTech, publicado en Hugging Face bajo el identificador `kiel2/Kiel-2.2-Sol`. Se trata de un ajuste fino (SFT) del modelo base Kiel-2.1-Sol, distribuido como pesos fusionados y autónomos en formato safetensors, sin dependencias de PEFT, lo que simplifica su despliegue directo en entornos de producción.

El modelo cuenta con aproximadamente 3.212 millones de parámetros y está orientado a tareas de razonamiento lógico, generación de código avanzado (incluyendo patrones asíncronos en Python) y resolución de problemas multidominio con seguimiento estricto de instrucciones. Forma parte del ecosistema Kiel AI Suite, donde actúa como motor de texto principal para interfaces conversacionales y pipelines generativos de backend.

Su relevancia actual radica en que ofrece un modelo de tamaño medio (3,2B) con licencia Apache 2.0, compatible con motores de servicio de alto rendimiento como vLLM y TGI, y con soporte nativo en la librería `transformers`. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama, segun tag `llama`) |
| Parametros totales | 3.212.749.824 (~3,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; pesos publicados en FP16 (safetensors). Compatible con cuantizacion posterior via herramientas estandar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | Ingles (segun model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP16, pesos fusionados standalone) |

## Arquitectura y entrenamiento

Kiel-2.2-Sol es un modelo de lenguaje causal basado en la arquitectura Transformer de la familia Llama, segun las etiquetas del repositorio. Se distribuye como pesos completamente fusionados (fully merged standalone weights), lo que indica que el ajuste fino se ha integrado en los pesos base y no requiere adaptadores PEFT en tiempo de inferencia. El modelo base es Kiel-2.1-Sol y el entrenamiento de Kiel-2.2-Sol se describe como SFT (supervised fine-tuning).

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card menciona el uso de `trust_remote_code=True` en el ejemplo de carga, lo que sugiere que el repositorio puede incluir código personalizado para la tokenización o la carga del modelo.

## Capacidades

- Generación de texto conversacional multi-turno con seguimiento estricto de instrucciones.
- Razonamiento lógico complejo y resolución de problemas multidominio.
- Generación de código avanzado, con énfasis explícito en patrones asíncronos en Python (asyncio, aiohttp) y razonamiento sobre arquitectura de software.
- Ejecución de tareas multidominio que requieren instrucciones estrictas.
- Capacidad de actuar como backend generativo para interfaces de chat y pipelines de backend.
- Integración declarada con el ecosistema Kiel AI Suite (KielForge, Kiel-2-OCR/VQA), aunque las capacidades de visión o audio del propio modelo no están documentadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el razonamiento lógico está mencionado de forma genérica.
- Capacidades multilingües: el modelo declara únicamente inglés.
- Modo de razonamiento (thinking mode): no disponible.

## Casos de uso

- Asistentes conversacionales avanzados: el modelo está diseñado para interfaces de chat y sidebars conversacionales, gestionando diálogos multi-turno con seguimiento estricto de instrucciones del sistema.
- Generación de código asíncrono en Python: su entrenamiento enfatiza patrones con asyncio y aiohttp, por lo que es adecuado para generar funciones concurrentes de obtención de datos o clientes HTTP asíncronos.
- Razonamiento sobre arquitectura de software: puede emplearse como asistente de diseño técnico, proponiendo estructuras de componentes y patrones de integración a partir de requisitos en lenguaje natural.
- Backend de APIs comerciales: al publicarse con licencia Apache 2.0 y pesos fusionados, puede desplegarse como motor de texto principal en servicios de generación mediante vLLM o TGI para servir peticiones de producción.
- Automatización de tareas multidominio: adecuado para pipelines que combinan generación de texto, resolución de problemas y código dentro de un mismo flujo de trabajo con instrucciones estrictas.
- Integración en el ecosistema Kiel AI Suite: puede combinarse con los módulos Kiel-2-OCR/VQA y KielForge para construir aplicaciones que requieran texto, visión y orquestación de herramientas dentro de la misma suite.
- Prototipado rápido en investigación: su tamaño de 3,2B y formato FP16 permiten cargarlo con `transformers` en una sola GPU de gama alta para experimentación y evaluación de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,4 GB solo para pesos (3,2B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada con cuantización de 8 bits: en torno a 3,5-4 GB de pesos.
- VRAM estimada con cuantización de 4 bits: en torno a 2-2,5 GB de pesos.
- GPU recomendadas para FP16: NVIDIA A100, H100, L40S o RTX 4090 (24 GB) para servir con margen de contexto.
- Compatibilidad con GPU de consumo: sí; cabe en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (ejemplo oficial con `trust_remote_code=True`), vLLM y Text Generation Inference (TGI), ambos mencionados explícitamente por el autor. No se documenta soporte oficial para llama.cpp u Ollama, aunque la conversión a GGUF sería posible con herramientas estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kiel-2.2-Sol | ~3,2B | No disponible | Apache 2.0 | SFT sobre Kiel-2.1-Sol; enfocado a código asíncrono y razonamiento |
| Llama 3.2 3B Instruct | ~3,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | Modelo de referencia de tamaño similar; benchmarks publicados |
| Qwen2.5 3B Instruct | ~3,1B | 32K (segun documentacion publica de Alibaba) | Apache 2.0 (variantes) | Alternativa de tamaño comparable con amplio soporte multilingüe |

La comparativa se ofrece a nivel de categoría (modelos de ~3B parámetros); no se dispone de benchmarks de Kiel-2.2-Sol que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un modelo entrenado principalmente en inglés, es previsible un sesgo hacia contenido y convenciones anglófonas.
- Riesgo de alucinación: no evaluado ni documentado; como todo modelo de 3,2B, el riesgo de generar contenido plausible pero incorrecto es relevante en tareas de razonamiento y código.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada, lo que dificulta planificar aplicaciones con entradas largas. El único idioma declarado es el inglés; no hay evidencia de soporte para español u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el uso de `trust_remote_code=True` implica ejecutar código del repositorio, lo que debe revisarse antes de desplegar en producción.
- Caveats para producción: el modelo tiene muy poca tracción en el Hub (140 descargas, 0 likes) y no presenta benchmarks ni documentación de entrenamiento detallada, por lo que su calidad debe validarse internamente antes de adoptarlo. La ausencia de datos sobre tool calling y agentes limita su uso en flujos que dependan de esas capacidades.
- El repositorio ocupa 13,0 GB, coherente con pesos FP16 más posibles archivos adicionales; conviene verificar el contenido completo antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiel2/Kiel-2.2-Sol
- Modelo base: https://huggingface.co/kiel2/Kiel-2.1-Sol
