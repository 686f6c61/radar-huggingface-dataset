# Mast-LLM/Gargantua-Pi

## Resumen

Gargantua Pi es un modelo de lenguaje de 268 millones de parámetros desarrollado por MastLLM, una empresa brasileña de ingeniería e inteligencia artificial. Se trata de un ajuste fino (fine-tuning) del modelo FunctionGemma 270M de Google, especializado en el uso de herramientas (tool calling) para el asistente openTARS Pi, orientado a placas de bajo consumo como Raspberry Pi y Orange Pi. El modelo elige entre cuatro herramientas concretas: ejecutar un comando de terminal, buscar en la web, recordar un hecho y olvidar un hecho.

Su relevancia radica en su extrema ligereza: el archivo GGUF en cuantización Q8_0 ocupa unos 0,3 GB y se ejecuta íntegramente en CPU, sin necesidad de GPU. Está pensado para despliegues locales en hardware embebido y de bajo consumo, donde modelos mayores no caben ni en memoria ni en presupuesto de cómputo. Responde en portugués e inglés y declina educadamente las peticiones que no puede atender.

La arquitectura subyacente es la de Gemma 3 (etiquetada como gemma3 en la model card), heredada del modelo base de Google, con licencia Gemma Terms of Use. El modelo se distribuye exclusivamente en formato GGUF para llama.cpp y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, según la model card) |
| Parámetros totales | 268.098.176 (≈270M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (única publicada) |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un modelo de la familia Gemma 3 de 270 millones de parámetros ya ajustado para instrucciones y uso de funciones. MastLLM realizó un fine-tuning adicional sobre datos propios de uso de herramientas del asistente openTARS, centrados en cuatro funciones: `execute_terminal`, `search_web`, `remember` y `forget`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal es la especialización extrema en una tarea acotada (selección y llamada de cuatro herramientas) con un modelo de tamaño mínimo, lo que permite ejecutarlo en placas de 1 GB de RAM. El modelo incorpora el renderer y parser `functiongemma` en Ollama, lo que facilita el formateo de llamadas a herramientas sin infraestructura adicional.

## Capacidades

- Selección de herramientas entre cuatro opciones: ejecutar terminal, buscar en la web, recordar un hecho y olvidar un hecho.
- Generación de llamadas a funciones (function calling / tool use) en formato compatible con el renderer y parser `functiongemma`.
- Conversación multi-turno básica en portugués e inglés.
- Declinación explícita de peticiones fuera de su alcance (por ejemplo, mirar la pantalla).
- Ejecución en CPU sin GPU, con pesos mapeados en memoria.
- No se documentan capacidades de razonamiento complejo, matemáticas avanzadas, código general, visión ni audio.

## Casos de uso

- Asistente de terminal en placas SBC: el modelo interpreta peticiones en lenguaje natural ("¿cuánta memoria libre hay?") y las traduce en llamadas a `execute_terminal`, adecuado por su huella de 0,3 GB y ejecución en CPU.
- Automatización doméstica y de laboratorio sobre Raspberry Pi u Orange Pi: gestión de comandos del sistema y consultas de estado sin depender de la nube, gracias a su funcionamiento local.
- Búsqueda web asistida desde dispositivos embebidos: el modelo decide cuándo invocar `search_web`, útil en asistentes de bajo consumo que necesitan información actualizada.
- Memoria persistente de hechos: uso de `remember` y `forget` para mantener un almacén de datos del usuario en asistentes personales locales.
- Kioscos y dispositivos de interfaz por voz o texto: integración como capa de enrutamiento de intenciones hacia herramientas, con latencia baja y sin GPU.
- Prototipado de agentes de tool calling en entornos con recursos limitados: sirve como banco de pruebas para pipelines de agentes antes de escalar a modelos mayores.
- Educación y demostraciones de IA local: ejemplo práctico de fine-tuning de un modelo tiny para una tarea concreta, ejecutable en hardware asequible.

## Benchmarks y rendimiento

Los datos disponibles son pruebas propias del autor, no benchmarks públicos.

| Prueba | Resultado |
|---|---|
| Selección del programa correcto (198 peticiones no vistas en entrenamiento) | 150 aciertos |
| Llamada al terminal (198 peticiones no vistas) | 196 aciertos |
| Versión anterior (misma prueba de selección) | 6 aciertos |
| Generación en Orange Pi Zero 2W (4x Cortex-A53, 1 GB) | ≈9 tokens/s en CPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB (inferencia en CPU); el archivo Q8_0 ocupa unos 0,3 GB y se mapea en memoria.
- RAM recomendada: al menos 1 GB para el modelo y el runtime (probado en Orange Pi Zero 2W con 1 GB).
- GPU recomendadas: no necesarias; funciona en CPU. Cualquier GPU compatible con llama.cpp puede acelerar la inferencia, pero no es requisito.
- Cabe en cualquier consumer GPU y en placas SBC de gama baja (Raspberry Pi, Orange Pi).
- Opciones de despliegue: llama.cpp y Ollama (con renderer y parser `functiongemma` integrados).
- Latencia y throughput: ≈9 tokens/s en Orange Pi Zero 2W (4x Cortex-A53, 1 GB) en CPU; no se documentan cifras para otros hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gargantua Pi | ≈270M | no disponible | Tool calling (4 herramientas) | Gemma Terms of Use | GGUF en HF |
| google/functiongemma-270m-it | ≈270M | no disponible | Instrucciones y funciones (base) | Gemma Terms of Use | HF |
| Modelos tiny de propósito general (p. ej. familia Qwen 0.5B) | ≈500M | variable | Propósito general | variable | HF |

La comparación con alternativas de propósito general no está documentada en la información proporcionada; los datos de contexto y rendimiento de los modelos comparables no están disponibles.

## Limitaciones y advertencias

- No debe confiarse en él para hechos ni rutas de archivos: el propio autor advierte que openTARS Pi responde esos casos mediante código y búsqueda.
- Riesgo de alucinación elevado por su tamaño (270M); no apto para generación de contenido factual sin verificación.
- Solo soporta portugués e inglés; no se documentan otros idiomas.
- Longitud de contexto no especificada; probablemente limitada por el modelo base.
- Especializado en cuatro herramientas concretas; fuera de ese ámbito su utilidad es muy reducida.
- Licencia Gemma Terms of Use: quien lo redistribuya debe transmitir esas condiciones; revisar restricciones de uso comercial antes de producción.
- Solo se publica cuantización Q8_0; no hay variantes Q4 ni otras.
- El autor recomienda pedir confirmación antes de ejecutar comandos que modifiquen el sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-Pi
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Repositorio openTARS Pi: https://github.com/MastLLM/OpenTARS-Pi
- Web de MastLLM: https://mastllm.com
