# inference4j/kokoro-82m-v1.0

## Resumen

Kokoro-82M v1.0 es un modelo de síntesis de voz (text-to-speech) de 82 millones de parámetros desarrollado originalmente por hexgrad, construido sobre la arquitectura StyleTTS 2 con un decodificador iSTFTNet. Esta ficha concreta es un espejo en formato ONNX publicado por inference4j, que replica sin cambios el grafo exportado por onnx-community y los tensores de voz en float32, con el objetivo de integrar el modelo en inference4j, una biblioteca de inferencia para Java.

El modelo resuelve la generación de audio hablado a partir de texto en inglés, con 28 voces predefinidas (20 americanas y 8 británicas), y produce PCM mono float32 a 24 kHz. Su tamaño reducido (unos 0,1 GB en el repositorio) y su licencia Apache 2.0 lo hacen especialmente atractivo para despliegues ligeros, aplicaciones de escritorio y entornos donde no se dispone de GPU dedicada.

La relevancia actual del espejo reside en su formato: al estar en ONNX con pesos cuantizados a int8 (Q8), puede ejecutarse en runtimes multiplataforma sin depender de PyTorch, lo que facilita su uso en Java, C# o entornos embebidos. La entrada está limitada a 510 tokens de fonemas por llamada, lo que obliga a fragmentar textos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 con decodificador iSTFTNet |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 510 tokens de fonemas por llamada (512 con los dos tokens de padding) |
| Tipos de cuantizacion | int8 (Q8, `model_quantized.onnx` en origen), opset 20 |
| Idiomas soportados | Ingles (americano `af_*`/`am_*` y britanico `bf_*`/`bm_*`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) y voces en float32 little-endian sin cabecera (`voices/<name>.bin`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS 2 de Li et al., que combina un codificador de estilo con un decodificador iSTFTNet para generar forma de onda directamente a partir de fonemas y un vector de estilo de 256 dimensiones. La inferencia en este espejo ONNX es determinista: el grafo no introduce ruido aleatorio, por lo que entradas idénticas producen salidas idénticas. La salida es aproximadamente 3 dB más alta (factor de ~1,41) que la del modelo de referencia en PyTorch sobre las mismas entradas, aunque los espectros coinciden.

Según la model card original, Kokoro v1.0 se entrenó con unos cientos de horas de audio permisivo o sin copyright, con etiquetas de fonemas IPA: audio de dominio público, audio bajo licencias como Apache o MIT y audio sintético generado por modelos TTS cerrados de grandes proveedores (sin audio sintético de modelos abiertos ni clones de voz). El conjunto incluye dos corpus CC BY: el japonés Koniwa `tnc` (CC BY 3.0, menos de 1 hora) y el francés SIWIS (CC BY 4.0, menos de 11 horas). El resto de fuentes no se detalla en la model card original. No se especifica el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto en inglés americano y británico, con 28 voces predefinidas.
- Control de velocidad mediante el parámetro `speed` (divisor de duración: 1,0 es normal, 1,2 es un 20 % más rápido).
- Selección de estilo por longitud de fonemas: se usa la fila `len(phonemes) - 1` del fichero de voz, un vector de 256 dimensiones.
- Conversión de texto a fonemas en el alfabeto misaki, con vocabulario definido en `config.json`.
- Salida determinista en PCM mono float32 a 24 kHz, apta para concatenación de fragmentos sin silencio añadido.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.
- Capacidad multilingüe limitada al inglés en este espejo (el modelo original upstream incluye voces en japonés, mandarín, español, francés, hindi, italiano y portugués, no incluidas aquí).

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo convierte texto en audio de forma local y determinista, con voces americanas y británicas seleccionables, sin depender de servicios en la nube.
- Asistentes de voz para escritorio o aplicaciones Java: gracias a la integración con inference4j y al formato ONNX, puede embeberse en aplicaciones JVM sin runtime de Python, usando `KokoroSynthesizer.builder().build()`.
- Generación de audiolibros y pódcasts automatizados: la concatenación de fragmentos sin silencio añadido y el control de velocidad permiten producir narraciones continuas, fragmentando el texto por puntuación para respetar el límite de 510 fonemas.
- Sistemas de respuesta vocal en atención al cliente: al ser determinista y ligero, puede desplegarse en servidores modestos para generar respuestas habladas con latencia predecible.
- Pruebas automatizadas de pipelines de audio: la reproducibilidad exacta (mismas entradas, mismas salidas) facilita la validación de integraciones TTS en CI.
- Prototipado de interfaces conversacionales en entornos sin GPU: el tamaño de 82M parámetros y la cuantización int8 permiten ejecución en CPU.
- Generación de avisos y notificaciones habladas en aplicaciones móviles o de escritorio con licencia Apache 2.0, sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 82M parámetros en int8 el modelo ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con soporte ONNX Runtime es suficiente (RTX 4090, A100, H100 no son necesarias).
- Cabe en GPU consumer: sí, y también en CPU, dado el reducido tamaño del grafo.
- Opciones de despliegue: ONNX Runtime (formato nativo del espejo), inference4j para Java; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/limite | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kokoro-82M v1.0 (este espejo) | 82M | 510 fonemas por llamada | Ingles | Apache 2.0 | ONNX int8 |
| Kokoro-82M v1.0 (upstream hexgrad) | 82M | 510 fonemas por llamada | Ingles, japones, mandarin, espanol, frances, hindi, italiano, portugues | Apache 2.0 | PyTorch |
| Kokoro-82M v1.0 ONNX (onnx-community) | 82M | 510 fonemas por llamada | Ingles | Apache 2.0 | ONNX |

Las alternativas de otros autores no están disponibles en la información proporcionada; la comparación se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Solo inglés en este espejo; las voces en otros idiomas del modelo original no están incluidas.
- Límite estricto de 510 fonemas por llamada; textos más largos deben fragmentarse por puntuación de frase o cláusula.
- Rendimiento más débil en entradas muy cortas (menos de unos 10-20 fonemas) y tendencia a acelerar en entradas largas (más de unos 400 fonemas), según notas del modelo original.
- La salida es aproximadamente 3 dB más alta que la del modelo PyTorch de referencia; conviene normalizar el volumen en producción.
- Riesgo de alucinación acústica o pronunciación incorrecta en palabras fuera del vocabulario de fonemas; los caracteres no presentes en `config.json` se descartan.
- No se dispone de información sobre sesgos demográficos o acentos más allá de las 28 voces incluidas.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución a hexgrad, onnx-community y los autores de StyleTTS 2.
- El modelo es determinista, lo que puede resultar en una prosodia menos variada que modelos con muestreo estocástico.

## Enlaces

- Repositorio Hugging Face de este espejo: https://huggingface.co/inference4j/kokoro-82m-v1.0
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Exportación ONNX de origen: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Lista de voces y grados: https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md
- Repositorio de inference4j: https://github.com/inference4j/inference4j
- StyleTTS 2 (arquitectura): https://github.com/yl4579/StyleTTS2
- Corpus Koniwa: https://github.com/koniwa/koniwa
- Corpus SIWIS: https://datashare.ed.ac.uk/handle/10283/2353
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
