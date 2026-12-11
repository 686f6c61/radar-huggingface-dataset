# My-Name-Is-Jeff/vitrine-sing

## Resumen

Vitrine Sing es un conjunto de tres modelos de separación de fuentes de audio orientados a la extracción de la pista vocal, empaquetados en formato Core ML para su ejecución local en iPhone. El repositorio, publicado por el usuario My-Name-Is-Jeff, es un espejo del modelo original Darkkos/spoti-sing, mantenido para que la aplicación Vitrine pueda descargarlo. El objetivo es permitir karaoke en tiempo real sobre canciones en reproducción, atenuando la voz sin que el audio abandone el dispositivo.

La pieza central es una exportación de Mel-Band RoFormer con el checkpoint vocal de KimberleyJensen, junto a una variante optimizada para el Neural Engine (ANE) y un modelo ligero basado en Mini-BS-RoFormer-18M de HiDolen para iPhones más antiguos. Los modelos no reciben audio directamente: operan sobre un espectro STFT de forma `[1, 2050, 201, 2]` y devuelven el espectro vocal de la misma forma, dejando el cálculo de la STFT a la aplicación anfitriona.

El interés de esta ficha es doble: documenta una conversión Core ML (coremltools 9) con cuantización paletizada a 6 bits y fp16 que mantiene una calidad de 14,58 dB SDR, y sirve como referencia de despliegue de separación de fuentes en hardware móvil con latencias de 226-359 ms por ventana de 1,5 s en un iPhone 15 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (modelo principal y ANE); BS-RoFormer (modelo ligero) |
| Parametros totales | No disponible para el modelo principal; 17,9 M para el modelo ligero |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 2 s por inferencia (forma de entrada `[1, 2050, 201, 2]`) |
| Tipos de cuantizacion | fp16 (ANE y ligero); pesos paletizados a 6 bits agrupados por 16 canales (ANE); float32 de referencia (modelo principal) |
| Idiomas soportados | No aplica (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `.mlmodelc` compilado para Core ML (weight.bin, model.mil, metadata.json, coremldata.bin) |

## Arquitectura y entrenamiento

El modelo principal es Mel-Band RoFormer, una arquitectura transformer con atención rotatoria aplicada sobre bandas mel, en la variante entrenada para separación vocal por KimberleyJensen. La conversión a Core ML conserva únicamente el núcleo espectral: la aplicación calcula la STFT (2048 puntos, ventana Hann, hop 441) y el modelo estima la máscara vocal sobre el espectro. El checkpoint original está bajo licencia MIT y fue convertido con coremltools 9 siguiendo el trabajo de john-rocky/coreai-model-zoo.

La variante ANE reescribe el grafo para ejecutarse íntegramente en el Neural Engine: tensores en layout `(B, C, 1, S)`, convoluciones 1×1 para las capas lineales, embedding rotatorio plegado en las proyecciones, atención dividida por cabeza y todas las operaciones en fp16. Para evitar desbordamiento en fp16, cada RMSNorm divide la fila por su propio máximo antes de normalizar (operación invariante a escala). Los pesos se paletizan a 6 bits con grupos de 16 canales. El modelo ligero es el stem vocal de Mini-BS-RoFormer-18M (BS-RoFormer, 17,9 M de parámetros, entrenado sobre MUSDB18-HQ), del que solo se conserva el estimador de máscara vocal. No se documentan detalles sobre el número de tokens de entrenamiento ni sobre fases de RLHF o DPO, ya que se trata de un modelo de audio y no de lenguaje.

## Capacidades

- Separación de fuente vocal sobre espectrogramas STFT de canciones (extracción de la pista de voz).
- Funcionamiento completamente local en el dispositivo: ningún audio sale del iPhone.
- Tres variantes con el mismo contrato de entrada/salida (`spectrum` → `vocals_spectrum`), lo que permite intercambiarlas según el hardware.
- Ejecución en Neural Engine (variante ANE), liberando GPU y reduciendo el consumo térmico.
- Ejecución en CPU y GPU (modelo principal) para dispositivos sin Neural Engine.
- Modo ligero para iPhones antiguos con menor huella de memoria (unos 0,3 GB).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de procesamiento de audio especializado.

## Casos de uso

- Karaoke en tiempo real en iPhone: la aplicación reproduce la canción y pasa ventanas de 2 s al separador para atenuar la voz mientras suena, con latencias de 226-359 ms por ventana de 1,5 s en la variante ANE de un iPhone 15 Pro.
- Aplicaciones de práctica vocal: el usuario puede cantar sobre la base instrumental generada al vuelo, sin subir la canción a ningún servidor, lo que preserva la privacidad y evita costes de infraestructura.
- Remezcla y edición móvil: extracción de la pista vocal para crear versiones instrumentales o a capela directamente en el teléfono, útil en apps de edición de audio.
- DJing y mashups en directo: atenuación o aislamiento de la voz sobre la marcha en un dispositivo móvil, con la variante ANE manteniendo el teléfono frío durante sesiones largas.
- Accesibilidad auditiva: reducción del componente vocal para resaltar la instrumentación en contextos donde la voz enmascara otras señales de interés.
- Procesamiento por lotes en el dispositivo: separación de una biblioteca musical local sin conexión, usando el modelo ligero en dispositivos antiguos y el principal en los modernos.
- Integración en pipelines de investigación de separación de fuentes: servir como referencia de exportación Core ML de Mel-Band RoFormer para experimentos de despliegue en hardware Apple.

## Benchmarks y rendimiento

| Metrica | Modelo principal (GPU) | Modelo ANE | Modelo ligero |
|---|---|---|---|
| SDR frente a voces reales (4 extractos MUSDB18) | 14,61 dB | 14,58 dB | No disponible (calidad inferior, según el autor) |
| SDR frente a la salida del modelo principal | — | 34 dB | — |
| Latencia por ventana (iPhone 15 Pro) | 800-960 ms (GPU) | 226-359 ms por 1,5 s de canción | ~500 ms (CPU) / 240-280 ms (ANE) en una exportación previa |
| Tiempo de primera carga | No disponible | ~30 s (compilación); <0,5 s en cargas posteriores | No disponible |
| Memoria | No disponible | No disponible | ~0,3 GB |
| Coincidencia numérica con el checkpoint publicado | — | — | 135 dB en float32; 53 dB en fp16 sobre CPU |

## Requisitos de hardware

- Plataforma: iOS 18 o superior (Core ML specification 9, op set `ios18`).
- Dispositivo recomendado: iPhone con Neural Engine (iPhone 15 Pro medido) para la variante ANE.
- VRAM/memoria: el modelo ligero ocupa unos 0,3 GB; el principal pesa 489 MB en disco y el ANE 209 MB, sin cifras de memoria en ejecución publicadas.
- No cabe ni está pensado para GPU de escritorio: es un artefacto Core ML exclusivo de Apple.
- Despliegue: aplicación iOS con Core ML; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: la variante ANE procesa 1,5 s de canción en 226-359 ms, aproximadamente 4-6 veces más rápido en tiempo real que el modelo principal en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | SDR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vitrine Sing (principal) | Mel-Band RoFormer | No disponible | Ventana 2 s | 14,61 dB | MIT | Core ML, iOS 18 |
| Vitrine Sing (ANE) | Mel-Band RoFormer | No disponible | Ventana 2 s | 14,58 dB | MIT | Core ML, iOS 18 |
| Vitrine Sing (ligero) | BS-RoFormer | 17,9 M | Ventana 2 s | No disponible | MIT | Core ML, iOS 18 |
| KimberleyJSN/melbandroformer | Mel-Band RoFormer | No disponible | No disponible | No disponible | MIT | PyTorch (Hugging Face) |
| HiDolen/Mini-BS-RoFormer-18M | BS-RoFormer | 17,9 M | No disponible | No disponible | No disponible | PyTorch (Hugging Face) |

## Limitaciones y advertencias

- Solo separa la pista vocal; no extrae batería, bajo u otros stems.
- El modelo ligero presenta menor calidad: según el autor, deja pasar más voz y la música puede quedar por debajo de ella.
- La ventana de 2 s implica que la aplicación debe gestionar el solapamiento y la continuidad entre ventanas; no hay procesamiento de contexto largo.
- El modelo ligero se alimenta con una STFT de hop 441, distinta del hop 512 con el que fue entrenado, lo que puede afectar a la calidad.
- Dependencia estricta de iOS 18 y del Neural Engine para la variante rápida; en dispositivos sin ANE la latencia sube a 800-960 ms por ventana.
- El repositorio es un espejo de Darkkos/spoti-sing; la autoría del checkpoint original es de KimberleyJensen y la del modelo ligero de HiDolen, con licencia MIT en ambos casos según lo indicado.
- No se han publicado datos sobre sesgos, alucinación (no aplica a audio) ni comportamiento en idiomas, al ser un modelo de señal.
- La primera carga de la variante ANE requiere unos 30 s de compilación, lo que conviene tener en cuenta en la experiencia de usuario inicial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/My-Name-Is-Jeff/vitrine-sing
- Modelo original espejado: https://huggingface.co/Darkkos/spoti-sing
- Checkpoint vocal de KimberleyJensen: https://huggingface.co/KimberleyJSN/melbandroformer/tree/ac9b0614ab3cd7f77219e18ba494dfd93956c348
- Modelo ligero de HiDolen: https://huggingface.co/HiDolen/Mini-BS-RoFormer-18M/tree/d3ff400db0c72c236775ecc82e038f3117e52bf8
- Conversión de referencia: https://github.com/john-rocky/coreai-model-zoo/tree/5029e6df8100650fe175d3e276fffb0177754ca1/conversion/melband_roformer
- Repositorio de la aplicación Vitrine: https://github.com/My-Name-Is-Jeff/vitrine
- Paper de referencia (arXiv:2309.02612): https://arxiv.org/abs/2309.02612
