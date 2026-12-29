# AsmoKoskinen/Llama-Orpheus-Asmo-Plus-FI

## Resumen

Llama-Orpheus-Asmo-Plus-FI es un modelo de síntesis de voz (text-to-speech) en finés, de un único hablante, publicado por AsmoKoskinen. Combina un fine-tuning del modelo Orpheus 3B de Canopy Labs sobre voz finlandesa con un adaptador de hablante (LoRA) propio y un decodificador SNAC adaptado al hablante, todo empaquetado en tres shards de safetensors en BF16, sin necesidad de checkpoint base externo, adaptador PEFT ni grabación de referencia para sintetizar.

El modelo sigue la arquitectura de Llama 3.2 3B Instruct (transformer tipo decoder con 3.300.864.000 parámetros) y predice códigos de audio mediante `AutoModelForCausalLM`, que después se decodifican con SNAC a 24 kHz en mono. Su relevancia radica en que ofrece síntesis de voz finlandesa de calidad razonable en un único repositorio autocontenido, con instrucciones de inferencia reproducibles y una variante opcional (`--plus`) que selecciona automáticamente la toma más coherente mediante reconocimiento de voz y similitud de hablante.

El repositorio incluye ejemplos sintéticos y scripts de inferencia, y el autor advierte explícitamente de que la voz generada debe etiquetarse como sintética. La licencia es Llama 3.2 Community License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Llama 3.2 3B Instruct) con predicción de códigos de audio y decodificador SNAC |
| Parámetros totales | 3.300.864.000 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | Finés (fi) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Safetensors (BF16, tres shards) |

## Arquitectura y entrenamiento

El modelo parte de `canopylabs/orpheus-3b-0.1-pretrained`, que a su vez se basa en Llama 3.2 3B Instruct. Orpheus genera códigos de audio discretos que se decodifican con SNAC a 24 kHz. El fine-tuning de Orpheus se realizó sobre 61,89 horas de voz finlandesa procedente de colecciones locales de Harri, Common Voice y VoxPopuli.

A continuación se añadió un adaptador de hablante entrenado sobre 959 clips filtrados (69,62 minutos) durante 1.095 pasos y tres épocas, con particiones de validación y test de 60 clips cada una. La entropía cruzada de tokens en el test cayó de 4,2843 a 3,3466. El decodificador SNAC de 24 kHz se adaptó durante 2.400 pasos con pérdida de reconstrucción mel multiresolución. Los tres componentes (fine-tune, LoRA y decodificador) se fusionan en los tres shards de safetensors publicados.

## Capacidades

- Síntesis de voz en finés de un único hablante, con salida en WAV mono PCM16 a 24 kHz.
- Inferencia mediante `AutoModelForCausalLM` para predecir códigos de audio y decodificación posterior con SNAC.
- Funcionamiento autocontenido: no requiere checkpoint base externo, adaptador PEFT ni grabación de referencia.
- Modo opcional `--plus` que genera por defecto seis tomas, las transcribe con Whisper large-v3-turbo y las puntúa por coincidencia de transcripción y similitud de hablante para seleccionar la mejor.
- Posibilidad de aportar una grabación de referencia propia (`--reference`) solo para la selección de tomas.
- Uso de semilla configurable (por defecto 42).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multiturno.

## Casos de uso

- Audiolibros y narración en finés: el modelo convierte frases cortas en WAV a 24 kHz, adecuado para generar capítulos por fragmentos y concatenar después.
- Avisos y mensajes pregrabados para aplicaciones: integrable en un script Python que genera mensajes cortos bajo demanda sin grabación humana.
- Accesibilidad y lectura de textos: lectura en voz alta de contenido escrito en finés para usuarios con discapacidad visual o dislexia.
- Prototipado de interfaces de voz: generación rápida de prompts actualizados en asistentes o IVR finlandeses durante desarrollo y pruebas.
- Localización de contenido multimedia: sustitución o generación de pistas de voz finlandesas en vídeos y presentaciones.
- Evaluación de modelos TTS: el modo `--plus` con Whisper y MECT permite medir coherencia de transcripción y similitud de hablante en experimentos internos.
- Generación de datos sintéticos para entrenamiento o aumento de datasets de voz finlandesa, etiquetando siempre las muestras como sintéticas.

