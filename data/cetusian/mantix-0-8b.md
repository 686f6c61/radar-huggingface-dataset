# cetusian/mantix-0.8b

## Resumen

mantix-0.8b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario cetusian dentro de su colección denominada "cetus fleet". El modelo está especializado en una tarea muy concreta: convertir peticiones en lenguaje natural de un usuario de teléfono móvil en llamadas a funciones (function calling) exactas sobre un conjunto cerrado de siete herramientas (linterna, ajustes de Wi-Fi, calendario, mapas, correo electrónico, contactos y alguna más). El problema que resuelve es el de la ejecución incompleta de instrucciones compuestas: el modelo base tendía a ejecutar solo la primera de varias acciones solicitadas.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) durante 20 pasos sobre una única GPU L40S en aproximadamente 60 minutos, usando el motor surogate. La receta emplea LoRA con rango 16, 32 peticiones por paso con 8 rollouts cada una, respuestas de hasta 256 tokens y modo de razonamiento (thinking) desactivado. El conjunto de datos es google/mobile-actions (CC-BY-4.0), con 8.693 peticiones de entrenamiento.

La relevancia del modelo es doble: por un lado, demuestra que un ajuste fino con RL sobre un modelo de 0,8B de parámetros puede mejorar sustancialmente una tarea de tool calling con recursos mínimos; por otro, todo el kit (configuraciones, entorno, función de recompensa y guía) está publicado, lo que permite reproducir el proceso o adaptarlo a tareas propias. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5): 24 capas en ritmo 3:1, 18 capas Gated DeltaNet (memoria rápida) + 6 capas de atención completa, ancho 1024 |
| Parametros totales | 0,8B (modelo base); el adaptador LoRA añade un número no especificado de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible (las peticiones de entrenamiento del dataset google/mobile-actions están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida de 24 capas organizadas en un ritmo 3:1: 18 capas Gated DeltaNet, que actúan como memoria de ejecución rápida, y 6 capas de atención completa para la "mirada profunda" sobre el contexto. El ancho del modelo es de 1024. Sobre esta base se aplica un adaptador LoRA de rango 16 entrenado con GRPO.

El entrenamiento usó el dataset google/mobile-actions con 8.693 peticiones de entrenamiento y una partición de evaluación de 961 peticiones held-out. La función de recompensa replica la regla de exact-match de Google: cada nombre de función y cada argumento deben coincidir en orden, sin puntuación parcial. Se realizaron 20 pasos de GRPO con 32 peticiones por paso y 8 rollouts por petición, respuestas de hasta 256 tokens y thinking desactivado, todo en una sola GPU L40S con el motor surogate (trainer e inferencia compartiendo la tarjeta). El autor señala que un entrenamiento más largo (40 pasos) obtuvo peor resultado (83,8 % frente a 85,3 %), por lo que recomienda quedarse en el paso 20.

## Capacidades

- Generación de llamadas a funciones (function calling) sobre un conjunto cerrado de siete herramientas de teléfono: linterna, ajustes de Wi-Fi, calendario, mapas, correo electrónico, contactos y otras.
- Ejecución de instrucciones compuestas: resuelve peticiones que requieren varias llamadas encadenadas, que era el principal fallo del modelo base.
- Extracción y conservación de argumentos contextuales: por ejemplo, mantiene la ubicación ("Brooklyn") dentro del argumento de búsqueda del mapa.
- Generación de texto general heredada del modelo base Qwen3.5-0.8B.
- Soporte de tool calling mediante el parámetro `tools=` de `apply_chat_template`.
- Modo de razonamiento (thinking) disponible en el modelo base, aunque el adaptador se entrenó con thinking desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada; el entrenamiento se realizó en inglés.

## Casos de uso

- Asistentes de voz para móvil: el modelo traduce una petición hablada ("enciende la linterna y muéstrame la biblioteca en el mapa") en las llamadas exactas a las APIs del sistema, con argumentos correctos y en orden.
- Automatización de acciones compuestas en apps: integrar el adaptador en un pipeline que reciba la transcripción del usuario y emita las llamadas a funciones para ejecutar varias acciones en una sola interacción.
- Prototipado de agentes de teléfono de bajo coste: al ser un modelo de 0,8B, puede desplegarse en entornos con recursos limitados para validar flujos de tool calling antes de escalar a modelos mayores.
- Investigación en RL aplicado a tool calling: el kit completo (configuraciones, entorno, recompensa y guía) permite reproducir el entrenamiento o adaptarlo a un conjunto de herramientas propio.
- Filtrado y enrutamiento de intenciones: usar el modelo para clasificar y convertir peticiones de usuario en llamadas estructuradas dentro de un sistema mayor de atención al cliente o de domótica.
- Evaluación comparativa de técnicas de ajuste: sirve como referencia reproducible para medir el impacto de GRPO con LoRA sobre un modelo pequeño en una tarea de exact-match estricto.
- Generación de datos sintéticos de function calling: el adaptador puede producir ejemplos de llamadas correctas para aumentar datasets de entrenamiento de otros modelos.

## Benchmarks y rendimiento

| Modelo / paso | Exact match (961 held-out) |
|---|---|
| Qwen3.5-0.8B base | 74,2 % |
| mantix-0.8b, paso 20 | 85,3 % |
| mantix-0.8b, paso 40 | 83,8 % |

Comprobación externa con `transformers` + `peft` sobre las primeras 48 peticiones held-out: base 72,9 % → 89,6 % (8 corregidas, 0 rotas). Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de 0,8B en bfloat16, la huella del modelo base ronda 1,6 GB, más el adaptador LoRA y el contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) debería poder ejecutar el modelo base en bfloat16 o cuantizado; el entrenamiento se realizó en una NVIDIA L40S.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con al menos 4-6 GB de VRAM, aunque el dato exacto no está confirmado en la información disponible.
- Opciones de despliegue: `transformers` + `peft` (según el manual del autor), o `surogate serve` con el adaptador cargado en tiempo de ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mantix-0.8b | 0,8B + LoRA | No disponible | 85,3 % exact match en mobile-actions | Apache 2.0 | Hugging Face |
| corvex-0.8b (misma flota) | 0,8B | No disponible | 1 % → 69,5 % en aritmética countdown | No disponible | Hugging Face |
| sentrikat-0.8b (misma flota) | 0,8B | No disponible | 54,4 % → 78,1 % en guard de políticas de contenido | No disponible | Hugging Face |
| spinnex-0.8b (misma flota) | 0,8B | No disponible | 67,6 % → 87,8 % en documentos a JSON | No disponible | Hugging Face |

