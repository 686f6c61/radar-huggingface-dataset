# jssaluja/sggs-asr-sravaani-v6-onnx

## Resumen

sggs-asr-sravaani-v6-onnx es la exportación a ONNX con cuantización dinámica int8 de un modelo de reconocimiento automático del habla (ASR) especializado en panyabí en escritura gurmukhi, concretamente orientado al corpus de bani sij (Guru Granth Sahib, Dasam Bani y Bhai Gurdas Ji). Lo publica el usuario jssaluja a partir de un ajuste fino CTC de ARTPARK-IISc/SraVaani-1.0 con un vocabulario SentencePiece de 512 piezas y una cabeza CTC.

El modelo resuelve la transcripción de audio en panyabí en entornos sin GPU: el grafo ONNX incluye el frontend, el encoder y la cabeza CTC, y está cuantizado dinámicamente sobre los operadores MatMul, lo que permite ejecutarlo con ONNX Runtime en CPU con `CPUExecutionProvider`. El repo pesa 0,6 GB y el fichero de pesos int8 son 641.525.574 bytes.

Es relevante porque combina un caso de uso muy específico (transcripción de recitación religiosa en gurmukhi) con un despliegue ligero y reproducible: se acompaña de un decodificador CTC con búsqueda por haces y una lista cerrada de palabras del corpus, además de digests SHA-256 de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ASR tipo SraVaani-1.0 con cabeza CTC (salida a 12,5 frames/s); frontend, encoder y cabeza CTC dentro del grafo ONNX |
| Parametros totales | no disponible en la ficha (pesos int8 de 641.525.574 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 16.000 Hz mono float32, sin límite declarado en la ficha |
| Tipos de cuantizacion | int8 dinámica sobre operadores MatMul |
| Idiomas soportados | panyabí (pa, pan), escritura gurmukhi |
| Licencia | no disponible |
| Formato de pesos | ONNX (`sggs-asr-sravaani-v6.int8.onnx`), más `bpe.model` (SentencePiece), `decode.py`, `words.txt` y `config.json` |

## Arquitectura y entrenamiento

El modelo base es jssaluja/sravaani-sggs-v5-augkirtan-avg-a75, un ajuste fino solo CTC de ARTPARK-IISc/SraVaani-1.0 con un vocabulario SentencePiece de 512 piezas orientado a Gurbani. La exportación ONNX conserva la arquitectura del encoder de SraVaani-1.0 y la cabeza CTC, con 513 clases de salida: 512 piezas del vocabulario más el blank, que tiene ID 512 (la última). La entrada es audio PCM mono float32 a 16 kHz con forma `[1, samples]` y longitud `[1]` en int64; la salida principal son `log_probs` (puntuaciones CTC por frame) y `out_len` (número de frames válidos).

El grafo expone además dos salidas opcionales heredadas del entrenamiento: `base_log_probs`, correspondiente a una cabeza de "letras base" (letras de cada palabra sin signos vocálicos, palabras separadas por espacios, 46 símbolos más blank con ID 46), y `first_log_probs`, correspondiente a una cabeza de "primera letra" de cada palabra con la misma estructura de 46 símbolos más blank. Ambas pueden ignorarse solicitando solo `log_probs` y `out_len`. No se menciona uso de RLHF, DPO ni modelos de lenguaje: la model card indica explícitamente que es un modelo acústico CTC sin LM y sin alineamiento forzado.

La cuantización es dinámica int8 sobre MatMul y se aplica sobre el checkpoint final promediado del ajuste fino. El repo incluye un `decode.py` que implementa búsqueda por haces (32 mejores transcripciones) con una penalización fija para palabras fuera de `words.txt`, lista que contiene todas las palabras distintas del corpus de bani (Guru Granth Sahib, Dasam Bani, Bhai Gurdas Ji). No se usan frecuencias de palabras o frases, de modo que solo el audio decide entre dos palabras listadas.

## Capacidades

- Reconocimiento automático del habla en panyabí (gurmukhi) mediante CTC, con salida a 12,5 frames por segundo.
- Decodificación CTC con búsqueda por haces de 32 hipótesis y lista de palabras permitidas del corpus de bani.
- Penalización configurable (`word_penalty`) para palabras fuera de la lista; se recomienda `word_penalty=0` para voz que no sea bani.
- Salidas auxiliares opcionales de letras base y primera letra de cada palabra (cabezas auxiliares del entrenamiento).
- Ejecución en CPU con ONNX Runtime (`CPUExecutionProvider`) sobre audio de 16 kHz mono.
- No realiza alineamiento forzado ni marcas temporales por palabra.
- No incorpora modelo de lenguaje ni corrección contextual.

## Casos de uso

- Transcripción de recitación de bani sij en dispositivos sin GPU: el modelo se ejecuta con ONNX Runtime en CPU y devuelve texto gurmukhi a partir de grabaciones de 16 kHz, lo que encaja en aplicaciones de escucha o archivo de recitaciones.
- Indexación y búsqueda de audio de kirtan o paath: al transcribir con el vocabulario restringido al corpus, el texto resultante puede compararse con el corpus de bani para localizar pasajes, siempre con revisión humana antes de mostrarlo.
- Aplicaciones educativas de lectura de Gurbani: permite comprobar la pronunciación del estudiante comparando la transcripción con el texto esperado, dado que el decodificador favorece palabras del corpus.
- Despliegue en servidores modestos o edge: al estar cuantizado en int8 y ser un único grafo ONNX, se puede servir con ONNX Runtime sin pila CUDA ni framework de deep learning completo.
- Herramientas de accesibilidad para contenido en panyabí: subtitulado aproximado de grabaciones en gurmukhi, con la advertencia de que la salida es texto acústico crudo y debe cotejarse con el texto real.
- Pipeline de preprocesado para corpus: generación de transcripciones preliminares de audio en panyabí que después se corrigen manualmente, aprovechando las salidas auxiliares de letras base y primera letra para alinear con listas de palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo está pensado para `CPUExecutionProvider` de ONNX Runtime; los pesos int8 ocupan 641.525.574 bytes (unos 0,6 GB), por lo que el pico de memoria dependerá de la longitud del audio procesado.
- GPU: no se indica soporte ni requisitos de GPU en la información disponible; el export está orientado a CPU.
- Opciones de despliegue: ONNX Runtime (Python, con `onnxruntime`, `sentencepiece`, `soundfile`, `numpy` y `huggingface_hub`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrada obligatoria: audio 16.000 Hz, mono, float32; el script de ejemplo lee un WAV con `soundfile` y comprueba frecuencia y número de canales.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sggs-asr-sravaani-v6-onnx | ASR CTC, ONNX int8 | panyabí (gurmukhi) | audio 16 kHz mono, sin límite declarado | no disponible | Hugging Face (59 descargas) |
| jssaluja/sravaani-sggs-v5-augkirtan-avg-a75 | ASR CTC (checkpoint base) | panyabí (gurmukhi) | no disponible en la ficha | no disponible | Hugging Face |
| ARTPARK-IISc/SraVaani-1.0 | ASR (modelo original) | no disponible en la ficha | no disponible en la ficha | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a procedencia, formato y disponibilidad.

## Limitaciones y advertencias

- La salida es texto acústico crudo: la model card advierte de que debe cotejarse con el bani real antes de mostrarlo a usuarios.
- El decodificador con lista de palabras puede sustituir una palabra fuera de la lista por otra similar listada; para voz que no sea bani se recomienda `word_penalty=0`.
- No usa modelo de lenguaje ni frecuencias de palabras o frases, de modo que no hay corrección contextual más allá de la restricción léxica.
- No calcula marcas temporales por palabra ni realiza alineamiento forzado.
- Licencia no disponible: no puede confirmarse si se permite uso comercial; conviene consultar al autor antes de integrarlo en producto.
- Cobertura limitada al panyabí en gurmukhi y, por el vocabulario y la lista de palabras, especialmente orientado al dominio de bani; el comportamiento fuera de ese dominio no está documentado.
- El blank tiene ID 512 y las cabezas auxiliares usan blank ID 46; un decodificador propio debe respetar esos índices.
- Riesgo de alucinación léxica: la penalización a palabras no listadas puede forzar transcripciones plausibles pero incorrectas en audio ambiguo.
- El repo tiene 59 descargas y 0 likes; no hay evidencia pública de validación en producción ni benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v6-onnx
- Modelo base (checkpoint concreto): https://huggingface.co/jssaluja/sravaani-sggs-v5-augkirtan-avg-a75/tree/38cc3559415c50dcde8a2a65895cd227efeccd04
- Modelo original SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
