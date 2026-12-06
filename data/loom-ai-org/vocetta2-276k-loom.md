# loom-ai-org/vocetta2-276k-loom

## Resumen

Vocetta2 276K es un modelo de síntesis de voz (text-to-speech) en inglés, desarrollado originalmente por VantoraLabs y exportado a formato GGUF por loom-ai-org para su uso con el motor loom.cpp. A diferencia de los grandes modelos generativos de texto, se trata de un sistema compacto y especializado: una red de duración, una red acústica que produce un espectrograma mel y un decodificador ConvNeXt/iSTFT que genera la forma de onda a 24 kHz. El modelo base declara 276.765 parámetros, y el export cuantizado que nos ocupa reporta 288.852 parámetros en safetensors.

La relevancia de este modelo radica en su extrema ligereza: el archivo F32 ocupa 1,2 MB y la variante cuantizada q8_0 apenas 0,6 MB, con un pico de memoria de 57-58 MB dominado casi por completo por el propio runtime. Esto lo sitúa en el terreno de los dispositivos embebidos y de los entornos con recursos muy limitados, como una Raspberry Pi Zero, donde puede ejecutarse a velocidad similar a la de precisión completa.

El export es autocontenido: un único GGUF que incluye las topologías del grafo, el tokenizador (si procede) y el script de control (driver), generado por loom-exporter. Se distribuye bajo licencia MIT, heredada del modelo base, y está pensado para ejecutarse con la librería loom-py (paquete `loom-py-rt` en PyPI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de duracion + red acustica a mel spectrogram + decodificador ConvNeXt/iSTFT a 24 kHz |
| Parametros totales | 276.765 (modelo base); 288.852 (reportado en safetensors del export) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Maximo 207 simbolos foneticos por llamada (BOS y EOS incluidos); texto mas largo debe dividirse por frases |
| Tipos de cuantizacion | F32 (completa, 1,2 MB); q8_0_pc (0,6 MB: capas pointwise y head del decodificador en int8 por canal, la mitad de las convoluciones de la red acustica en Q8_0) |
| Idiomas soportados | Ingles (en), una sola voz |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico archivo autocontenido con grafo, tokenizador y driver) |

## Arquitectura y entrenamiento

El modelo sigue un diseno clasico de TTS neural en tres etapas. Primero, una red de duracion predice la longitud de cada fonema; despues, una red acustica genera el espectrograma mel; finalmente, un decodificador basado en ConvNeXt e iSTFT reconstruye la forma de onda a 24 kHz. El export a loom.cpp conserva las mismas topologias de grafo que el modelo original y las empaqueta junto al driver que documenta todos los argumentos aceptados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La model card si detalla un aspecto tecnico relevante: el export no reproduce el recorte de 2400 fotogramas del modelo original (25,6 segundos). Mientras que el modelo upstream trunca el espectrograma en ese limite, este export sintetiza todos los fotogramas que solicitan las duraciones; por debajo de 2400 fotogramas, que es el caso practico habitual, el audio coincide con el del original. El decodificador recibe ruido cero por defecto, tal como lo renderiza el modelo original; el parametro `noise_scale` (junto con `seed`) anade ruido gaussiano, que el autor midio como peor en todas las metricas, y `length_scale` permite acelerar o ralentizar el habla.

## Capacidades

- Sintesis de voz en ingles a partir de texto escrito (ortografia) o de simbolos foneticos IPA.
- Generacion de audio a 24 kHz mediante decodificador ConvNeXt/iSTFT.
- Control de velocidad del habla mediante el parametro `length_scale`.
- Control de ruido de decodificacion mediante `noise_scale` y `seed`.
- Fonemizacion integrada mediante orthography2ipa, con soporte de lexico de pronunciacion (se incluye el lexico en_US de misaki, Apache-2.0).
- Entrada directa de fonemas IPA para maxima calidad, evitando la puerta de texto integrada.
- Streaming por frases: el stream sintetiza una frase por llamada a `infer` (con `stream.exact` en False, ya que las uniones difieren de una llamada unica sobre todo el texto).
- Acceso de bajo nivel al driver embebido mediante `model.infer(...)` para ajustar parametros no expuestos por la API de alto nivel.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio de entrada ni capacidades multilingues.

## Casos de uso

