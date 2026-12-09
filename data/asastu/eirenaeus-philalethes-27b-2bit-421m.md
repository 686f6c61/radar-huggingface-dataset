# asastu/Eirenaeus-Philalethes-27B-2bit-421M

## Resumen

Eirenaeus-Philalethes-27B-2bit-421M es un modelo compuesto (compound-model) publicado por el usuario asastu que combina un modelo de decisión rápido de 421M parámetros ejecutado en CPU con un modelo de razonamiento de 27B cuantizado a ternario (PQ2_0) ejecutado en GPU. El objetivo no es un nuevo modelo de pesos, sino una arquitectura de orquestación: un "System 1" (Laya, basado en ModernBERT-large con cabezas de decisión) decide en aproximadamente medio segundo cuánto debe pensar el "System 2" (Ternary-Bonsai-2-27B, derivado de Qwen3.8-27B), mientras un supervisor en CPU detecta bucles de razonamiento y un sistema de memoria verificada inyecta contexto relevante.

El paquete se presenta como un único endpoint compatible con la API de OpenAI, con un solo identificador de modelo, pensado para ejecutarse en una GPU de consumo con 12 GB de VRAM. Los pesos del modelo de razonamiento no se modifican: el valor añadido reside en la capa de enrutamiento, supervisión y memoria que envuelve al modelo base.

La relevancia actual del proyecto es metodológica: propone empaquetar el patrón de "enrutador semántico + modelo de razonamiento" como un artefacto local reproducible, con mediciones pareadas contra el modelo base servido solo. El autor reporta aceleraciones de entre 1,2x y 2,0x sin diferencias significativas de calidad en los benchmarks probados, aunque los resultados son preliminares y el propio autor los describe como el estado inicial del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo compuesto: System 1 (Laya, ModernBERT-large + cabezas de decisión, 421M) + System 2 (Ternary-Bonsai-2-27B, transformer ternario PQ2_0 con proyector de visión) + supervisor de bucle + memoria verificada (Engram/Dokimos) |
| Parametros totales | 26.895.998.464 (pesos safetensors del paquete); el modelo de decisión aporta 421M |
| Parametros activos | No aplica (no es MoE); el System 1 de 421M se ejecuta en CPU y el System 2 de 27B en GPU |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria PQ2_0 para el modelo de razonamiento; el paquete incluye safetensors y GGUF |
| Idiomas soportados | Inglés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro capas. La primera es Laya (ModernBERT-large con cabezas de decisión, 421M parámetros), que se ejecuta en CPU en torno a 0,5 segundos y estima cuánto esfuerzo de razonamiento requiere cada petición, si es código, si lleva imágenes o si necesita datos en vivo. La segunda es Ternary-Bonsai-2-27B, un transformer de 27B cuantizado a ternario PQ2_0 y derivado de Qwen3.8-27B, con un proyector de visión, servido en GPU mediante un fork de llama.cpp de Prism. La tercera es un supervisor que monitoriza el flujo de razonamiento y, si detecta una duda repetida tres veces, detiene el bucle y solicita la respuesta. La cuarta es una capa de memoria basada en Engram, con Dokimos descartando entradas caducadas, que inyecta tres memorias relevantes sin que el modelo las busque activamente.

