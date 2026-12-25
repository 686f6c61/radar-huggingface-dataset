# jmtl/hk-cantonese-cc0-qwen3-tts-GGUF

## Resumen
El modelo `hk-cantonese-cc0-qwen3-tts-GGUF` es una cuantización en formato GGUF de una voz femenina en cantonés de Hong Kong, construida como adaptación (adapter) sobre Qwen3-TTS de 1,7B y su tokenizador de audio a 12 Hz. Lo publica el usuario `jmtl` bajo licencia Apache 2.0 y está pensado para síntesis de voz (text-to-speech) local en C++, sin dependencia de PyTorch en tiempo de inferencia.

El problema que resuelve es disponer de una voz cantonesa de Hong Kong de calidad utilizable con un runtime ligero (qwen3-tts.cpp) en lugar de las voces por defecto del modelo base, orientadas al mandarín. La versión v0.0.6 añade además soporte de mandarín identificado como `cmn`, manteniendo el cantonés como `zh`.

Con unos 1.916.676.352 parámetros en los metadatos del Hub, un tamaño de repositorio de 9,6 GB y archivos cuantizados de 1,3 GB (4 bits) y 2,0 GB (8 bits) más un códec de 291 MB, el modelo cabe en GPUs de consumo y en CPU, aunque en CPU la generación es más lenta que el tiempo real de la locución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo de texto a voz basado en transformer, adaptación de voz sobre Qwen3-TTS de 1,7B con tokenizador de audio a 12 Hz) |
| Parametros totales | 1.916.676.352 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: q8_0 y q4_0 (el códec se distribuye en q8_0) |
| Idiomas soportados | Cantonés (`yue`, invocado como `zh`), mandarín (`cmn`), inglés, coreano, alemán, francés, ruso, español; japonés, portugués e italiano solo en el archivo de 8 bits |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml); también etiquetado TFLite |
| Modelo base | jmtl/hk-cantonese-cc0-qwen3-tts y Qwen/Qwen3-TTS-Tokenizer-12Hz |
| Tamano de archivos | 2,0 GB (q8_0), 1,3 GB (q4_0), 291 MB (códec q8_0) |

## Arquitectura y entrenamiento
El modelo es un adaptador de voz femenina en cantonés de Hong Kong sobre Qwen3-TTS en su variante de 12 Hz y 1,7B de parámetros, con un tokenizador de audio separado (`Qwen/Qwen3-TTS-Tokenizer-12Hz`) que codifica y decodifica el audio. Los pesos se distribuyen cuantizados en GGUF (q8_0 y q4_0) para ejecutarse con el runtime C++ qwen3-tts.cpp, de modo que la inferencia no requiere PyTorch.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. La model card indica que los datos de entrenamiento, las pruebas y la forma de adaptador residen en el repositorio principal `jmtl/hk-cantonese-cc0-qwen3-tts`. La innovación práctica de esta versión es la inclusión de una fila de idioma nueva (`cmn`) para mandarín; para usarla es necesario un parche en el runtime que lea los idiomas desde el propio archivo del modelo, ya que el binario estándar de qwen3-tts.cpp compila diez nombres de idioma y rechaza `cmn`.

## Capacidades
- Síntesis de voz femenina en cantonés de Hong Kong, con la voz identificada como `hk_voice_343` en los ejemplos de la model card.
- Síntesis de mandarín desde v0.0.6 invocando el idioma como `cmn` o `mandarin`; la model card advierte de que ningún oyente ha confirmado que suene como la misma persona.
- Multilingüe: inglés, coreano, alemán, francés, ruso y español en ambos archivos; japonés, portugués e italiano solo en el archivo de 8 bits.
- Inferencia local en C++ mediante qwen3-tts.cpp, con build para CPU o para GPU con CUDA.
- Control de aleatoriedad mediante `--seed` y selección de voz mediante `--speaker`.
- Soporte de dos niveles de cuantización orientados a compromisos distintos de calidad, latencia y tamaño.
- No dispone de tool calling, agentes ni capacidades de visión; es un modelo exclusivamente de texto a voz.

