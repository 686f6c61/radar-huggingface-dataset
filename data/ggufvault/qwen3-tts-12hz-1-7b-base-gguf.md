# ggufvault/Qwen3-TTS-12Hz-1.7B-Base-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-Base es un modelo de síntesis de voz (text-to-speech) desarrollado por Qwen (Alibaba) y publicado en Hugging Face bajo el identificador `Qwen/Qwen3-TTS-12Hz-1.7B-Base`. El repositorio analizado, `ggufvault/Qwen3-TTS-12Hz-1.7B-Base-GGUF`, es una conversión cuantizada a formato GGUF realizada por el usuario ggufvault empleando `llama.cpp`, pensada para ejecución local en entornos como Ollama, LM Studio, Jan o llama.cpp. El pipeline declarado en la ficha del Hub es `text-generation`, aunque el modelo subyacente es de texto a voz.

La versión cuantizada conserva el modelo base con aproximadamente 1.933 millones de parámetros (el Hub reporta 1.733.157.888 parámetros totales en los metadatos) y se ofrece en cuatro cuantizaciones estáticas K-Quant: `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`. La licencia es Apache 2.0, lo que permite uso comercial, y el repositorio ocupa 6,0 GB. La relevancia actual reside en que permite desplegar un sistema TTS de calidad usando hardware de consumo, sin depender de servicios en la nube.

No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los requisitos exactos de hardware en el material proporcionado; estos datos se marcan como no disponibles en las secciones correspondientes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (`qwen3_tts`) |
| Parametros totales | 1.933 millones (metadatos del Hub: 1.733.157.888) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3TTSForConditionalGeneration`, identificada en el repo como `qwen3_tts`. No se detalla en la información disponible si emplea transformer estándar, híbrido u otra variante, ni el número de capas, cabezas de atención ni dimensiones ocultas. Se trata de un modelo de texto a voz con una frecuencia de muestreo nominal de 12 Hz (según el nombre del modelo), lo que lo distingue de la variante de 25 Hz de la misma familia y sugiere un diseño optimizado para síntesis más eficiente en cómputo.

Respecto al entrenamiento, no hay información sobre el número de tokens, la composición del conjunto de datos ni si se aplicó RLHF o DPO. La conversión a GGUF se realizó con cuantización K-Quant estática mediante `llama.cpp`, calibrada con el corpus `bartowski_v6` (mezcla de chat, tool calling, código y chain-of-thought) que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los valores por defecto de generación indicados en `generation_config.json` del modelo fuente son `temperature=0.9`, `top_p=1.0`, `top_k=50` y `repetition_penalty=1.05`.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) con 12 Hz de frecuencia nominal.
- Conversión a GGUF compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Ejecución local sin conexión a servicios externos.
- Cuantizaciones estáticas K-Quant (Q8_0 a Q4_K_M) con degradación controlada de calidad.
- Compatibilidad con el pipeline `transformers` del Hub y con `endpoints_compatible`.
- Soporte de tool calling y agentes: no consta en la información disponible; el calibrado del cuantizador incluye corpus de tool calling, pero no se confirma que el modelo TTS lo utilice.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio de entrada o thinking mode: no disponible.

## Casos de uso

- Narración de artículos o documentos en local: el modelo puede convertir texto a voz sin depender de APIs externas, integrándose en pipelines editoriales mediante llama.cpp o Ollama y exportando audio para podcasts o audiolibros.
- Asistentes por voz para aplicaciones de escritorio: al ejecutarse en hardware de consumo, permite añadir salida de voz a asistentes locales sin latencia de red ni coste por token.
- Sistemas de megafonía o avisos automatizados en entornos industriales o de domótica: la conversión GGUF y la licencia Apache 2.0 permiten desplegar en dispositivos con GPU modestas o incluso CPU.
- Pruebas de investigación en síntesis de voz: el modelo base de 1.7B sirve como referencia para experimentos de prosodia, velocidad y calidad de habla en condiciones controladas.
- Generación de voz para prototipos de videojuegos o experiencias interactivas: la cuantización Q4_K_M reduce el peso del modelo, facilitando su distribución junto al juego.
- Integración en flujos de accesibilidad: lectura automática de contenido en aplicaciones para personas con discapacidad visual, desplegable en local por motivos de privacidad.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece cuatro niveles (Q8_0 a Q4_K_M) para medir el impacto de la compresión en calidad de audio y en velocidad de inferencia.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles provienen del modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` y corresponden a métricas de consistencia de contenido (Content Consistency) sobre SEED test-zh y test-en. No hay datos de rendimiento específicos de la versión cuantizada GGUF.

