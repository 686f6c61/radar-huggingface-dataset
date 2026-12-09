# gatitolabs/gatita-z1

## Resumen

Gatita-Z1 es un modelo de lenguaje de 7.298 millones de parámetros desarrollado por Gatito Labs, orientado a generación de texto con razonamiento compacto, diseño de frontend, escritura y código. Se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse en GPUs de consumo, con un enfoque explícito en eficiencia de tokens: el autor declara que su razonamiento interno emplea notas muy breves (denominadas "caveman" en la model card) en lugar de cadenas de pensamiento extensas.

El modelo se construye sobre la arquitectura Olmo 3 (según los tags del repositorio) y expone una ventana de contexto de 65.536 tokens. Incorpora tres niveles de razonamiento controlables mediante system prompt o conmutadores en línea: `none`, `low` (por defecto) y `max`. Esta configurabilidad permite intercambiar latencia por profundidad de razonamiento sin cambiar de modelo.

Su relevancia actual radica en la combinación de tamaño contenido (7.3B), contexto largo, licencia permisiva y disponibilidad en múltiples formatos (Safetensors BF16, GGUF y Ollama). El autor publica además una suite de evaluación propia de 26 tareas ejecutada sobre una RTX 5070 de 12 GB, cuyos resultados se recogen más abajo con las cautelas correspondientes al tratarse de datos no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Olmo 3, según tags del repositorio) |
| Parametros totales | 7.298.011.136 (7,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en `gatitolabs/gatita-z1-GGUF` (incluye Q4_K_M según benchmarks); distribución nativa en Ollama |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

La información disponible indica que Gatita-Z1 es un transformer decoder-only de 7,3B parámetros construido sobre la base de Olmo 3, según los tags del repositorio de Hugging Face. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

La innovación técnica destacada por el autor es el razonamiento compacto: el modelo genera notas internas muy breves entre etiquetas think antes de la respuesta final, lo que según sus mediciones reduce el consumo de tokens hasta 4,5 veces y mejora la velocidad hasta 4,7 veces frente a modelos locales con razonamiento extenso. También se documenta un sistema de tres niveles de profundidad de razonamiento (`none`, `low`, `max`) activable por prompt, y la identidad y el estilo del modelo están integrados en los pesos, dejando el system prompt libre para instrucciones del usuario. No se dispone de información sobre mecanismos de atención lineal, decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Razonamiento con modo thinking configurable en tres niveles (`none`, `low`, `max`) mediante system prompt o conmutadores en línea.
- Generación de código, con énfasis declarado en componentes React y estilos Tailwind CSS.
- Diseño de frontend: layouts de UI modernos, landing pages y secciones tipo hero, con orientación explícita a evitar clichés genéricos de IA ("anti-slop").
- Escritura y copy creativo.
- Lógica y resolución de problemas con restricciones (constraint precision).
- Eficiencia de tokens en razonamiento, pensada para despliegue local en GPUs de consumo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente más allá de los niveles de razonamiento.
- Visión y audio: no soportados según la información disponible.

## Casos de uso

- Generación de componentes frontend en producción: el modelo puede producir componentes React con Tailwind CSS y maquetación de landing pages directamente utilizables, gracias a su entrenamiento específico en diseño de UI y a su orientación a evitar patrones genéricos.
- Asistente de código en IDE o pipeline de CI/CD: con 7,3B parámetros y contexto de 65.536 tokens, puede revisar fragmentos de código, sugerir refactorizaciones y mantener contexto de un repositorio mediano dentro de la ventana.
- Chat de atención al cliente multi-turno: la ventana de 65.536 tokens permite conservar historiales largos de conversación, y el modo `none` reduce la latencia para respuestas inmediatas.
- Generación de copy y textos de marketing: el perfil "anti-slop" declarado lo hace adecuado para producir textos sin fórmulas repetitivas de IA, útil en equipos de contenido que revisan grandes volúmenes.
- Prototipado local en estación de trabajo con GPU de consumo: al caber en 12 GB en cuantización Q4_K_M, permite iterar sin depender de APIs externas ni incurrir en costes por token.
- Tareas de lógica con restricciones estrictas: por ejemplo, validación de formatos, generación de respuestas con estructuras fijas o resolución de problemas con reglas explícitas, aprovechando el modo `max` para mayor profundidad.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable en local vía Ollama o llama.cpp, puede usarse en escenarios donde los datos no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

Los siguientes resultados proceden del model-index y de la model card del autor. Fueron medidos con Ollama (Q4_K_M, temperature=0.0) sobre una NVIDIA RTX 5070 de 12 GB en una suite propia de 26 tareas verificadas programáticamente. No son resultados verificados de forma independiente.

| Modelo | Tamano | Overall | Design Craft | Coding & Logic | Constraints | Tokens/tarea | Latencia media | Velocidad | Calidad/100 tok |
|---|---|---|---|---|---|---|---|---|---|
| gatita-z1 (7B, default) | 4,5 GB | 93,3% | 100,0% | 90,0% | 90,0% | 140,9 | 1,89 s | 79,0 t/s | 66,2 |
| gemma4:e4b (thinking) | 9,6 GB | 89,7% | 79,2% | 90,0% | 100,0% | 340,8 | 5,44 s | 69,8 t/s | 26,3 |
| mistral-nemo:12b | 7,1 GB | 87,2% | 91,7% | 80,0% | 90,0% | 116,8 | 2,60 s | 57,2 t/s | 74,7 |
| gatita-z1:none (7B, no-think) | 4,5 GB | 81,0% | 93,1% | 80,0% | 70,0% | 133,2 | 1,81 s | 80,2 t/s | 60,8 |
| mistral:7b | 4,4 GB | 71,5% | 94,4% | 60,0% | 60,0% | 136,3 | 1,16 s | 130,2 t/s | 52,5 |
| qwen3.5:4b (thinking) | 3,3 GB | 52,3% | 56,9% | 60,0% | 40,0% | 636,5 | 8,85 s | 76,6 t/s | 8,2 |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,6 GB en BF16 (tamaño del repo), en torno a 4,5 GB en cuantización Q4_K_M según las mediciones del autor.
- GPU recomendadas: RTX 5070 (12 GB) validada por el autor; tarjetas consumer de 12 GB o más para Q4_K_M; para BF16 se necesita una GPU de 16-24 GB (RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF de 4-5 bits en tarjetas de 8-12 GB; en BF16 requiere 16 GB o más.
- Opciones de despliegue: Transformers (BF16), llama.cpp/GGUF, Ollama (imagen nativa `gatitolabs/gatita-z1` con variantes `:none` y `:max`), text-generation-inference (tag TGI en el repo).
- Latencia y throughput declarados por el autor: 1,89 s de latencia media y 79,0 t/s en RTX 5070 con Q4_K_M en modo por defecto; 80,2 t/s en modo `none`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gatita-Z1 | 7,3B | 65.536 | 93,3% | Apache 2.0 | HF (Safetensors, GGUF), Ollama |
| Mistral Nemo | 12B | 128.000 (según Mistral) | 87,2% | Apache 2.0 | HF, Ollama |
| Mistral 7B | 7,3B | 32.000 (según Mistral) | 71,5% | Apache 2.0 | HF, Ollama |
| Qwen 3.5 4B | 4B | No disponible | 52,3% | No disponible | Ollama |

Las cifras de rendimiento de esta tabla corresponden a la suite propia de Gatito Labs y no son comparables con benchmarks estándar. Los datos de contexto de los modelos competidores provienen de sus respectivas documentaciones públicas y pueden variar según la versión.

## Limitaciones y advertencias

- Los benchmarks son internos, no verificados de forma independiente y están diseñados por el propio autor del modelo; deben interpretarse con cautela.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en tareas de conocimiento factual extenso.
- Idiomas soportados limitados a inglés y español; el rendimiento en otros idiomas no está documentado.
- El razonamiento compacto puede reducir la profundidad en problemas complejos de múltiples pasos; el modo `max` mitiga esto a costa de más tokens y latencia.
- El sesgo hacia el estilo "anti-slop" y la identidad integrada en los pesos pueden condicionar el tono de las respuestas en dominios donde se requiera un registro formal o neutro.
- No se documentan capacidades de tool calling ni de agente, por lo que integrarlo en pipelines que dependan de function calling requiere validación previa.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar los términos exactos del repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/gatitolabs/gatita-z1
- GGUF: https://huggingface.co/gatitolabs/gatita-z1-GGUF
- Ollama: https://ollama.com/gatitolabs/gatita-z1
- Sitio del desarrollador: https://gatito.tech
- Repositorio de assets y benchmarks: https://github.com/gatitotech/gatita
- Dataset de evaluación: https://huggingface.co/datasets/gatitolabs/gatita-z1-eval
