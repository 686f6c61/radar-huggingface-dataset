# albralemam/akkah-lfm

## Resumen

AKKAH Light («إكة الخفيف») es un ajuste fino completo de LiquidAI/LFM2.5-1.2B-Instruct, desarrollado por el usuario albralemam para la aplicación «إكة» (AKKAH). El modelo responde preguntas sobre el juego saudí de Baloot y sobre la propia aplicación, tanto en árabe saudí como en inglés. Se distribuye como un único archivo GGUF Q4_K_M de 806.395.968 bytes, sin adaptadores, listo para ejecutarse en llama.cpp.

El modelo parte de la arquitectura LFM2 de Liquid AI, con 1.304.558.336 parámetros totales y un enfoque de ajuste fino supervisado sobre 45.431 conversaciones en árabe e inglés relacionadas con las reglas del Baloot, las subastas, los proyectos, el juego, la regulación y la aplicación. No se trata de un modelo de propósito general, sino de un asistente vertical especializado en un dominio muy concreto.

Su relevancia radica en la combinación de un tamaño reducido (1,2B), una cuantización Q4_K_M que cabe en hardware de consumo y un rendimiento declarado por el autor del 71,5% de respuestas completamente correctas en 180 preguntas reservadas, frente al 74,0% de Bonsai 4B, el modelo más potente de la aplicación. La licencia LFM Open License v1.0 permite su uso bajo los términos del modelo base de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer, modelo base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.304.558.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor no documenta otras |
| Idiomas soportados | ar (árabe saudí), en (inglés) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF (akkah-lfm-1.2b-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo se basa en LFM2.5-1.2B-Instruct de Liquid AI, una arquitectura transformer de 1,3 mil millones de parámetros. Sobre esta base se realizó un ajuste fino completo (full fine-tune) de 3 épocas, calculando la pérdida únicamente sobre los turnos del asistente. El conjunto de entrenamiento consta de 45.431 conversaciones en árabe e inglés centradas en las reglas del Baloot, la subasta, los proyectos, el juego, la regulación y la aplicación, con y sin pasajes de contexto fuente.

El prompt utiliza el formato de chat propio de LFM (`<|startoftext|><|im_start|>system ...`) y no incluye bloque de razonamiento ni etiquetas think. El autor recomienda una temperatura de 0,1, top_k de 50 y una penalización de repetición de 1,05. Los pesos se convirtieron posteriormente a GGUF Q4_K_M. No se documentan detalles sobre el dataset de preentrenamiento original, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá del ajuste fino supervisado.

## Capacidades

- Generación de texto conversacional en árabe saudí e inglés sobre el dominio del Baloot y la aplicación AKKAH.
- Respuesta a preguntas sobre reglas del juego, subasta, proyectos, juego, regulación y la propia app.
- Funcionamiento con y sin pasajes de contexto fuente (respuestas basadas en contexto o de memoria).
- Formato de chat compatible con llama.cpp y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada a los dos idiomas declarados (ar, en).

## Casos de uso

- Asistente de reglas del Baloot: el modelo responde dudas sobre las normas del juego y la subasta en árabe saudí, aprovechando las 45.431 conversaciones de entrenamiento específicas del dominio.
- Soporte dentro de la aplicación AKKAH: integrado como chatbot que resuelve preguntas sobre el funcionamiento de la app, los proyectos y la regulación, con respuestas en árabe o inglés según el idioma del usuario.
- Despliegue en dispositivos de consumo: al ocupar un único GGUF Q4_K_M de unos 806 MB, puede ejecutarse en portátiles y equipos sin GPU dedicada mediante llama.cpp.
- Atención al cliente de bajo coste: al ser un modelo de 1,2B, permite servir conversaciones multi-turno con requisitos de hardware mínimos y latencia baja en CPU.
- Respuestas aumentadas con contexto: el entrenamiento incluye conversaciones con pasajes fuente, lo que permite usar el modelo en un pipeline RAG que le pase fragmentos de la documentación del juego o de la app.
- Prototipado y evaluación de asistentes verticales: sirve como referencia para comparar el rendimiento de un modelo pequeño especializado frente a uno mayor (Bonsai 4B) en una tarea concreta.

## Benchmarks y rendimiento

| Metrica | AKKAH Light (1.2B) | Bonsai 4B (referencia del autor) |
|---|---|---|
| Preguntas reservadas evaluadas | 180 | 180 |
| Respuestas completamente correctas | 71,5% | 74,0% |
| Calidad de lenguaje | 95% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores proceden de una evaluación ciega realizada por el autor sobre 180 preguntas reservadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 806.395.968 bytes (unos 0,8 GB); con overhead de contexto, se puede ejecutar con aproximadamente 1-2 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; también funciona en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), endpoints compatibles; no se documenta soporte de vLLM, TGI ni Ollama, aunque el formato GGUF es compatible con herramientas basadas en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AKKAH Light | 1,2B | no disponible | 71,5% correctas (180 preguntas) | LFM Open License v1.0 | GGUF en Hugging Face |
| Bonsai 4B | no disponible | no disponible | 74,0% correctas (180 preguntas) | no disponible | modelo interno de la app AKKAH |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |

La comparación con otros modelos de propósito general de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo vertical: su conocimiento se limita al Baloot y a la aplicación AKKAH; no es adecuado como asistente general.
- Riesgo de alucinación en preguntas fuera del dominio de entrenamiento o cuando se usa sin pasajes de contexto.
- Idiomas limitados a árabe saudí e inglés; no se garantiza un comportamiento correcto en otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o pipelines RAG con muchos fragmentos.
- Licencia LFM Open License v1.0: es necesario revisar los términos del modelo base de Liquid AI antes de un uso comercial.
- Solo se distribuye la cuantización Q4_K_M; no hay versiones en otros formatos ni pesos sin cuantizar.
- El rendimiento declarado (71,5%) procede de una evaluación del propio autor sobre 180 preguntas, sin validación externa independiente.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/albralemam/akkah-lfm
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia LFM Open License v1.0: incluida en el repositorio (archivo LICENSE)
