# Mast-LLM/Gargantua-Pro

## Resumen

Gargantua Pro es un modelo de lenguaje de 12B parámetros desarrollado por MastLLM, una empresa brasileña de ingeniería e inteligencia artificial, como fine-tune del modelo base google/gemma-4-12b-it. Está diseñado específicamente como motor del asistente openTARS, orientado a tareas de agente: planificar pasos, invocar herramientas, verificar resultados y continuar hasta completar el objetivo. Con 11.907.350.576 parámetros reales y una licencia Apache-2.0, se distribuye en formato GGUF cuantizado Q4_K_M (7,4 GB) para ejecución local con llama.cpp y Ollama.

El modelo conserva la ventana de contexto y la arquitectura del Gemma 4 12B original, y añade un fine-tune sobre datos propios de tool-use de MastLLM. Soporta los mismos 19 tools que su predecesor Gargantua 2, pero sobre una base mayor, lo que lo hace adecuado para flujos multi-paso más largos y con mayor margen de razonamiento.

Es relevante ahora porque ofrece una alternativa local, ligera (unos 8 GB de VRAM en Q4_K_M) y con licencia permisiva para pipelines de agentes que necesitan tool calling sin depender de APIs en la nube. Su disponibilidad es todavía temprana: 483 descargas y 1 like en Hugging Face, y el autor no ha publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 12B) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Gemma 4 12B; no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors no disponible en el repo |
| Tamano del repo | 7,6 GB |
| Modelo base | google/gemma-4-12b-it |
| Libreria | llama.cpp |
| Fecha de creacion | 2026-11-06 |
| Ultima actualizacion | 2026-12-11 |

## Arquitectura y entrenamiento

Gargantua Pro parte de google/gemma-4-12b-it, un transformer decoder-only de 12B parámetros, y se ha afinado mediante fine-tuning supervisado sobre datos propios de tool-use de MastLLM para el asistente openTARS. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; tampoco especifica innovaciones arquitectónicas adicionales sobre el modelo base.

La integración con llama.cpp incluye renderer y parser `gemma4` nativos, lo que permite que el modelo emita llamadas a herramientas en el formato estándar de Ollama sin capas adicionales. El fine-tune se centra en el ciclo de agente (planificar, invocar tool, comprobar resultado, continuar) sobre un conjunto de 19 herramientas definidas por la aplicación openTARS, que es quien las inyecta en cada petición.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Tool calling / function calling mediante la API estándar de Ollama, con 19 herramientas predefinidas en el ecosistema openTARS.
- Razonamiento multi-paso y comportamiento de agente: planificación de pasos, ejecución de herramientas, verificación de resultados y continuación del flujo.
- Ejecución local en llama.cpp y Ollama con renderer y parser `gemma4` integrados.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de visión, audio o modo thinking: no disponibles (el archivo distribuido es text only).
- Capacidades matemáticas o de código específicas: no documentadas en la model card.

## Casos de uso

- Asistente personal openTARS: el modelo actúa como motor del asistente de MastLLM, gestionando conversaciones multi-turno con invocación de las 19 herramientas del ecosistema para tareas como consultas, automatizaciones y operaciones encadenadas.
- Automatización de flujos multi-paso en local: al ejecutarse con Ollama y unos 8 GB de VRAM, permite desplegar agentes que planifican, llaman herramientas y validan resultados sin enviar datos a APIs externas.
- Prototipado de agentes con tool calling: desarrolladores que quieran probar pipelines de agentes con un modelo Apache-2.0 y formato GGUF pueden integrarlo vía la API de Ollama y sustituir el backend por otro modelo sin cambiar la lógica de herramientas.
- Atención al cliente en portugués e inglés: conversaciones multi-turno con contexto heredado del base Gemma 4 12B, adecuado para mercados lusófonos donde el soporte local y la privacidad son requisitos.
- Integración en aplicaciones de escritorio o edge: el tamaño Q4_K_M (7,4 GB) permite empaquetar el modelo en estaciones de trabajo con GPU de 8 GB o ejecución en CPU con RAM suficiente, útil para herramientas internas sin conectividad.
- Evaluación comparativa de fine-tunes de tool-use: sirve como referencia para medir cómo un fine-tune específico de agente sobre Gemma 4 12B se comporta frente al base en tareas de invocación de herramientas, aunque el autor aún no publica métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que es la primera release y que no han publicado números de benchmark.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para el archivo Q4_K_M (7,4 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100). El autor menciona "una tarjeta gráfica de unos 8 GB".
- Ejecución en CPU: viable con RAM suficiente ("plenty of RAM on the CPU" según el autor); no se especifica la cantidad exacta.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama (renderer y parser `gemma4` integrados). vLLM y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Gargantua Pro | 11,9B | no disponible | Apache-2.0 | GGUF | Agente y tool-use local |
| google/gemma-4-12b-it (base) | 12B | no disponible | Apache-2.0 (según el autor) | safetensors / GGUF | Modelo general instruction-tuned |
| Gargantua 2 | no disponible | no disponible | no disponible | GGUF | Tool-use (predecesor, 19 tools) |

La comparación con alternativas de la misma categoría (otros fine-tunes de agente de ~12B) no está disponible en la información proporcionada, ya que no se han publicado benchmarks ni se han identificado modelos comparables en la búsqueda.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real en tareas de agente, razonamiento o tool calling no está cuantificado por el autor.
- Idiomas limitados a portugués e inglés; no se declara soporte para castellano ni otros idiomas.
- El archivo distribuido es solo texto (`text only`); no hay capacidades multimodales aunque el base Gemma 4 pudiera tenerlas.
- Riesgo de alucinación inherente a los modelos de 12B, especialmente en cadenas de herramientas largas; el autor no documenta tasas de error.
- Sesgos: no documentados en la model card; al derivar de Gemma 4 12B, hereda los sesgos del base y de los datos de fine-tune de MastLLM, no auditados públicamente.
- Dependencia del ecosistema openTARS: las 19 herramientas están definidas por la aplicación; su uso fuera de ese contexto requiere aportar definiciones propias.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base google/gemma-4-12b-it, ya que la model card no detalla condiciones adicionales.
- Proyecto en primera release con adopción muy baja (483 descargas, 1 like): madurez y soporte limitados.
- Longitud de contexto no confirmada: no se especifica en la model card, por lo que no debe asumirse un valor concreto en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-Pro
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Web de MastLLM: https://mastllm.com
- Perfil del autor en Hugging Face: https://huggingface.co/Mast-LLM
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
