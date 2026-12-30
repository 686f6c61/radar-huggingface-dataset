# ggufvault/Qwen3-TTS-12Hz-0.6B-CustomVoice-i1-GGUF

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-i1-GGUF es una colección de cuantizaciones GGUF del modelo de síntesis de voz (text-to-speech) Qwen3-TTS-12Hz-0.6B-CustomVoice de Alibaba Qwen, generada por el usuario ggufvault mediante `llama.cpp` e imatrix. El modelo base está orientado a conversión de texto en audio con voces personalizables, y esta edición i1 ofrece tres cuantizaciones no lineales (IQ4_NL, IQ4_XS e IQ3_M) pensadas para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base declara 602.341.376 parámetros en los metadatos del Hub (la model card indica 906M para la arquitectura `Qwen3TTSForConditionalGeneration`), una frecuencia de trabajo de 12 Hz en el módulo de audio y soporte para ocho idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso y portugués. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que permite desplegar TTS multilingüe con voz personalizada en hardware muy modesto (aproximadamente 1 GB de RAM/VRAM para las cuantizaciones de 4 y 3 bits), algo poco habitual en modelos de voz de calidad. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (`qwen3_tts`), text-to-speech con módulo de audio a 12 Hz |
| Parametros totales | 602.341.376 según metadatos del Hub; la model card indica 906M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); protección de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja), coreano (ko), alemán (de), francés (fr), ruso (ru), portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

Ficheros disponibles:

