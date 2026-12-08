# Gabbotampo/qwen3-QWSE-E17-deepseek-8b-uncensored

## Resumen

qwen3-QWSE-E17-deepseek-8b-uncensored es un modelo derivado de Qwen3-8B creado por Gabbotampo mediante edición de pesos en espacio de pesos (weight-space editing), sin ningún tipo de entrenamiento adicional. El modelo parte de la versión abliterated de Huihui (Huihui-Qwen3-8B-abliterated-v2) y aplica una interpolación lineal cerrada con los pesos de DeepSeek-R1-0528-Qwen3-8B, reaplicando después la proyección de abliteración para conservar el comportamiento sin censura. El resultado se cuantiza una sola vez a Q4_K_M usando una importance matrix calculada sobre texto de calibración disjunto de los benchmarks.

La relevancia del modelo es metodológica más que de rendimiento: demuestra que es posible ajustar un modelo de 8B en un portátil mediante scripts de forma cerrada, sin GPUs de entrenamiento ni datasets anotados, y obtener mejoras marginales pero medibles en codificación y una reducción notable del tiempo de razonamiento (de 290 a 228 minutos en la suite coding-v1). Mantiene la arquitectura, tamaño y velocidad del modelo de partida (8.190.735.360 parámetros), por lo que se ejecuta en llama.cpp, Ollama y Unsloth sin modificaciones.

El modelo se distribuye únicamente en formato GGUF cuantizado Q4_K_M (5.027.779.616 bytes), con licencia dual Apache-2.0 y MIT heredada de sus modelos base. Está pensado para uso local en hardware modesto, incluyendo iGPU integradas, y conserva la ventana de contexto de Qwen3-8B (32k tokens verificados en la iGPU de 7 CU del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B), pesos editados por interpolación lineal cerrada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k tokens (verificado en iGPU de 7 CU); contexto nativo de Qwen3-8B |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | no disponible (fidelidad de idioma de respuesta 10/10 en la suite del estudio, sin listado de idiomas) |
| Licencia | Apache-2.0 y MIT (dual, heredada de Qwen3-8B y DeepSeek-R1-0528-Qwen3-8B) |
| Formato de pesos | GGUF (Q4_K_M); el repo no incluye safetensors |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado. Se construye mediante la fórmula W = P(I + 0,15 (D − I)), donde I son los pesos BF16 de Qwen/Qwen3-8B (commit b968826d9c46dd6066d109eabc6255188de91218), D son los pesos BF16 de deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (commit 6e8885a6ff5c1dc5201574c8fd700323f23c25fa) y P = I − r rᵀ reaplica la abliteración del modelo de partida Huihui-Qwen3-8B-abliterated-v2, proyectando una dirección r fuera de cada escritor residual. El coeficiente de interpolación es λ = 0,15. La arquitectura resultante es idéntica a Qwen3-8B: transformer decoder-only con atención completa y ventana de contexto de 32k tokens.

La innovación técnica es el propio método QWSE (weight-space editing), documentado en un paper archivado en Zenodo y con un repositorio de reproducibilidad que permite reconstruir el archivo byte a byte (docs/REPRODUCIBILITY.md). La cuantización se realiza una sola vez a Q4_K_M con una importance matrix calculada sobre texto de calibración disjunto de todos los benchmarks del estudio, lo que evita contaminación de la evaluación. No hay RLHF, DPO ni fine-tuning; el autor indica que el código y la edición de pesos fueron escritos por Claude Opus 5.5 en Claude Code como script de forma cerrada.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think), heredado de Qwen3-8B.
- Generación de código: la suite coding-v1 (thinking, 2 semillas sobre 32) sube de 20 a 21 aciertos y coding-v2 (greedy más 2 semillas muestreadas sobre 96) de 55 a 56.
- Razonamiento matemático y de código evaluado vía HumanEval held-out: de 101 a 102 sobre 123.
- Comportamiento sin censura (abliterated): la proyección P = I − r rᵀ se reaplica para conservar la ausencia de rechazos del modelo de partida.
- Fidelidad de idioma de respuesta: 10/10 en la suite del estudio (responde en el idioma de la petición).
- Contexto largo: recuperación de 3 códigos plantados en 32k tokens verificado en iGPU de 7 CU.
- Compatibilidad con llama.cpp, Ollama y Unsloth en su formato GGUF.
- Tool calling y function calling: no disponible en la información proporcionada (no se documenta explícitamente).
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión y audio: no disponible (modelo solo texto).

## Casos de uso

