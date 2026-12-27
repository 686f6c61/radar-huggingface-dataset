# mangaba-ai/Mangaba-Agente-Zero-125M

## Resumen

Mangaba-Agente-Zero-125M es un modelo de lenguaje de tipo decodificador con 125,1 millones de parámetros, desarrollado por Mangaba AI y entrenado desde pesos aleatorios (sin partir de ningún modelo base de terceros) para la tarea específica de llamada a funciones en portugués e inglés. Su arquitectura sigue el estilo Qwen3 (30 capas, dimensión 576, FFN 1.536, contexto de 2.048 tokens) y emplea un tokenizador BPE de bytes propio de 32.768 tokens con los tokens `<tool_call>`, `<tool_response>` y `<tools>` como unidades únicas.

El modelo resuelve el problema de decidir si debe invocar una herramienta y, en ese caso, emitir una llamada JSON válida con el nombre y los argumentos correctos. Su relevancia radica en que demuestra que un modelo de 125M puede alcanzar un 95,1% de JSON válido y un 97,0% de precisión en la decisión de llamar o responder, entrenado en unas 6 h 20 min en una única NVIDIA L40S de 48 GB.

Es un experimento de entrenamiento desde cero con infraestructura en Brasil, BPE propio y optimizador Muon, orientado a escenarios de agentes con pocas herramientas por petición en lugar de conversación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Qwen3 (30 capas, dimension 576, 9 cabezas, 3 de clave/valor, FFN 1.536) |
| Parametros totales | 125.081.664 (18,9 M en embedding, compartido con la salida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo de la model card usa bfloat16) |
| Idiomas soportados | Portugues (pt, con ejemplos traducidos a portugues europeo) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo decodificador con 30 capas, dimensión oculta de 576, 9 cabezas de atención (3 de clave/valor, es decir, atención agrupada) y FFN de 1.536. Tiene 125,1 millones de parámetros, de los cuales 18,9 M están en el embedding, compartido con la matriz de salida. El tokenizador BPE propio de 32.768 tokens reserva tokens únicos para las etiquetas de herramienta (`<tool_call>`, `<tool_response>`, `<tools>`), lo que simplifica el formato de llamada.

El preentrenamiento consumió 1.130 millones de tokens durante 5 h 10 min, con una composición de portugués 45% (GigaVerbo-v2, porción educativa), inglés 25% (FineWeb-Edu), código 15% (CodeParrot) y conversaciones con herramientas 15%. Después se aplicó un ajuste supervisado (SFT) sobre 283.597 conversaciones con herramientas (xLAM/APIGen, Glaive, Hermes y las versiones en portugués de function-calling-pt-pt), durante 3 épocas en 70 min, calculando la pérdida solo en los turnos del asistente. El optimizador fue Muon en las matrices y AdamW en el resto, con un cronograma WSD y un decaimiento 1−√. Todo el entrenamiento se realizó en bf16 sobre una única NVIDIA L40S de 48 GB.

## Capacidades

- Generación de llamadas a herramientas en formato OpenAI, delimitadas por las etiquetas tool_call.
- Decisión explícita entre invocar una herramienta o responder en texto cuando ninguna es adecuada (100% de acierto en la prueba When2Call, 568 ejemplos, EN y PT).
- Emisión de JSON estructuralmente válido en el 95,1% de los casos.
- Soporte bilingüe portugués-inglés, con especial énfasis en portugués brasileño y europeo en los datos de ajuste.
- Conversación multi-turno en el formato de chat de la plantilla, con mensajes de rol `tool` para devolver resultados.
- Capacidad incipiente de generación de código derive de la porción de CodeParrot en el preentrenamiento.
- No incluye visión, audio, modo de pensamiento explícito ni razonamiento matemático avanzado.

## Casos de uso

- Enrutamiento de peticiones a herramientas en asistentes de voz: el modelo decide en menos de 2.048 tokens de contexto si la consulta del usuario requiere una función y emite la llamada JSON, adecuado para flujos con pocas herramientas por petición.
- Atención al cliente con catálogos acotados: por ejemplo, consultar estado de pedido, saldo o dirección con tres o cuatro funciones; su 97% de precisión en la decisión llamar/responder reduce respuestas erróneas en dominios cerrados.
- Agentes embebidos en aplicaciones móviles o de borde: con 125M parámetros y pesos en bfloat16 (unos 0,25 GB), cabe en GPUs de consumo y permite despliegue local sin red.
- Validación de intenciones en pipelines de automatización: como clasificador que decide si un mensaje debe pasar a una acción estructurada, antes de un modelo mayor que complete la ejecución.
- Generación de llamadas a API en prototipos de bajo coste: integrado con transformers y plantillas de chat, sin necesidad de inferencia en la nube para pruebas internas.
- Investigación en entrenamiento desde cero: modelo de referencia reproducible (datos públicos, 6 h 20 min en una L40S) para estudiar optimizador Muon, tokenizadores BPE propios y ajuste SFT selectivo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.855 ejemplos separados antes del entrenamiento (xLAM, Glaive, ToolACE, When2Call y Hermes, en PT y EN), primer turno del asistente y generación voraz. Una llamada solo cuenta como correcta si el nombre y los argumentos coinciden exactamente con la referencia.

