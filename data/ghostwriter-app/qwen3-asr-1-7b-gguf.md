# ghostwriter-app/Qwen3-ASR-1.7B-gguf

## Resumen

Qwen3-ASR-1.7B-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba y portado por el usuario ghostwriter-app (con conversiones publicadas también bajo handy-computer) para su uso con el motor transcribe.cpp. El modelo resuelve el problema de la transcripción multilingüe offline: recibe audio de 16 kHz mono y genera la transcripción en el idioma detectado automáticamente, sin necesidad de conexión a servicios en la nube.

La arquitectura es de tipo audio-LLM: un codificador de audio bidireccional (d_model=1024, 16 cabezas) alimenta un modelo de lenguaje causal Qwen3 (hidden_size=2048, intermediate_size=6144) mediante inyección de tokens de audio. Con 2.038.078.608 parámetros reales, la variante 1.7B ofrece más margen de cuantización que la versión de 0.6B, manteniendo el WER prácticamente intacto hasta Q6_K y con una regresión de apenas ~0.2 puntos en Q4_K_M.

Su relevancia actual radica en que permite desplegar ASR multilingüe de calidad en hardware de consumo (el archivo Q4_K_M ocupa 1,32 GB) y en CPU, con licencia Apache-2.0, lo que facilita su integración en productos comerciales sin ataduras de licencia. Es una opción práctica para pipelines de transcripción locales, privacidad de datos y aplicaciones en tiempo casi real sobre equipos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM: codificador de audio bidireccional + LM causal Qwen3 con inyección de tokens de audio |
| Parametros totales | 2.038.078.608 (~2,04 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 30: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk (la familia Qwen3-ASR declara 52 idiomas y dialectos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo sigue un diseño audio-LLM en el que un codificador de audio bidireccional procesa la señal acústica y sus representaciones se inyectan como tokens en un modelo de lenguaje causal Qwen3. En esta variante de 1,7B el codificador tiene d_model=1024 con 16 cabezas de atención, mientras que el LM presenta hidden_size=2048 e intermediate_size=6144. La entrada es audio WAV mono a 16 kHz y la salida es texto plano en el idioma detectado.

El modelo base fue entrenado por Qwen con datos de habla a gran escala y capacidades de comprensión de audio; la model card original menciona el uso de grandes volúmenes de datos de entrenamiento de habla, aunque no se detalla en la información disponible el número exacto de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO específicas para ASR. La conversión GGUF fue portada desde el commit upstream 7278e1e (fijado el 2026-04-19) y validada contra la referencia qwen_asr 0.0.6 en el commit 3f61df7 de transcribe.cpp el 2026-04-20. El modelo incluye detección automática de idioma (lang_detect: true), no soporta streaming ni traducción, y no genera marcas de tiempo (timestamps: none).

## Capacidades

- Reconocimiento automático del habla (ASR) offline sobre audio de 16 kHz mono en formato WAV.
- Detección automática del idioma del audio entre 30 idiomas y emisión de la transcripción en ese mismo idioma.
- Cobertura multilingüe amplia: chino, inglés, cantonés, árabe, alemán, francés, español, portugués, indonesio, italiano, coreano, ruso, tailandés, vietnamita, japonés, turco, hindi, malayo, neerlandés, sueco, danés, finés, polaco, checo, filipino, persa, griego, rumano, húngaro y macedonio.
- Soporte de caracteres no latinos (chino, japonés, coreano, tailandés, cantonés) evaluado mediante CER en lugar de WER.
- No soporta streaming: el procesamiento es por lotes sobre el archivo completo.
- No soporta traducción: transcribe en el idioma original detectado.
- No genera marcas de tiempo.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente de transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo procesa archivos WAV de 16 kHz y devuelve la transcripción en el idioma detectado, lo que permite mantener el audio dentro de la infraestructura propia sin enviarlo a APIs externas, algo crítico para datos confidenciales.
- Subtitulado de contenido audiovisual multilingüe: dado que detecta el idioma automáticamente entre 30 lenguas, se puede usar en pipelines que ingieren vídeos de orígenes diversos y generan el texto base antes de una fase de traducción o alineación.
- Atención al cliente y análisis de llamadas: la transcripción de grabaciones de soporte permite alimentar sistemas de análisis de sentimiento, control de calidad o búsqueda sobre conversaciones, con la ventaja de que el modelo Q4_K_M (1,32 GB) cabe en servidores modestos y procesa por lotes.
- Investigación lingüística y corpus de habla: útil para construir corpus transcritos en lenguas menos representadas (macedonio, filipino, persa, húngaro) con una licencia Apache-2.0 que no restringe el uso académico ni comercial.
- Accesibilidad y dictado: integración en aplicaciones de escritorio o móviles que conviertan voz a texto en tiempo casi real; el rendimiento medido (RTF de 2,47 en CPU Ryzen 4750U y 41,08 con Metal en M4 Max) permite procesar audio más rápido que tiempo real en hardware de consumo.
- Despliegue en dispositivos con recursos limitados: la cuantización Q4_K_M con 1,81 % de WER en LibriSpeech test-clean hace viable la transcripción en equipos sin GPU dedicada, ideal para kioscos, sistemas embebidos o aplicaciones de campo sin conectividad.

## Benchmarks y rendimiento

Resultados de WER (word error rate) y CER (character error rate) publicados en la model card, con cuantización Q8_0 salvo donde se indica, sobre el conjunto FLEURS:

| Idioma | Metrica | Valor (%) |
|---|---|---|
| Italiano | WER | 2,68 |
| Ingles | WER | 3,23 |
| Espanol | WER | 3,31 |
| Aleman | WER | 4,25 |
| Portugues | WER | 4,37 |
| Frances | WER | 4,52 |
| Japones | CER | 5,29 |
| Indonesio | WER | 5,37 |
| Coreano | CER | 4,60 |
| Vietnamita | WER | 6,15 |
| Ruso | WER | 6,25 |
| Tailandes | CER | 6,89 |
| Chino | CER | 7,14 |
| Cantonés | CER | 6,13 |
| Hindi | WER | 7,84 |
| Neerlandes | WER | 7,43 |
| Turco | WER | 9,46 |
| Malayo | WER | 10,42 |
| Polaco | WER | 12,50 |
| Arabe | WER | 14,91 |
| Macedonio | WER | 18,22 |
| Sueco | WER | 19,68 |
| Rumano | WER | 20,46 |
| Danes | WER | 21,23 |
| Checo | WER | 22,97 |
| Filipino | WER | 24,29 |
| Finés | WER | 25,48 |
| Persa | WER | 28,29 |
| Griego | WER | 29,22 |
| Hungaro | WER | 32,84 |

WER en LibriSpeech test-clean (2.620 enunciados, batch size 1) según cuantización:

| Cuantizacion | Tamano | WER (%) |
|---|---|---|
| BF16 | 4,08 GB | 1,62 |
| F16 | 4,09 GB | 1,62 |
| Q8_0 | 2,19 GB | 1,62 |
| Q6_K | 1,69 GB | 1,65 |
| Q5_K_M | 1,52 GB | 1,65 |
| Q4_K_M | 1,32 GB | 1,81 |

Rendimiento (RTF, menor es mejor):

| Plataforma | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 9,59 |
| Apple M4 Max | Metal | 41,08 |
| AMD Ryzen 4750U | CPU | 2,47 |
| AMD Ryzen 4750U | Vulkan | 4,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más overhead; Q4_K_M requiere ~1,5 GB, Q8_0 ~2,5 GB y BF16 ~4,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para BF16, una RTX 4090 o A100/H100 ofrecen margen holgado.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs de 4-8 GB; incluso en CPU funciona con RTF de 2,47 en un Ryzen 4750U.
- Opciones de despliegue: transcribe.cpp (motor nativo del formato), con soporte de backend CPU, Metal y Vulkan. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: RTF de 2,47 (CPU Ryzen 4750U), 4,08 (Vulkan en la misma CPU), 9,59 (CPU M4 Max) y 41,08 (Metal M4 Max). El RTF mide la relación entre tiempo de procesamiento y duración del audio; valores superiores a 1 indican procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (este) | ~2,04 mil M | 30 (52 en la familia) | Apache-2.0 | GGUF | ASR offline con detección de idioma |
| Qwen3-ASR-0.6B | ~0,6 mil M | 30 (52 en la familia) | Apache-2.0 | GGUF | Variante menor, menor margen de cuantización |
| Whisper large-v3 | ~1,55 mil M | ~99 | MIT | safetensors, GGUF | Referencia ASR multilingüe de OpenAI |
| Whisper small | ~244 M | ~99 | MIT | safetensors, GGUF | Opción ligera para hardware muy limitado |

No se dispone en la información proporcionada de resultados comparativos directos entre Qwen3-ASR-1.7B y Whisper u otros modelos sobre los mismos conjuntos, por lo que la comparación se limita a parámetros, licencia y cobertura de idiomas.

## Limitaciones y advertencias

- Solo procesa audio de 16 kHz mono en WAV; es necesario convertir otros formatos con ffmpeg antes de la inferencia.
- No soporta streaming: debe procesarse el archivo completo, lo que impide su uso en transcripción en vivo sin segmentación previa.
- No soporta traducción: transcribe en el idioma detectado, no traduce a otro idioma.
- No genera marcas de tiempo, lo que limita su uso en subtitulado sincronizado sin un paso adicional de alineación.
- El rendimiento varía notablemente por idioma: el WER supera el 20 % en húngaro (32,84), griego (29,22), persa (28,29), finés (25,48), filipino (24,29), checo (22,97) y danés (21,23), por lo que no es adecuado para producción en esos idiomas sin revisión humana.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes; no se han publicado métricas específicas para estas condiciones.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero al ser un modelo entrenado con datos a gran escala puede heredar sesgos de los corpus de habla.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la model card upstream para términos completos y el archivo NOTICE de la conversión.
- La librería transcribe.cpp es menos madura que alternativas como whisper.cpp o faster-whisper; el despliegue requiere compilar desde fuente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/Qwen3-ASR-1.7B-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Commit upstream del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/commit/7278e1e
- transcribe.cpp (repositorio): https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/3f61df7
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/qwen3-asr-1.7b.md
- Conversiones GGUF alternativas: https://huggingface.co/handy-computer/Qwen3-ASR-1.7B-gguf
- Paper referenciado (arXiv): https://arxiv.org/abs/2601.21337
