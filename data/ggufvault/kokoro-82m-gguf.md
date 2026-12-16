# ggufvault/Kokoro-82M-GGUF

## Resumen

Kokoro-82M-GGUF es la versión cuantizada en formato GGUF del modelo Kokoro-82M de hexgrad, una línea de modelos de síntesis de voz (text-to-speech) derivada de la arquitectura StyleTTS2. El repositorio, mantenido por ggufvault, ofrece cuatro cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base declara 82 millones de parámetros (los metadatos del Hub registran 5.815.552 tensores de pesos en el repo cuantizado) y está orientado a la generación de voz en inglés. Su relevancia actual radica en que permite ejecutar TTS neuronal de forma local en hardware muy modesto, con requisitos de memoria del orden de 0,6 GB de VRAM/RAM según la model card, lo que lo hace apto para portátiles, Raspberry Pi o entornos sin GPU dedicada.

La ficha se basa exclusivamente en la información del repositorio y de la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de StyleTTS2; el pipeline declarado en el Hub es text-generation, aunque la tarea real es text-to-speech) |
| Parámetros totales | 82M (según nombre del modelo base); 5.815.552 parámetros de pesos registrados en metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos de ejecución usan `-c 8192`, pero no se especifica contexto nativo) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); el modelo base usa pesos originales no especificados |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M pertenece a la familia de modelos TTS derivados de StyleTTS2 (la model card cita yl4579/StyleTTS2-LJSpeech como linaje upstream). Se trata, por tanto, de un modelo de síntesis de voz y no de un modelo de lenguaje generativo, pese a que el Hub lo etiqueta con el pipeline `text-generation` y la etiqueta `feature-extraction`.

La cuantización se realizó con llama.cpp mediante conversión K-Quant estática. La model card indica que se usó un corpus de calibración denominado `audio_speech_probes` (compuesto por "Speech Prosody + Codec Dialogue + Anchor"), con los parámetros `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibración. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Conversión a GGUF con cuantizaciones K-Quant para ejecución local en CPU y GPU.
- Compatibilidad con runtimes llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Soporte de offload completo a GPU (`-ngl 99`) y Flash Attention (`-fa auto`) en los runtimes que lo permitan.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- **Lectura de artículos y documentos en local**: el modelo puede convertir texto en voz en un portátil sin GPU, ya que el archivo Q8_0 ocupa 0,01 GB y requiere unos 0,6 GB de VRAM/RAM según la model card, lo que permite integrarlo en lectores de RSS o pipelines de accesibilidad.
- **Asistentes de voz offline para domótica**: al ejecutarse vía Ollama o llama.cpp sin conexión, es adecuado para dispositivos tipo Raspberry Pi o mini-PC que necesitan respuestas habladas en inglés con baja huella de memoria.
- **Generación de audiolibros o podcasts automatizados**: la cuantización Q4_K_M (~4,85 bpw) ofrece el mejor equilibrio velocidad/calidad para procesar lotes largos de texto en CPU con AVX2/AVX512.
- **Pruebas de integración en pipelines de CI/CD**: el tamaño reducido del GGUF permite incluirlo en contenedores de test para validar flujos de TTS sin depender de APIs externas.
- **Prototipado de interfaces conversacionales**: combinado con un LLM local en Ollama, el modelo puede actuar como capa de salida de voz en demos de asistentes, aprovechando la compatibilidad con la API OpenAI de `llama-server`.
- **Evaluación de cuantizaciones**: el repositorio ofrece cuatro niveles (Q8_0 a Q4_K_M) que permiten medir el impacto de la cuantización en calidad de voz en un mismo entorno, útil para investigadores que comparan K-Quants frente a I-Quants.
- **Accesibilidad web**: integrado en un servidor local (`llama-server --port 8080`), puede servir texto-a-voz para usuarios con discapacidad visual en entornos restringidos sin salida a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, latencia) ni comparativas numéricas con otros modelos TTS.

## Requisitos de hardware

- **VRAM/RAM estimada**: ~0,6 GB para Q8_0 y Q6_K según la model card; para Q5_K_M y Q4_K_M no se indica cifra, aunque por tamaño de archivo (0,01 GB en Q8_0/Q6_K) el requisito será igual o inferior.
- **GPU recomendadas**: no se especifican modelos concretos; la model card menciona compatibilidad con Metal (Apple), CUDA (NVIDIA), Vulkan, rocBLAS (AMD) y CPU con AVX2/AVX512.
- **Consumer GPU**: cabe en cualquier GPU con al menos ~1 GB de VRAM libre, incluidas iGPU y GPUs de gama baja; también funciona en CPU pura.
- **Opciones de despliegue**: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- **Latencia y throughput**: no disponibles. La model card recomienda Q4_K_M como "daily driver" por equilibrio velocidad/calidad, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kokoro-82M-GGUF (este repo) | 82M | No disponible | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Cuantización de Kokoro-82M para ejecución local |
| hexgrad/Kokoro-82M (base) | 82M | No disponible | Apache 2.0 | Pesos originales (no especificado) | Modelo upstream sin cuantizar |
| yl4579/StyleTTS2-LJSpeech | No disponible | No disponible | No disponible | No disponible | Linaje arquitectónico citado en la model card |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- **Idioma**: solo inglés; no hay soporte multilingüe documentado.
- **Etiquetado del Hub inconsistente**: el repositorio declara `pipeline: text-generation` y la etiqueta `feature-extraction`, pero la tarea real es text-to-speech. Los consumidores que esperen un LLM encontrarán un modelo TTS.
- **Calidad de cuantización**: las cuantizaciones Q4_K_M y Q5_K_M no tienen tamaño de archivo ni métricas publicadas; la afirmación de "near-perfect reasoning & coding retention" en la model card es genérica y no aplica a un modelo TTS.
- **Riesgo de alucinación**: no aplica en el sentido de LLM, pero no hay evaluación publicada de fidelidad prosódica ni de inteligibilidad tras la cuantización.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del linaje StyleTTS2-LJSpeech, no detallada en el repositorio.
- **Sesgos**: no se documentan sesgos de voz, acento o género; el dataset de calibración (`audio_speech_probes`) no está descrito en detalle.
- **Soporte del mantenedor**: el repositorio tiene 242 descargas y 0 likes, con fecha de creación en diciembre de 2026; es un proyecto de cuantización de terceros, no oficial de hexgrad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Kokoro-82M-GGUF
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Linaje upstream: https://huggingface.co/yl4579/StyleTTS2-LJSpeech
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
