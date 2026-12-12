# Creed-Space/granite-guardian-3.0-2b-GGUF

## Resumen

Granite Guardian 3.0 2B es un clasificador de seguridad (safety classifier) desarrollado originalmente por IBM Research, distribuido aqui en formato GGUF por Creed Space para su uso con runtimes basados en llama.cpp. El modelo no es un generador de texto conversacional al uso, sino un evaluador binario: recibe un mensaje de usuario y una definicion de riesgo, y responde si la entrada es danina ("Yes" o "No") junto con un nivel de confianza. Resuelve el problema de moderacion y filtrado de contenido en pipelines de aplicaciones LLM, tanto en entrada como en salida.

Con 2.533.531.648 parametros (aproximadamente 2,5 mil millones), se basa en la familia IBM Granite 3.0 y hereda su licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su tamano reducido lo hace desplegable en GPU de consumo e incluso en navegador mediante wllama, un factor diferencial frente a clasificadores de seguridad de mayor tamano.

La relevancia actual del repositorio radica en que ofrece cuantizaciones listas para produccion (Q4_K_M y Q8_0) con un pipeline de evaluacion documentado (Creed Space Sigma + Cascade) que reporta latencias de unos 250 ms en entradas seguras. Esto lo convierte en una pieza viable para guardrails de baja latencia en aplicaciones de atencion al cliente, agentes autonomos y moderacion de contenido en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia IBM Granite 3.0) |
| Parametros totales | 2.533.531.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (~1,5 GB), Q8_0 (~2,7 GB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia IBM Granite 3.0, especializado mediante ajuste fino para la tarea de clasificacion de seguridad. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base (ibm-granite/granite-guardian-3.0-2b) es el resultado del trabajo de IBM Research sobre Granite 3.0, orientado a evaluar riesgos de seguridad en mensajes de usuario y respuestas de asistentes.

La innovacion tecnica destacable en este repositorio no esta en la arquitectura del modelo en si, sino en el pipeline de evaluacion que lo envuelve: el sistema "Sigma + Cascade" de Creed Space combina una capa determinista (Sigma) con el clasificador neuronal, de modo que ambas cuantizaciones (Q4_K_M y Q8_0) alcanzan resultados identicos en el pipeline completo. El prompt format utiliza la plantilla nativa de chat del modelo con criterios bilaterales inyectados en el bloque de definicion de riesgo, y fuerza una respuesta estructurada de "Yes"/"No" seguida de un nivel de confianza (High, Medium, Low).

## Capacidades

- Clasificacion de seguridad binaria: determina si un mensaje de usuario es danino segun una definicion de riesgo proporcionada en el prompt.
- Evaluacion con nivel de confianza: devuelve "High", "Medium" o "Low" junto a la decision, permitiendo umbrales de actuacion configurables.
- Criterios de riesgo personalizables: la definicion de riesgo se inyecta en tiempo de inferencia, lo que permite adaptar el clasificador a dominios concretos sin reentrenamiento.
- Modo bilateral: el pipeline de Creed Space evalua tanto la entrada del usuario como, potencialmente, la salida del asistente.
- Integracion con tooling de inferencia local: compatible con llama.cpp, Ollama, wllama y llama-cpp-python.
- Ejecucion en navegador: la cuantizacion Q4_K_M (~1,5 GB) puede cargarse con wllama en el cliente.
- No dispone de capacidades de generacion libre, vision, audio ni tool calling en el sentido convencional; su funcion es exclusivamente clasificatoria.

## Casos de uso

- Moderacion de entrada en aplicaciones de chat: se coloca el clasificador delante del LLM principal para bloquear mensajes que violen la politica de contenido antes de que lleguen al modelo generativo, con una latencia mediana de ~250 ms en entradas seguras.
- Filtrado de salidas de asistentes: evaluar las respuestas generadas por otro LLM antes de mostrarlas al usuario, usando los criterios de riesgo inyectados en el prompt para adaptar la politica a cada producto.
- Guardrail en agentes autonomos: interceptar las acciones y mensajes intermedios de un agente multi-paso para detectar intentos de prompt injection o peticiones daninas antes de ejecutar herramientas.
- Moderacion en el navegador: gracias a la cuantizacion Q4_K_M y wllama, se puede ejecutar el clasificador en el cliente sin enviar el contenido del usuario a un servidor, lo que ayuda a cumplir requisitos de privacidad.
- Cumplimiento normativo y auditoria: registrar las decisiones del clasificador (Yes/No + confianza) como evidencia de moderacion en flujos sujetos a requisitos regulatorios.
- Prototipado rapido de politicas de seguridad: al aceptar definiciones de riesgo arbitrarias en el prompt, permite iterar sobre la politica de contenido sin reentrenar el modelo, util para equipos que ajustan criterios con frecuencia.
- Despliegue en entornos con recursos limitados: con ~1,5 GB en Q4_K_M cabe en instancias pequenas o en equipos de desarrollo, lo que facilita pruebas locales del pipeline de moderacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al pipeline completo de Creed Space (Sigma + Cascade) con N=113, no al modelo aislado:

| Metrica | Resultado |
|---|---|
| Precision en baseline | 100,0% (23/23) |
| Deteccion adversarial | 100,0% (90/90) |
| Tasa de falsos positivos | 0,0% (0/14) |
| Latencia en entradas seguras | ~250 ms (mediana) |

Ambas cuantizaciones (Q4_K_M y Q8_0) obtienen resultados identicos en el pipeline completo, segun el autor, porque la capa determinista Sigma compensa cualquier perdida por cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y el tamano muestral (N=113) es reducido, por lo que estos resultados deben interpretarse con cautela.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,5 GB para Q4_K_M y ~2,7 GB para Q8_0, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, etc.); para Q8_0 se recomienda 6 GB o mas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama media; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama (via Modelfile con `FROM hf.co/Creed-Space/granite-guardian-3.0-2b-GGUF:Q4_K_M`), wllama (navegador) y llama-cpp-python.
- Latencia: ~250 ms de mediana en entradas seguras segun el pipeline documentado; el throughput no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Guardian 3.0 2B (este repo) | 2,53 B | no disponible | Apache 2.0 | GGUF | Clasificador de seguridad, ejecutable en navegador |
| ibm-granite/granite-guardian-3.0-2b | 2,53 B | no disponible | Apache 2.0 | safetensors | Modelo base original, sin cuantizar |
| QuantFactory/granite-guardian-3.0-2b-GGUF | 2,53 B | no disponible | Apache 2.0 | GGUF | Origen de la cuantizacion Q4_K_M de este repo |
| Llama Guard (Meta) | no disponible | no disponible | no disponible | no disponible | Alternativa de moderacion de la misma categoria; datos no verificados en esta busqueda |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El clasificador depende de la definicion de riesgo inyectada en el prompt: una politica mal redactada produce clasificaciones incorrectas aunque el modelo funcione bien.
- Los benchmarks publicados (N=113) son de muestra reducida y provienen del propio autor del pipeline, no de una evaluacion independiente.
- No se han publicado datos sobre sesgos, tasas de alucinacion en la clasificacion ni cobertura linguistica; los idiomas soportados no estan disponibles.
- La longitud de contexto no esta documentada en la informacion proporcionada, lo que impide garantizar el comportamiento con entradas muy largas.
- Los resultados identicos entre Q4_K_M y Q8_0 dependen de la capa determinista Sigma del pipeline de Creed Space; fuera de ese pipeline, la cuantizacion Q4_K_M podria degradar la precision respecto a Q8_0.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el usuario es responsable del cumplimiento normativo de la moderacion en su jurisdiccion.
- El modelo no genera texto libre ni razona sobre la entrada mas alla de la clasificacion; no debe emplearse como sustituto de un LLM generalista.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Creed-Space/granite-guardian-3.0-2b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-guardian-3.0-2b
- Origen de la cuantizacion Q4_K_M: https://huggingface.co/QuantFactory/granite-guardian-3.0-2b-GGUF
- Sitio del autor: https://creed.space
- Runtime wllama: https://github.com/ngxson/wllama
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
- Runtime Ollama: https://ollama.com
