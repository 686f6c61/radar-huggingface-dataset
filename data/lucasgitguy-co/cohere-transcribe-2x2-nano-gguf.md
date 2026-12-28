# Lucasgitguy-co/cohere-transcribe-2x2-nano-GGUF

## Resumen

cohere-transcribe-2x2-nano-GGUF es una cuantización en formato GGUF del modelo Cohere Transcribe 2 Nano, una variante ampliada a 16 idiomas del modelo de reconocimiento automático del habla de CohereLabs. La variante 2x2 añade galés y suajili al conjunto original de 14 idiomas, manteniendo las capacidades del modelo base: marcas de tiempo a nivel de palabra, detección de idioma y los modos clean y verbatim. El autor es Lucasgitguy-co y se distribuye bajo licencia Apache 2.0.

Con 456 millones de parámetros, el modelo está pensado para ejecutarse en CPU y GPU de gama media con latencias razonables. La build GGUF ocupa 0,53 GB en Q8_0 y 0,94 GB en F16, y está probada en Windows y Linux sin tarjeta gráfica, así como en Linux con una NVIDIA Tesla T4. Su relevancia radica en la cobertura de idiomas poco representados (galés y suajili) y en la disponibilidad de un runtime ligero (transcribe.cpp) que permite integrar ASR en entornos sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento del habla; no se detalla en la información) |
| Parámetros totales | 456.018.823 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0, GGUF F16 (builds adicionales: Safetensors fp32, MLX 8-bit) |
| Idiomas soportados | árabe, galés, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, suajili, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors y MLX en repositorios hermanos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de encoder/decoder, atención, etc.). Se trata de una cuantización del modelo base Cohere Transcribe 2.0 Nano, al que el autor ha añadido dos idiomas: galés y suajili. El entrenamiento se apoya en conjuntos de datos públicos citados en la model card: google/fleurs, fixie-ai/common_voice_17_0 y espnet/yodas2.1.

El autor impuso un límite estricto durante el entrenamiento: ningún idioma original debía empeorar de forma medible en FLEURS. Según los resultados publicados, el criterio no se cumple para neerlandés, polaco, portugués y vietnamita, que empeoran entre 0,4 y 0,7 puntos. Las marcas de tiempo a nivel de palabra se desplazan una media de 5 ms respecto al modelo original, medido sobre 1.906 fronteras de palabra en los clips de referencia de Cohere.

## Capacidades

- Reconocimiento automático del habla en 16 idiomas (14 del modelo original más galés y suajili).
- Marcas de tiempo a nivel de palabra.
- Detección automática de idioma.
- Dos modos de transcripción: clean y verbatim.
- Ejecución en CPU sin tarjeta gráfica (Windows y Linux probados) y con GPU NVIDIA en Linux.
- Compatible con macOS según el autor (velocidad comparable a la build MLX).
- No se documentan capacidades de tool calling, agentes ni multimodalidad distinta del audio.

## Casos de uso

- Transcripción de reuniones en CPU: el build Q8_0 ocupa 0,8-0,9 GB de memoria en procesadores de 4 núcleos y procesa aproximadamente 8-9 segundos de audio por segundo de cómputo, suficiente para transcribir reuniones en segundo plano en servidores sin GPU.
- Generación de borradores de subtítulos en inglés, español, francés o italiano: con tasas de error de palabras del 4-5 % en FLEURS, el resultado sirve como primera versión que requiere revisión humana antes de publicar.
- Búsqueda y archivado de audio en gallego, suajili u otros idiomas europeos de menor cobertura: las transcripciones, aunque con errores del 28 % en galés, permiten indexar y recuperar contenido por palabras clave.
- Procesamiento por lotes en máquinas virtuales de bajo coste: la build GGUF Q8_0 en Linux con CPU procesa audio a 9x en tiempo real, adecuada para trabajos nocturnos sobre grandes archivos de audio en infraestructura sin aceleración.
- Integración en aplicaciones de escritorio Windows/Linux: el paquete transcribe-cpp se instala mediante pip y no requiere controladores de GPU, lo que simplifica su distribución en herramientas locales de dictado o notas de voz.
- Investigación lingüística comparativa en idiomas de bajos recursos: el modelo permite obtener transcripciones automáticas de corpus de galés y suajili con un coste computacional mínimo en un Tesla T4 (118x tiempo real).
- Transcripción en tiempo cuasi-real en GPU de gama modesta: en una Tesla T4 el modelo procesa audio a 118x, lo que permite cubrir niveles de streaming con margen amplio.

