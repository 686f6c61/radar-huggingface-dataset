# Esmerubphire/FeiyuVoice-RVC

## Resumen

FeiyuVoice-RVC (肥鱼翻唱声库) es un modelo de conversión de voz a voz basado en RVC v2, desarrollado por Esmerubphire. No es un modelo de texto a voz ni un sistema de síntesis de canto autónomo: recibe una pista vocal limpia ya existente y la transforma para que suene con el timbre del personaje Feiyu (肥鱼). El repositorio incluye pesos de inferencia, un índice de recuperación de características y herramientas locales para el preprocesado y postprocesado del audio.

Técnicamente se apoya en la arquitectura RVC v2 a 40 kHz con extracción de F0 mediante RMVPE, codificador de contenido ContentVec de 768 dimensiones y vocoder HiFi-GAN, configurado para un único cantante. La versión v2 (W61) se publicó el 14 de noviembre de 2026 y reutiliza el índice de recuperación de la v1; el repositorio ocupa aproximadamente 0,1 GB y está orientado a su importación en motores compatibles como Applio o RVC.

Su relevancia es acotada pero concreta: cubre el caso de uso de clonación de timbre para covers cantados y doblaje de voz con un personaje fijo, con un flujo de trabajo reproducible (parámetros de inferencia documentados, verificación de hashes y un servicio de voz opcional vía AstrBot). La licencia es propia (`feiyuvoice-distribution-notice`), no estándar, y condiciona su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (conversión voz a voz), 40 kHz, F0, HiFi-GAN, monomodelo de cantante único |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en `.pth` de precisión completa) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | `feiyuvoice-distribution-notice` (licencia propia, ver NOTICE.md) |
| Formato de pesos | `.pth` (PyTorch) + `.index` (índice de recuperación) |
| Codificador de contenido | ContentVec 768 |
| Método de F0 | RMVPE |
| Frecuencia de muestreo | 40 kHz |
| Vocoder | HiFi-GAN |
| Tamaño del repositorio | ~0,1 GB |
| Actualizaciones del optimizador | 2000 (v1) |

## Arquitectura y entrenamiento

El modelo sigue el esquema RVC v2: un codificador de contenido (ContentVec, 768 dimensiones) extrae representaciones lingüístico-fonéticas independientes del hablante, mientras que la estimación de la frecuencia fundamental se realiza con RMVPE. Un decoder condicionado por el embedding del cantante y por el índice de recuperación transforma esas representaciones en el espectro mel, y un vocoder HiFi-GAN a 40 kHz sintetiza la forma de onda final. El índice `.index` almacena características de recuperación que aproximan el timbre objetivo durante la inferencia (Index Rate 0,3).

El entrenamiento se realizó sobre material de audio original del creador de contenido 星落落_oi, con autorización explícita del autor original para el entrenamiento del banco de voces. La versión v1 completó 2000 actualizaciones del optimizador; la v2 (W61) se publica como checkpoint de inferencia sin reentrenamiento adicional del índice, que se mantiene de la v1. No se documentan en la información disponible el volumen de tokens de audio, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables en un modelo de conversión de voz). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal, que no forman parte de este tipo de arquitectura.

## Capacidades

- Conversión de timbre voz a voz: transforma una pista vocal limpia (WAV/FLAC) en la voz del personaje Feiyu.
- Conversión de voz cantada (singing voice conversion) sobre pistas previamente separadas de la mezcla.
- Soporte de dos idiomas de entrada: chino e inglés.
- Control de inferencia mediante parámetros ajustables: transposición (recomendado 0), Index Rate (0,3), Protect (0,33), Volume Envelope (1,0), Speaker/Seed (0/42).
- Herramienta offline de atenuación manual de respiraciones (`换气区间标记.html` + `apply_breath.py`): reduce hasta −24 dB en las regiones marcadas por el usuario, con transición cosenoidal en dB, sin alterar tono, EQ ni loudness.
- Entrada independiente con runtime fijo (`run_rvc.py`, `Convert.ps1`) que verifica hashes SHA256 y el código del runtime antes de convertir.
- Integración opcional con el plugin AstrBot (`astrbot_plugin_feiyu_voice`) para exponer la conversión como servicio de voz.
- No incluye tool calling, function calling, razonamiento multi-paso, visión, audio de entrada directa desde texto ni modo de pensamiento: es exclusivamente un modelo de audio a audio.

## Casos de uso

