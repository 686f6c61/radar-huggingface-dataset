# 1bit-MONSTER/OLMo-2-0425-1B-Instruct-GGUF

## Resumen

OLMo-2-0425-1B-Instruct-GGUF es un repositorio espejo (mirror) del modelo OLMo-2-0425-1B-Instruct de AllenAI, publicado en el Hub de Hugging Face por el usuario 1bit-MONSTER en formato GGUF cuantizado a Q4_K_M. No se trata de una cuantización propia: el autor indica explícitamente que re-aloja los bytes generados por AllenAI sin modificarlos, convirtiéndolos ni re-elaborar la model card. El modelo base es un transformer decoder-only de 1.484.916.736 parámetros (~1,48 mil millones) entrenado y publicado por el Allen Institute for AI (AllenAI) bajo licencia Apache 2.0.

El interés de este repositorio radica en que incluye mediciones de rendimiento sobre una plataforma concreta (AMD Ryzen AI Max+ 395 con Radeon 8060S, conocida como Strix Halo) ejecutando el motor llama.cpp dentro del ecosistema 1bit, además de una evaluación de calidad de la cuantización Q4_K_M mediante divergencia KL frente al modelo en F16. Esa evaluación concluye que la cuantización Q4_K_M se queda por debajo del umbral de calidad del autor (87,1 % de coincidencia top-1 frente a un objetivo del 95 %), por lo que recomienda usar Q8_0 o superior para aplicaciones sensibles a la calidad.