| Cuantizacion | Tamano | RAM/VRAM minima | Notas |
|---|---:|---:|---|
| IQ4_NL | 0,44 GB | ~1,0 GB | 4 bits no lineal con imatrix; supera a Q4_K_S a tamano similar |
| IQ4_XS | 0,43 GB | ~1,0 GB | 4 bits compacto con imatrix; equilibrio calidad/tamano recomendado |
| IQ3_M | 0,40 GB | ~1,0 GB | 3 bits con imatrix; supera a Q3_K_M mediante calibración por importancia |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3TTSForConditionalGeneration`, una variante de la familia Qwen3 adaptada a síntesis de voz con una frecuencia de 12 Hz en el módulo de audio y la capacidad «CustomVoice» para condicionar la voz generada. Esta edición no modifica la arquitectura: solo cuantiza los pesos mediante `llama.cpp` con calibración imatrix y perfil de protección de tensores (`sota_protect`, corpus de referencia `bartowski_v6`).

El corpus de calibración es el «GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)», compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata de un conjunto estratificado de chat multiturno, tool calling, razonamiento matemático y código, que puede no ser óptimo para un modelo de audio, ya que el repositorio no documenta un corpus de calibración específico de voz. El formato de prompt declarado es ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`; los valores por defecto de generación son temperatura 0,9, top_p 1,0, top_k 50 y penalización de repetición 1,05. No se dispone de datos sobre el entrenamiento del modelo base (número de horas de audio, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Síntesis de voz (text-to-speech) en modo «CustomVoice», con condicionamiento de la voz.
- Generación multilingüe en chino, inglés, japonés, coreano, alemán, francés, ruso y portugués.
- Formato de prompt ChatML con soporte documentado para tool calling y function calling (`<tool_call>` con argumentos JSON).
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y compatibilidad con endpoints OpenAI mediante `llama serve`.
- Soporte de cuantización agresiva con protección de tensores de salida y embedding en Q8_0.
- No se documentan capacidades de visión, audio de entrada (ASR), modo thinking ni razonamiento multi-paso más allá del formato ChatML.

## Casos de uso

- Lectura de artículos en voz alta en local: el modelo convierte texto en audio en ocho idiomas sobre un portátil, con solo 0,43 GB de fichero, lo que permite integrarlo en un cliente de lectura sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales: ejecutado con `llama serve` y la API compatible con OpenAI, el modelo puede ser el backend de TTS de un asistente de chat que responda por voz en español e inglés a partir de un sistema de diálogo existente.
- Generación de audiolibros y locuciones de bajo coste: con la variante CustomVoice y temperatura 0,9, se pueden producir locuciones en lote por CPU en un servidor modesto, manteniendo el tono entre segmentos mediante el condicionamiento de voz.
- Dobla de contenido local para streaming: para un mismo texto en chino o inglés, el modelo puede generar versiones en varios idiomas (alemán, francés, portugués, ruso) como paso previo a procesos de mezcla y sincronización en herramientas de postproducción.
- Accesibilidad en aplicaciones de escritorio: integrado vía Ollama, permite que un lector de pantalla o un plugin de navegador lea contenido dinámico en local sin enviar texto a terceros, relevante para entornos con datos sensibles.
- Generación de prompts de voz para benchmarking de ASR: el modelo puede sintetizar audios controlados (frases, números, nombres propios) en los ocho idiomas para construir conjuntos de evaluación de sistemas de reconocimiento de voz y comparar tasas de error por idioma.
- Demos educativas de TTS en el aula: el reducido requisito de recursos (~1 GB) permite que estudiantes ejecuten el modelo en equipos sin GPU dedicada y experimenten con la parametrización de temperatura, top_k y voz personalizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas objetivas (MOS, WER, latencia, etc.) ni comparaciones numéricas con otros modelos; solo afirma que las cuantizaciones IQ superan a sus equivalentes K-quants a tamaño similar.

## Requisitos de hardware

- VRAM/RAM mínima: ~1,0 GB para las tres cuantizaciones, según la model card; el repositorio completo ocupa 1,3 GB.
- Cabe en CPU: sí, las versiones IQ4_XS e IQ3_M están pensadas para portátiles sin GPU minimal; llama.cpp ejecuta inferencia por CPU sin problema.
- GPU consumer: cabe con margen en cualquier GPU con más de 2 GB de VRAM (GTX 1650, RTX 3050, Raspberry Pi clasificada como CPU, etc.). No es necesario un modelo profesional.
- GPU recomendadas para servir varias peticiones: RTX 4090, A10, L4 o H100 para despliegues concurrentes y baja latencia; el modelo es demasiado pequeño para justificar A100/H100 en una sola petición.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama serve`), Ollama (`ollama run hf.co/...`), LM Studio, Jan, Open WebUI. El repositorio no documenta si funciona con vLLM o TGI, y dado el formato GGUF no es compatible directamente con ambos.
- Latencia y throughput estimados: no disponible. No se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---:|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice (original) | 602M (metadatos) / ~906M (model card) | No disponible | transformers (safetensors) | Apache 2.0 | Modelo base completo, requiere GPU o ejecución via transformers; mayor memoria (1,3 GB de repositorio) |
| Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF (K-quants) | 602M (metadatos) | No disponible | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Apache 2.0 | Alternativa estándar del mismo repo ggufvault, con cuantizaciones lineales; menor eficiencia a bajo bitrate que IQ* |
| Qwen3-TTS-12Hz-0.6B-CustomVoice-i1-GGUF (este) | 602M (metadatos) / ~906M | No disponible | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | Cuantizaciones con imatrix; el equilibrio calidad/tamano recomendado es IQ4_XS (0,43 GB) |
| Modelos TTS de tamaño comparable (p. ej., Coqui XTTS, Piper) | No disponible en esta búsqueda | No disponible | No disponible | No disponible | No se han recopilado datos suficientes en la información proporcionada |

No se dispone de resultados de benchmarks para comparar el rendimiento real entre estas variantes.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos del modelo base ni de la cuantización; al ser un TTS entrenado con corpus multilingüe, puede heredar sesgos de pronunciación y entonación por idioma.
- Riesgo de alucinación: como modelo de generación de audio, puede producir entonaciones o pausas incorrectas, o leer de forma inesperada caracteres especiales o idiomas no soportados; se recomienda validar audios en producción.
- Limitaciones de idioma: aunque se listan 8 idiomas, no se especifica la cobertura real por idioma; el español no aparece en la lista de idiomas declarados, lo que debe considerarse si se precisa TTS en castellano.
- Corpus de calibración no específico de audio: el imatrix se construyó con un dataset de chat, tool calling, matemáticas y código (OpenHermes, GSM8K, Python instrucciones), lo que puede penalizar la calidad en tensores del módulo de audio.
- Licencia: Apache 2.0, uso comercial permitido con atribución y aviso; no impone restricciones de redistribución, pero conviene revisar la licencia del modelo base y de los componentes de audio.
- Discrepancia de parámetros: los metadatos del Hub declaran 602M y la model card 906M; conviene verificarlo antes de dimensionar hardware.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación por terceros.
- Compatibilidad: llama.cpp, Ollama y LM Studio están documentados; vLLM y TGI no; la inferencia con transformers nativo sobre GGUF no es estándar y puede requerir conversión.
- Sin información sobre latencia ni calidad subjetiva: no hay datos para prever el rendimiento en tiempo real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-CustomVoice-i1-GGUF
- Ficheros concretos: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-CustomVoice-i1-GGUF/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio de cuantizaciones K-quant del mismo autor: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-0.6B-CustomVoice-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
