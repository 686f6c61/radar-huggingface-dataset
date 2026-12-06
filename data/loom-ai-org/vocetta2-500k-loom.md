# loom-ai-org/vocetta2-500k-loom

## Resumen

Vocetta2 500K Loom es la exportación al formato GGUF del motor loom.cpp del modelo de síntesis de voz Vocetta2 500K, desarrollado originalmente por VantoraLabs y empaquetado por loom-ai-org. Se trata de un sistema completo de text-to-speech para inglés que integra en un único artefacto una red de duraciones, una red acústica que produce espectrogramas mel y un decodificador ConvNeXt/iSTFT que genera la forma de onda a 24 kHz. Su rasgo más llamativo es el tamaño: 499.528 parámetros, lo que lo sitúa en la categoría de los modelos de voz ultraligeros, pensados para ejecutarse en hardware muy limitado.

La relevancia de esta ficha no está en la calidad absoluta de la voz, sino en el formato de distribución. El GGUF es autodescriptivo: incluye las topologías de grafo, el tokenizador (si lo hay) y el script de controlador embebido, de modo que un único fichero puede ejecutarse con el runtime loom-py sin depender del código original del modelo. Esto simplifica el despliegue en dispositivos empotrados y en entornos donde instalar un stack de inferencia completo no es viable.

