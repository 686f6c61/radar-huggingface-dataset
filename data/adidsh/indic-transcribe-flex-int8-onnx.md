# adidsh/indic-transcribe-flex-int8-onnx

## Resumen

Indic Transcribe Flex INT8 es una versión cuantizada a INT8 en formato ONNX del modelo de reconocimiento automático de voz bodhan-ai/indic-transcribe-flex, publicada por el contribuidor adidsh. Su propósito es permitir transcripción de voz completamente offline en dispositivos móviles, sin enviar audio a servidores externos, cubriendo 27 lenguas de la India, incluyendo las 22 lenguas oficiales, el inglés indio y cuatro variedades de bajos recursos (bhojpuri, chhattisgarhi, haryanvi y bhili).

La arquitectura subyacente es Canary AED (Attention Encoder-Decoder) de NVIDIA, concretamente la variante canary-1b-v2, con un encoder FastConformer de 32 capas y un decoder Transformer autorregresivo de 24 capas. El paquete cuantizado reduce el checkpoint original de 4,55 GB en FP32 a 1,45 GB, un 68,1 % menos, manteniendo en FP32 las rutas sensibles a la precisión (submuestreo convolucional, LayerNorm, embeddings posicionales rotatorios y sumas residuales).

La relevancia actual reside en su orientación a edge-AI: el repositorio está diseñado como contrato de consumo para una app Android concreta, con manifiesto versionado, checksums SHA-256 y sesiones de ONNX Runtime en CPU. Es una pieza de despliegue más que un modelo de investigación, y su licencia derivada (Indic Open Model License v1.0) impone umbrales comerciales específicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Canary AED: encoder FastConformer de 32 capas + decoder Transformer de 24 capas |
| Parámetros totales | 1.229.877.232 (1,23 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de audio no especificada en la información) |
| Tipos de cuantización | INT8 dinámico W8A8 (activaciones dinámicas + pesos estáticos); rutas críticas en FP32 |
| Idiomas soportados | 27: en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur, bho, hne, bgc, bhb |
| Licencia | Indic Open Model License v1.0 (arquitectura base CC-BY-4.0) |
| Formato de pesos | ONNX (encoder.onnx y decoder.onnx); también etiquetado como gguf en los tags |

## Arquitectura y entrenamiento

El modelo es un sistema AED (attention encoder-decoder) heredado de NVIDIA Canary-1B-v2. El encoder FastConformer procesa el audio con bloques de submuestreo convolucional seguidos de 32 capas de atención, mientras que el decoder Transformer de 24 capas genera la transcripción de forma autorregresiva condicionada por un token de idioma. La cuantización afecta a 530 capas `nn.Linear` (289 en el encoder, 241 en el decoder), convertidas a operaciones `MatMulInteger` de ONNX Runtime, con 1.060 tensores de pesos INT8 y cuantización dinámica de activaciones mediante nodos `DynamicQuantizeLinear`. Las LayerNorm, las convoluciones de submuestreo, las RoPE y las conexiones residuales permanecen en FP32.

No se dispone de información sobre el volumen de tokens de audio, la composición exacta del dataset de entrenamiento ni si el modelo upstream empleó RLHF o DPO; esos datos corresponden a la model card del modelo base bodhan-ai/indic-transcribe-flex, no incluida en la información proporcionada. El vocabulario multilingüe es SentencePiece con 7.152 piezas, y el paquete incluye configuración de generación autorregresiva y tokens de prompt por idioma.

## Capacidades

