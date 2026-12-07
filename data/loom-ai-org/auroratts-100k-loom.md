# loom-ai-org/auroratts-100k-loom

## Resumen

AuroraTTS-100K es un modelo de sintesis de voz (text-to-speech) en ingles desarrollado por AuroraAI-Research y exportado al formato GGUF por loom-ai-org para su ejecucion con el runtime loom.cpp. A diferencia de los TTS neuronales convencionales, no emplea un vocoder neuronal: combina un codificador convolucional con una BiGRU, predictores de duracion y tono, y un sintetizador DSP de tipo armonico-mas-ruido (harmonic-plus-noise) que genera la forma de onda final a 22,05 kHz. El resultado es un modelo extremadamente compacto, del orden de 95.638 parametros segun la model card (el recuento de safetensors del repo indica 111.855), lo que lo situa en la categoria de TTS embebible y de bajisimo coste computacional.

Esta ficha corresponde a la exportacion `loom-ai-org/auroratts-100k-loom`, un unico fichero GGUF autodescriptivo que incluye las topologias del grafo, el lexico fonetico opcional y el driver de inferencia. El modelo base es `AuroraAI-Research/AuroraTTS-100K` y la exportacion conserva sus pesos sin modificar en la variante F32. La relevancia actual reside en su tamano (menos de 1 MB en disco) y en que permite sintesis de voz en CPU sin dependencias de aprendizaje profundo pesadas, a costa de una calidad y expresividad muy limitadas frente a los TTS neuronales modernos.

El modelo solo soporta ingles y una unica voz (entrenada sobre LJSpeech), con licencia Apache 2.0 heredada del modelo base. Su publico objetivo son desarrolladores que necesitan un TTS ligero para prototipos, sistemas embebidos o pipelines donde el coste por sintesis debe ser minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional + BiGRU + predictores de duracion y tono + sintetizador DSP armonico-mas-ruido (sin vocoder neuronal) |
| Parametros totales | 95.638 (model card); 111.855 (safetensors del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin contexto de texto en el sentido de LLM) |
| Tipos de cuantizacion | F32 y Q8_0 per-channel (solo capas finales de los predictores de duracion y tono) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (loom.cpp), fichero autodescriptivo con grafo y driver embebidos |

## Arquitectura y entrenamiento

La arquitectura es una cadena TTS clasica no neuronal en su etapa final: un codificador convolucional procesa la secuencia de fonemas, una BiGRU modela el contexto temporal, y dos predictores (duracion y tono, este ultimo sobre log-F0) generan los parametros acusticos. La sintesis final la realiza un sintentizador DSP de tipo armonico-mas-ruido a 22,05 kHz, que sustituye al vocoder neuronal habitual. Esta eleccion explica el reducido numero de parametros y la velocidad de inferencia, pero tambien limita la naturalidad de la voz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que la voz es unica y proviene de LJSpeech. La exportacion a loom.cpp conserva los pesos originales en F32 (con una desviacion de la forma de onda de 4,8e-4 respecto al modelo original, dentro de la dispersion f32-vs-f64 del propio modelo base). La variante Q8_0 cuantiza solo las dos ultimas capas (de 32 de ancho) de los predictores de duracion y tono, ya que el resto de pesos son kernels depthwise o de 56 de ancho que no admiten int8 per-channel; el ahorro es de 6 KB y no aporta ganancia de velocidad.

Una innovacion destacable es el uso de semillas deterministas: la mitad de ruido del sintetizador se extrae del flujo de ATen, de modo que `seed=s` reproduce exactamente lo que daria `torch.manual_seed(s)` seguido de la funcion `synthesize` del modelo original. La fase armonica se acumula en doble precision para todas las locuciones.

## Capacidades