El modelo hereda la licencia MIT del modelo base y solo soporta inglés con una única voz. La exportación incluye tanto pesos en F32 como variantes cuantizadas (Q8_0 con capas pointwise en int8 por canal) y un léxico de pronunciación estadounidense derivado de misaki. La fecha de creación del repositorio (octubre de 2026) y la actividad de descargas (103) indican un proyecto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de duraciones + red acústica a mel spectrogram + decodificador ConvNeXt/iSTFT a 24 kHz |
| Parametros totales | 499.528 (506.174 según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; límite de 207 símbolos fonémicos por llamada (BOS y EOS incluidos) |
| Tipos de cuantizacion | F32 y Q8_0 con capas pointwise en int8 por canal (`q8_0_pc`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (F32 y Q8_0_pc) |
| Frecuencia de muestreo | 24 kHz |
| Tamaño del repo | 0,0 GB (F32: 2,1 MB; Q8_0_pc: 1,2 MB) |
| Librería de ejecución | loom-py-rt (PyPI), motor loom.cpp |

## Arquitectura y entrenamiento

La arquitectura es un pipeline TTS en tres etapas: una red de duraciones que predice la longitud de cada símbolo fonémico, una red acústica que convierte la secuencia fonémica en un espectrograma mel y un decodificador ConvNeXt con cabecera iSTFT que sintetiza la forma de onda a 24 kHz. El conjunto suma 499.528 parámetros, un orden de magnitud por debajo de los TTS neuronales convencionales, lo que explica su idoneidad para dispositivos como una Raspberry Pi Zero.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. La model card no documenta el proceso de entrenamiento del modelo base; solo describe la exportación. La innovación técnica destacable no está en el entrenamiento sino en el empaquetado: el GGUF autodescriptivo embebe grafos, tokenizador y controlador, y el runtime aplica el windowing, muestreo y ensamblado necesarios. El decodificador se alimenta con ruido cero por defecto, tal como lo renderiza el modelo original; el parámetro `noise_scale` añade ruido gaussiano, que el autor midió como peor en todas las métricas. El parámetro `length_scale` permite acelerar o ralentizar el habla.

Una diferencia relevante respecto al modelo original: upstream trunca el espectrograma a 2400 frames (25,6 s), mientras que esta exportación sintetiza todos los frames que piden las duraciones. Por debajo de 2400 frames, que es el caso prácticamente siempre, el audio coincide con el de upstream.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto ortográfico o de fonemas IPA.
- Fonemización integrada mediante orthography2ipa, con soporte de léxico de referencia (misaki) para reglas de acentuación y contexto en inglés.
- Aceptación de fonemas IPA externos vía el argumento `phonemes`, lo que permite usar el G2P propio del usuario para máxima calidad.
- Streaming por frases: el flujo habla una frase por llamada a `infer`; `stream.exact` es False porque las uniones difieren de una llamada única sobre todo el texto.
- Control de velocidad del habla mediante `length_scale`.
- Control de ruido del decodificador mediante `noise_scale` y `seed`.
- Ejecución en hardware de muy bajos recursos gracias al tamaño reducido del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada. Es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en dispositivos empotrados: el modelo cabe en unos pocos megabytes y se ejecuta en una Raspberry Pi Zero, por lo que puede integrarse en altavoces, wearables o electrodomésticos con recursos mínimos para leer respuestas en inglés.
- Lectura de notificaciones y alertas: con un límite de 207 símbolos fonémicos por llamada, se trocea el texto por frases y se encolan las síntesis; adecuado para mensajes cortos de sistemas de monitorización.
- Generación de audiolibros o pódcast de bajo coste: la licencia MIT permite uso comercial y la síntesis por frases facilita el procesado por lotes de textos largos, aunque la calidad depende del G2P empleado.
- Pruebas de accesibilidad en aplicaciones: sirve como motor TTS ligero para validar flujos de lectura de pantalla en inglés sin depender de servicios en la nube.
- Prototipado de pipelines TTS: al ser un GGUF autodescriptivo con controlador embebido, permite experimentar con la API de loom-py y comparar cuantizaciones (F32 frente a Q8_0_pc) con un coste de integración mínimo.
- Educación y aprendizaje de pronunciación: pasando fonemas IPA explícitos se puede controlar la pronunciación objetivo, útil en herramientas de práctica de inglés para hablantes no nativos.
- Investigación en TTS ultraligero: como referencia de 499.528 parámetros, sirve para estudiar el compromiso entre tamaño y calidad y para comparar estrategias de cuantización en modelos de voz.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de error de palabra (WER) medidas con Whisper small sobre síntesis del propio modelo, no benchmarks estándar de TTS:

| Metrica | Resultado |
|---|---|
| WER con léxico incluido (30 frases LibriSpeech, Whisper small) | 15,7 % |
| WER con G2P propio de upstream (mismas 30 frases) | 7,7 % |
| WER Q8_0_pc (60 síntesis, Whisper small) | 11,5 % |
| WER F32 (60 síntesis, Whisper small) | 11,7 % |
| Diferencia de forma de onda F32 frente a upstream | hasta 3,0e-5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 2,1 MB en F32 y 1,2 MB en Q8_0_pc; la memoria pico en ejecución es de 57-58 MB en F32, casi toda del runtime, y 1-4 MB menos en Q8_0_pc.
- GPU recomendadas: no requiere GPU; está diseñado para CPU. Cabe en cualquier GPU consumer (RTX 4090, etc.) pero no se aprovecharía.
- Cabe en consumer GPU y en dispositivos de muy bajos recursos: el autor reporta ejecución en Raspberry Pi Zero a la misma velocidad que F32 y en Raspberry Pi 4 más lento con Q8_0_pc.
- Opciones de despliegue: loom-py (`pip install -U "loom-py-rt[hub,phonemes]>=1.0.0"`) sobre el motor loom.cpp. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor solo indica comparativas relativas de velocidad entre cuantizaciones en Pi Zero y Pi 4.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Por categoría, cabría comparar con otros TTS ultraligeros o con modelos TTS neuronales de mayor tamaño, pero no hay datos de parámetros, contexto ni rendimiento de alternativas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vocetta2 500K Loom | 499.528 | 207 símbolos fonémicos por llamada | MIT | GGUF en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés y una única voz; no hay soporte multilingüe ni cambio de hablante.
- Límite estricto de 207 símbolos fonémicos por llamada (BOS y EOS incluidos); textos más largos deben trocearse por frases.
- La puerta de texto integrada (orthography2ipa con léxico misaki) obtiene un 15,7 % de WER frente al 7,7 % del G2P propio de upstream; sin léxico, el inglés empeora notablemente. Para calidad de upstream hay que fonemizar con `microtts.g2p` y pasar `phonemes=`.
- El streaming no es exacto: `stream.exact` es False y las uniones entre frases difieren de una síntesis única del texto completo.
- La exportación no reproduce el truncado de 2400 frames de upstream; sintetiza todos los frames que piden las duraciones. Por debajo de ese umbral el audio coincide con upstream.
- El ruido del decodificador está a cero por defecto; añadir `noise_scale` empeora todas las métricas según las mediciones del autor.
- Riesgo de alucinación acústica y errores de pronunciación en palabras fuera del léxico o con ortografía irregular, dado el tamaño extremo del modelo.
- La licencia MIT permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones del léxico misaki (Apache-2.0) si se redistribuye.
- El proyecto se declara work in progress; la fonemización integrada puede cambiar y no se garantiza estabilidad de la API.
- No se documentan sesgos específicos, pero un modelo entrenado solo en inglés y con una voz única puede presentar sesgos de pronunciación y prosodia limitados a ese registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/vocetta2-500k-loom
- Modelo base: https://huggingface.co/VantoraLabs/Vocetta2-500k
- Runtime loom-py: https://github.com/loom-ai-org/loom-py
- Motor loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Léxico misaki (hexgrad): https://github.com/hexgrad/misaki
- Léxico en el repo: https://huggingface.co/loom-ai-org/vocetta2-500k-loom/resolve/main/lexicons/en_US-misaki.tsv
