# mradermacher/PhoneAgent-0.8B-GGUF

## Resumen

PhoneAgent-0.8B-GGUF es la versión cuantizada en formato GGUF del modelo PhoneAgent-0.8B, desarrollado originalmente por alexc09 y convertido por mradermacher. Se trata de un modelo especializado en tool calling y function calling orientado a su ejecución en dispositivos móviles ("on-device"), lo que lo convierte en una pieza relevante para agentes telefónicos ligeros que necesitan operar localmente sin depender de la nube. La licencia Apache 2.0 y su reducido tamaño lo hacen atractivo para integraciones en producción con requisitos estrictos de privacidad y latencia.

El modelo base dispone de 100.592.896 parámetros reales según los tensores safetensors, lo que contradice parcialmente la nomenclatura "0.8B" del nombre (probablemente heredada del checkpoint original o de una convención de nombrado del autor). El repositorio GGUF ocupa 0,3 GB e incluye cuantizaciones estáticas en varios niveles de precisión, además de suplementos multimodales (mmproj) que sugieren capacidades de visión, aunque la información disponible no detalla su alcance.

La relevancia actual del modelo radica en su orientación específica hacia agentes que interactúan con APIs de telefonía y herramientas de sistema, un nicho en crecimiento para asistentes móviles locales. No obstante, la ausencia de benchmarks publicados, de documentación detallada sobre el entrenamiento y de métricas de rendimiento limita seriamente la evaluación rigurosa de sus capacidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer, presumiblemente, según tags de transformers) |
| Parametros totales | 100.592.896 (según safetensors del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; además mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Los tags de Hugging Face indican compatibilidad con transformers y llama.cpp, y el nombre del modelo sugiere una arquitectura transformer estándar, pero no se confirma si emplea atención lineal, decodificación especulativa u otras innovaciones. El dataset de entrenamiento referenciado es `alexc09/PhoneAgent-data`, del cual no se proporcionan detalles sobre número de tokens, composición ni procesos de RLHF o DPO.

El proceso de cuantización realizado por mradermacher es de tipo estático (quantize_version 2, output_tensor_quantised 1), con conversión desde HF. No se han generado cuantizaciones ponderadas ni con imatrix para este modelo, según indica el autor en la model card. La presencia de ficheros mmproj (multi-modal supplement) sugiere que el modelo base podría tener capacidades multimodales, aunque no se especifica qué modalidad adicional soporta ni cómo se integra en el pipeline de tool calling.

## Capacidades

- Tool calling y function calling: el modelo está etiquetado explícitamente para estas tareas, lo que indica que puede invocar funciones externas y estructurar llamadas a herramientas.
- Orientación a agentes telefónicos: los tags "phone" y "on-device" sugieren un diseño para gestionar interacciones con APIs de telefonía (llamadas, SMS, contactos).
- Ejecución en dispositivo: su tamaño reducido y las cuantizaciones GGUF permiten inferencia local en hardware limitado.
- Capacidades multimodales: la presencia de ficheros mmproj sugiere soporte de visión, aunque no se detalla su alcance ni su calidad.
- Generación de texto: capacidad básica de un modelo de lenguaje, aunque no se documentan tareas específicas como razonamiento, código o matemáticas.
- Multilingüismo: limitado al inglés según la model card.

## Casos de uso

- Asistente telefónico local: el modelo puede gestionar llamadas entrantes y salientes en un dispositivo móvil, invocando funciones del sistema (marcar, colgar, enviar SMS) mediante tool calling, sin enviar datos a la nube.
- Automatización de tareas de telefonía en aplicaciones Android/iOS: integración en apps que necesitan interpretar comandos del usuario y ejecutar acciones sobre el sistema telefónico, gracias a su formato GGUF y su reducido tamaño.
- Agentes de atención al cliente en el dispositivo: despliegue en terminales de punto de venta o dispositivos embebidos para gestionar consultas básicas con llamadas a APIs locales, manteniendo la privacidad del usuario.
- Enrutamiento de llamadas y clasificación de intenciones: el modelo puede analizar el texto de una transcripción y decidir qué función invocar (transferir, consultar saldo, agendar cita) en un pipeline de telefonía IP.
- Prototipado rápido de agentes de voz: combinado con un motor de reconocimiento de voz y síntesis, puede construir asistentes de voz locales para pruebas de concepto en hardware de consumo.
- Filtrado y preprocesado de datos telefónicos: uso del modelo para estructurar información no estructurada de llamadas (extraer entidades, clasificar motivos) antes de enviarla a un sistema central, reduciendo el ancho de banda y mejorando la privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~100M de parámetros, las cuantizaciones Q4_K_M ocuparían aproximadamente 60-80 MB, y la f16 alrededor de 200 MB. Los ficheros mmproj añaden 0,2-0,3 GB adicionales si se usa la componente multimodal.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en dispositivos móviles de gama media.
- Opciones de despliegue: llama.cpp, Ollama (si se publica la configuración), y potencialmente transformers con el modelo base. vLLM y TGI no están confirmados para este formato GGUF específico.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| PhoneAgent-0.8B-GGUF | ~100M | No disponible | Apache 2.0 | GGUF | Tool calling telefónico on-device |
| Qwen2.5-0.5B-Instruct | 0.5B | 32K | Apache 2.0 | Safetensors, GGUF | Propósito general, multilingüe |
| SmolLM2-135M-Instruct | 135M | 8K | Apache 2.0 | Safetensors, GGUF | Propósito general, inglés |
| TinyLlama-1.1B-Chat | 1.1B | 2K | Apache 2.0 | Safetensors, GGUF | Chat general |

La comparativa es aproximada: no se dispone de datos de rendimiento de PhoneAgent-0.8B que permitan una comparación cuantitativa con estas alternativas. Su ventaja diferencial es la especialización en tool calling telefónico, mientras que los modelos citados son de propósito general con mayor contexto documentado.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su calidad en tool calling, razonamiento o generación.
- Idiomas: solo inglés, lo que limita su uso en entornos hispanohablantes sin adaptación.
- Contexto desconocido: se desconoce la ventana de contexto, lo que impide planificar conversaciones multi-turno largas.
- Riesgo de alucinación: inherente a modelos de este tamaño; la invocación de funciones podría generar llamadas erróneas o parámetros inventados.
- Documentación escasa: no se detalla el dataset de entrenamiento, el proceso de alineación ni las limitaciones específicas del modelo base.
- Componente multimodal no documentada: los ficheros mmproj existen pero no se especifica su funcionalidad ni su calidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Cuantizaciones estáticas únicamente: no hay versiones ponderadas o imatrix, lo que puede afectar a la calidad en cuantizaciones bajas (Q2_K, Q3_K_S).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PhoneAgent-0.8B-GGUF
- Modelo base: https://huggingface.co/alexc09/PhoneAgent-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Página de descargas del autor: https://hf.tst.eu/model#PhoneAgent-0.8B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