| Modelo | SEED test-zh | SEED test-en |
|---|---|---|
| Seed-TTS | 1.12 | 2.25 |
| MaskGCT | 2.27 | 2.62 |
| E2 TTS | 1.97 | 2.19 |
| F5-TTS | 1.56 | 1.83 |
| Spark TTS | 1.20 | 1.98 |
| Llasa-8B | 1.59 | 2.97 |
| KALL-E | 0.96 | 1.94 |
| FireRedTTS 2 | 1.14 | 1.95 |
| CosyVoice 3 | 0.71 | 1.45 |
| MiniMax-Speech | 0.83 | 1.65 |
| Qwen3-TTS-25Hz-0.6B-Base | 1.18 | 1.64 |
| Qwen3-TTS-25Hz-1.7B-Base | 1.10 | 1.49 |
| Qwen3-TTS-12Hz-0.6B-Base | 0.92 | 1.32 |

La tabla de la model card queda truncada tras la fila de `Qwen3-TTS-12Hz-0.6B-Base`, por lo que el valor de `Qwen3-TTS-12Hz-1.7B-Base` no está disponible en el material proporcionado. No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni de calidad de audio perceptiva para esta versión GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general, un modelo de 1.7B en Q8_0 ocupa aproximadamente 1,8 GB de pesos, en Q4_K_M aproximadamente 1,0 GB, más el overhead de contexto y activaciones.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 4 GB o más de VRAM en cuantizaciones Q4_K_M o Q5_K_M, aunque no hay confirmación en la documentación del repositorio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y compatible con el pipeline `transformers`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base (GGUF, este repo) | 1.933M | no disponible | Apache 2.0 | GGUF en Hub | Cuantizado por ggufvault |
| Qwen3-TTS-12Hz-0.6B-Base | 0.6B | no disponible | Apache 2.0 | Hub | Misma familia, menor tamaño; SEED test-zh 0.92, test-en 1.32 |
| Qwen3-TTS-25Hz-1.7B-Base | 1.7B | no disponible | Apache 2.0 | Hub | Variante de 25 Hz; SEED test-zh 1.10, test-en 1.49 |
| CosyVoice 3 | no disponible | no disponible | no disponible | Paper | SEED test-zh 0.71, test-en 1.45 |
| F5-TTS | no disponible | no disponible | no disponible | Paper | SEED test-zh 1.56, test-en 1.83 |

Los valores de SEED de CosyVoice 3 y F5-TTS proceden de la tabla de benchmarks del modelo base y corresponden a materiales de los respectivos papers citados en la model card.

## Limitaciones y advertencias

- Alucinación y artefactos de síntesis: no hay información específica sobre la tasa de errores de pronunciación o artefactos en esta versión cuantizada; las cuantizaciones Q4_K_M y Q5_K_M pueden introducir degradación de calidad respecto al modelo base en fp16/bf16.
- Sesgos conocidos: no se documentan en la información disponible; el modelo TTS hereda los sesgos de los datos de entrenamiento del modelo base, que no se detallan.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar la licencia del modelo base original por si hubiera condiciones adicionales.
- Caveat de producción: el tag `text-generation` en el pipeline del Hub puede no reflejar correctamente la tarea real (text-to-speech); los desarrolladores deben verificar la compatibilidad de la integración con `transformers` o con llama.cpp para TTS.
- Calibración del cuantizador: el corpus `bartowski_v6` está orientado a chat, tool calling y código, no específicamente a audio/TTS, lo que podría no ser óptimo para este dominio.
- La model card está truncada y faltan datos clave (contexto, idiomas, hardware, benchmarks de la variante 1.7B 12Hz).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Repositorio de cuantizaciones IQ: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-Base-i1-GGUF
- Autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de arquitectura (model card): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/overview.png
