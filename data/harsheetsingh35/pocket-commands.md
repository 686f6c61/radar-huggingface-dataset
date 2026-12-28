# harsheetsingh35/pocket-commands

## Resumen
Pocket Commands es un clasificador de audio de 20.885 parámetros entrenado desde cero para reconocer las palabras "up", "down", "left" y "right" en clips de un segundo de duración. La quinta clase absorbe el resto de palabras. Lo desarrolla harsheetsingh35 y se publica en Hugging Face con el pipeline de audio-classification y etiquetas orientadas a tinyML y keyword spotting.

El modelo resuelve un problema concreto: ofrecer una entrada push-to-talk de baja latencia y ejecución local para aplicaciones como visores de presentaciones o recetas. Su relevancia radica en su tamaño mínimo (el grafo ONNX exportado ocupa 42.117 bytes y la inferencia en un Apple M5 tarda 0,32 ms de mediana) y en la validación explícita frente a ruido de fondo a 10 dB de SNR.

La arquitectura es una red convolucional con bloques temporales depthwise y pointwise, entrenada sobre Minis Speech Commands con partición por hablante. La licencia no está indicada, el idioma soportado es inglés y el contexto se limita a clips aislados de un segundo a 16 kHz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional con 5 capas (1 conv de 48 canales + 4 bloques temporales depthwise/pointwise) |
| Parámetros totales | 20.885 (según model card); 21.749 según metadatos del Hub |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Clip de audio de 1 segundo a 16 kHz mono 16-bit PCM (entrada espectral [batch, 40, 98]) |
| Tipos de cuantización | ONNX int8 (pesos int8 por canal con signo, activaciones uint8, entrada/salida float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch y ONNX cuantizado int8 (`commands.int8.onnx`) |

## Arquitectura y entrenamiento
La red recibe un espectrograma mel de forma [batch, 40, 98] calculado con ventana Hann de 25 ms y paso de 10 ms. Sobre esa entrada aplica una convolución de 48 canales seguida de cuatro bloques temporales compuestos por convoluciones depthwise y pointwise, terminando en cinco logits correspondientes a las clases "up", "down", "left", "right" (con "go" excluido) y "other". Se entrenó con cross-entropy, AdamW, decaimiento coseno, tamaño de lote 128, 32 épocas y semilla 35, seleccionando el checkpoint de mínima pérdida de validación. Ambos experimentos aplican enmascaramiento en tiempo y frecuencia.

Los datos provienen de Mini Speech Commands con los identificadores de hablante agrupados en diez cubos: entrenamiento (cubos 0–7, 5.620 clips, 1.374 hablantes), validación (cubo 8, 686 clips, 170 hablantes) y test (cubo 9, 798 clips, 190 hablantes). Se reservan 896 clips de "go" fuera del test y las palabras "yes", "no" y "stop" se agrupan como "other". La segunda receta añade aumentación de ruido: se precalcula una variante ruidosa por clip con SNR aleatorio entre 0 y 25 dB, y cada época usa esa variante con probabilidad 0,5. La cuantización estática int8 se calibra con 256 clips y el umbral se selecciona entre 0,50 y 1,00 en pasos de 0,01, exigiendo como máximo un 1 % de falsos disparos sobre negativos familiares de validación.

## Capacidades
- Clasificación de audio en cinco clases ("up", "down", "left", "right", "other") en clips de un segundo.
- Keyword spotting de vocabulario cerrado, con entrenamiento específico contra ruido de fondo.
- Ejecución completamente offline con solo NumPy y ONNX Runtime, sin salida de audio del dispositivo.
- Descarta fragmentos con RMS inferior a 0,001 y respeta el umbral configurado para evitar disparos en silencio.
- Sin soporte de tool calling, agentes, generación de texto, visión ni multi-step reasoning.
- Idioma único (inglés) y vocabulario reducido a cuatro comandos.

## Casos de uso
- Visor de presentaciones por voz: el prototipo actúa como entrada push-to-talk para cambiar de diapositiva o sección con comandos "up", "down", "left", "right" sobre clips de un segundo; la latencia de 0,32 ms de mediana permite uso interactivo incluso sin GPU.
- Control de recetas en cocina con manos ocupadas: el modelo clasifica comandos direccionales grabados de un segundo para avanzar o retroceder pasos en un visor de recetas, funcionando localmente sin conexión.
- Demostración educativa de tinyML: el notebook `learn.ipynb` y el lab interactivo permiten recorrer la pipeline completa (espectrograma, formas de capa, un paso de gradiente, selección de checkpoint y despliegue) sobre un modelo de 20.885 parámetros.
- Clasificación local embebida en dispositivos con recursos limitados: el grafo ONNX int8 de 42.117 bytes cabe en microcontroladores o aplicaciones móviles que solo proveen ONNX Runtime y NumPy.
- Prototipos de accesibilidad motriz: como entrada por voz de cuatro direcciones, útil para navegación básica en pantallas o menús cuando se dispone de un botón de pulsar para hablar.
- Evaluación de robustez acústica en entornos domésticos: el modelo entrenado con aumentación de ruido mantiene entre 258 y 358 aciertos sobre 384 según el ruido (aspiradora, tren, viento, lluvia, motor, tecleo) a 10 dB de SNR, lo que permite medir degradación en escenarios controlados.

## Benchmarks y rendimiento

Aciertos en claves válidas (acción correcta sobre 384 clips de test, requiriendo dirección exacta y superar el umbral):

| Ruido de fondo (10 dB SNR) | Receta base | Receta con ruido |
| --- | ---: | ---: |
| Limpio | 344 | 364 |
| Ruido blanco | 151 | 346 |
| Aspiradora | 308 | 345 |
| Tren | 336 | 357 |
| Tecleo | 217 | 258 |
| Viento | 334 | 358 |
| Lluvia | 257 | 341 |
| Motor | 335 | 353 |

Métricas adicionales reportadas:
- Precisión global sobre 798 clips (sin filtrado por confianza): 89,60 % en FP32 y 89,60 % tras cuantización, con coincidencia del 99,75 % entre los dos grafos.
- Tamaño del grafo: 84.772 bytes en FP32, 42.117 bytes en ONNX int8.
- Latencia en Apple M5 con un hilo de ONNX Runtime: 0,32 ms de mediana y 0,91 ms de p95 sobre 200 clips secuenciales tras 20 calentamientos (incluye la extracción de características con NumPy y la clasificación; excluye carga del modelo, I/O y grabación).
- Falsos disparos: con el umbral de 0,80, la red con ruido disparó en 7 de 310 negativos familiares y en 44 de 104 instancias de "go"; la línea base, con umbral 0,97, disparó en 3 y 28 respectivamente. A umbral fijo de 0,97 la receta con ruido bajó los disparos en "go" de 28 a 19 y los negativos familiares de 3 a 0, pero redujo los aciertos limpios de 344 a 337.

## Requisitos de hardware
- El modelo es viable en CPU sin GPU: 20.885 parámetros y un grafo ONNX int8 de ~42 KB.
- VRAM estimada: irrisoria; cabe en cualquier GPU consumer (por ejemplo, RTX 4090, o incluso los modelos integrados en SoC móviles). No aplica un reparto estándar de VRAM por la magnitud del parámetro.
- GPU recomendadas: innecesarias; el ejecutor de referencia es ONNX Runtime en CPU (un hilo testado). GPU opcional para lotes grandes.
- Compatible con microcontroladores y dispositivos edge al requerir solo NumPy y ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), PyTorch (~84 KB en FP32) y, dado que no se exportan GGUF/llama.cpp, vLLM/TGI/Ollama no son aplicables a este tipo de modelo.
- Latencia: 0,32 ms mediana y 0,91 ms p95 en Apple M5 con un hilo (excluye grabación, carga y E/S).