No se dispone de comparación con modelos de tool calling de propósito general de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente para las siete herramientas del dataset google/mobile-actions; una herramienta nueva requiere filas de entrenamiento nuevas.
- Las fechas son relativas a la fecha incluida en el system prompt del dataset, lo que puede provocar errores en producción si no se ajusta ese contexto.
- La métrica de exact-match es estricta: una palabra extra en un argumento cuenta como error, por lo que el rendimiento en producción con entradas ruidosas puede ser inferior al reportado.
- Los resultados provienen de una sola ejecución y una sola semilla; no hay validación estadística de la variabilidad.
- El autor reconoce que parte de la mejora consiste en que el modelo aprenda a "terminar la frase" (ejecutar todas las acciones pedidas), no en una mejora general de razonamiento.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al heredar el modelo base, pueden persistir los del mismo.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y del dataset google/mobile-actions (CC-BY-4.0, que requiere atribución).
- El modo thinking se entrenó desactivado; activarlo podría degradar el rendimiento en la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/mantix-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/google/mobile-actions
- Motor surogate: https://github.com/invergent-ai/surogate
- Guía del kit de teléfono: https://docs.surogate.ai/engine/examples/kits/phone/
- Perfil del autor: https://huggingface.co/cetusian
- Modelos de la flota: https://huggingface.co/cetusian/corvex-0.8b, https://huggingface.co/cetusian/sentrikat-0.8b, https://huggingface.co/cetusian/spinnex-0.8b, https://huggingface.co/cetusian/octorig-2b, https://huggingface.co/cetusian/sonorca-2b
