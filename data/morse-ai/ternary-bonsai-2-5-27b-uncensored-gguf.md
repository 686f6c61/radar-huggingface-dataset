# Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-GGUF es una cuantización en formato GGUF publicada por Morse-AI sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF. Se trata de una variante "uncensored" (abliterated) orientada a conversación, razonamiento, tool calling y flujos agénticos, distribuida para su uso con llama.cpp en entornos locales. El nombre indica pesos ternarios (cuantización PTQ 1.0, etiqueta `ptq1_0`) y una familia derivada de Qwen 3.5 según los tags del repositorio.

El modelo resulta relevante porque combina un esquema de cuantización ternaria de muy baja precisión con un tamaño nominal de 27B, lo que permite reducir drásticamente la huella de memoria frente a pesos en FP16/BF16 y facilita el despliegue en hardware de consumo. El repositorio ocupa 6,0 GB, coherente con pesos de baja precisión, y acumula 2.863 descargas y 3 likes en el momento de la consulta.

La ficha se redacta únicamente con la información disponible en la ficha de Hugging Face; no se han publicado detalles de arquitectura interna, dataset de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5 según tags; detalles internos no disponibles) |
| Parámetros totales | 27B (según denominación del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Ternaria (PTQ 1.0, etiqueta `ptq1_0`), formato GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del repositorio | 6,0 GB |
| Modelo base | prism-ml/Ternary-Bonsai-2.5-27B-GGUF |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la denominación del modelo (27B, familia Qwen 3.5 según los tags) y del esquema de cuantización ternaria PTQ 1.0. No se especifican número de capas, dimensiones de atención, mecanismo de atención (estándar, lineal o híbrido) ni si emplea mezcla de expertos.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. La variante "uncensored/abliterated" sugiere que se ha aplicado una modificación sobre el modelo base para reducir los mecanismos de rechazo, pero no se describe el procedimiento concreto. No hay información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento (tag `reasoning`).
- Soporte de tool calling y function calling.
- Capacidades agénticas y de razonamiento multi-paso (tag `agentic`).
- Orientado a red-teaming y pruebas de seguridad (tags `red-teaming`, `uncensored`, `abliterated`).
- Ejecución local mediante llama.cpp.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp en una máquina de sobremesa y mantener conversaciones multi-turno sin depender de servicios en la nube, gracias a su formato GGUF y a la cuantización ternaria que reduce el requisito de memoria.
- Automatización de agentes con tool calling: al soportar function calling, puede integrarse en pipelines que invoquen APIs externas, bases de datos o herramientas de desarrollo dentro de un bucle agéntico.
- Red-teaming y evaluación de seguridad: la variante abliterated está pensada para probar resistencias y comportamientos en escenarios adversarios, útil en auditorías de sistemas de IA.
- Generación de código asistida en local: puede emplearse como copiloto en entornos sin conexión o con requisitos de privacidad, aprovechando el soporte de tool calling para ejecutar acciones sobre el repositorio.
- Investigación sobre cuantización ternaria: sirve como banco de pruebas para estudiar la degradación de calidad de modelos de 27B al pasar a pesos ternarios en tareas de razonamiento y conversación.
- Prototipado de asistentes especializados: al ser un modelo abierto con licencia Apache 2.0, permite ajustes posteriores o integración en productos internos sin restricciones comerciales de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 6,0 GB, lo que sugiere que los pesos ternarios caben en GPUs de consumo con 8 GB o más, aunque no se confirma el overhead de contexto y KV cache.
- GPU recomendadas: no disponibles. Por tamaño de pesos, cabría esperar compatibilidad con RTX 3060/4060 de 8-12 GB y superiores, pero es una estimación no verificada.
- Cabe en GPU de consumo: probablemente sí, en función del tamaño del repositorio (6,0 GB), sin confirmación oficial.
- Opciones de despliegue: llama.cpp (librería declarada), y por extensión cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, entre otros), siempre que soporte el esquema ternario `ptq1_0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Acceso |
|---|---|---|---|---|---|
| Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF | 27B (no verificado) | No disponible | Ternaria (PTQ 1.0), GGUF | Apache 2.0 | Gated |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B (no verificado) | No disponible | Ternaria, GGUF | No disponible en esta ficha | No disponible |
| Modelos Qwen 3.5 estándar en BF16 (referencia de familia) | Variable | No disponible | BF16/FP16 | Variable según variante | Público |

La comparación con alternativas concretas no está disponible en la información proporcionada; los datos del modelo base y de la familia Qwen 3.5 no se detallan en la ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser una variante abliterated, es esperable una menor adherencia a mecanismos de rechazo, lo que puede aumentar la probabilidad de respuestas inapropiadas o dañinas.
- Riesgo de alucinación: no cuantificado; los modelos de 27B cuantizados a precisión ternaria pueden mostrar degradación adicional en tareas de razonamiento y hechos.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: el esquema ternario `ptq1_0` requiere runtimes que lo soporten; no se garantiza compatibilidad con todas las versiones de llama.cpp. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él. No hay benchmarks publicados que respalden el rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
