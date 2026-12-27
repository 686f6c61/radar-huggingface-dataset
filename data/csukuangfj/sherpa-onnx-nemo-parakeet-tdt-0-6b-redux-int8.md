# csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int8

## Resumen

`sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int8` es un paquete ONNX de reconocimiento automático de voz (ASR) offline derivado de Moondream's Parakeet Redux, que a su vez es una versión ternaria de 1,58 bits de NVIDIA parakeet-tdt-0.6b-v3. Lo publica el usuario csukuangfj en Hugging Face como exportación lista para usar con la librería sherpa-onnx, una de las herramientas de referencia para despliegue en local de modelos de voz.

El modelo emplea una arquitectura transducer TDT (Token-and-Duration Transducer) con encoder, decoder y joiner, y un vocabulario de 8193 tokens. Soporta 25 idiomas europeos, incluidos el castellano, el catalán, el portugués, el alemán, el francés y el maltés. En esta variante int8, el encoder se cuantiza a 8 bits mientras que el decoder y el joiner mantienen la precisión del checkpoint base; el tamaño del repositorio es de 2,6 GB.

Es relevante ahora porque permite ejecutar ASR multilingüe de calidad razonable en CPU y en dispositivos de borde sin dependencia de servicios en la nube, con cuantizaciones que van desde fp32 hasta INT2 experimental en el encoder. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transducer TDT (encoder, decoder, joiner) exportado a ONNX |
| Parámetros totales | no disponible (el nombre indica 0,6b sobre el modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; se recomienda fragmentar audio en tramos de 15-20 s cortados en silencios |
| Tipos de cuantización | fp32, int8 (esta variante), int4 en encoder y int2 experimental en encoder |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX con pesos externos (`.weights`), plus `tokens.txt` y archivos auxiliares |

## Arquitectura y entrenamiento

La arquitectura es un transducer offline TDT (Token-and-Duration Transducer) heredado de NVIDIA parakeet-tdt-0.6b-v3. Moondream Parakeet Redux mantiene la misma arquitectura y el vocabulario de 8193 tokens, pero entrena una versión ternaria de 1,58 bits en la que cada peso lineal del encoder y de las convoluciones pointwise del encoder toma valores en {-1, 0, +1}, con una escala por grupo de 128 columnas. El checkpoint original pesa aproximadamente 178 MB.

Como ONNX Runtime no dispone de kernels ternarios, esta exportación descomprime el empaquetado ternario a un grafo denso y después lo cuantiza. En esta variante int8, el encoder se cuantiza a 8 bits con pesos externos (`encoder.int8.weights`), y el decoder y el joiner también se exportan en int8. Antes de la cuantización, las capas pointwise Conv1d no agrupadas, sin stride y sin padding se reescriben como operaciones MatMul equivalentes; las convoluciones depthwise y de subsampling se mantienen en float32. Las activaciones permanecen también en float32. El grafo se exporta cargando directamente el checkpoint de Redux, no cuantizando la versión fp32 de v3.

El entrenamiento concreto, el número de tokens y la composición del dataset utilizados por el modelo base no aparecen en la información proporcionada. El export no aplica entrenamiento adicional: es una conversión y cuantización de pesos.

## Capacidades

- Transcripción de voz a texto (ASR offline) en 25 idiomas europeos.
- Reconocimiento de inglés, castellano, alemán, francés, maltés, griego, entre otros del bloque europeo.
- Arquitectura transducer con decoder TDT que incorpora duraciones, lo que permite mejorar el alineado temporal frente a un transducer clásico.
- Funciona sobre audio WAV de 16 kHz mono, con decodificación por stream.
- Integración directa con sherpa-onnx, que permite despliegue en local sin GPU.
- No incluye capacidades de generación de texto, tool calling, agentes, visión, audio clasificación ni reconocimiento de idioma: el modelo transcribe y no informa qué idioma ha detectado.

## Casos de uso

- Transcripción de reuniones en local: usando el paquete int8 con sherpa-onnx, se procesan grabaciones a 16 kHz fragmentadas en tramos de 15-20 segundos cortados en silencios, sin enviar audio a terceros.
- Subtitulado de vídeo para algunos de los 25 idiomas cubiertos: se decodifica la pista de audio y se genera texto con alineación temporal aprovechando el decoder TDT.
- Voice notes en aplicaciones de mensajería: transcripción en el dispositivo sin conexión a internet, útil para clientes que priorizan privacidad o entornos sin red.
- Atención al cliente multilingüe: para el catálogo de idiomas europeos, se emplea como primer ASR saliente y se combina con un modelo de texto separado para la respuesta.
- Accesibilidad y dictado: captura de voz en aplicaciones de escritorio con sherpa-onnx sobre CPU, sin necesidad de GPU.
- Transcripción de grabaciones de campo o entrevistas etnográficas en zonas sin cobertura, ejecutando el modelo en un portátil o mini-PC con 2,6 GB de disco disponibles.
- Evaluación de pipelines ASR: como referencia de calidad frente a la versión v3 int8 o Ultra int8, dado que la model card del propio export proporciona errores por idioma sobre FLEURS.

## Benchmarks y rendimiento

Datos del propio export sobre FLEURS test, 300 clips deterministas por idioma, sin puntuación y en minúsculas. WER en %. Son cifras del proyecto del export y no son directamente comparables con los benchmarks publicados por NVIDIA.

| Idioma | Redux int8 (este paquete) | Redux fp32 | v3 int8 | Ultra int8 |
|---|---|---|---|---|
| Inglés | 13.86 | 7.62 | 11.16 | 8.51 |
| Alemán | 11.00 | — | 6.84 | 5.20 |
| Francés | 10.97 | — | 8.69 | 7.48 |
| Español | 5.04 | — | 4.55 | 3.81 |
| Maltés | 39.74 | — | 56.41 | 44.74 |
| Griego | 49.46 | — | 46.64 | 45.19 |
| Media de los seis | 21.68 | — | 22.38 | 19.16 |

Redux int8 supera a v3 int8 en maltés por 16,7 puntos y queda por detrás en inglés, alemán, francés y griego; la media de los seis idiomas está ligeramente por encima de v3 int8. Frente a Ultra int8 pierde en todos los idiomas salvo el maltés.

## Requisitos de hardware

- VRAM estimada: el paquete int8 de encoder más decoder y joiner int8 está pensado para ejecución en CPU; con sherpa-onnx se puede ejecutar sin GPU. La versión fp32 o los paquetes con encoder int4/int2 requieren más memoria si se ejecutan en GPU.
- GPU recomendadas: no se especifica una GPU concreta; por el perfil del paquete (ONNX, sherpa-onnx, audio fingerprint 16 kHz mono) es un modelo orientado a CPU y dispositivos de borde. Cualquier GPU con soporte de ONNX Runtime (RTX 4090, A100, H100) puede ejecutarlo si se quiere acelerar, pero no es el escenario objetivo.
- Compatibilidad con consumer GPU: irrelevante para el caso de uso; el modelo está diseñado para correr en CPU.
- Opciones de despliegue: sherpa-onnx es la librería principal y la que documenta la model card. El paquete se ofrece en variantes fp32, int8, int4 y int2 experimental para el encoder; se recomienda usar la variante int8 o fp32 cuando se necesite el perfil de precisión documentado.
- Latencia y throughput: no disponibles en la información proporcionada. La model card advierte de que los graphes con cuantización INT4 o INT2 del encoder deben evaluarse por separado en precisión y tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Paquete | Idiomas | Licencia | Estado |
|---|---|---|---|---|
| Redux int8 (este) | sherpa-onnx ONNX int8 | 25 | CC-BY-4.0 | Publicado |
| Redux fp32 | sherpa-onnx ONNX fp32 | 25 | CC-BY-4.0 | Publicado |
| parakeet-tdt-0.6b-v3 (NVIDIA) | NeMo, no sherpa-onnx | Referencia base de 25 idiomas | Ver model card de NVIDIA | Fuente del encoder original |
| Moondream Parakeet Redux | Checkpoint ternario empaquetado | 25 | CC-BY-4.0 | Fuente de pesos |
| Ultra int8 (mencionado en la model card) | Referencia comparativa interna | mismo conjunto | no disponible | no disponible |

En cifras de WER de la tabla anterior, Ultra int8 supera en precisión a este paquete en cinco de los seis idiomas evaluados. Redux int8 es interesante cuando importa el tamaño de descarga (los pesos ternarios comprimen bien con bzip2 y el archivo es menor que el de Ultra int8) o en maltés.

## Limitaciones y advertencias

- La variante INT4 del encoder necesita evaluación separada de precisión y runtime; la documentación recomienda fp32 o int8 si se quiere el perfil documentado.
- El audio largo debe segmentarse en silencios en tramos de 15-20 s, no en ventanas fijas. Procesar una grabación completa como un solo clip degrada la calidad y hace crecer el uso de memoria; esta limitación se hereda del decoder offline de v3.
- El modelo transcribe y no informa del idioma detectado, por lo que el enrutado por idioma debe hacerse con otro componente.
- Las cifras de WER de la model card son del proyecto del propio export y no son directamente comparables con benchmarks publicados por NVIDIA.
- Riesgo de alucinación en ASR: no se documenta explícitamente, pero los WER en griego (49,46) y maltés (39,74) en esta variante int8 indican fiabilidad baja para esos idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar el requisito de atribución al distribuir productos.
- El export está etiquetado como `base_model: quantized:moondream/parakeet-redux`, lo que implica que la precisión depende de la calidad de la conversión ternaria a denso y de la cuantización posterior; no se proporciona una validación exhaustiva de todos los idiomas.
- No se han podido obtener datos adicionales (paper, entrenamiento, GPU recomendadas) de la información proporcionada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int8
- Modelo base (Moondream Parakeet Redux): https://huggingface.co/moondream/parakeet-redux
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