- Asistencia de código en local sobre portátil: el modelo está diseñado y medido en un Ryzen 7 4800H con iGPU de 7 CU, por lo que sirve para autocompletado, refactorización y explicación de código sin conexión ni GPU dedicada, con un tiempo de razonamiento reducido (228 min frente a 290 min en coding-v1) que acelera iteraciones.
- Despliegue en Ollama para equipos de desarrollo: al ser un GGUF Q4_K_M de unos 5 GB, se integra con una Modelfile que declare la plantilla ChatML de Qwen3 y los parámetros de muestreo recomendados (temperatura 0,6, top-p 0,95, top-k 20), lo que permite tener un asistente de código reproducible en cada máquina del equipo.
- Investigación sobre edición de pesos: el repositorio incluye MANIFEST.json con entradas, λ, dirección, importance matrix y cambio por tensor, lo que permite reproducir el experimento y auditar el efecto de cada edición, útil para estudiar métodos de ajuste sin entrenamiento.
- Generación de contenido sin restricciones de rechazo: para entornos donde se necesita que el modelo no declive peticiones (por ejemplo, redacción creativa o análisis de textos sensibles en investigación), la abliteración conservada evita las negativas del modelo alineado original.
- Procesamiento de documentos largos: con 32k tokens de contexto verificados, puede resumir o extraer información de contratos, informes o hilos de issues extensos en una sola pasada, siempre que el hardware soporte la ventana completa.
- Evaluación comparativa de métodos de compresión: al publicarse una única cuantización Q4_K_M con importance matrix, sirve como caso de estudio para medir el impacto de la cuantización con imatrix sobre un modelo editado, comparándolo con el modelo de partida en las mismas suites.
- Prototipado de asistentes multilingües: la fidelidad de idioma 10/10 en la suite del estudio permite usar el modelo para respuestas en el idioma del usuario en prototipos, aunque no se publica listado formal de idiomas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (portátil Ryzen 7 4800H, suites congeladas del estudio):

| Prueba | Original (Huihui Qwen3-8B abliterated v2) | E17 |
|---|---:|---:|
| coding-v1, thinking (2 semillas, de 32) | 20 | 21 |
| coding-v2 (greedy + 2 semillas, de 96) | 55 | 56 |
| HumanEval held-out (de 123) | 101 | 102 |
| Tiempo de thinking en coding-v1 | 290 min | 228 min |
| Fidelidad de idioma de respuesta | 10/10 | 10/10 |
| Contexto máximo en iGPU de 7 CU (3 códigos recuperados) | 32k | 32k |

El autor advierte que las diferencias son pequeñas y las muestras reducidas; E17 se sitúa entre el original y el E16 del estudio (donante Nemotron, no distribuible) en todas las pruebas. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para el archivo Q4_K_M; con overhead de contexto, entre 6 y 8 GB para ventanas de 32k tokens.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A100, H100). El modelo cabe holgadamente en todas ellas.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores; también en iGPU integradas, como demuestra la validación del autor en una iGPU de 7 CU con contexto de 32k.
- Opciones de despliegue: llama.cpp, Ollama (con plantilla ChatML declarada en la Modelfile), Unsloth. vLLM y TGI no están verificados en la información disponible para este GGUF.
- Latencia y throughput: no disponible como cifra de tokens por segundo; el único dato de rendimiento es el tiempo total de thinking en coding-v1 (228 min frente a 290 min del original en el mismo portátil).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3-QWSE-E17-deepseek-8b-uncensored | 8.190.735.360 | 32k | GGUF Q4_K_M | Apache-2.0 + MIT | Edición de pesos sin entrenamiento; sin censura |
| Huihui-Qwen3-8B-abliterated-v2 | 8B | 32k | safetensors y GGUF | según Qwen3 | Modelo de partida; sin censura; referencia de los benchmarks |
| Qwen/Qwen3-8B | 8B | 32k | safetensors y GGUF | Apache-2.0 | Base alineada; con rechazos; sin edición de pesos |
| DeepSeek-R1-0528-Qwen3-8B | 8B | 32k | safetensors | MIT | Donante de los pesos en la interpolación; orientado a razonamiento |

No se dispone de comparativas con otros modelos de 8B fuera del linaje del estudio en la información proporcionada.

## Limitaciones y advertencias

- Las mejoras medidas son marginales (1 acierto de diferencia en cada suite) y las muestras son pequeñas, por lo que no debe asumirse una superioridad robusta frente al modelo de partida.
- El archivo GGUF no incluye plantilla de chat: es necesario declarar la plantilla ChatML de Qwen3 en Ollama o en el cliente de llama.cpp para obtener respuestas correctas.
- El modelo es abliterated y, por tanto, no aplica rechazos de seguridad: puede generar contenido dañino, sesgado o ilegal sin filtro, lo que exige moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de 8B, no mitigado por la edición de pesos; no se han publicado evaluaciones de factualidad.
- Solo se publica una cuantización Q4_K_M; no hay versiones BF16, Q8_0 ni Q5_K_M, lo que limita el ajuste fino de calidad frente a velocidad.
- No se documentan idiomas soportados formalmente ni evaluaciones multilingües más allá de la fidelidad de idioma 10/10 en la suite del estudio.
- No se documentan capacidades de tool calling ni de agente; no deben asumirse.
- La licencia es dual (Apache-2.0 y MIT) y ambos textos se incluyen, pero conviene revisar las obligaciones de atribución de cada modelo base antes de uso comercial.
- El modelo fue creado con asistencia de Claude Opus 5.5 en Claude Code; el autor publica el recetario de reproducibilidad, pero la verificación independiente del proceso queda a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabbotampo/qwen3-QWSE-E17-deepseek-8b-uncensored
- Repositorio del estudio QWSE: https://github.com/Gabbotampo/qwse
- Paper QWSE (Zenodo): https://doi.org/10.5281/zenodo.24844949
- Código, benchmarks y receta de reconstrucción (Zenodo): https://doi.org/10.5281/zenodo.24843949
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo de partida abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Donante de pesos DeepSeek-R1-0528-Qwen3-8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Licencia Apache-2.0 incluida: https://huggingface.co/Gabbotampo/qwen3-QWSE-E17-deepseek-8b-uncensored/blob/main/LICENSE-Apache-2.0
