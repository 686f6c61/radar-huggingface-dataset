# arankays/melroformer-vocals-ov

## Resumen

Melroformer-vocals-ov es una exportación a OpenVINO IR del modelo de separación de fuentes musicales Mel-Band RoFormer de Kimberley Jensen (KimberleyJSN/melbandroformer), especializado en extraer la pista vocal de una mezcla estéreo. El autor, arankays, ha convertido los pesos originales en un grafo intermedio de OpenVINO con formas estáticas (batch 1, fragmentos de 2,5 s a 44,1 kHz) pensado para ejecutarse en NPU, GPU y CPU de Intel.

El modelo resuelve el problema de separar voces de instrumentales en producción, con un consumo de memoria contenido (912 MB de pesos en fp32) y una latencia de 0,59 s por fragmento en NPU. Su relevancia actual radica en que demuestra que un transformer de separación de audio de ~900 MB puede ejecutarse en hardware consumer con aceleración NPU, sin necesidad de GPU dedicada ni de servicios en la nube.

La arquitectura subyacente es un Mel-Band RoFormer (band split + 6 capas transformer en tiempo/frecuencia + estimador de máscara), derivado de lucidrains/BS-RoFormer y publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (band split + 6 capas transformer tiempo/frecuencia + estimador de máscara) |
| Parametros totales | no disponible (pesos fp32 de 912.814.080 bytes, ~228 M parámetros estimados a partir del tamaño del bin) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 2,5 s por llamada (110.250 muestras a 44,1 kHz, 251 frames STFT) |
| Tipos de cuantizacion | fp32 en el IR; la NPU ejecuta internamente en fp16 |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`) más dos ficheros `.npy` auxiliares (`freq_indices.npy`, `num_bands_per_freq.npy`) |

## Arquitectura y entrenamiento

El modelo original es un Mel-Band RoFormer: realiza una STFT estéreo (n_fft 2048, hop 441, ventana Hann periódica, center=True con padding reflect), intercala los canales en el eje de frecuencia y agrupa las filas en 60 bandas mel solapadas (3.958 índices de frecuencia). Sobre esas bandas aplica 6 capas transformer en tiempo y frecuencia y un estimador de máscara, que luego se promedia por frecuencia y se aplica a la STFT para obtener la vocal; la instrumental se obtiene por resta.

La exportación a OpenVINO IR incluye únicamente la parte de red (band split, capas transformer y estimador de máscara). La STFT, el band gather, el promediado de máscara y la iSTFT quedan fuera del grafo, implementados en Python/NumPy. Para audio más largo que 2,5 s se procesan fragmentos de 110.250 muestras con 50 % de solapamiento y crossfade triangular. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Separación de fuentes musicales: extrae la pista vocal de una mezcla estéreo a 44,1 kHz; la instrumental se obtiene restando la vocal de la mezcla.
- Procesamiento estéreo nativo: la STFT se calcula sobre ambos canales y se intercalan en el eje de frecuencia.
- Inferencia por fragmentos con solapamiento y crossfade: permite procesar pistas de duración arbitraria sin artefactos en los bordes.
- Ejecución en NPU, GPU y CPU de Intel mediante OpenVINO.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de audio.
- No es un modelo de visión, texto ni audio general: su única tarea es la separación vocal.

## Casos de uso

- Karaoke y pistas de acompañamiento: a partir de una canción estéreo, el modelo genera la vocal aislada y, por resta, la instrumental, lista para uso en karaoke o remezclas. La ventana de 2,5 s con 50 % de solapamiento y crossfade evita discontinuidades en pistas largas.
- Producción musical y remezcla: permite aislar voces para aplicar procesado (reverb, compresión, afinación) sin arrastrar la instrumentación, con una latencia de 0,59 s por fragmento en NPU.
- Transcripción y análisis de letras: como paso previo a ASR, la separación vocal mejora la relación señal-ruido y la precisión de la transcripción en mezclas densas.
- Limpieza de archivos de audio antiguos: separar voz de música en grabaciones de baja calidad para restaurar o remasterizar la pista vocal.
- Investigación en MIR (Music Information Retrieval): obtención de stems vocales para entrenar o evaluar modelos de detección de tono, alineación letra-audio o clasificación de género.
- Despliegue en portátiles con NPU: el modelo cabe en 0,9 GB de pesos y se ejecuta en un portátil Intel Wildcat Lake con 15 GB de RAM, procesando una pista de 1 min 45 s en 57 s en NPU (frente a 5 min 46 s en PyTorch CPU).
- Pipeline de separación en servidor CPU: para entornos sin GPU, la exportación OpenVINO en CPU ofrece una alternativa reproducible al stack PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (SDR, SIR, SAR) en la información disponible. El autor sí reporta mediciones de tiempo y fidelidad en hardware concreto:

| Medición | Valor |
|---|---|
| NPU, un fragmento de 2,5 s | 0,59 s |
| NPU, pista completa de 1 min 45 s (87 fragmentos, 50 % solapamiento, STFT NumPy incluida) | 57 s |
| Compilación NPU en frío | 146 s |
| Carga NPU desde `CACHE_DIR` | 0,1 s |
| PyTorch CPU (audio-separator, fragmentos de 8 s), pista completa | 5 min 46 s |
| Diferencia NPU vs PyTorch fp32 por fragmento | −39,6 dB (la NPU calcula en fp16) |
| Diferencia CPU vs PyTorch fp32 por fragmento | −113 dB |
| Correlación de vocales IR vs PyTorch (fragmentos nativos de 8 s) en pista completa | 0,992 |
| Diferencia de vocales IR vs PyTorch en pista completa | −18 dB |
| Exportación de 8 s (801 frames) en GPU (f32) | 8,7 s por fragmento |
| Exportación de 8 s (801 frames) en CPU | 14,1 s por fragmento |

## Requisitos de hardware

- VRAM/RAM: los pesos ocupan 912.814.080 bytes (~0,9 GB) en fp32. La compilación del grafo de 2,5 s en NPU usa menos de 7 GB de memoria.
- GPU recomendadas: el autor no especifica modelos concretos; la exportación de 8 s se ejecuta en GPU con `INFERENCE_PRECISION_HINT=f32` a 8,7 s por fragmento. Cualquier GPU Intel con soporte OpenVINO debería poder ejecutar el IR.
- NPU: validado en Intel Wildcat Lake (arquitectura NPU 5020). La forma de 2,5 s compila; la forma de 8 s (801 frames) no compila en NPU (el compilador agotó 5,1 GB tras 14 min y fue terminado por falta de memoria).
- CPU: la forma de 2,5 s y la de 8 s se ejecutan en CPU; la de 8 s tarda 14,1 s por fragmento.
- Despliegue: OpenVINO (runtime de Python o C++). No se proporcionan recetas para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,59 s por fragmento de 2,5 s en NPU; 57 s para una pista de 1 min 45 s con solapamiento del 50 %.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Melroformer-vocals-ov (este) | Mel-Band RoFormer, OpenVINO IR | ~228 M (estimado por tamaño) | 2,5 s por llamada | MIT | Hugging Face, OpenVINO |
| KimberleyJSN/melbandroformer | Mel-Band RoFormer, PyTorch | no disponible | 8 s nativos | MIT | Hugging Face |
| lucidrains/BS-RoFormer | BS-RoFormer (referencia de arquitectura) | no disponible | no disponible | MIT | GitHub |
| audio-separator (stack de inferencia) | Wrapper PyTorch para separación | no aplica | 8 s por fragmento | no disponible | PyPI/GitHub |

No se dispone de datos de benchmarks SDR para comparar objetivamente la calidad de separación frente a otras alternativas.

## Limitaciones y advertencias

- El IR es solo la red: la STFT, el band gather, el promediado de máscara y la iSTFT deben implementarse fuera del grafo siguiendo la receta de la model card; un uso incorrecto produce artefactos.
- La forma de 8 s no compila en NPU por falta de memoria del compilador; si se necesita esa ventana hay que usar GPU o CPU.
- La NPU calcula en fp16, con una diferencia de −39,6 dB respecto a PyTorch fp32 por fragmento; para aplicaciones que exijan fidelidad numérica estricta, usar CPU.
- El compilador de NPU emite numerosos errores `Got non broadcastable dimensions pair` durante la compilación, aunque termina correctamente; conviene verificar la salida frente a PyTorch.
- La ventana fija de 2,5 s obliga a fragmentar y solapar; pistas muy largas requieren gestión de memoria y crossfade.
- No hay datos publicados de SDR/SIR/SAR ni de sesgos; la calidad de separación en géneros concretos (ópera, coros, voces procesadas) no está documentada.
- Licencia MIT del modelo base y de la arquitectura; el autor de la exportación también declara MIT. No obstante, el uso comercial debe verificar la licencia del checkpoint original y de las dependencias (OpenVINO, NumPy).
- Modelo especializado exclusivamente en voces: no separa batería, bajo u otros stems.

## Enlaces

- Hugging Face: https://huggingface.co/arankays/melroformer-vocals-ov
- Modelo base: https://huggingface.co/KimberleyJSN/melbandroformer
- Arquitectura de referencia: https://github.com/lucidrains/BS-RoFormer
