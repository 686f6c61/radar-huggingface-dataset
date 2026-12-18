# mradermacher/Evaryx-Vortex-Coder-7B-GGUF

## Resumen

Evaryx-Vortex-Coder-7B es un modelo de lenguaje especializado en programación y ingeniería de software, desarrollado por EvaryxTechnologies. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en hardware de consumo mediante llama.cpp, Ollama y otras herramientas compatibles con GGUF. El modelo base está construido sobre Qwen2.5-Coder, según las etiquetas de la model card, y cuenta con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones).

El modelo está orientado a tareas de codificación, uso de herramientas (function calling), agentes de IA y desarrollo full-stack, con soporte explícito para integraciones como Cline y Ollama. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas. La versión GGUF ofrece múltiples niveles de cuantización (desde Q2_K hasta f16) para adaptarse a distintos presupuestos de memoria y requisitos de calidad.

La relevancia de esta ficha radica en que permite evaluar rápidamente un modelo de código de tamaño medio (7B) con capacidades de agente y tool calling, desplegable en GPU de consumo, lo que lo hace adecuado para entornos de desarrollo local y pipelines de CI/CD con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base está etiquetado como qwen2.5-coder, lo que sugiere una arquitectura transformer decoder-only derivada de Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (versión cuantizada); el modelo base está en formato transformers/safetensors según la librería declarada |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Las etiquetas de la model card indican que el modelo base es `EvaryxTechnologies/Evaryx-Vortex-Coder-7B` y que está construido sobre Qwen2.5-Coder, lo que sugiere una arquitectura transformer decoder-only con atención causal estándar. El número de parámetros (7.615.616.512) es consistente con un modelo denso de aproximadamente 7,6B parámetros.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste instruccional. La model card menciona la etiqueta `unsloth`, lo que podría indicar que el ajuste fino se realizó con herramientas de Unsloth, pero no se detalla el proceso. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código y asistencia en programación: el modelo está especializado en tareas de codificación y ingeniería de software, según las etiquetas `coding` y `software-engineering`.
- Function calling y tool use: soporta llamadas a funciones y uso de herramientas, con etiquetas explícitas `function-calling` y `tool-use`.
- Agentes de IA: diseñado para flujos de agentes, con soporte para razonamiento multi-paso y etiqueta `ai-agents`.
- Desarrollo full-stack: etiqueta `full-stack`, orientado a tareas de desarrollo web y de aplicaciones completas.
- Integración con Cline: etiqueta `cline`, lo que indica compatibilidad con el asistente de codificación Cline.
- Compatibilidad con Ollama: etiqueta `ollama`, facilitando el despliegue local mediante este runtime.
- Capacidades conversacionales: etiqueta `conversational` y pipeline de transformers, lo que indica soporte para diálogo multi-turno.
- Multilingüe: limitado a inglés (`en`) según los metadatos; no se declara soporte para otros idiomas.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Asistente de codificación en IDE: el modelo puede integrarse en extensiones como Cline para autocompletar código, generar funciones y explicar fragmentos, aprovechando su especialización en programación y su soporte de tool calling para interactuar con el entorno de desarrollo.
- Automatización de tareas de desarrollo en CI/CD: con soporte de function calling, el modelo puede invocar herramientas para ejecutar tests, analizar errores de compilación o generar parches, integrándose en pipelines automatizados.
- Agentes autónomos de resolución de incidencias: el modelo puede operar como agente multi-paso que lee logs, consulta repositorios y propone correcciones, gracias a sus capacidades de agentes y uso de herramientas.
- Generación de código full-stack: adecuado para crear componentes de frontend y backend, endpoints de API y esquemas de base de datos en tareas de desarrollo web.
- Despliegue local en estaciones de trabajo: al estar disponible en GGUF con cuantizaciones desde 3,1 GB (Q2_K) hasta 8,2 GB (Q8_0), puede ejecutarse en portátiles y equipos de desarrollo sin GPU dedicada de gama alta, usando Ollama o llama.cpp.
- Prototipado rápido de asistentes conversacionales técnicos: su naturaleza conversacional y su enfoque en software permiten construir chatbots de soporte técnico para desarrolladores con contexto de código.
- Evaluación y benchmarking de modelos de código en entornos con recursos limitados: las múltiples cuantizaciones permiten comparar calidad frente a tamaño de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K (3,1 GB): aproximadamente 4-5 GB de VRAM con overhead de contexto.
  - Q3_K_S (3,6 GB): aproximadamente 4,5-5,5 GB.
  - Q4_K_S (4,6 GB) / Q4_K_M (4,8 GB): aproximadamente 6-7 GB.
  - Q8_0 (8,2 GB): aproximadamente 9-10 GB.
  - f16 (15,3 GB): aproximadamente 16-18 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB permiten ejecución cómoda; para f16 se recomienda A100 40 GB, H100 o RTX 4090 24 GB con margen ajustado.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_S/Q4_K_M en GPUs con 8 GB o más de VRAM (RTX 3060 8 GB, RTX 4060, RTX 3070); en Q2_K/Q3_K_S puede ejecutarse incluso en GPUs de 6 GB o en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta explícita), y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Evaryx-Vortex-Coder-7B (esta ficha) | 7,6B | no disponible | Apache 2.0 | Sí | Basado en Qwen2.5-Coder; orientado a agentes y tool calling |
| Qwen2.5-Coder-7B | 7,6B | 32K (según documentación pública de Qwen, no verificada en esta ficha) | Apache 2.0 | Sí (versiones comunitarias) | Modelo base probable; referencia de comparación |
| DeepSeek-Coder-V2-Lite | 16B (MoE, 2,4B activos) | 128K (según documentación pública, no verificada aquí) | MIT (según documentación pública) | Sí | Mayor tamaño y contexto, pero requiere más recursos |
| CodeLlama-7B | 7B | 16K (según documentación pública) | Llama 2 (restrictiva) | Sí | Licencia más restrictiva para uso comercial |

Nota: los datos de contexto y licencia de los modelos comparables provienen de conocimiento general y no de la información proporcionada en esta ficha; se indican como referencia y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado principalmente en inglés, puede presentar sesgos lingüísticos y culturales propios de datasets en inglés.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar código incorrecto o APIs inexistentes; se recomienda validación en producción.
- Limitaciones de contexto o idioma: el modelo declara únicamente inglés (`en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas. La longitud de contexto no está documentada en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base podría tener condiciones adicionales que deben verificarse en `EvaryxTechnologies/Evaryx-Vortex-Coder-7B`.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; para producción se recomienda Q4_K_M o superior. No hay benchmarks publicados que respalden el rendimiento frente a modelos de referencia, por lo que se recomienda evaluación propia antes de desplegar.
- La model card indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación; solo se ofrecen cuantizaciones estáticas.
- El tamaño del repositorio (68,1 GB) incluye todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/mradermacher/Evaryx-Vortex-Coder-7B-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B
- Página de descargas de mradermacher: https://hf.tst.eu/model#Evaryx-Vortex-Coder-7B-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