- Sintesis de voz en ingles a partir de texto (text-to-speech) a 22,05 kHz.
- Entrada alternativa por fonemas ARPAbet con digitos de acento, tal como los produce g2p_en, mediante el argumento `phonemes=`.
- Lexico fonetico integrado (CMUdict en IPA) para la puerta de texto de alto nivel.
- Control de velocidad mediante `speed=` (divide las duraciones) y de tono mediante `pitch_shift=` (sumado a log-F0).
- Salida determinista por semilla (`seed=`), reproducible respecto al modelo original.
- Streaming por frases: la API `text2speech.stream` emite una pieza por frase (`stream.exact` es False, las uniones difieren de una llamada unica).
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Prototipado rapido de interfaces de voz: permite generar audio de prueba en CPU en milisegundos sin descargar modelos de cientos de MB, adecuado para validar flujos de UX antes de invertir en un TTS neuronal.
- Sistemas embebidos y dispositivos con recursos limitados: con menos de 1 MB en disco y sin vocoder neuronal, puede integrarse en firmware o aplicaciones de borde donde no cabe un modelo de difusion o un vocoder basado en redes.
- Generacion de avisos y notificaciones cortas: frases como alertas, confirmaciones o mensajes de estado se sintetizan con latencia minima y coste despreciable por llamada.
- Pruebas automatizadas de pipelines de audio: la reproducibilidad por semilla permite comparar regresiones de audio de forma determinista en CI, usando el WER de Whisper como metrica de calidad.
- Educacion y accesibilidad en entornos sin GPU: lectura de texto a voz para aplicaciones de aprendizaje de ingles o lectores de pantalla ligeros, aceptando la limitacion de una unica voz.
- Investigacion en TTS de bajo coste: sirve como linea base para comparar tecnicas de sintesis DSP frente a vocoders neuronales en terminos de calidad, latencia y huella de memoria.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de error de palabra (WER) medidas con Whisper small sobre sintesis del propio modelo:

| Metrica | F32 | Q8_0 per-channel | Referencia (g2p_en) |
|---|---|---|---|
| WER en 30 frases de LibriSpeech (puerta de texto con lexico) | no disponible | no disponible | 8,5 % |
| WER en 30 frases de LibriSpeech (puerta de texto con lexico, modelo exportado) | 12,3 % | no disponible | no disponible |
| WER en 60 sintesis | 10,4 % | 10,6 % | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: inferior a 0,1 GB; el modelo F32 ocupa 0,5 MB en disco y la variante Q8_0 0,5 MB (6 KB menos). Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU (RTX 4090, A100, H100) ejecutaria la inferencia sin cuello de botella, pero no es necesario.
- Cabe en GPU consumer: si, en todas, incluida cualquier iGPU o SoC.
- Opciones de despliegue: runtime loom.cpp mediante el paquete `loom-py-rt` (PyPI), con API de alto nivel `text2speech.infer` y `text2speech.stream`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma numerica; por el tamano y la ausencia de vocoder neuronal se espera latencia muy baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / idioma | Vocoder | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuroraTTS-100K (esta ficha) | ~95.638 | Ingles, una voz | DSP armonico-mas-ruido | Apache 2.0 | GGUF en HF, runtime loom-py |
| Piper TTS | no disponible | Multilingue, multiples voces | VITS neural | MIT (segun proyecto) | ONNX, ampliamente desplegado |
| Coqui TTS (modelos ligeros) | no disponible | Multilingue | VITS / Tacotron | MPL 2.0 (varia) | Python, HF |
| Kokoro TTS | no disponible | Ingles y otros | Estilo neuronal ligero | Apache 2.0 | ONNX, HF |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de Piper, Coqui y Kokoro son orientativos y no se han verificado en esta busqueda.

## Limitaciones y advertencias

- Solo ingles y una unica voz (LJSpeech); no hay soporte multilingue ni cambio de hablante.
- La puerta de texto de alto nivel no es el front-end original: usa orthography2ipa con CMUdict y obtiene un 12,3 % de WER frente al 8,5 % con los tokens de g2p_en; ademas descarta la puntuacion. Para calidad maxima hay que pasar los tokens de g2p_en como `phonemes=`.
- Calidad acustica limitada por el sintetizador DSP: no alcanza la naturalidad de los TTS neuronales modernos.
- Riesgo de alucinacion acustica y errores de pronunciacion en palabras fuera del lexico o con ortografia irregular, ya que el fonemizador integrado es un "navaja suiza" y no un G2P neuronal completo.
- El streaming no es exacto (`stream.exact` es False): las uniones entre frases difieren de una sintesis unica.
- La cuantizacion Q8_0 apenas reduce tamano (6 KB) y no acelera la inferencia; no aporta ventajas practicas.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del mismo.
- El proyecto loom-py se declara "work in progress"; la API y el formato pueden cambiar.
- El recuento de parametros difiere entre la model card (95.638) y los safetensors del repo (111.855); conviene tomar el dato de la model card como referencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/auroratts-100k-loom
- Modelo base: https://huggingface.co/AuroraAI-Research/AuroraTTS-100K
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- CMUdict: https://github.com/cmusphinx/cmudict
- Lexico incluido: https://huggingface.co/loom-ai-org/auroratts-100k-loom/resolve/main/lexicons/en_US-cmudict.tsv