- Transcripción de voz a texto en 27 lenguas de la India, incluidas las 22 oficiales y el inglés indio.
- Identificación automática de idioma en el audio, con menor fiabilidad en fragmentos cortos (menos de 2 segundos) entre variedades del norte de la India.
- Paso explícito de token de idioma como prompt cuando la lengua es conocida, para evitar errores de identificación.
- Dictado en tiempo real mediante troceado adaptativo del audio (chunking), no mediante estados de streaming nativos de la arquitectura Canary.
- Inferencia 100 % local y offline en CPU ARM64, sin llamadas de red.
- Verificación de integridad mediante SHA-256 y manifiesto versionado para despliegue determinista.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Dictado offline en apps Android: integración mediante ONNX Runtime CPU con sesiones `CanaryAedEngine.kt`, útil para notas de voz y campos de texto por voz sin conexión y con privacidad total del audio.
- Transcripción de reuniones y entrevistas en lenguas indias: el modelo cubre conversación de un solo hablante, escenario para el que está optimizado, y permite generar actas locales sin subir grabaciones a la nube.
- Atención al ciudadano en administraciones multilingües: transcripción de consultas en hindi, tamil, bengala o urdu con identificación de idioma, para enrutar y documentar casos.
- Subtitulado de contenido audiovisual regional: generación de subtítulos en lenguas oficiales indias a partir de audio de un hablante, con el paquete INT8 ejecutándose en servidores de bajo coste o en el propio dispositivo.
- Investigación de campo y encuestas: captura de respuestas habladas en variedades de bajos recursos como bhojpuri, chhattisgarhi, haryanvi y bhili en zonas sin conectividad, con almacenamiento y verificación local de los modelos.
- Aplicaciones de accesibilidad: entrada por voz para personas con movilidad reducida en dispositivos de gama media con 4 GB de RAM, gracias al tamaño reducido del paquete (1,45 GB de pesos).
- Despliegue en kioscos o terminales sin red: transcripción de comandos o formularios hablados en entornos con requisitos de privacidad, usando la verificación de checksums del manifiesto antes de cargar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, CER ni comparaciones numéricas con otros sistemas.

## Requisitos de hardware

- VRAM/RAM estimada: inferencia en CPU; se requieren al menos 4 GB de RAM total del sistema y 2 GB libres durante la inferencia según el autor.
- Almacenamiento: más de 2,0 GB libres para la descarga y verificación; pesos cuantizados de 1,45 GB (encoder 1,04 GB, decoder 427,5 MB).
- GPU: no se documenta soporte GPU; el paquete está orientado a ONNX Runtime CPU.
- CPU: procesador ARM64-v8a como requisito mínimo para el escenario móvil.
- Cabe en dispositivos de consumo: sí, en móviles ARM64 con 4 GB de RAM; no se especifican requisitos para RTX 4090, A100 o H100.
- Despliegue: ONNX Runtime (CPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| Indic Transcribe Flex INT8 (este) | 1,23 mil millones | 27 lenguas indias + inglés | ONNX INT8 | Indic Open Model License v1.0 | no disponible |
| bodhan-ai/indic-transcribe-flex (upstream) | 1,23 mil millones | 27 lenguas indias + inglés | safetensors FP32 (4,55 GB) | Indic Open Model License v1.0 | no disponible |
| nvidia/canary-1b-v2 (arquitectura base) | no disponible | no disponible | no disponible | CC-BY-4.0 | no disponible |

La comparación se limita a la línea de procedencia porque la información disponible no incluye métricas de rendimiento ni otros modelos ASR comparables con datos verificables.

## Limitaciones y advertencias

- Optimizado para habla conversacional de un solo hablante; solapamiento de voces o distorsión de fondo intensa degradan la salida.
- La identificación automática de idioma en fragmentos de menos de 2 segundos puede tener baja confianza entre variedades índicas del norte; se recomienda forzar el token de idioma cuando se conozca.
- El streaming es simulado mediante troceado adaptativo, no nativo; puede introducir latencia y cortes en la segmentación.
- Requiere ARM64-v8a y al menos 4 GB de RAM; no apto para dispositivos de gama muy baja.
- Licencia "other": el uso comercial self-hosted está permitido, pero productos con más de 500 millones de usuarios activos mensuales o más de 250 millones de dólares de ingresos anuales requieren una licencia comercial separada.
- Riesgo de alucinación en transcripciones con audio ruidoso o lenguas de bajos recursos con pocos datos, aunque no se cuantifica en la información disponible.
- Es un derivado cuantizado, no un modelo fundacional original; los derechos y la arquitectura pertenecen a Bodhan AI y NVIDIA, y deben preservarse las atribuciones de NOTICE.md.
- No se documentan sesgos específicos ni evaluaciones de robustez por lengua.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adidsh/indic-transcribe-flex-int8-onnx
- Modelo upstream: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Arquitectura base: https://huggingface.co/nvidia/canary-1b-v2
- Licencia de la arquitectura base: https://creativecommons.org/licenses/by/4.0/
- Licencia del modelo: incluida en el repositorio como LICENSE (Indic Open Model License v1.0)