## Benchmarks y rendimiento

El autor publica una comparación del decodificador con códigos de voz idénticos para cuatro frases finlandesas y seis tomas cada una. La referencia era la grabación original del hablante; el autor advierte de que no constituye un benchmark independiente.

| Decodificador | MECT cosine | Chatterbox cosine | Whisper exact words |
|---|---:|---:|---:|
| Original | 0,5323 | 0,8172 | 18/24 |
| Asmo Plus | 0,5866 | 0,8546 | 20/24 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Probado por el autor en una GPU NVIDIA de 16 GiB con soporte BF16.
- El repositorio pesa 6,7 GB en BF16, por lo que el modelo completo con el decodificador cabe en GPUs de 16 GiB o superiores.
- GPU orientativas: RTX 4080/4090 (16-24 GiB), A100, H100, L40S. No se recomienda su uso en GPUs consumer de menos de 12 GiB.
- El modo `--plus` requiere además torchaudio con CUDA, Whisper large-v3-turbo y pesos MECT de ZONOS3-Mini, lo que aumenta considerablemente los requisitos de VRAM.
- Opciones de despliegue: script `inference.py` del repositorio con transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI específicas para el decodificador SNAC.
- Latencia y throughput: no disponibles. Una toma está limitada a unos 15 segundos de audio.
- Requiere Python 3.12 y una build de PyTorch con CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Orpheus-Asmo-Plus-FI | 3,3B | No disponible | Coca MECT 0,5866 (comparación interna) | Llama 3.2 Community License | Hugging Face |
| canopylabs/orpheus-3b-0.1-pretrained | 3,3B (aprox.) | No disponible | Base sin fine-tuning en finés | Apache 2.0 (según NOTICE) | Hugging Face |
| hubertsiuzdak/snac_24khz | No disponible | No aplica | Decodificador base | MIT | Hugging Face |

## Limitaciones y advertencias

- Diseñado exclusivamente para finés; no se garantiza un rendimiento correcto en otros idiomas.
- Una sola voz y un solo hablante: no permite cambiar de locutor ni clonar voces.
- Las tomas están limitadas a unos 15 segundos; se recomienda usar frases cortas y un nombre de archivo nuevo por ejecución.
- La pronunciación, el ritmo y la similitud con la voz real varían; las métricas automáticas no garantizan naturalidad ni identidad.
- La licencia Llama 3.2 Community License incluye una política de uso aceptable y restricciones para uso comercial que deben revisarse antes de desplegar.
- Los ejemplos del repositorio son sintéticos y las grabaciones originales no se distribuyen; el autor prohíbe presentar la salida como grabación real de una persona.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o entonación anómala; se recomienda escuchar antes de usar en producción.
- El modo `--plus` depende de modelos adicionales (Whisper large-v3-turbo, ZONOS3-Mini MECT) con sus propias licencias y requisitos de cómputo.
- No se publican datos de contexto de tokens ni rendimiento en benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/AsmoKoskinen/Llama-Orpheus-Asmo-Plus-FI
- Modelo base Orpheus: https://huggingface.co/canopylabs/orpheus-3b-0.1-pretrained
- Decodificador SNAC 24 kHz: https://huggingface.co/hubertsiuzdak/snac_24khz
- Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Política de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy/
- Whisper large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- ZONOS3-Mini (pesos MECT): https://huggingface.co/Zyphra/ZONOS3-Mini
- Repositorio ZONOS3-Mini en GitHub: https://github.com/Zyphra/ZONOS3-Mini
- Common Voice: https://commonvoice.mozilla.org/
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
