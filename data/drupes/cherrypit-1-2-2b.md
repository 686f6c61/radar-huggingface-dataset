# DRUPEs/CherryPit-1.2-2B

## Resumen

CherryPit-1.2-2B es un modelo de lenguaje causal de aproximadamente 2.500 millones de parámetros desarrollado por DRUPEs (Dense Representation & Unified Parameter Encoding Systems), un proyecto independiente. Se construye sobre MiniCPM5-2B de openbmb mediante una fusión de pesos (weight merge) con el fine-tune matemático Caldalis/MiniCPM5-2B-Math, seguida de un ajuste fino adicional sobre datos propios verificados de aplicaciones web, Python, seguimiento de instrucciones y código. Es la tercera entrega de la familia CherryPit (tras 1.0 y 1.1).

El modelo mantiene la arquitectura Llama estándar, el mismo tamaño y la misma velocidad que sus predecesores, pero mejora de forma notable en matemáticas: AIME 2025 + 2026 con modo thinking pasa de 67,5 a 79,2, y MATH-500 sin thinking de 87,2 a 91,8. También progresa en generación de aplicaciones web con múltiples funcionalidades y en seguimiento de instrucciones (IFEval de 86,1 a 87,2), mientras que el rendimiento en código se mantiene estadísticamente plano.

