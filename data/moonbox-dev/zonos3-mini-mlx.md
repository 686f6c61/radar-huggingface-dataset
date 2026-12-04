# moonbox-dev/ZONOS3-Mini-MLX

## Resumen

ZONOS3-Mini-MLX es una conversión al framework MLX del modelo de síntesis de voz ZONOS3-Mini, desarrollado originalmente por Zyphra y adaptado por Moonbox para su ejecución nativa en Apple Silicon. Se trata de un modelo text-to-speech con capacidad de clonación de voz y soporte multilingüe, distribuido en cinco precisiones (bf16, fp16, 8bit, 6bit y 4bit) que permiten ajustar el equilibrio entre calidad de audio y consumo de memoria en equipos Mac con chip de la familia M.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y local para generación de voz sin depender de servicios en la nube, con un pipeline completo que incluye codec de audio, modelo de lenguaje y encoder de hablante. El repositorio ocupa 6,4 GB en total y cada precisión se distribuye como carpeta independiente con sus propios pesos y configuración.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) según las etiquetas del repositorio, aunque la model card no detalla el número de parámetros totales ni activos. La licencia Apache 2.0 facilita su uso comercial, y las mediciones incluidas en la model card permiten evaluar la fidelidad de cada cuantización respecto al modelo original en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según etiquetas del repositorio; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp16, 8bit, 6bit, 4bit |
| Idiomas soportados | no disponible (etiqueta "multilingual" sin listado concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con config.json, tokenizer.json y mlx_model.py por carpeta |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de la etiqueta "mixture-of-experts" y su naturaleza text-to-speech. El pipeline se compone de tres artefactos empaquetados por precisión: un codec de audio (452,3 MB en todas las precisiones, mismo hash sha256), un modelo de lenguaje (lm.safetensors, cuyo tamaño varía según la cuantización: 1,77 GB en bf16/fp16, 989,8 MB en 8bit, 781,1 MB en 6bit) y un encoder de hablante (45,4 MB, idéntico en todas las versiones). El tokenizer y el código del modelo (mlx_model.py) se mantienen constantes entre precisiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco documenta innovaciones técnicas específicas como decodificación especulativa o atención lineal. La conversión a MLX preserva el pipeline original de Zyphra y solo sustituye los componentes indicados, según se afirma en el README.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto de entrada.
- Clonación de voz mediante encoder de hablante dedicado (speaker.safetensors).
- Soporte multilingüe según la etiqueta del repositorio, aunque sin listado explícito de idiomas.
- Generación de audio con codec propio integrado en el pipeline.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- Cinco niveles de cuantización que permiten ajustar calidad y memoria.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Generación de audiolibros y contenido narrado en local: el modelo permite sintetizar voz de forma offline en un Mac, con la precisión bf16 para máxima fidelidad o 8bit para reducir memoria a 2,2 GB de pico.
- Clonación de voz para doblaje y localización: el encoder de hablante permite replicar un timbre concreto, útil en estudios pequeños que necesitan generar variantes de voz sin infraestructura cloud.
- Asistentes de voz embebidos en aplicaciones macOS: la integración con MLX facilita incluir TTS en apps nativas de Apple Silicon con latencia RTF de 0,26-0,32 según precisión.
- Prototipado rápido de interfaces conversacionales: desarrolladores que necesitan validar flujos de voz en local antes de escalar a producción pueden usar la versión 6bit con 2,1 GB de pico.
- Accesibilidad: generación de voz para lectores de pantalla o aplicaciones de asistencia personal en equipos Mac sin conexión.
- Investigación en síntesis de voz: la disponibilidad de cinco precisiones con métricas comparadas (WER, CER, similitud de hablante, DNSMOS) permite estudiar el impacto de la cuantización en calidad de audio.
- Generación de contenido para podcasts o demos: la versión fp16 ofrece RTF 0,26, la más rápida del conjunto, adecuada para producción de audio en lotes pequeños.

## Benchmarks y rendimiento

La model card incluye métricas comparativas entre cada precisión MLX y el modelo original en PyTorch. Se presentan a continuación los valores reportados (formato: valor MLX / valor original cuando se indica).

| Precision | WER | CER | Similitud hablante | DNSMOS | RTF | Pico memoria |
|---|---|---|---|---|---|---|
| bf16 | 0,0 % / 0,0 % | 0,0 % / 0,65 % | 0,961 / 0,961 | 3,33 / 3,28 | 0,31 | 3,2 GB |
| fp16 | 0,0 % | 0,0 % | 0,963 / 0,959 | 3,32 / 3,34 | 0,26 | 3,2 GB |
| 8bit | 0,0 % | 0,0 % | 0,969 / 0,959 | 3,27 / 3,38 | 0,27 | 2,2 GB |
| 6bit | 0,0 % | 0,0 % | 0,960 / 0,960 | 3,10 / 3,30 | 0,32 | 2,1 GB |
| 4bit | 1,8 % | 10,4 % | 0,955 / 0,957 | 3,03 / 3,08 | 0,27 | 2,0 GB |

La model card marca la versión 4bit como experimental y por debajo del umbral de calidad aceptable. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es de síntesis de voz, no de lenguaje.

## Requisitos de hardware

- VRAM/pico de memoria: 3,2 GB en bf16 y fp16; 2,2 GB en 8bit; 2,1 GB en 6bit; 2,0 GB en 4bit (datos de la model card).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en equipos consumer Apple: cualquier Mac con al menos 8 GB de memoria unificada puede ejecutar las versiones 6bit y 8bit; bf16 y fp16 requieren idealmente 16 GB.
- Opciones de despliegue: MLX (librería nativa); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF entre 0,26 (fp16) y 0,32 (6bit), lo que indica generación más rápida que tiempo real en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otros sistemas TTS como XTTS, Bark, StyleTTS2 o Piper, ni datos de parámetros del modelo base que permitan establecer una comparación cuantitativa. Se indica "no disponible".

## Limitaciones y advertencias

- La versión 4bit está marcada como experimental y por debajo del umbral de calidad: WER 1,8 % y CER 10,4 %, con degradación notable frente al resto.
- No se documentan los idiomas concretos soportados pese a la etiqueta "multilingual"; el rendimiento por idioma es desconocido.
- No se dispone de información sobre sesgos en la voz generada (género, acento, edad) ni sobre el dataset de entrenamiento.
- Riesgo de alucinación en la pronunciación o en la prosodia no cuantificado en la model card.
- La clonación de voz plantea riesgos éticos y legales (suplantación, deepfakes); la licencia Apache 2.0 no exime del cumplimiento de normativa sobre voz y datos personales.
- Solo se documenta ejecución en Apple Silicon vía MLX; no hay soporte verificado para otras plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- El tamaño del repo (6,4 GB) incluye las cinco precisiones; el usuario debe descargar solo la carpeta necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/ZONOS3-Mini-MLX
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Paper referenciado en etiquetas: arxiv:2611.16525 (no verificable en la información proporcionada)
- No se han encontrado otros enlaces (blogs, repos, demos) en la información disponible.
