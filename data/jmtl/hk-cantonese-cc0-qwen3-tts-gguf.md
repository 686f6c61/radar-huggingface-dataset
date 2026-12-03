# jmtl/hk-cantonese-cc0-qwen3-tts-GGUF

## Resumen

hk-cantonese-cc0 es un modelo de síntesis de voz (text-to-speech) especializado en cantonés de Hong Kong, desarrollado por el usuario jmtl y publicado en Hugging Face. Se trata de una adaptación del modelo Qwen3-TTS de Alibaba, concretamente sobre la variante de 12 Hz y 1.7B parámetros, a la que se ha entrenado con datos de una única voz femenina donante para producir habla en cantonés con pronunciación nativa. El resultado se distribuye en formato GGUF cuantizado a q8_0, lo que permite su ejecución sin Python ni PyTorch mediante el runtime qwen3-tts.cpp.

El modelo resuelve un problema concreto: la mayoría de sistemas TTS multilingües tratan el cantonés como una variante del chino mandarín, con resultados deficientes en tonos, vocabulario vernáculo y pronunciación. Esta ficha corresponde a la conversión GGUF del checkpoint fusionado (versión v0.0.5), que incluye tanto el "talker" (el modelo generador de tokens acústicos) como el códec tokenizador de Qwen3-TTS-Tokenizer-12Hz empaquetado de forma autocontenida.

