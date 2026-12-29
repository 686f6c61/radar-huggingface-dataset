# ggufvault/Qwen3-TTS-12Hz-1.7B-Base-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF de Qwen3-TTS-12Hz-1.7B-Base, la variante de 1,7B de la familia de modelos text-to-speech de Qwen con representaciones acústicas a 12 Hz. Los archivos han sido generados por ggufvault con llama.cpp aplicando cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) con protección de tensores de salida y embeddings en Q8_0, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base pertenece a Qwen y se publica con licencia Apache 2.0. La cuantización reduce el peso de los 1,93B parámetros hasta repositorios de unos pocos gigabytes, lo que permite ejecutar síntesis de voz en GPU de consumo. La arquitectura declarada es Qwen3TTSForConditionalGeneration (qwen3_tts), aunque el pipeline etiquetado en el Hub es text-generation.

Es relevante ahora porque ofrece una alternativa estándar y reproducible de TTS en abierto, con benchmark de consistencia de contenido sobre SEED test-zh y test-en en el que la variante de 1,7B a 12 Hz obtiene 0,77 y 1,24, el mejor resultado de la familia Qwen3-TTS-12Hz publicada y competitivo con sistemas propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (qwen3_tts) |
| Parametros totales | 1.733.157.888 (metadatos del Hub); 1,93B segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

Datos adicionales: tamaño del repositorio 3,3 GB; autor de la cuantización ggufvault; modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base; configuración de generación recomendada temperature=0.9, top_p=1.0, top_k=50, repetition_penalty=1.05.

## Arquitectura y entrenamiento

El modelo base es un sistema text-to-speech de Qwen3 que combina un transformer lenguaje Qwen3 con una cabeza de generación condicional de tokens acústicos (Qwen3TTSForConditionalGeneration). La variante 12Hz opera con una tasa de tramas acústicas de 12 Hz, inferior a la variante 25Hz, lo que reduce la longitud de la secuencia generada y el coste computacional. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, ya que la información proporcionada no los incluye.

La cuantización se ha realizado con llama.cpp siguiendo el esquema iMatrix: cuantizaciones no lineales compactas (IQ4_NL, IQ4_XS e IQ3_M) calculadas con una matriz de importancia, manteniendo en Q8_0 los tensores de salida y los embeddings para preservar la fidelidad de la predicción acústica. El chat template es ChatML, con tokens de parada e inicio |im_end| y |im_start|.

## Capacidades

- Generación text-to-speech: convierte texto en representaciones acústicas y audio mediante la cabeza Qwen3TTS.
- Soporte de representaciones a 12 Hz, con menor número de tramas por segundo para inferencia más rápida.
- Modo base con configuración de generación determinista por defecto (temperature 0.9, top_p 1.0, top_k 50, repetition_penalty 1.05).
- Compatibilidad con llama.cpp, Ollama, LM Studio, Jan y Open WebUI para ejecución local.
- Pipeline etiquetado en el Hub como text-generation; el README no documenta capabilities adicionales como tool calling, agentes o visión.

## Casos de uso

- Generación de locuciones para podcasts y videos: el modelo convierte guiones de texto en audio a 12 Hz, lo que reduce la longitud de secuencia y permite síntesis más rápida en máquinas locales.
- Asistentes de voz embebidos en aplicaciones de escritorio: las cuantizaciones IQ4 e IQ3 caben en GPU de consumo, por lo que se puede integrar TTS local en clientes sin depender de una API externa.
- Audio-guías y accesibilidad: lectura automática de artículos o documentos largos en castellano, un contexto de texto largo traducido a audio por segmentos.
- Prototipado de voces sintéticas con el modo base: el modelo base sin fine-tuning permite experimentar con ingeniería de prompts y configuraciones de sampling antes de entrenar variantes.
- Evaluación de cuantizaciones en pipelines de investigación: el repositorio permite comparar IQ4_NL frente a IQ4_XS e IQ3_M respecto a las K-quants estándar para medir degradación acústica.
- Integración en servidores Ollama o llama.cpp: un endpoint local de TTS para herramientas de terceros (por ejemplo, Open WebUI) que consuman audio generado.
- Streaming de audio de baja latencia en aplicaciones interactivas: gracias a la menor tasa de tramas (12 Hz) y a cuantizaciones que reducen la memoria necesaria.