## Casos de uso
- Doblaje y locución en cantonés de Hong Kong: generar audio para vídeos, anuncios o material formativo con una voz femenina coherente, usando el archivo de 8 bits para maximizar fidelidad y el de 4 bits para acelerar la generación en equipos modestos.
- Asistentes de voz locales para dispositivos sin conexión: el runtime en C++ y el formato GGUF permiten ejecutar la síntesis en CPU o en GPU de consumo sin PyTorch, lo que encaja en dispositivos con recursos limitados.
- Accesibilidad y lectura en voz alta de contenidos en chino: convertir artículos o avisos escritos en cantonés o mandarín a audio para usuarios con discapacidad visual o de lectura.
- Prototipado de aplicaciones de TTS en investigación: el adaptador se puede combinar con el tokenizador de 12 Hz y comparar cuantizaciones q8_0 frente a q4_0 en calidad percibida y latencia.
- Generación de audio multilingüe en un único pipeline: usar `-l` con los códigos `zh`, `cmn`, `en`, `ko`, `de`, `fr`, `ru` o `es` para producir locuciones en varios idiomas con el mismo modelo y voz.
- Evaluación de calidad de cuantización en producción: la model card documenta que el archivo de 4 bits tarda aproximadamente un 7 % más en decir la misma frase y pierde con más frecuencia el final de frases largas, datos útiles para decidir el nivel de cuantización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Solo se dispone de mediciones cualitativas del autor: en dos ejecuciones sobre una CPU Core i9-12900K con carga, la velocidad de generación en procesador fue de 1,4 y 2,4 veces la duración del audio resultante (es decir, más lenta que el tiempo real). El archivo de 4 bits tarda aproximadamente un 7 % más en pronunciar la misma frase que el de 8 bits.

## Requisitos de hardware
- VRAM estimada: no se indica de forma explícita en la información disponible; por tamaño de archivo, el modelo q8_0 de 2,0 GB más el códec de 291 MB requiere del orden de 2,5 GB de memoria para pesos en el peor caso, y el q4_0 de 1,3 GB requiere menos de 2 GB.
- GPU recomendadas: no se especifican modelos concretos en la model card. El build con CUDA se probó con CUDA 12.8 sobre Ubuntu 22.04.
- Caben en GPU de consumo: sí, por el tamaño de los archivos; no se indican modelos concretos de tarjeta.
- Despliegue: qwen3-tts.cpp (binario `qwen3-tts-cli`), ggtts 1.1.3 o anterior (con limitaciones para mandarín), Qwen-TTS Studio (no probado con v0.0.6) y el repositorio de receta `qwen3-tts-cantonese-recipe` que compila el runtime con parche.
- En CPU: el build para procesador se compila en menos de un minuto; la inferencia es más lenta que el tiempo real del audio (1,4 y 2,4 veces más) en dos mediciones sobre un Core i9-12900K.
- En GPU: el build con CUDA tardó 20 minutos con dos trabajos de compilación en una máquina con carga; no se publican cifras de latencia o throughput en GPU.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de modelos de referencia comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hk-cantonese-cc0-qwen3-tts-GGUF | 1.916.676.352 | No disponible | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-TTS-Tokenizer-12Hz | No disponible | No disponible | No disponible en la información | Hugging Face, modelo base del códec de audio |
| jmtl/hk-cantonese-cc0-qwen3-tts | No disponible | No disponible | Apache 2.0 | Hugging Face, repositorio principal de adaptador y entrenamiento |

## Limitaciones y advertencias
- La voz de mandarín añadida en v0.0.6 no ha sido validada por oyentes como la misma identidad vocal que la voz en cantonés; puede sonar ligeramente distinta.
- El archivo de 4 bits no pasa en japonés, portugués e italiano y pierde el final de frases largas con más frecuencia; además es aproximadamente un 7 % más lento que el de 8 bits.
- El runtime estándar de qwen3-tts.cpp compila diez nombres de idioma y rechaza `cmn`; es necesario aplicar el parche de la receta para usar mandarín. Herramientas como ggtts 1.1.3 y anteriores o Qwen-TTS Studio no permiten solicitar `cmn` sin cambios.
- El modelo no tiene archivos con nombres de idioma `cantonese` ni `yue`: el cantonés se pide como `zh` (o `chinese` en Python) y el mandarín como `cmn` o `mandarin`. Si no se especifica idioma, el comportamiento equivale a v0.0.5.
- En CPU la generación es más lenta que el tiempo real del audio según las mediciones del autor, lo que puede invalidar usos interactivos en procesador.
- Riesgo de alucinación y de pronunciación defectuosa en textos atípicos, nombres propios o mezclas de idiomas: no se han publicado evaluaciones sistemáticas.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0; conviene verificar el repositorio principal por si existen condiciones adicionales.
- El repositorio incluye archivos de versiones anteriores (v0.0.5) que conviven con los nuevos; es necesario seleccionar explícitamente los archivos de v0.0.6.

## Enlaces
- Repositorio GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Repositorio principal con adaptador, entrenamiento y pruebas: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Modelo base del tokenizador: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Paper referenciado (arXiv 2601.15621): https://arxiv.org/abs/2601.15621
- Runtime qwen3-tts.cpp: https://github.com/Danmoreng/qwen3-tts.cpp
- Receta de compilación con parche para cantonés y mandarín: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe
- Herramienta ggtts: https://github.com/dandelion-love/ggtts
- Qwen-TTS Studio: https://github.com/Danmoreng/qwen-tts-studio