Con 1.916.676.352 parámetros totales y un peso de repositorio de 4,5 GB, el modelo está pensado para despliegue en CPU o GPU de gama media mediante llama.cpp/ggml. La licencia Apache-2.0 y el hecho de que los datos de entrenamiento sean CC0 lo hacen apto para uso comercial, aunque con las limitaciones propias de un modelo de voz única sin capacidad de clonación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (talker autoregresivo + códec tokenizador 12 Hz), convertido a GGUF/ggml |
| Parámetros totales | 1.916.676.352 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa fragmentos de hasta 45 caracteres) |
| Tipos de cuantización | q8_0 (única publicada en este repositorio) |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (qwen-talker-hk-cantonese-cc0-v0.0.5-q8_0.gguf, 2,0 GB; qwen-tokenizer-12hz-q8_0.gguf, 278 MB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-TTS, un sistema de síntesis de voz que combina un componente generativo ("talker") que predice tokens acústicos discretos con un códec tokenizador que reconstruye la forma de onda a partir de dichos tokens. La variante utilizada opera a 12 Hz, es decir, el códec produce representaciones a una frecuencia de trama baja, lo que reduce el coste computacional de la generación. Sobre esta base, el autor ha entrenado una adaptación específica para cantonés mediante un recipe público y reproducible (qwen3-tts-cantonese-recipe, tag v0.0.5) que entrena, fusiona y convierte los pesos en un solo paso.

Los datos de entrenamiento provienen de clips de una única voz femenina donante, con licencia CC0, lo que permite redistribuir el modelo y los datos subyacentes sin restricciones adicionales. La versión v0.0.5 introduce nuevos datos y limpieza respecto a v0.0.1, entrenamiento reproducible (el md5 del archivo GGUF se reproduce a partir de los mismos clips de entrada), fragmentación en trozos de hasta 45 caracteres y el renombrado del hablante a `hk_voice_343`. En una prueba ciega con un oyente nativo, v0.0.5 fue preferido sobre v0.0.1 en 15 párrafos frente a 8, y su rango de sonoridad es 1,4 dB más estrecho. El repositorio incluye también presets de emoción (ira, miedo, tristeza) que requieren el runtime ggtts con soporte de steering por capas (21 a 25) y escala 0,1875.

## Capacidades

- Síntesis de voz en cantonés de Hong Kong con una voz femenina integrada (`hk_voice_343`), sin necesidad de audio de referencia.
- Generación de habla a partir de texto escrito en caracteres chinos, con lectura basada en jyutping (pronunciación cantonesa estándar).
- Procesamiento por fragmentos de hasta 45 caracteres, pensado para dividir párrafos largos en unidades manejables.
- Reproducibilidad mediante semilla (`--seed`): la misma entrada y semilla producen la misma salida.
- Control emocional opcional (ira, miedo, tristeza) mediante presets de steering, solo con el runtime ggtts.
- Ejecución sin Python ni PyTorch a través de qwen3-tts.cpp, con soporte de compilación para CPU y CUDA.
- No soporta clonación de voz: el modelo condiciona sobre un hablante "horneado" en los pesos, no sobre audio de referencia.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multimodales más allá del texto a voz.

## Casos de uso

- **Locución de contenido en cantonés para medios digitales:** el modelo genera audio narrativo a partir de guiones escritos en caracteres chinos, adecuado para podcasts, audiolibros o vídeos dirigidos al público de Hong Kong, con una voz nativa y sin necesidad de estudios de grabación.
- **Sistemas de anuncios y megafonía:** integración en aplicaciones de transporte, aeropuertos o comercios que necesiten mensajes pregrabados o dinámicos en cantonés, aprovechando la reproducibilidad por semilla para mantener consistencia entre renders.
- **Accesibilidad para personas con discapacidad visual:** conversión de texto en pantalla a voz cantonesa en lectores de pantalla o aplicaciones de asistencia, con la ventaja de ejecutarse localmente sin depender de servicios en la nube.
- **Prototipado de asistentes conversacionales locales:** combinación con modelos de lenguaje para construir pipelines de voz a voz en cantonés que funcionen en hardware de consumo, usando qwen3-tts.cpp como componente TTS.
- **Generación de material didáctico para aprendizaje de cantonés:** creación de ejercicios de escucha con pronunciación controlada y jyutping asociado, útil en plataformas de enseñanza de lenguas.
- **Doblaje y localización de contenido breve:** sustitución de voces en vídeos cortos o tutoriales destinados al mercado de Hong Kong, con la limitación de disponer de una sola voz y sin clonación.
- **Pruebas de calidad y evaluación de TTS:** el repositorio incluye muestras y métricas de comparación entre versiones, lo que permite usar el modelo como referencia en investigaciones sobre síntesis de voz en lenguas minorizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una comparación subjetiva entre versiones: en una prueba ciega con un oyente nativo, v0.0.5 fue preferido sobre v0.0.1 en 15 párrafos frente a 8, y su rango de sonoridad es 1,4 dB más estrecho. No se proporcionan métricas objetivas como MOS, WER ni latencia.

## Requisitos de hardware

- **VRAM estimada:** el talker q8_0 ocupa 2,0 GB y el códec 278 MB, por lo que la inferencia completa requiere aproximadamente 2,5 a 3 GB de memoria, incluyendo overhead del runtime.
- **GPU recomendadas:** cualquier GPU con al menos 4 GB de VRAM; funcionan RTX 3060, RTX 4060, RTX 4090, A100 y H100. La compilación con `-DGGML_CUDA=ON` habilita aceleración por GPU.
- **CPU:** el modelo puede ejecutarse en CPU sin GPU (compilación sin CUDA), aunque con mayor latencia; se recomienda compilar en un sistema de archivos nativo, ya que bajo WSL sobre `/mnt` la compilación es mucho más lenta.
- **Opciones de despliegue:** qwen3-tts.cpp (runtime oficial recomendado, commit 16bb5afcd06311031c72a8488f8d59660dc2fb46), ggtts (para steering emocional). No se menciona soporte en vLLM, llama.cpp estándar, Ollama ni TGI.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hk-cantonese-cc0-qwen3-tts-GGUF | 1,92 B | no disponible (fragmentos de 45 caracteres) | yue, zh | Apache-2.0 | GGUF q8_0 | Voz única femenina, sin clonación, runtime qwen3-tts.cpp |
| Qwen3-TTS base (Qwen/Qwen3-TTS-Tokenizer-12Hz y modelo TTS completo) | no disponible | no disponible | multilingüe | Apache-2.0 | safetensors | Modelo generalista; el cantonés no es su especialidad |
| Kitten-TTS 2 Cantonese QAT (jmtl) | no disponible | no disponible | yue | no disponible | safetensors y GGUF | Alternativa del mismo autor, cuantización QAT |
| hk-cantonese-cc0-qwen3-tts (adaptador original) | 1,92 B | no disponible | yue, zh | Apache-2.0 | safetensors | Adaptador SVD del que deriva esta conversión GGUF |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Voz única:** el modelo solo dispone de la voz `hk_voice_343`; no puede clonar voces ni generar hablantes distintos sin reentrenamiento.
- **Sin benchmarks objetivos:** no hay métricas publicadas de MOS, WER ni inteligibilidad; la evaluación se limita a una prueba ciega con un oyente nativo y a la inspección manual de errores de pronunciación.
- **Errores de lectura documentados:** la model card muestra caracteres leídos incorrectamente en las muestras (por ejemplo, 爭 en contexto vernáculo); no se garantiza la pronunciación correcta de todos los caracteres polifónicos.
- **Fragmentación obligatoria:** el texto debe dividirse en trozos de hasta 45 caracteres, lo que puede afectar a la prosodia en párrafos largos.
- **Dependencia de runtime específico:** requiere qwen3-tts.cpp en un commit concreto; los presets de emoción solo funcionan con ggtts, no con otros runtimes GGUF.
- **Riesgo de alucinación acústica:** como todo modelo generativo de voz, puede producir artefactos o pronunciaciones inventadas ante texto fuera de distribución, especialmente con jerga, nombres propios o mezcla de códigos.
- **Cobertura lingüística limitada:** solo cantonés y chino; no se garantiza un comportamiento correcto con texto en inglés u otros idiomas insertados.
- **Licencia:** Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen3-TTS y de los clips CC0 originales; la licencia no cubre posibles reclamaciones sobre la identidad de la voz donante.
- **Sesgos:** al entrenarse con una única voz femenina, el modelo no representa la diversidad de voces, edades ni registros del cantonés de Hong Kong.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Modelo principal (adaptador): https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Presets de emoción: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-emotion-steering
- Kitten-TTS 2 Cantonese QAT: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat
- Kitten-TTS 2 Cantonese QAT GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat-GGUF
- Modelo base del códec: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Runtime qwen3-tts.cpp: https://github.com/Danmoreng/qwen3-tts.cpp
- Runtime ggtts: https://github.com/dandelion-love/ggtts
- Recipe de entrenamiento: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe
- Referencia arXiv citada en los tags: arxiv:2601.15621 (no verificada en la información disponible)
