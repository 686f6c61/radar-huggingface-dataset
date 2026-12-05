# loom-ai-org/vocetta2-1m-loom

## Resumen

Vocetta2 1M es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por VantoraLabs y exportado al formato GGUF por loom-ai-org para su uso con el motor loom.cpp. Con 1.031.754 parámetros, es un modelo extremadamente compacto que integra tres componentes: una red de duración, una red acústica que genera un espectrograma mel y un decodificador ConvNeXt/iSTFT que produce audio a 24 kHz. Su reducido tamaño lo hace adecuado para despliegues en dispositivos con recursos muy limitados.

La versión aquí descrita (vocetta2-1m-loom) es una exportación autocontenida en un único archivo GGUF que incluye las topologías de grafo, el tokenizador y el script de control necesarios para su ejecución. Se distribuye en varias precisiones (F32 y q8_0_pc) y mantiene la licencia MIT del modelo base.

Su relevancia radica en la combinación de un tamaño mínimo (4,2 MB en F32) con una calidad de síntesis razonable para inglés, lo que permite ejecutarlo en hardware muy modesto, incluidas placas como Raspberry Pi Zero, aunque con limitaciones claras de idioma, voz única y longitud de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de duración + red acústica a espectrograma mel + decodificador ConvNeXt/iSTFT a 24 kHz |
| Parametros totales | 1.031.754 (1.045.638 segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo 207 símbolos fonémicos por llamada (incluye BOS y EOS) |
| Tipos de cuantizacion | F32 y q8_0_pc (capas pointwise del decodificador y cabeza en int8 por canal; red acústica en F32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (exportación loom.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura en cascada típica de TTS neuronal: una red de duración predice la longitud de cada fonema, una red acústica transforma la secuencia fonémica en un espectrograma mel y un decodificador ConvNeXt/iSTFT convierte dicho espectrograma en forma de onda a 24 kHz. El modelo completo cabe en poco más de un millón de parámetros, lo que supone un ejercicio de compresión extrema frente a los sistemas TTS habituales.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es VantoraLabs/Vocetta2-1m, del que esta exportación hereda los pesos sin modificar en el archivo F32. La exportación a loom.cpp añade un grafo autodescriptivo y un driver embebido que documenta los argumentos aceptados. Como innovación destacable, el export reproduce todas las tramas que solicitan las duraciones, a diferencia del modelo original que truncaba el espectrograma a 2400 tramas (25,6 s).

## Capacidades

- Síntesis de voz en inglés a partir de texto ortográfico o de fonemas IPA.
- Generación de audio a 24 kHz mediante decodificador ConvNeXt/iSTFT.
- Control de velocidad del habla mediante el parámetro `length_scale`.
- Añadido de ruido gaussiano opcional mediante `noise_scale` y `seed` (aunque el autor indica que empeora las métricas).
- Fonemización integrada mediante orthography2ipa con lexicón de pronunciación estadounidense (misaki) incluido en el repositorio.
- Aceptación de fonemas IPA externos para máxima calidad.
- Streaming por frases: el modelo no tiene ruta en vivo propia, pero la API trocea el texto y sintetiza frase a frase.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del TTS.

## Casos de uso

- Asistentes de voz embebidos en dispositivos de bajos recursos: con 4,2 MB en F32 y un pico de memoria de 57-58 MB, puede ejecutarse en placas como Raspberry Pi Zero para leer notificaciones o responder consultas breves en inglés.
- Lectura de textos cortos en aplicaciones de accesibilidad: la ventana de 207 fonemas permite sintetizar frases y párrafos divididos por oraciones, útil para lectores de pantalla ligeros.
- Generación de avisos y locuciones en sistemas domóticos: el modelo cabe en el firmware de un dispositivo y produce audio a 24 kHz sin depender de la nube.
- Prototipado rápido de interfaces de voz: la instalación vía `pip install loom-py-rt` y la carga de un único GGUF permiten integrar TTS en un script de Python en minutos.
- Pruebas de concepto de TTS en investigación: su tamaño mínimo lo convierte en un banco de pruebas para estudiar el impacto de la cuantización (F32 frente a q8_0_pc) en la calidad de síntesis.
- Sustitución de locuciones pregeneradas en videojuegos o aplicaciones interactivas: la síntesis por frases con streaming permite reproducir diálogos cortos en tiempo de ejecución sin almacenar muestras de audio.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de error de palabra (WER) con lexicón incluido, 30 frases de LibriSpeech, Whisper small | 9,8 % |
| Tasa de error de palabra (WER) con G2P original del modelo, mismas 30 frases | 7,2 % |
| WER de q8_0_pc frente a F32 en 60 síntesis | 8,5 % en ambos casos |
| Fidelidad de forma de onda F32 frente al modelo original | 1,8e-4 (dispersión f32-f64 del propio modelo) |

No se han publicado resultados de benchmarks adicionales (MOS, MCD u otras métricas subjetivas) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pico de memoria del runtime es de 57-58 MB en F32, casi todo correspondiente al propio motor; la cuantización q8_0_pc reduce 1-4 MB ese pico.
- GPU recomendadas: no requiere GPU; está diseñado para ejecución en CPU.
- Cabe en cualquier GPU de consumo e incluso en placas como Raspberry Pi Zero; en Raspberry Pi 4 la versión q8_0_pc es más lenta que F32.
- Opciones de despliegue: loom.cpp y la librería loom-py (`loom-py-rt` en PyPI, con extras `hub` y `phonemes`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que en Pi Zero la versión q8_0_pc corre a la misma velocidad que F32 y en Pi 4 más lenta.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS en inglés de tamaño similar) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo admite inglés y una única voz.
- La puerta de texto integrada (orthography2ipa con lexicón misaki) obtiene un WER del 9,8 % frente al 7,2 % del G2P original del modelo; sin lexicón, el inglés empeora notablemente.
- Límite de 207 símbolos fonémicos por llamada (BOS y EOS incluidos); es necesario dividir textos largos por oraciones.
- No reproduce el truncado original a 2400 tramas: sintetiza todas las tramas que piden las duraciones, lo que puede diferir del comportamiento del modelo base en casos extremos.
- El ruido gaussiano opcional (`noise_scale`) empeora todas las métricas según las mediciones del autor.
- El streaming no es exacto: la concatenación de fragmentos difiere de una síntesis completa del texto.
- Riesgo de alucinación no aplica en el sentido habitual, pero la fonemización incorrecta de palabras desconocidas puede producir pronunciaciones erróneas.
- Licencia MIT, que permite uso comercial con atribución; el lexicón misaki incluido es Apache-2.0 y debe respetarse por separado.
- El proyecto se declara trabajo en curso, con posibles cambios en la API y en el fonemizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/vocetta2-1m-loom
- Modelo base: https://huggingface.co/VantoraLabs/Vocetta2-1m
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Lexicón misaki: https://github.com/hexgrad/misaki