No se modifican los pesos de ninguno de los dos modelos. Cuando el System 1 no está seguro, responde el System 2 y esa respuesta se registra como etiqueta de entrenamiento para el modelo rápido, de modo que este puede aprender del lento con el uso. El autor no detalla el volumen ni la composición del dataset de entrenamiento de Laya, ni si hubo RLHF o DPO en su construcción. La innovación principal es la orquestación: enrutamiento por confianza, supervisión de bucles de razonamiento, memoria verificada e inyección de contexto, todo empaquetado como un único endpoint compatible con OpenAI.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) gestionado dinámicamente por el System 1.
- Generación de código y resolución de problemas matemáticos, con enrutamiento específico para peticiones de código.
- Soporte de tool calling y function calling (medido con BFCL v4, 400 llamadas, con resultado de empate respecto al modelo base).
- Capacidades de visión mediante el proyector de imágenes del modelo de razonamiento (evaluado con MMMU-Pro, 200 preguntas no vistas, dentro del ruido estadístico).
- Comportamiento de agente: detiene llamadas a herramientas repetidas con el mismo resultado fallido para evitar bucles.
- Modo conversacional ("talk mode"): respuestas rápidas de charla sin razonamiento ni herramientas, y confirmación de una sola pregunta antes de iniciar una tarea.
- Mensaje de reconocimiento en el idioma del usuario antes de empezar a trabajar, desactivable mediante la variable de entorno EIRENAEUS_FIRST_WORD=0.
- Memoria verificada: inyección de hasta tres memorias relevantes por petición, sin búsqueda activa por parte del modelo.

## Casos de uso

- Asistencia de programación en local: el System 1 detecta peticiones de código y asigna esfuerzo de razonamiento, mientras el System 2 genera la solución; el paquete se sirve en un endpoint compatible con OpenAI y cabe en una GPU de 12 GB, lo que permite integrarlo en editores y flujos de trabajo sin depender de la nube.
- Razonamiento matemático con control de coste: en problemas tipo AIME el sistema decide cuánto pensar y corta los bucles de duda repetida, lo que según el autor reduce el tiempo total un 1,27x sin pérdida de aciertos en la muestra medida.
- Atención al cliente multilingüe: el modo conversacional responde charla trivial en aproximadamente 0,8 segundos y, ante una tarea, pide confirmación antes de arrancar el razonamiento, lo que encaja en interfaces de chat con usuarios que alternan inglés y español.
- Agentes con herramientas: el soporte de tool calling y la detección de llamadas repetidas fallidas permiten construir agentes que no se quedan atascados en bucles, adecuado para automatizaciones de varios pasos con APIs externas.
- Análisis de imágenes con razonamiento: el proyector de visión permite enviar imágenes junto a preguntas; el System 1 marca si la petición lleva imágenes y el System 2 las procesa, útil para tareas de descripción o extracción de información visual.
- Memoria persistente entre sesiones: la integración con Engram y Dokimos permite inyectar recuerdos relevantes y descartar los caducados, lo que resulta útil en asistentes personales que necesitan continuidad sin reentrenar el modelo.
- Despliegue en hardware de consumo: al requerir una sola GPU de 12 GB y ejecutar la capa de decisión en CPU, sirve para prototipos y demos locales donde no hay acceso a clústeres con A100 o H100.

## Benchmarks y rendimiento

Resultados reportados por el autor, con temperatura 0, comparando el paquete tal cual se descarga contra Ternary-Bonsai-2-27B servido solo en la misma máquina (prueba exacta de McNemar sobre los problemas donde discrepan):

| Benchmark | Problemas | Paquete | Base solo | McNemar p | Velocidad |
|---|---|---|---|---|---|
| HumanEval+ | 164 | 151 | 154 | 0,45 | 2,00x |
| Mezcla reservada (código y matemáticas) | 105 | 97 | 98 | 1,00 | 1,20x |

Resultados del sistema completo descrito en el whitepaper, con más contexto y más benchmarks:

| Benchmark | Problemas | Eirenaeus | Base solo | McNemar p | Velocidad |
|---|---|---|---|---|---|
| HumanEval+ | 164 | 156 | 154 | 0,62 | 1,93x |
| MBPP+ | 378 | 308 | 309 | 1,00 | 1,57x |
| AIME 2025 | 30 | 27 | 27 | 1,00 | 1,27x |
| Mezcla reservada | 105 | 97 | 98 | 1,00 | 1,30x |
| Total | 677 | | | | 1,51x (512 vs 771 min) |