Su relevancia actual reside en que demuestra que una fusión de pesos bien diseñada, sin añadir parámetros, puede superar a ambos modelos parentales en razonamiento matemático de presupuesto largo, manteniendo un tamaño apto para despliegue en dispositivo (on-device) y una licencia Apache 2.0 permisiva. El contexto declarado es de 128K tokens (131.072).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama estándar |
| Parámetros totales | 2.516.756.480 (~2,5B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantización | bf16 (pesos completos); GGUF con Q4_K_M (redondeo Hessian-aware) en repo separado |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en DRUPEs/CherryPit-1.2-2B-GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal estándar de tipo Llama, sin innovaciones estructurales respecto a la base MiniCPM5-2B. No se añadieron parámetros en la versión 1.2. La construcción sigue un proceso en dos fases: primero, una media de pesos entre CherryPit-1.0 y Caldalis/MiniCPM5-2B-Math (fine-tune matemático Apache 2.0 del mismo modelo base), que según el autor superó a ambos parentales en matemáticas de presupuesto largo y redujo la frecuencia de respuestas incorrectas con alta confianza. Después, un ajuste fino sobre datos propios verificados de aplicaciones web, Python, seguimiento de instrucciones y código, seguido de una mezcla 75/25 con un modelo de la línea CherryPit-1.1, lo que elevó el seguimiento de instrucciones por encima de ambos parentales.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. El autor indica que ninguno de los benchmarks reportados se usó para entrenamiento y que la proporción de mezcla 75/25 se fijó antes de medir resultados. La versión GGUF Q4_K_M incorpora un redondeo Hessian-aware que, según el autor, está aproximadamente 2,2 veces más cerca de la precisión completa con el mismo tamaño.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat integrada.
- Razonamiento matemático con modo thinking (hasta 32K tokens nuevos recomendados para problemas difíciles) y modo directo sin thinking.
- Generación de código y aplicaciones web, incluyendo componentes React con una a cuatro funcionalidades combinadas.
- Tool calling / function calling soportado a través de la plantilla de chat integrada.
- Seguimiento de instrucciones estricto a nivel de prompt (IFEval).
- Modo thinking activable o desactivable mediante el parámetro `enable_thinking` en `apply_chat_template` (en vLLM, `chat_template_kwargs`).
- Capacidades multilingües limitadas al inglés según la model card.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Resolución de problemas matemáticos de competición: con modo thinking y hasta 32K tokens nuevos, el modelo aborda problemas tipo AIME y MATH-500 con un rendimiento reportado de 79,2 y 91,8 respectivamente, adecuado para asistentes de estudio o verificación de soluciones.
- Generación de componentes React: la plantilla permite producir componentes con una o varias funcionalidades (WebApp1K React, Duo, Trio, Quartet), útil para prototipado rápido de interfaces en entornos de desarrollo.
- Asistente de código en pipelines de CI/CD: el soporte de tool calling y la plantilla de chat permiten integrarlo en flujos automatizados de revisión, generación de tests o corrección de fragmentos Python, con la cautela de que el rendimiento en código es similar al de la versión 1.1.
- Despliegue en dispositivo (on-device): con ~2,5B parámetros y cuantización Q4_K_M, cabe en hardware de consumo y puede ejecutarse con llama.cpp, Ollama o LM Studio para asistentes locales sin conexión.
- Atención al cliente o asistentes conversacionales multi-turno: el contexto de 128K tokens permite mantener conversaciones largas con historial extenso, aunque el idioma soportado es únicamente inglés.
- Agentes con razonamiento multi-paso: el modo thinking y el tool calling integrado permiten construir agentes que planifican, invocan funciones y razonan sobre resultados intermedios en tareas de matemáticas o generación web.
- Filtrado y verificación de respuestas matemáticas: el autor señala que la fusión reduce la frecuencia de respuestas incorrectas con alta confianza, lo que resulta útil en tareas de validación donde importa la calibración.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos con el mismo harness, ítems, prompts y semillas (bf16 en vLLM, un token de inicio de texto):

| Benchmark | Configuración | CherryPit-1.1 | CherryPit-1.2 | Δ |
|---|---|---:|---:|---:|
| AIME 2025 + 2026 | thinking, 32K, 2 muestras | 67,5 | 79,2 | +11,7 |
| MATH-500 | sin thinking, greedy | 87,2 | 91,8 | +4,6 |
| WebApp1K-React, 1 funcionalidad | sin thinking, 1.000 tareas | 83,2 | 84,6 | +1,4 |
| WebApp1K Duo, 2 funcionalidades | sin thinking, 1.000 tareas | 48,3 | 52,7 | +4,4 |
| WebApp1K Trio, 3 funcionalidades | sin thinking, 1.000 tareas | 45,7 | 49,7 | +4,0 |
| WebApp1K Quartet, 4 funcionalidades | sin thinking, 1.000 tareas | 29,5 | 35,0 | +5,5 |
| LiveCodeBench v6 | thinking, 8K, media de 2 | 47,7 | 45,7 | −2,0 (no significativo) |
| LiveCodeBench v6 | sin thinking, media de 4 | 38,4 | 36,0 | −2,4 (no significativo) |
| HumanEval+ | sin thinking, greedy | 84,8 | 84,1 | −0,7 (no significativo) |
| MBPP+ | sin thinking, greedy | 68,3 | 68,8 | +0,5 |
| IFEval | strict, nivel de prompt | 86,1 | 87,2 | +1,1 |

El autor indica que, problema a problema en AIME, la versión 1.2 resuelve 22 que la 1.1 falla y falla 8 que la 1.1 resuelve (test de signos unilateral, p = 0,008). Ningún benchmark empeoró de forma significativa según pruebas de signos emparejadas por ítem.

## Requisitos de hardware

- VRAM estimada: en bf16, los ~2,5B parámetros ocupan aproximadamente 5 GB de pesos, más overhead de activaciones y caché KV; en Q4_K_M, alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060/4060 en adelante); A100 o H100 para despliegues de mayor concurrencia o contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060, 4060, 4070, 4080, 4090 y equivalentes, especialmente con cuantización GGUF.
- Opciones de despliegue: transformers (bf16), vLLM (`vllm serve DRUPEs/CherryPit-1.2-2B --max-model-len 32768`), llama.cpp, Ollama y LM Studio mediante el repo GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| CherryPit-1.2-2B | ~2,5B | 128K | Apache 2.0 | Fusión con fine-tune matemático; AIME 79,2, MATH-500 91,8 |
| CherryPit-1.1-2B | ~2,5B | 128K | Apache 2.0 | Versión previa; AIME 67,5, MATH-500 87,2 |
| Caldalis/MiniCPM5-2B-Math | ~2,5B | no disponible | Apache 2.0 | Fine-tune matemático del mismo base, parental de la fusión |
| openbmb/MiniCPM5-2B | ~2,5B | no disponible | no disponible | Modelo base original |

No se dispone de datos de benchmarks de los modelos parentales en la información proporcionada, por lo que la comparación cuantitativa se limita a las versiones de la propia familia CherryPit.

## Limitaciones y advertencias

- Es un modelo de 2B: puede responder con alta confianza de forma incorrecta; conviene verificar respuestas en aplicaciones críticas.
- El rendimiento en código no mejora respecto a 1.1: LiveCodeBench −2,0 con thinking y −2,4 sin thinking, HumanEval+ −0,7, todos dentro del ruido estadístico.
- La combinación de funcionalidades en un mismo componente sigue sin resolverse: cuatro funcionalidades pasan el 35,0% de las veces frente al 84,6% con una sola.
- Solo probado en inglés; no se declaran capacidades multilingües.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantías del autor.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.
- El modo thinking consume hasta 32K tokens nuevos en problemas difíciles, con el coste de latencia asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Repositorio GGUF: https://huggingface.co/DRUPEs/CherryPit-1.2-2B-GGUF
- Versión previa: https://huggingface.co/DRUPEs/CherryPit-1.1-2B
- Fine-tune matemático parental: https://huggingface.co/Caldalis/MiniCPM5-2B-Math
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