## Benchmarks y rendimiento

Se muestran los datos de consistencia de contenido (SEED, test-zh y test-en) copiados del modelo base antes de cuantización. No hay datos específicos de los archivos GGUF cuantizados.

| Modelo | test-zh | test-en |
|---|---|---|
| CosyVoice 3 | 0,71 | 1,45 |
| MiniMax-Speech | 0,83 | 1,65 |
| Qwen3-TTS-25Hz-0.6B-Base | 1,18 | 1,64 |
| Qwen3-TTS-25Hz-1.7B-Base | 1,10 | 1,49 |
| Qwen3-TTS-12Hz-0.6B-Base | 0,92 | 1,32 |
| Qwen3-TTS-12Hz-1.7B-Base | 0,77 | 1,24 |
| Seed-TTS | 1,12 | 2,25 |
| MaskGCT | 2,27 | 2,62 |
| E2 TTS | 1,97 | 2,19 |
| F5-TTS | 1,56 | 1,83 |
| Spark TTS | 1,20 | 1,98 |
| Llasa-8B | 1,59 | 2,97 |
| KALL-E | 0,96 | 1,94 |
| FireRedTTS 2 | 1,14 | 1,95 |

Métricas más bajas indican mejor consistencia de contenido. Qwen3-TTS-12Hz-1.7B-Base alcanza el mejor resultado en test-en (1,24) y el segundo mejor en test-zh (0,77), solo por detrás de CosyVoice 3.

## Requisitos de hardware

- VRAM estimada en cuantización: alrededor de 1,0–1,5 GB para IQ3_M/IQ4_XS/IQ4_NL, más memoria de contexto y estado acústico; el repo completo ocupa 3,3 GB.
- GPU recomendadas para 1,93B en GGUF: RTX 3060/4070/4090, L4, A10; cualquier GPU con más de 4 GB de VRAM es suficiente para las variantes IQ.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB y Apple Silicon con 8 GB o más.
- Despliegue: llama.cpp (binario llama-cli/servidor), Ollama (Modelfile desde GGUF), LM Studio, Jan y Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SEED test-zh / test-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base (este repo, GGUF) | 1,93B | no disponible | 0,77 / 1,24 | apache-2.0 | GGUF en HF |
| Qwen3-TTS-12Hz-0.6B-Base | ~0,6B | no disponible | 0,92 / 1,32 | no disponible en ficha | HF |
| Qwen3-TTS-25Hz-1.7B-Base | ~1,7B | no disponible | 1,10 / 1,49 | no disponible en ficha | HF |
| CosyVoice 3 | no disponible | no disponible | 0,71 / 1,45 | no disponible | paper |
| MiniMax-Speech | no disponible | no disponible | 0,83 / 1,65 | propietario | API |

Los resultados muestran que la variante 12Hz-1.7B supera a sus hermanas 0.6B y 25Hz-1.7B en consistencia de contenido y es competitiva con CosyVoice 3 y MiniMax-Speech.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinación; al ser un sistema TTS, los errores se manifiestan como malas pronunciaciones, omisiones o inserciones de contenido.
- No se detallan los idiomas soportados oficialmente; los benchmarks solo cubren chino (test-zh) e inglés (test-en), por lo que el soporte de castellano no está garantizado.
- La cuantización introduce degradación respecto al modelo base; los benchmarks mostrados corresponden al modelo sin cuantizar y no a los GGUF.
- El pipeline del Hub figura como text-generation, pero el modelo es TTS: los consumidores deben usar la cabeza Qwen3TTSForConditionalGeneration, no un texto→texto convencional.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos empleados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la captura: es un artefacto nuevo y sin validación comunitaria extensa.
- No se proporcionan datos de VRAM, latencia o throughput reales para las cuantizaciones i1-GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de la arquitectura del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/overview.png