- Covers cantados de aficionado: se separa la instrumentación de la canción original, se aísla la voz limpia y se convierte con el `.pth` y el `.index` en Applio/RVC para obtener una versión con el timbre de Feiyu; después se remezcla. Es adecuado porque el modelo está entrenado específicamente para voz cantada monofónica.
- Doblaje de personaje en vídeos cortos: se graba una locución limpia en chino o inglés y se convierte para mantener un timbre consistente entre episodios, aprovechando que el modelo fija un único cantante/hablante.
- Prototipado de contenido para comunidades de fans: generación de muestras de voz del personaje para vídeos, podcasts o mods, con el flujo de verificación de hashes del repositorio para garantizar reproducibilidad.
- Integración en bots conversacionales vía AstrBot: el plugin `astrbot_plugin_feiyu_voice` permite que un agente reciba texto, lo sintetice con el banco de voz de habla (`FeiyuVoice-CosyVoice3`) y, si se requiere canto, encadene SVS + esta conversión RVC.
- Postproducción de audio con control fino de respiraciones: uso de `apply_breath.py` sobre la salida `rvc_native.wav` para rebajar respiraciones en pasajes concretos sin tocar el resto de la señal, útil en locuciones largas o tomas con ruido de respiración.
- Investigación en conversión de voz: banco de pruebas reproducible con parámetros documentados (RMVPE, Index Rate, Protect) para comparar configuraciones de inferencia sobre un timbre fijo, con hashes SHA256 publicados.
- Pipeline "partitura + letra → SVS → RVC": cuando se dispone de un motor SVS externo y referencias alineadas, el servicio de voz puede generar canto sintético y aplicar después este modelo para el timbre final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ofrecen nuevas puntuaciones de precisión de identidad ni de naturalidad para la versión v2, y que la calidad debe evaluarse por audición según el material de entrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio (~0,1 GB) solo contiene pesos e índice, no el runtime completo.
- GPU recomendadas: no disponible. El repositorio menciona compatibilidad con entornos CUDA y WSL ROCm, pero el soporte para AMD está marcado como experimental y no validado en hardware real.
- GPU de consumo: no se confirma compatibilidad con tarjetas consumer; el runtime de referencia es un entorno Applio GPU ya desplegado.
- Opciones de despliegue: Applio o RVC (importación directa de `.pth` + `.index`); entrada independiente `run_rvc.py` / `Convert.ps1` sobre runtime Applio; servicio de voz vía AstrBot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card advierte que distintos GPUs, configuraciones de segmentación y motores de terceros no garantizan resultados idénticos bit a bit.
- Requisitos de entorno: Python y CUDA (o WSL ROCm) con Applio; ContentVec y RMVPE se descargan de sus repositorios upstream y no se incluyen en el banco de voces.

## Comparativa con modelos similares

| Modelo | Tipo | Muestreo | Codificador / F0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FeiyuVoice-RVC (este) | RVC v2, cantante único | 40 kHz | ContentVec 768 / RMVPE | `feiyuvoice-distribution-notice` | Hugging Face, ModelScope, GitHub |
| FeiyuVoice-CosyVoice3 | TTS (texto a voz) del mismo autor | no disponible | no disponible | no disponible | Hugging Face |
| RVC v2 genérico (upstream) | RVC v2, multi-cantante | 40 kHz (típico) | ContentVec / RMVPE | MIT (código upstream) | Repositorios comunitarios |
| Applio (framework) | Entorno de entrenamiento/inferencia RVC | configurable | ContentVec / RMVPE | según proyecto upstream | GitHub |

La comparación cuantitativa de parámetros y rendimiento con alternativas no está disponible en la información proporcionada. La diferencia principal frente a un RVC genérico es el timbre fijado a un personaje concreto y la documentación de parámetros de inferencia; frente a FeiyuVoice-CosyVoice3, el presente modelo no sintetiza desde texto, sino que convierte audio existente.

## Limitaciones y advertencias

- No es un modelo de texto a voz ni genera canto desde MIDI o partitura; requiere audio vocal limpio de entrada.
- La model card reconoce baja solidez en registros graves, inestabilidad en agudos y artefactos de respiración electrónica en algunas combinaciones de entrada y muestreo aleatorio.
- El entrenamiento se detuvo a la espera de nuevo material; la v2 no ha sido reentrenada respecto a la v1 en cuanto al índice.
- La licencia `feiyuvoice-distribution-notice` es propia y no estándar: es imprescindible revisar NOTICE.md y COPYRIGHT.md antes de cualquier uso comercial o redistribución. Los derechos sobre el audio original pertenecen al creador 星落落_oi.
- El repositorio no incluye las grabaciones de entrenamiento, las canciones originales, las muestras de prueba, los estados de reanudación del entrenamiento, el entorno Python/CUDA ni credenciales locales.
- No es un servicio de inferencia alojado ni un ejecutable autónomo: requiere un runtime Applio previamente desplegado.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de artefactos y de conversión defectuosa en entradas ruidosas o con F0 mal estimada.
- Idiomas limitados a chino e inglés; no se documenta soporte para castellano.
- El soporte ROCm/AMD está sin validar en hardware real y no debe considerarse certificado.
- No se ofrecen métricas objetivas de identidad de hablante ni de naturalidad para la v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Esmerubphire/FeiyuVoice-RVC
- Espejo en ModelScope: https://modelscope.cn/models/Esmerubphire/FeiyuVoice-RVC
- Aviso de licencia (NOTICE.md): https://huggingface.co/Esmerubphire/FeiyuVoice-RVC/blob/main/NOTICE.md
- Atribución y derechos (COPYRIGHT.md): https://huggingface.co/Esmerubphire/FeiyuVoice-RVC/blob/main/COPYRIGHT.md
- Registro de cambios (CHANGELOG.md): https://huggingface.co/Esmerubphire/FeiyuVoice-RVC/blob/main/CHANGELOG.md
- Plugin y servicio de voz (GitHub): https://github.com/Esmerubphire/astrbot_plugin_feiyu_voice
- Guía de runtime del servicio: https://github.com/Esmerubphire/astrbot_plugin_feiyu_voice/blob/main/server/RUNTIME.md
- Guía de instalación del agente: https://github.com/Esmerubphire/astrbot_plugin_feiyu_voice/blob/main/server/INSTALL_AGENT.md
- Banco de voz de habla relacionado: https://huggingface.co/Esmerubphire/FeiyuVoice-CosyVoice3
- Autor del audio original: https://space.bilibili.com/30584746/