- Sintesis de voz en dispositivos embebidos: con 1,2 MB en F32 y 0,6 MB en q8_0, el modelo cabe en microcontroladores y placas como la Raspberry Pi Zero, donde puede generar audio a 24 kHz sin acelerador dedicado; el pico de memoria de 57-58 MB esta dominado por el runtime.
- Lectura de textos cortos en aplicaciones de accesibilidad: integrado en lectores de pantalla o asistentes de voz para personas con discapacidad visual, dividiendo el texto por frases para respetar el limite de 207 simbolos foneticos por llamada.
- Anuncios y avisos en sistemas de megafonia o domotica: mensajes breves (avisos de transporte, recordatorios del hogar) que requieren una voz clara en ingles y una huella de memoria minima.
- Prototipado rapido de interfaces de voz: gracias a la instalacion sencilla (`pip install loom-py-rt`) y a la API `text2speech.infer`, permite validar flujos de TTS en fases tempranas de desarrollo sin infraestructura GPU.
- Generacion de audio en pipelines offline por lotes: al ser un GGUF autocontenido y determinista (ruido cero por defecto), encaja en procesos que convierten grandes volumenes de frases a audio en CPU, con la opcion de fonemizar externamente para maxima calidad.
- Educacion y aprendizaje de ingles: sintesis de frases con lexico de pronunciacion estadounidense (misaki) para practicar la pronunciacion, aceptando fonemas IPA personalizados si se desea un control fino.
- Investigacion en TTS de bajo coste: como referencia compacta y reproducible para experimentos de cuantizacion y despliegue en hardware limitado, comparando F32 frente a q8_0_pc.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de error de palabra (WER) medidas con Whisper small sobre sintesis del propio modelo:

| Metrica | Resultado |
|---|---|
| WER con lexico integrado (30 frases de LibriSpeech, Whisper small) | 11,9 % |
| WER con G2P propio de upstream (30 frases de LibriSpeech, Whisper small) | 7,7 % |
| WER de q8_0_pc (60 sintesis) | 9,6 % |
| WER de F32 (60 sintesis) | 9,8 % |
| Diferencia de forma de onda F32 frente a upstream | 3,9e-5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de texto. En cuanto a rendimiento de ejecucion, la model card indica que q8_0_pc corre a la misma velocidad que F32 en una Raspberry Pi Zero y mas lento en una Raspberry Pi 4, con un pico de memoria de 1-4 MB por debajo de los 57-58 MB de F32; se trata, por tanto, de una descarga mas pequena mas que de un modelo mas rapido o ligero.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU y su pico de memoria es de 57-58 MB (casi todo el runtime), con 1-4 MB menos en la variante q8_0_pc.
- GPU recomendadas: no se mencionan GPU en la informacion disponible; el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU de consumo: no disponible; por tamano (1,2 MB en F32) cabria en cualquier GPU, pero no se documenta soporte GPU.
- Hardware validado: Raspberry Pi Zero (q8_0_pc a la velocidad de F32) y Raspberry Pi 4 (q8_0_pc mas lento que F32).
- Opciones de despliegue: loom-py (`loom-py-rt` en PyPI, con extras `[hub,phonemes]`) sobre el motor loom.cpp; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles de forma numerica; solo se indica la comparativa relativa de velocidad entre F32 y q8_0_pc en Pi Zero y Pi 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vocetta2 276K (este export) | 276.765 (base) / 288.852 (safetensors) | 207 simbolos foneticos por llamada | MIT | GGUF | TTS en ingles, 24 kHz, una voz, disenado para CPU y embebidos |
| VantoraLabs/Vocetta2-276k | No disponible | No disponible | MIT (heredada) | No disponible | Modelo base original del que se exporta este GGUF |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion sobre modelos comparables en la busqueda realizada |

## Limitaciones y advertencias

- La puerta de texto integrada no es el front end del modelo original: con el lexico incluido obtiene un 11,9 % de WER frente al 7,7 % del G2P propio de upstream; sin lexico, el ingles empeora notablemente. Para la calidad del original hay que fonemizar con `microtts.g2p` de upstream y pasar los fonemas con `phonemes=`.
- Limite estricto de 207 simbolos foneticos por llamada (BOS y EOS incluidos); el texto mas largo debe dividirse por frases.
- Solo ingles y una unica voz; no hay soporte multilingue ni cambio de hablante.
- El recorte de 2400 fotogramas (25,6 segundos) del modelo original no se reproduce: este export sintetiza todos los fotogramas solicitados, por lo que por encima de ese limite el audio puede diferir del de upstream.
- El decodificador usa ruido cero por defecto; anadir ruido gaussiano con `noise_scale` fue medido por el autor como peor en todas las metricas.
- El streaming no es exacto (`stream.exact` es False): las uniones entre frases difieren de una sintesis unica sobre todo el texto.
- La fonemizacion integrada se basa en orthography2ipa, descrita como solucion provisional; para idiomas de ortografia profunda como el ingles requiere un lexico de referencia.
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni comportamientos de alucinacion en la informacion disponible; al ser un modelo de sintesis, el riesgo se limita a errores de pronunciacion o prosodia.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y revisar la licencia del lexico incluido (misaki, Apache-2.0).
- El proyecto se declara trabajo en curso; la API y el comportamiento pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/vocetta2-276k-loom
- Modelo base: https://huggingface.co/VantoraLabs/Vocetta2-276k
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Lexico misaki (hexgrad): https://github.com/hexgrad/misaki