## Comparativa con modelos similares

No se han publicado comparativas directas frente a otros modelos de keyword spotting en la información disponible. A modo de referencia estructural, la red base de Google para Speech Commands (arXiv:1804.03209) tiene del orden de 10^5 parámetros, pero no se dispone de datos de benchmark comparables en esta ficha para esos modelos. Para alternativas como modelos de reconocimiento de voz más generales (por ejemplo Whisper tiny) la comparativa no está disponible en la documentación proporcionada.

## Limitaciones y advertencias
- Vocabulario cerrado y limitado: solo entiende "up", "down", "left", "right"; cualquier otra palabra, incluida "go", cae en "other" o cuenta como falso disparo (44 de 104 instancias de "go" en la red con ruido con umbral 0,80).
- El modelo no está validado para escucha continua (always-on): el autor advierte explícitamente que no debe conectarse a acciones con consecuencias.
- Los falsos disparos sobre negativos familiares (7/310) y sobre "go" (44/104) son significativos para un uso en producción.
- La puntuación softmax usada como umbral no está calibrada como probabilidad; el umbral fijado en 0,80 proviene de la validación y no de un análisis de campo.
- Un único seed, un único idioma y un dataset limitado impiden establecer generalización a otros acentos, micrófonos o audio continuo.
- Las pruebas de ruido son ensayos controlados a 10 dB SNR sobre archivos de 5 s, no pruebas de campo.
- Licencia no indicada: no se puede asumir empleo comercial sin aclaración del autor.
- Requiere clips mono de 16 kHz a 16 bits, de 1 segundo o menos, con una única palabra aislada; las entradas más largas o de menor calidad no se contemplan.

## Enlaces
- [Hugging Face: harsheetsingh35/pocket-commands](https://huggingface.co/harsheetsingh35/pocket-commands)
- [Space interactivo: pocket-commands](https://huggingface.co/spaces/harsheetsingh35/pocket-commands)
- [Repositorio de código](https://github.com/harsheet35/pocket-commands)
- [Notebook de entrenamiento](https://github.com/harsheet35/pocket-commands/blob/main/learn.ipynb)
- [Notas de investigación](https://github.com/harsheet35/pocket-commands/blob/main/READING.md)
- [Paper de referencia Mini Speech Commands](https://arxiv.org/abs/1804.03209)
