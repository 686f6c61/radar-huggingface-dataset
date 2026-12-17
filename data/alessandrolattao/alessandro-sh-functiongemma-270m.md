# alessandrolattao/alessandro-sh-functiongemma-270m

## Resumen

alessandro.sh FunctionGemma 270M es un ajuste fino (fine-tuning) de google/functiongemma-270m-it, desarrollado por Alessandro Lattao, diseñado para funcionar como el motor de un shell LLM que se ejecuta íntegramente en el navegador del visitante. El modelo está especializado en invocar cuatro herramientas concretas del shell (`get_location`, `get_weather`, `memory` y `schedule`) y en responder en inglés, italiano, alemán, francés y español.

Se trata de un modelo de 270 millones de parámetros derivado de la familia FunctionGemma de Google, orientado a function calling ligero en entornos con recursos muy limitados. Su relevancia radica en que demuestra un caso de uso de inferencia local en el navegador mediante WebAssembly y Web Workers, con pesos cuantizados a int8 y un formato propio del motor en Go, lo que permite desplegar un asistente con llamadas a herramientas sin servidor ni GPU.

La distribución no emplea safetensors, sino un formato binario propietario del motor (`model.bin` y `prefix.bin`), por lo que no es cargable directamente con `transformers`. El repositorio ocupa aproximadamente 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/functiongemma-270m-it; detalles internos no disponibles) |
| Parametros totales | 270 millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 en grupos de 32 con escala f16 por grupo (capas lineales y embedding); normas en f32 |
| Idiomas soportados | Inglés, italiano, alemán, francés y español |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Formato propio del motor en Go (`model.bin`, `prefix.bin`), tokenizer en formato Hugging Face `tokenizers` (`tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un modelo base de la familia FunctionGemma de Google orientado a function calling, y ha sido ajustado por Alessandro Lattao para invocar las cuatro herramientas del shell (`get_location`, `get_weather`, `memory`, `schedule`) y responder en cinco idiomas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO.

La innovación técnica destacable no está en la arquitectura del modelo en sí, sino en el pipeline de despliegue: los pesos se cuantizan a int8 (grupos de 32 con escala f16) y se convierten a un formato binario propio de un motor escrito en Go que se ejecuta como WebAssembly en un Web Worker. Además, se precalcula `prefix.bin`, la caché KV del prefijo fijo de cada prompt (el turno de desarrollador con las declaraciones de herramientas), etiquetada con el sha256 de `model.bin`, lo que evita recalcular ese prefijo en cada inferencia. El tokenizador se mantiene en el formato estándar de Hugging Face `tokenizers`.

## Capacidades

- Generación de texto en inglés, italiano, alemán, francés y español.
- Function calling especializado en cuatro herramientas: `get_location`, `get_weather`, `memory` y `schedule`.
- Ejecución de inferencia local en el navegador mediante WebAssembly y Web Workers.
- Reutilización de caché KV de prefijo para reducir el coste de cada prompt.
- Modelo de muy pequeño tamaño (270M) apto para entornos con memoria y cómputo restringidos.
- No se dispone de información sobre capacidades de razonamiento multi-paso, agentes complejos, visión, audio o modo de pensamiento.

## Casos de uso

- Asistente meteorológico en navegador: el modelo invoca `get_location` y `get_weather` para responder consultas del tiempo sin salir del cliente, aprovechando su tamaño reducido y su ejecución en WebAssembly.
- Gestión de recordatorios personales: mediante la herramienta `schedule`, el modelo puede crear y consultar eventos en una aplicación web de agenda que funcione íntegramente en el navegador.
- Memoria conversacional ligera: la herramienta `memory` permite almacenar y recuperar preferencias del usuario entre sesiones, útil en demos de asistentes sin backend.
- Atención al cliente multilingüe en entornos embebidos: al soportar cinco idiomas, puede atender consultas básicas en un widget web sin coste de servidor.
- Demostraciones educativas de function calling: sirve como ejemplo didáctico de ajuste fino de un modelo pequeño para llamadas a herramientas y de despliegue en el navegador.
- Prototipado de agentes ligeros: permite validar flujos de decisión con herramientas antes de escalar a modelos mayores en producción.
- Aplicaciones offline o de privacidad: al ejecutarse en el cliente, los datos del usuario no abandonan el navegador, lo que encaja en escenarios con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario principal, ya que el modelo se ejecuta en el navegador mediante WebAssembly; el repositorio ocupa aproximadamente 0,3 GB.
- GPU recomendadas: no aplica para el despliegue previsto; no se proporcionan requisitos de GPU.
- Cabe en consumer GPU: no disponible (el diseño apunta a ejecución en CPU dentro del navegador).
- Opciones de despliegue: motor propio en Go compilado a WebAssembly y ejecutado en un Web Worker; no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alessandrolattao/alessandro-sh-functiongemma-270m | 270M | No disponible | Binario propio del motor Go (int8) | Gemma Terms of Use | Hugging Face (0 descargas, 0 likes) |
| google/functiongemma-270m-it | 270M | No disponible | Safetensors (formato estándar) | Gemma Terms of Use | Hugging Face (modelo base) |
| Otros modelos de function calling de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo es un derivado directo de google/functiongemma-270m-it; la diferencia principal es el ajuste fino para las cuatro herramientas del shell y la conversión a un formato binario cuantizado a int8 para ejecución en navegador. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El formato de pesos es propietario del motor en Go: `transformers` no puede cargarlo, lo que limita su reutilización fuera de ese entorno.
- El ajuste fino está orientado a cuatro herramientas concretas; el comportamiento fuera de ese conjunto de herramientas no está documentado.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de calidad en los cinco idiomas soportados.
- La licencia Gemma Terms of Use impone restricciones de uso (sección 3.2): no se permite el uso para los fines restringidos de la Gemma Prohibited Use Policy ni en violación de leyes aplicables.
- El modelo es un Model Derivative de Gemma; su uso, reproducción y distribución están sujetos a los Gemma Terms of Use.
- No se dispone de información sobre la longitud de contexto efectiva ni sobre el rendimiento en tareas de razonamiento complejo.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia pública de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alessandrolattao/alessandro-sh-functiongemma-270m
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