| Base de prueba | Ejemplos | JSON valido | Decision correcta | Nombre correcto | Llamada identica |
|---|---:|---:|---:|---:|---:|
| xLAM (ingles) | 325 | 99,4% | 99,7% | 95,7% | 73,2% |
| xLAM traducido (portugues) | 321 | 98,8% | 99,1% | 94,4% | 70,7% |
| Glaive | 175 | 100% | 93,7% | 94,6% | 86,5% |
| ToolACE (ingles) | 201 | 89,3% | 92,0% | 61,0% | 42,4% |
| ToolACE (portugues) | 201 | 89,3% | 90,0% | 63,4% | 37,2% |
| When2Call (saber cuando no llamar), EN y PT | 568 | — | 100% | — | — |
| **General** | **1.855** | **95,1%** | **97,0%** | **83,0%** | **60,6%** |

## Requisitos de hardware

- VRAM estimada en inferencia: unos 0,25 GB con pesos en bfloat16 (125,1 M × 2 bytes); menos de 0,1 GB en cuantización de 4 bits si se convierte a ese formato.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM; la NVIDIA L40S de 48 GB usada en entrenamiento es la referencia del autor.
- Cabe en GPUs de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; incluso en CPU es viable dada la escala del modelo.
- Opciones de despliegue: transformers (ejemplo oficial de la model card con `apply_chat_template`), text-generation-inference y endpoints compatibles según los tags del Hub; vLLM, llama.cpp u Ollama no están indicados en la información disponible.
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información proporcionada. No obstante, dentro de la categoría de modelos pequeños orientados a llamada a funciones, el modelo debe evaluarse frente a alternativas como Qwen2.5-0.5B-Instruct, Llama-3.2-1B-Instruct o SmolLM2-135M-Instruct, todos con licencias permisivas (Apache-2.0 o similares) y contextos superiores, aunque no hay datos cuantitativos disponibles en esta ficha para comparar rendimiento en tareas de function calling.

| Modelo | Parametros | Contexto | Licencia | Enfoque | Comparativa disponible |
|---|---|---|---|---|---|
| Mangaba-Agente-Zero-125M | 125,1 M | 2.048 | Apache-2.0 | Function calling PT/EN | Este modelo |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32.768 | Apache-2.0 | Instrucción general | No evaluada |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 | Llama 3.2 Community | Instrucción general | No evaluada |
| SmolLM2-135M-Instruct | 135 M | 8.192 | Apache-2.0 | Instrucción general | No evaluada |

## Limitaciones y advertencias

- Modelo especializado en decisión y construcción de llamadas a herramientas; la conversación libre y el conocimiento general son débiles y no deben usarse para esas tareas.
- Los nombres propios en portugués (ciudades, personas) pueden salir intercambiados en los argumentos; el propio ejemplo de la model card advierte de que la ciudad puede aparecer incorrecta.
- Los argumentos que requieren copiar o transformar texto largo tienen una tasa de acierto del 60,6% en llamada idéntica; se recomienda validar los argumentos antes de ejecutar la herramienta.
- En conjuntos con muchas herramientas parecidas (ToolACE), la precisión en el nombre baja a ~62%; en producción conviene usar pocas herramientas por petición.
- Los ejemplos en portugués son traducciones al portugués europeo de bases en inglés, lo que puede introducir sesgos lingüísticos frente al portugués brasileño.
- Riesgo de alucinación relevante en contenido fuera de dominios estructurados, derivado de un modelo de 125M entrenado con 1.130 millones de tokens.
- Licencia Apache-2.0: uso comercial permitido con las atribuciones habituales; no hay restricciones adicionales declaradas por el autor.
- Contexto de 2.048 tokens, insuficiente para conversaciones largas o múltiples pasos de razonamiento con historial extenso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agente-Zero-125M
- Colección de modelos base desde cero: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Artículo del autor: https://www.mangaba.ia.br/artigos/agente-do-zero-em-uma-noite
- Dataset GigaVerbo-v2: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset CodeParrot: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset APIGen/xLAM: https://huggingface.co/datasets/argilla/apigen-function-calling