El autor indica que no hay diferencias significativas de calidad en ningún benchmark en ninguno de los dos montajes. En tool calling (BFCL v4, 400 llamadas) reporta empate sin ventaja de velocidad, y en imágenes (MMMU-Pro, 200 preguntas no vistas) 130 frente a 137, p = 0,23, dentro del ruido. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el paquete funciona en una GPU de consumo con 12 GB, gracias a la cuantización ternaria PQ2_0 del modelo de 27B.
- El System 1 (421M) se ejecuta en CPU con un coste de aproximadamente 0,5 segundos por decisión.
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una GPU de consumo con 12 GB. Para mayor margen de contexto y velocidad, cabría esperar GPUs de gama alta (A100, H100), pero no hay datos publicados al respecto.
- Cabe en GPU de consumo: sí, según el autor, con 12 GB de VRAM.
- Opciones de despliegue: llama.cpp mediante el fork de Prism para el modelo de razonamiento, con endpoint compatible con OpenAI; el paquete incluye un instalador propio. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: el modo conversacional responde en torno a 0,8 segundos y los comandos llegan a la herramienta del cliente en unos 2,6 segundos; la decisión del System 1 tarda aproximadamente 0,5 segundos. El sistema completo reporta 512 minutos frente a 771 del modelo base en el conjunto total de 677 problemas (1,51x). No hay datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eirenaeus-Philalethes-27B-2bit-421M | 27B (System 2) + 421M (System 1) | No disponible | Modelo compuesto con enrutamiento, supervisor y memoria | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2-27B | 27B | No disponible | Transformer ternario PQ2_0 con visión | No disponible | Hugging Face (prism-ml) |
| Laya | 421M | No disponible | ModernBERT-large con cabezas de decisión | No disponible | Hugging Face (convaiinnovations) |

La comparativa directa más relevante es contra Ternary-Bonsai-2-27B servido solo, que es el modelo base del System 2 y el referente de las mediciones pareadas del autor. No se dispone de datos de benchmarks de Laya ni de otros modelos compuestos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados son preliminares y medidos por el propio autor en su máquina; el proyecto se describe como estado inicial y las cifras no han sido replicadas de forma independiente.
- El tamaño de las muestras es reducido en varios benchmarks (30 problemas en AIME 2025, 105 en la mezcla reservada), lo que limita la potencia estadística de las conclusiones.
- El System 1 se declara inseguro en más de la mitad de las peticiones, lo que puede derivar en un uso excesivo del razonamiento profundo y en latencias mayores de lo esperado en cargas reales.
- Riesgo de alucinación inherente al modelo base de 27B; la capa de supervisor solo detecta bucles de duda repetida, no errores factuales.
- Solo se declaran inglés y español como idiomas soportados.
- No se especifica la longitud de contexto, lo que impide planificar despliegues con prompts largos; el autor menciona una mejora de aproximadamente 22 segundos con prompts de 25K tokens en clientes como Pi o Hermes, pero sin detallar el límite.
- La licencia Apache 2.0 del paquete no cubre necesariamente los modelos base; deben verificarse las licencias de Ternary-Bonsai-2-27B y Laya antes de uso comercial.
- El sistema depende de componentes externos (Engram, Dokimos, fork de llama.cpp de Prism) cuya madurez y mantenimiento no se detallan.
- El modo de mensaje de reconocimiento previo y el modo conversacional pueden interferir en integraciones que esperan respuestas directas; requieren configuración explícita para desactivarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asastu/Eirenaeus-Philalethes-27B-2bit-421M
- Whitepaper: https://github.com/Jc-asastu/eirenaeus-whitepaper
- Modelo base Ternary-Bonsai-2-27B: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Engram (memoria): https://github.com/Gentleman-Programming/engram
- Dokimos (gestión de memoria caducada): https://github.com/Jc-asastu/dokimos
- Blog del enrutador semántico de vLLM: https://vllm.ai/blog/2025-09-11-semantic-router
