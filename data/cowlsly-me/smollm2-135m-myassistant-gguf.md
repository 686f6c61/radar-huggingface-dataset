# Cowlsly-Me/SmolLM2-135M-MyAssistant-GGUF

## Resumen

SmolLM2-135M-MyAssistant-GGUF es una redistribución cuantizada del modelo SmolLM2-135M-Instruct de HuggingFaceTB, empaquetada por Cowlsly Labs (bajo el identificador Cowlsly-Me) para su uso en dispositivos Android con memoria RAM muy limitada. No se trata de un ajuste fino ni de un modelo nuevo: el autor indica explícitamente que no se ha aplicado fine-tuning y que el modelo se redistribuye tal cual desde la versión cuantizada de QuantFactory, únicamente reempaquetado en formato GGUF para despliegue móvil.

El objetivo declarado es conseguir un asistente residente en memoria en teléfonos de 3,4 GB de RAM, con un consumo total de runtime por debajo de los 400 MB. Con 134.515.008 parámetros (aproximadamente 135M), el modelo base es un transformer decoder-only de la familia SmolLM2, entrenado originalmente por Hugging Face. Esta ficha describe tanto el modelo base como el empaquetado GGUF que nos ocupa.

Su relevancia es práctica: demuestra que es viable ejecutar un modelo de lenguaje en CPU, dentro de Termux, en hardware Android de gama baja, con cuantizaciones Q4_K_M (~101 MB) y Q2_K (~85 MB). No obstante, conviene ser realista sobre sus capacidades: a 135M de parámetros el conocimiento del mundo es muy limitado y el modelo está pensado para tareas de enrutamiento, intención y conversación breve, no para razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2) |
| Parametros totales | 134.515.008 (~135M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (configurado en los ejemplos de uso del autor); el máximo del modelo base no se especifica en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (~101 MB), Q2_K (~85 MB) |
| Idiomas soportados | Ingles (el autor lo describe como centrado en ingles y debil en otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, SmolLM2-135M-Instruct, es un transformer decoder-only de pequeno tamano desarrollado por Hugging Face dentro de la familia SmolLM2. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en la variante Instruct; estos datos corresponden a la model card del modelo base y no se reproducen en el repositorio analizado.

El repositorio que nos ocupa no introduce cambios arquitectonicos ni de entrenamiento: es una cuantizacion GGUF derivada de la version de QuantFactory, pensada para llama.cpp. La innovacion es de despliegue, no de modelado: reduce el peso en disco a ~101 MB (Q4_K_M) y ~85 MB (Q2_K), y el autor estima un consumo de RAM en runtime de ~150 MB y ~120 MB respectivamente, incluyendo pesos, una cache KV de 2048 tokens y el overhead de llama.cpp en CPU. El formato de prompt utilizado es el de chat con etiquetas im_start e im_end, tal como aparece en los ejemplos de la model card.

## Capacidades

- Generacion de texto conversacional breve en ingles.
- Decisiones de intencion y enrutamiento (por ejemplo, clasificar si una entrada es una consulta de busqueda).
- Resumen corto y reescritura de texto.
- Planificacion de llamadas a funciones dentro de un bucle de herramientas simple, siempre que el arnes externo gestione la ejecucion.
- No dispone de navegacion web, acceso a herramientas ni memoria propia: todo ello debe aportarlo el sistema que lo integra.
- Capacidad multilingue muy limitada; el autor la califica de debil fuera del ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en dispositivo Android de gama baja: el modelo puede mantenerse cargado en RAM en un telefono de 3,4 GB mientras el usuario tiene abierto el navegador y Termux, gracias a su huella de ~150 MB en Q4_K_M.
- Enrutamiento de intenciones en un agente movil: clasificar si una frase del usuario es una busqueda, un comando o una pregunta general antes de derivarla a un componente mayor, aprovechando su baja latencia en CPU.
- Resumen y reescritura de mensajes cortos: condensar notificaciones o mensajes de chat en el propio dispositivo, sin enviar datos a la nube.
- Planificacion de llamadas a funciones en un bucle de herramientas simple: generar la estructura de una llamada que el arnes de la aplicacion ejecuta despues, adecuado para flujos de automatizacion ligeros.
- Prototipado y pruebas de pipelines de agentes: servir como modelo de sustitucion barato para validar la logica de orquestacion antes de pasar a modelos mayores.
- Educacion y demostraciones de inferencia local: ilustrar el funcionamiento de llama.cpp y de las cuantizaciones GGUF en hardware muy limitado, con un coste de descarga de apenas 0,2 GB.
- Respuestas de relleno o fallback en asistentes: cuando un modelo mayor no esta disponible por red, este puede ofrecer respuestas basicas y mantener la interfaz operativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni similares, ni comparaciones cuantitativas con otros modelos. Tampoco se proporcionan cifras de latencia o throughput mas alla de las estimaciones de consumo de RAM.

## Requisitos de hardware

- VRAM/RAM estimada: ~150 MB en runtime con Q4_K_M y ~120 MB con Q2_K (pesos + cache KV de 2048 tokens + overhead de llama.cpp, solo CPU).
- Cabe holgadamente en cualquier GPU de consumo, pero el caso de uso declarado es CPU en Android.
- GPU recomendadas: no aplica para el escenario objetivo; en escritorio puede ejecutarse en cualquier GPU moderna mediante llama.cpp con offload, aunque el modelo es demasiado pequeno para aprovechar aceleracion dedicada.
- Despliegue: llama.cpp (llama-cli, llama-server), y por extension las herramientas compatibles con GGUF como Ollama o interfaces basadas en llama.cpp. El autor documenta el uso en Termux con `pkg install llama-cpp`.
- Descarga directa desde el Hub con `llama-cli -hf Cowlsly-Me/SmolLM2-135M-MyAssistant-GGUF:Q4_K_M`.
- Latencia y throughput: no disponibles de forma numerica; el autor solo indica que el modelo permanece residente en un telefono de 3,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M-MyAssistant-GGUF | ~135M | 2048 (configurado) | Apache 2.0 | GGUF en HF | Reempaquetado sin fine-tuning; orientado a Android/Termux |
| HuggingFaceTB/SmolLM2-135M-Instruct | ~135M | no disponible | Apache 2.0 | Safetensors en HF | Modelo base original; requiere conversion a GGUF para movil |
| QuantFactory/SmolLM2-135M-GGUF | ~135M | no disponible | Apache 2.0 | GGUF en HF | Cuantizacion de referencia de la que deriva este repositorio |
| SmolLM2-360M-Instruct | ~360M | no disponible | Apache 2.0 | Safetensors en HF | Mayor capacidad a costa de mas RAM; no cabe con la misma holgura en telefonos de 3,4 GB |

## Limitaciones y advertencias

- Conocimiento del mundo muy limitado por el tamano (135M de parametros); no es fiable para preguntas factuales.
- Riesgo alto de alucinacion: el propio autor advierte de que puede inventar con seguridad y que debe verificarse cualquier dato factual.
- Centrado en ingles; rendimiento debil en castellano y otros idiomas.
- No incorpora navegacion, herramientas ni memoria; dependen por completo del arnes externo.
- La cuantizacion Q2_K degrada la calidad respecto a Q4_K_M; conviene usar Q4_K_M salvo que la RAM sea critica.
- Licencia Apache 2.0, que permite uso comercial, pero al ser una redistribucion sin cambios debe mantenerse la atribucion al modelo base y respetarse los terminos originales.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad mas alla de las pruebas cualitativas del autor.
- El repositorio tiene muy poca traccion (155 descargas, 0 likes) y no ha pasado por un proceso de validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cowlsly-Me/SmolLM2-135M-MyAssistant-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Cuantizacion de origen: https://huggingface.co/QuantFactory/SmolLM2-135M-GGUF