## Benchmarks y rendimiento

Tasa de error de palabra en porcentaje (tasa de error de carácter para japonés, coreano y chino); menor es mejor. Los datos de galés y suajili usan los mismos clips y puntuación que los modelos Rumble del autor.

| Prueba | Original Nano | Rumble 2.1 | Rumble 2.2 | Rumble 2.3 | 2x2 Nano |
|---|---:|---:|---:|---:|---:|
| Galés, FLEURS | 103,7 | 38,2 | 36,4 | 33,4 | 28,2 |
| Galés, Common Voice | 106,3 | 56,0 | 38,3 | 34,0 | 28,5 |
| Suajili, FLEURS | 93,7 | 26,6 | 28,4 | 30,8 | 16,9 |
| Suajili, Common Voice | 111,1 | 47,5 | 42,6 | 44,8 | 23,8 |

Comparativa de los 14 idiomas originales (300 clips de FLEURS por idioma):

| Idioma | Original Nano | 2x2 Nano | Cambio, intervalo 95 % | Veredicto |
|---|---:|---:|---:|---|
| Árabe | 11,1 | 11,3 | -0,4 a +0,6 | sin cambio claro |
| Chino | 9,2 | 9,6 | -0,1 a +0,8 | sin cambio claro |
| Neerlandés | 5,6 | 6,0 | +0,1 a +0,8 | peor |
| Inglés | 4,8 | 5,0 | -0,0 a +0,5 | sin cambio claro |
| Francés | 4,8 | 4,9 | -0,3 a +0,5 | sin cambio claro |
| Alemán | 4,0 | 4,3 | -0,1 a +0,7 | sin cambio claro |
| Griego | 8,0 | 8,5 | -0,0 a +0,9 | sin cambio claro |
| Italiano | 2,1 | 2,2 | -0,1 a +0,4 | sin cambio claro |
| Japonés | 4,2 | 4,3 | -0,3 a +0,5 | sin cambio claro |
| Coreano | 5,1 | 4,9 | -0,4 a -0,0 | mejor |
| Polaco | 6,1 | 6,8 | +0,1 a +1,3 | peor |
| Portugués | 3,9 | 4,3 | +0,2 a +0,7 | peor |
| Español | 3,3 | 3,5 | -0,2 a +0,4 | sin cambio claro |
| Vietnamita | 5,2 | 5,5 | +0,1 a +0,7 | peor |

En 200 clips de Common Voice por idioma (grabaciones más difíciles), las degradaciones son mayores: neerlandés de 2,9 a 4,9; vietnamita de 8,6 a 11,6; polaco de 6,8 a 7,9; griego de 14,2 a 14,9.

Comparativa de builds (tasa de error en porcentaje sobre 20 clips de FLEURS por idioma):

| Build | Galés | Suajili | Neerlandés | Inglés | Polaco | Griego | Velocidad | Memoria |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Safetensors fp32 | 24,0 | 15,3 | 6,0 | 6,4 | 5,6 | 8,0 | 20-29x | 3,4 GB |
| GGUF F16 | 24,2 | 14,9 | 6,0 | 6,4 | 5,6 | 8,0 | 31-49x | no medido |
| GGUF Q8_0 | 23,8 | 14,9 | 6,0 | 6,4 | 5,1 | 8,0 | 10-48x | no medido |
| MLX 8-bit | 24,4 | 16,1 | 6,2 | 6,4 | 5,6 | 8,2 | 31-52x | 3,9 GB |
| GGUF Q8_0, Windows, solo CPU | 24,2 | 14,4 | 6,0 | 6,4 | 5,6 | 8,0 | 8x | 0,8 GB |
| GGUF Q8_0, Linux, solo CPU | 24,0 | 14,9 | 6,0 | 6,4 | 5,6 | 8,2 | 9x | 0,9 GB |
| GGUF Q8_0, Linux, Tesla T4 | 23,8 | 14,9 | 6,0 | 6,4 | 5,6 | 8,0 | 118x | 0,7 GB |

