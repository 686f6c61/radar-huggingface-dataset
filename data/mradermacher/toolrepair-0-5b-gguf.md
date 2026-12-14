# mradermacher/toolrepair-0.5b-GGUF

## Resumen

ToolRepair-0.5b-GGUF es la versión cuantizada en formato GGUF del modelo ToolRepair-0.5b, desarrollado por el usuario vennyvirtuoso y cuantizado por mradermacher. Se trata de un modelo de 0,5 mil millones de parámetros especializado en function calling, uso de herramientas (tool use) y recuperación de errores en flujos agénticos, afinado a partir de Qwen2.5 mediante PEFT/LoRA y entrenado sobre el dataset ToolRepair.

El modelo está orientado a entornos de borde (edge AI) y a aplicaciones agénticas donde se requiere generar llamadas a herramientas y salidas estructuradas con capacidad de recuperarse de errores en la ejecución. Su reducido tamaño lo hace adecuado para despliegues con recursos limitados, aunque su conocimiento general y su cobertura multilingüe son limitados (solo inglés).

La relevancia actual radica en la creciente demanda de modelos pequeños capaces de operar como agentes en protocolos como MCP (Model Context Protocol), donde la latencia y el coste por inferencia son críticos. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5, afinado con PEFT/LoRA) |
| Parametros totales | 0,5 mil millones (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es vennyvirtuoso/toolrepair-0.5b, un fine-tuning mediante PEFT (LoRA) sobre Qwen2.5 de 0,5B parámetros. La arquitectura subyacente es un transformer decoder-only estándar de Qwen2.5, con atención causal y tokenizador propio de la familia Qwen. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ToolRepair ni si se emplearon técnicas de RLHF o DPO.

La especialización se centra en function calling, tool use, error recovery, agentic AI y salidas estructuradas (structured outputs), según las etiquetas de la model card. El modelo está pensado para integrarse en flujos donde el modelo debe invocar herramientas, interpretar resultados y corregir errores. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con soporte conversacional.
- Function calling y tool use: generación de llamadas a herramientas y salidas estructuradas.
- Recuperación de errores (error recovery) en flujos agénticos.
- Soporte para agentic AI y protocolos MCP (Model Context Protocol).
- Salidas estructuradas (structured outputs) compatibles con endpoints.
- Capacidad de operar en entornos de borde (edge AI) por su reducido tamaño.
- Razonamiento multi-paso limitado por el tamaño del modelo.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Orquestación de agentes en el borde: el modelo puede gestionar la generación de llamadas a herramientas en dispositivos con recursos limitados, integrándose en flujos MCP donde se requiere baja latencia y bajo consumo de memoria.
- Recuperación de errores en pipelines de automatización: cuando una llamada a herramienta falla, el modelo puede reformular la invocación o proponer una alternativa, gracias a su entrenamiento específico en error recovery.
- Generación de salidas estructuradas en APIs: el modelo puede producir JSON u otros formatos estructurados para integrarse en endpoints compatibles, útil en microservicios que requieren respuestas parseables.
- Asistentes de desarrollo para invocación de funciones: en entornos de CI/CD o herramientas internas, el modelo puede traducir intenciones en lenguaje natural a llamadas a funciones concretas.
- Prototipado rápido de agentes conversacionales: por su tamaño (0,5B) y licencia Apache 2.0, es adecuado para experimentar con flujos agénticos en local sin GPU dedicada.
- Clasificación y enrutamiento de tareas con tool calling: el modelo puede decidir qué herramienta invocar ante una petición del usuario, sirviendo como router ligero en arquitecturas multi-agente.
- Despliegue en dispositivos edge con llama.cpp u Ollama: al estar en GGUF, puede ejecutarse en CPU o GPU de gama baja para tareas de tool use en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 1,1 GB (f16), según el tamaño de los ficheros GGUF publicados. El modelo base en safetensors no se detalla, pero por tamaño (0,5B) cabría en torno a 1-2 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toolrepair-0.5b-GGUF | 0,5B | no disponible | Function calling, tool use, error recovery | Apache 2.0 | GGUF (Hugging Face) |
| Qwen2.5-0.5B | 0,5B | no disponible en la informacion | Modelo generalista base | Apache 2.0 | Safetensors, GGUF |
| Hermes-2-Pro / function calling small models | no disponible | no disponible | Function calling | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5 y entrenarse solo en inglés, puede heredar sesgos del modelo base y del dataset ToolRepair.
- Riesgo de alucinación: presente, especialmente en la generación de llamadas a herramientas y parámetros; el tamaño reducido (0,5B) limita la fiabilidad en tareas complejas.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el recuento de parámetros no está verificado; no hay benchmarks publicados; el modelo está especializado en una tarea concreta y no debe usarse como modelo generalista. Los cuantizados Q2_K y Q3_K_M tienen calidad reducida según la model card.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/toolrepair-0.5b-GGUF
- Modelo base: https://huggingface.co/vennyvirtuoso/toolrepair-0.5b
- Página de overview de cuantizados: https://hf.tst.eu/model#toolrepair-0.5b-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de comparación de cuantizados: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa patrocinadora: https://www.nethype.de/
