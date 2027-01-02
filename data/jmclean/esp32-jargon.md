# jmclean/esp32-jargon

## Resumen

ESP32 Jargon es un modelo de lenguaje de 10 millones de parámetros (5 millones en su núcleo) desarrollado por Justin McLean (jmclean) que reescribe una frase cotidiana en inglés como si fuera un post motivacional de LinkedIn, cargado de jerga corporativa y autobombo. El modelo está diseñado para ejecutarse íntegramente en un microcontrolador ESP32-S3 (concretamente en una placa M5Stack CoreS3 SE con 8 MB de PSRAM), con pesos cuantizados a 4 bits que ocupan 5,2 MB y una velocidad de unos 2,2 tokens por segundo.

La relevancia de este proyecto es fundamentalmente didáctica y experimental: demuestra que es posible entrenar y desplegar un transformer decoder-only completo dentro de un microcontrolador de gama baja, usando embeddings por capa y cuantización consciente durante el fine-tuning. No pretende competir en calidad de texto, sino servir como ejemplo reproducible de IA en el extremo (*edge AI*) y como juguete para demos y aprendizaje.

El modelo es monolingüe (inglés), tiene una ventana de contexto de 256 tokens y se distribuye bajo licencia MIT, con código de inferencia disponible en un fork de `esp32-ai`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings por capa (*per-layer embeddings*) |
| Parámetros totales | 10 millones (5 millones en el núcleo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | 4 bits (cuantización consciente durante el fine-tuning) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `model.bin` (pesos 4-bit de 5,2 MB) + `tokenizer.json` (BPE a nivel de byte, 4.096 tokens) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con ancho 192, 6 cabezas de atención, feed-forward SwiGLU de ancho 700, posiciones RoPE y embeddings por capa de ancho 128. El vocabulario tiene 4.096 tokens y proviene de un tokenizador BPE a nivel de byte aprendido sobre FineWeb y los pares de entrenamiento. La longitud de contexto es de 256 tokens y el objetivo de entrenamiento es entropía cruzada de predicción del siguiente token.

El entrenamiento se realizó desde pesos aleatorios en dos fases: primero 20.000 pasos sobre 164 millones de tokens de páginas web de FineWeb (batch 32 × 256 tokens, AdamW, learning rate 1e-3 con 200 pasos de warmup, unas 3,5 horas en un Apple M3), y después un fine-tuning de 2.000 pasos sobre 24.971 pares de frase llana y su versión *jargon*, cubriendo 106 temas cotidianos, generados por Claude (batch 16 × 256, learning rate 3e-4 con 100 pasos de warmup, unos 11 minutos). Los últimos 300 pasos del fine-tuning son de cuantización consciente: la propagación hacia delante y hacia atrás usa los pesos redondeados a 4 bits tal y como los tiene el dispositivo, mientras las actualizaciones se aplican a los pesos en precisión completa.

## Capacidades

- Generación de texto en inglés a partir de una línea con el formato `Plain: <línea>` seguido de `Jargon:` en la línea siguiente, produciendo un post que termina en salto de línea o en el token de fin de texto.
- Reescritura estilística con tono corporativo, motivacional y grandilocuente (el objetivo explícito del modelo).
- Ejecución completamente local en microcontrolador ESP32-S3 sin conexión a red ni servidor.
- Inferencia cuantizada a 4 bits con embeddings por capa para ajustarse a la memoria disponible.
- No dispone de tool calling, razonamiento multi-paso, capacidades multimodales, audio ni modo de razonamiento explícito.
- No dispone de capacidades multilingües: solo inglés.

## Casos de uso

- Demostración educativa de IA en microcontroladores: el modelo permite mostrar en una placa M5Stack CoreS3 SE un ciclo completo de entrada, inferencia transformar a 4 bits y salida en pantalla, útil en talleres, aulas y charlas sobre *edge AI*.
- Prueba de concepto de transformers en recursos restringidos: sirve para validar técnicas como embeddings por capa y cuantización consciente sobre hardware con 8 MB de PSRAM, como referencia para quienes diseñan modelos de bolsillo.
- Generación de texto humorístico y de broma: el resultado exagerado encaja en demos interactivas, juegos de fiesta o aplicaciones donde el objetivo es reírse del tono corporativo, no informar.
- Prototipado de pipelines de fine-tuning pequeños: los pares de entrenamiento (24.971) y la receta de dos fases sobre FineWeb constituyen una plantilla reproducible para experimentos de ajuste de dominio con modelos de 10 M de parámetros.
- Aplicación de escritorio o navegador sin GPU: el demo en Hugging Face Spaces y el código de inferencia permiten probar el modelo en CPU o en un navegador, útil para evaluación rápida antes de flashear el dispositivo.
- Investigación sobre cuantización 4-bit: el modelo permite comparar cualitativamente el efecto de la cuantización consciente durante el fine-tuning frente a técnicas alternativas en un caso controlado y de tamaño reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de evaluación facilitados son las pérdidas en conjuntos apartados:

| Conjunto | Pérdida | Perplejidad |
|---|---|---|
| Pares de fine-tuning (held-out) | 2,31 | 10,1 |
| FineWeb (antes del fine-tuning) | 3,62 | 37,4 |

Rendimiento medido en el dispositivo ESP32-S3 (M5Stack CoreS3 SE): aproximadamente 2,2 tokens por segundo, unos 5 segundos para leer la línea de entrada y entre 15 y 19 segundos para generar un post completo.

## Requisitos de hardware

- VRAM o memoria: 5,2 MB de pesos en 4 bits; el dispositivo objetivo cuenta con 8 MB de PSRAM.
- GPU recomendadas: no aplica para el despliegue previsto; el entrenamiento se realizó en un Apple M3 (PyTorch con MPS).
- Cabe en hardware de gama extremadamente baja: ESP32-S3 con 8 MB de PSRAM. También puede ejecutarse en CPU de un PC o en un navegador mediante el demo público.
- Opciones de despliegue: el código de inferencia del fork `justinmclean/esp32-ai` sobre el framework `esp32-ai`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 2,2 tokens por segundo en el ESP32-S3, con 15-19 segundos por post generado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de 10 millones de parámetros especializados en reescritura de jerga corporativa ni de otros modelos públicas con despliegue nativo en ESP32-S3 en la información proporcionada. Por tanto, la comparativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Los posts generados son deliberadamente exagerados y a menudo carecen de sentido; no deben usarse para publicaciones reales ni para ningún contenido que requiera precisión.
- El modelo se entrenó con líneas de hasta unos 90 caracteres; entradas más largas quedan fuera de la distribución vista.
- Ventana de contexto muy corta (256 tokens), lo que limita la coherencia a nivel de frase y dificulta interacciones multi-turno.
- Sesgos conocidos: no disponibles de forma explícita; el autor indica que los pares de entrenamiento fueron filtrados para evitar blasfemias, crueldad, personas reales, empresas, marcas o política, pero no hay un análisis de sesgos documentado.
- Riesgo de alucinación alto por el tamaño reducido del modelo y por el objetivo estilístico del fine-tuning.
- Licencia MIT, que permite uso comercial sin restricciones, aunque el modelo no está pensado para usos productivos.
- Para obtener resultados razonables se recomienda usar los ajustes del dispositivo: temperatura 0,5, top-k 40, min-p 0,1, con penalizaciones específicas sobre repeticiones de dos tokens, frases comodín (« for the opportunity», « the opportunity to lead», « I have successfully», « who believed», « Sometimes the most powerful»), primer token del post anterior y primeros tokens de las palabras de la línea.
- El tokenizador BPE a nivel de byte y el repositorio de pesos son muy pequeños; no hay garantías de reproducibilidad ni métricas estándar publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jmclean/esp32-jargon
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/jmclean/esp32-jargon-demo
- Repositorio de código del modelo: https://github.com/justinmclean/esp32-jargon
- Código de inferencia: https://github.com/justinmclean/esp32-ai
- Fork original de inferencia: https://github.com/slvDev/esp32-ai
- Dataset citado en el entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
