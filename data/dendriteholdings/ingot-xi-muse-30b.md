# dendriteholdings/Ingot-XI-Muse-30B

## Resumen
Ingot-XI-Muse-30B es un mirror público de un modelo cuantizado en formato GGUF publicado por dendriteholdings, derivado de `meta-models/Muse-Glimmer-1.5-30B` mediante el proceso de cuantización competitiva de Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo maestro fijo y el validador selecciona la copia más cercana al original. El modelo cuenta con 27.854.794.240 parámetros según los metadatos del Hub y un tamaño de repositorio de 10,8 GB, lo que corresponde a un empaquetado de precisión reducida respecto al maestro en BF16.

Su relevancia reside en que documenta una metodología de cuantización evaluada objetivamente: la fidelidad al maestro se mide mediante la divergencia KL (teacher ‖ modelo) por token de respuesta sobre las distribuciones de siguiente token, ponderada por dominio. El modelo ganador obtuvo un KL de 0,01615 frente al 0,01674 del modelo anterior que superó en la misma evaluación. No se han publicado datos sobre licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no disponible; empaquetado de ~10,8 GB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-XI-Muse-30B.gguf`) |

## Arquitectura y entrenamiento
No se dispone de detalles sobre la arquitectura del modelo base `meta-models/Muse-Glimmer-1.5-30B`: la model card no describe si se trata de un transformer denso, un MoE o una arquitectura híbrida. Tampoco se documentan datos de entrenamiento, composición del dataset ni fases de RLHF o DPO.

Lo que sí se especifica es el proceso de cuantización: el modelo es el peso subido byte a byte por el minero con hotkey `5DejUDwQea93WY67FW5vkwo3i7QPg7UYNdMXQmeD7TSqbp3V` (uid 202), premiado a partir de la sumisión `23b97218-1811-4fc8-b1cf-edeebe07db00` en la subred Ingot de Bittensor. La evaluación compara las distribuciones de siguiente token del modelo cuantizado contra el maestro en BF16 sobre los tokens de respuesta de cada dominio, con KL de 0,01615 frente a 0,01674 del "king" anterior. El GGUF tiene el diseño y el tokenizador de `dendriteholdings/Ingot-genesis-Muse-30B-11GB` y requiere el fork de llama.cpp de Dendrite (basado en el fork de PrismML) en el commit `40e2018`, por lo que no se ejecuta con llama.cpp estándar.

## Capacidades
- Generación de texto conversacional, según el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Compatibilidad con endpoints, según la etiqueta `endpoints_compatible` del Hub.
- Tool calling, function calling, razonamiento multi-paso, visión, audio y modo de razonamiento extendido: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades de agente: no disponibles.

## Casos de uso
- Reproducción de la evaluación de Ingot: usar el modelo y el maestro en BF16 para recalcular la divergencia KL por token de respuesta y verificar el resultado reportado (0,01615) con el mismo harness y el commit `40e2018`.
- Servidor compatible con la API de OpenAI: desplegar `llama-server -m Ingot-XI-Muse-30B.gguf -ngl 99 -fa on --jinja` y exponer una interfaz conversacional para cargas de texto generales.
- Estudio de métodos de cuantización: servir como peso de referencia ganador para comparar técnicas de cuantización alternativas midiendo KL frente al maestro, en lugar de depender de métricas agregadas poco informativas.
- Investigación sobre subredes de Bittensor: analizar el pipeline de minería y validación de Ingot con un artefacto trazable desde la sumisión hasta el peso final.
- Despliegue en entornos con memoria restringida: el empaquetado de 10,8 GB permite ejecutar un modelo de 27,85 mil millones de parámetros en GPUs de consumo, aunque con dependencia del fork de llama.cpp.
- Base para ajuste fino ligero o para destilación posterior a cuantización: sirve como punto de partida si se dispone de una licencia que lo permita (no verificada en la información disponible).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación publicado es la divergencia KL frente al maestro en BF16:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ Ingot-XI-Muse-30B), evaluación ganadora | 0,01615 |
| KL(teacher ‖ king anterior), misma evaluación | 0,01674 |

## Requisitos de hardware
- VRAM estimada: aproximadamente 11 GB para el GGUF de 10,8 GB más la memoria de contexto y de caché KV; la cuantización concreta y la longitud de contexto no están disponibles.
- GPU recomendadas: el comando de la model card usa `-ngl 99` y `-fa on` con `GGML_CUDA=ON`, lo que apunta a descargar todas las capas en GPU; no se indican modelos concretos de GPU.
- GPU de consumo: por tamaño del fichero, podría caber en tarjetas de 16 GB o 24 GB (RTX 4060 Ti 16 GB, RTX 4090) siempre que la memoria de contexto no exceda el margen disponible.
- Opciones de despliegue: exclusivamente el fork de `DendriteLabs/llama.cpp` en el commit `40e2018879d328e41cb0695ecaa862755172612c`; no funciona con llama.cpp estándar. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XI-Muse-30B | 27.854.794.240 | no disponible | KL 0,01615 frente al maestro | no disponible | GGUF en Hugging Face; requiere fork de llama.cpp |
| Ingot-genesis-Muse-30B-11GB | no disponible | no disponible | no disponible | no disponible | GGUF compatible; referencia para el diseño y tokenizador |
| `meta-models/Muse-Glimmer-1.5-30B` | no disponible | no disponible | maestro BF16 de referencia | no disponible | modelo base del proceso de cuantización |

No se dispone de otros modelos comparables de la misma categoría (cuantizaciones evaluadas por fidelidad a un maestro) en la información proporcionada.

## Limitaciones y advertencias
- Licencia no declarada: no se puede confirmar si se permite uso comercial, por lo que conviene verificar el régimen del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de usarlo en producción.
- No funciona con llama.cpp estándar: requiere el fork de Dendrite en el commit exacto `40e2018`; versiones posteriores o anteriores pueden no ser compatibles.
- Contexto e idiomas desconocidos: no se documentan longitud de ventana ni cobertura lingüística, lo que impide garantizar comportamiento fuera de la configuración evaluada.
- Riesgo de alucinación y sesgos: no evaluados ni documentados; el proceso de Ingot solo mide fidelidad al maestro, de modo que el cuantizado hereda los sesgos y errores del modelo base.
- Repositorio recién creado (0 descargas, 1 like): el peso proviene de un minero y no de un proceso oficial de publicación del autor del modelo base.
- La métrica KL no sustituye benchmarks de tareas: un KL bajo no garantiza rendimiento equivalente en razonamiento, código o matemáticas.

## Enlaces
- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XI-Muse-30B
- Modelo de referencia de diseño y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Fork de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