## Requisitos de hardware

- Memoria en CPU: 0,8 GB (Windows) y 0,9 GB (Linux) con GGUF Q8_0 en modo solo procesador; 3,4 GB con Safetensors fp32; 3,9 GB con MLX 8-bit en Apple silicon.
- GPU recomendadas: Tesla T4 (probada por el autor, 118x tiempo real, 0,7 GB). El autor indica que las GPU NVIDIA requieren la instalación con transcribe-cpp[cu12] y la URL de índice extra indicada en la model card.
- GPU no probadas: tarjetas gráficas en Windows, y GPU AMD o Intel no han sido testadas.
- Cabe en CPU: sí; el modelo está diseñado para ejecutarse sin tarjeta gráfica en Windows y Linux (procesadores de 4 núcleos probados).
- Opciones de despliegue: transcribe.cpp (versión 0.6.0 probada), con soporte para GGUF; builds alternativas en safetensors para transformers y MLX para Apple silicon.
- Latencia y throughput: 8x (CPU Windows), 9x (CPU Linux), 10-48x (GGUF Q8_0 en MacBook Air M4, con variación entre ejecuciones), 31-49x (GGUF F16 en MacBook Air M4), 118x (Tesla T4). La unidad es segundos de audio por segundo de cómputo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| cohere-transcribe-2x2-nano-GGUF | 456M | 16 (añade galés y suajili) | Apache 2.0 | GGUF, safetensors, MLX | Galés FLEURS 28,2; Suajili FLEURS 16,9 |
| Cohere Transcribe 2.0 Nano (original) | no disponible | 14 | no disponible en la información | safetensors | Inglés FLEURS 4,8; Galés FLEURS 103,7; Suajili 93,7 |
| Rumble 2.3 (del mismo autor) | no disponible | Galés y suajili (como mínimo) | no disponible en la información | no disponible | Galés FLEURS 33,4; Suajili FLEURS 30,8 |
| Rumble 2.2 | no disponible | Galés y suajili | no disponible | no disponible | Galés FLEURS 36,4; Suajili 28,4 |
| Rumble 2.1 | no disponible | Galés y suajili | no disponible | no disponible | Galés FLEURS 38,2; Suajili 26,6 |

## Limitaciones y advertencias

- Rendimiento insuficiente para subtítulos sin revisión en galés: más de una de cada cuatro palabras es incorrecta (28,2 % en FLEURS).
- En suajili, una de cada seis palabras es incorrecta en FLEURS (16,9 %) y una de cada cuatro en Common Voice (23,8 %).
- Regresión en cuatro idiomas originales: neerlandés, polaco, portugués y vietnamita empeoran entre 0,4 y 0,7 puntos en FLEURS respecto al original; en Common Voice, la degradación es mayor (neerlandés de 2,9 a 4,9; vietnamita de 8,6 a 11,6).
- Errores en números: el autor documenta un caso en el que "120" se transcribió como "170".
- Si solo se necesitan los 14 idiomas originales, el autor recomienda usar el modelo de Cohere en lugar de esta variante.
- El autor aclara que esta versión es independiente y no está fabricada, revisada ni soportada por Cohere.
- La build GGUF no está probada en GPU bajo Windows, ni en tarjetas AMD o Intel.
- La velocidad en Mac varía notablemente entre ejecuciones (de 10x a más de 30x con Q8_0).
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones documentadas adicionales.
- No se dispone de información sobre sesgos específicos detectados.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-GGUF
- Modelo base en safetensors: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano
- Modelo original de Cohere: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Build MLX: https://huggingface.co/Lucasgitguy-co/cohere-transcribe-2x2-nano-MLX
- Modelos Rumble del autor: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Índice de paquetes cu12 de transcribe.cpp: https://handy-computer.github.io/transcribe.cpp/whl/cu12
- Datasets citados: google/fleurs, fixie-ai/common_voice_17_0, espnet/yodas2.1