El repositorio ocupa 0,9 GB y acumula 400 descargas en el momento de la consulta. Es relevante para desarrolladores que despliegan modelos pequeños de instrucciones en hardware consumer o sistemas embebidos, ya que un modelo de ~1,5B en Q4_K_M cabe holgadamente en memoria unificada y permite inferencia en CPU/GPU integrada con latencias bajas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base OLMo-2-0425-1B-Instruct) |
| Parametros totales | 1.484.916.736 (~1,48B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo incluido en el repo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base, OLMo-2-0425-1B-Instruct, es un transformer decoder-only de ~1,48 mil millones de parámetros desarrollado por AllenAI como parte de la familia OLMo 2, orientada a modelos de lenguaje completamente abiertos (pesos, datos y recetas de entrenamiento publicados). La model card del repositorio espejo no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron fases de RLHF, DPO o instrucción supervisada más allá de la denominación "Instruct" del nombre del modelo. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

La contribución técnica de este repositorio concreto es la medición de calidad de la cuantización Q4_K_M frente al modelo en F16 del repositorio oficial de AllenAI (`allenai/OLMo-2-0425-1B-Instruct-GGUF`, revisión `62f8c199`). La evaluación se realizó con `llama-perplexity --kl-divergence` sobre 8 ventanas de 512 tokens de wikitext-2 en CPU, obteniendo un 87,1 % de coincidencia top-1 y una divergencia KL media de 0,0628. El autor fija su umbral de calidad para cuantizaciones anunciadas en el 95 %, por lo que marca este archivo como por debajo de su estándar y recomienda Q8_0 o superior.

## Capacidades

- Generación de texto conversacional en modo instruct (el repositorio está etiquetado como `conversational`).
- Razonamiento y respuesta a preguntas de propósito general, limitado por el tamaño de ~1,5B parámetros.
- Generación de código y matemáticas básicas (capacidad esperable en un modelo instruct de este tamaño, aunque no se documentan evaluaciones específicas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el repositorio no declara ninguna.

## Casos de uso

- Asistente conversacional en local para equipos de desarrollo: el modelo en Q4_K_M ocupa alrededor de 0,9 GB y puede ejecutarse íntegramente en memoria unificada de un Ryzen AI Max+ 395 o en una GPU consumer, sirviendo como chatbot de propósito general sin dependencia de la nube.
- Prototipado rápido de pipelines de instrucciones: al ser un modelo de ~1,5B con licencia Apache 2.0, es adecuado para validar prompts, plantillas de chat y flujos de evaluación antes de escalar a modelos mayores.
- Generación de texto en dispositivos con recursos limitados: su tamaño reducido permite desplegarlo en mini-PC, portátiles o sistemas embebidos con llama.cpp u Ollama, con throughput medido de 210 tok/s en generación sobre Strix Halo.
- Filtrado y clasificación de texto en pipelines de datos: tareas de etiquetado, resumen corto o extracción de entidades donde no se requiere razonamiento profundo y prima el coste por token.
- Educación e investigación sobre modelos abiertos: al ser un modelo de la familia OLMo con pesos, datos y receta abiertos, sirve para estudiar el comportamiento de modelos pequeños y reproducir experimentos de cuantización (como la evaluación KLD incluida en este repo).
- Evaluación de motores de inferencia: el repositorio incluye benchmarks reproducibles (`llama-bench -p 512 -n 128 -r 3`) que permiten comparar el rendimiento de distintos backends (HRX, Vulkan, CPU) sobre el mismo archivo GGUF.
- Base para fine-tuning ligero: con 1,48B parámetros y licencia Apache 2.0, es viable aplicar LoRA o QLoRA en una única GPU consumer para adaptarlo a dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí incluye mediciones de rendimiento de inferencia y de fidelidad de la cuantización:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs F16 | 87,1 % | 8 x 512 tokens wikitext-2, CPU, 2026-12-16 |
| Divergencia KL media vs F16 | 0,0628 | Misma evaluación |
| Umbral de calidad del autor | 95 % | Por debajo del cual no se recomienda el quant |
| pp512 (prefill) | 10.741 ± 419 tok/s | Strix Halo, HRX, llama.cpp build 5776842df, -ngl 99 |
| tg128 (generacion) | 210 ± 0,3 tok/s | Mismas condiciones, 2026-11-27 |
| pp512 (Vulkan, retirado) | 7.652 tok/s | Medicion anterior, 2026-09 |
| tg128 (Vulkan, retirado) | 215 tok/s | Medicion anterior, 2026-09 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,9 GB para el archivo Q4_K_M en disco; en memoria, aproximadamente 1-1,5 GB incluyendo overhead del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor ha medido sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, memoria unificada) con el backend HRX. También funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, iGPU con memoria unificada) e incluso en CPU.
- Opciones de despliegue: llama.cpp (backend HRX o Vulkan en el ecosistema 1bit), Ollama, y cualquier runtime compatible con GGUF. El repositorio incluye el comando `1bit serve -m OLMo-2-0425-1B-Instruct-Q4_K_M.gguf --device hrx`.
- Latencia y throughput estimados: 10.741 tok/s de prefill y 210 tok/s de generación medidos en Strix Halo con HRX; en Vulkan se midieron 7.652 tok/s de prefill y 215 tok/s de generación (backend posteriormente retirado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OLMo-2-0425-1B-Instruct (este repo, Q4_K_M) | ~1,48B | No disponible | Apache 2.0 | GGUF | Mirror de AllenAI con mediciones KLD y throughput en Strix Halo |
| allenai/OLMo-2-0425-1B-Instruct-GGUF (oficial) | ~1,48B | No disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Fuente original; incluye F16 y cuantizaciones superiores recomendadas por el autor del mirror |
| SmolLM (familia mencionada por el autor) | No disponible | No disponible | No disponible | GGUF | Familia comparable de modelos pequeños; datos concretos no disponibles en la información proporcionada |
| MiniCPM (familia mencionada por el autor) | No disponible | No disponible | No disponible | GGUF | Familia comparable de modelos pequeños; datos concretos no disponibles en la información proporcionada |

## Limitaciones y advertencias

- Calidad de cuantización insuficiente según el propio autor: Q4_K_M obtiene 87,1 % de coincidencia top-1 frente al F16, por debajo del umbral del 95 % que el autor considera aceptable; recomienda Q8_0 o superior para uso sensible a la calidad.
- Tamaño reducido (~1,5B parámetros): capacidad limitada de razonamiento complejo, matemáticas avanzadas y conocimiento factual; mayor propensión a alucinaciones que modelos de mayor escala.
- Longitud de contexto no documentada en la información disponible; no debe asumirse una ventana amplia para tareas de contexto largo.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado con datos web, es esperable que herede sesgos del corpus, pero no se documentan análisis específicos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el repositorio es un mirror no oficial, por lo que conviene verificar la integridad de los bytes frente al repositorio oficial de AllenAI antes de usarlo en producción.
- El repositorio no declara pipeline ni idiomas en los metadatos del Hub, lo que dificulta la integración automática con herramientas que dependen de esos campos.
- Las mediciones de rendimiento provienen de una única configuración de hardware (Strix Halo) y de una ejecución concreta; no deben extrapolarse sin validación en el hardware objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/OLMo-2-0425-1B-Instruct-GGUF
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Repositorio GGUF oficial de AllenAI: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
