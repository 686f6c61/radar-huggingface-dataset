# Jadson/alba-lfm3-2bits-onnx

## Resumen

Alba LFM3-2bits ONNX es una variante cuantizada a 2 bits, en formato ONNX, de LiquidAI/LFM3-Audio-2B, el modelo de audio y voz de 2.000 millones de parametros de Liquid AI. La publica el usuario Jadson como insumo para Alba Web, un asistente de voz que se ejecuta integramente en el navegador sobre WebGPU, donde el limite de memoria y de descarga en el dispositivo obliga a comprimir el decoder.

El repositorio contiene el decoder requantizado a 2 bits mediante el operador MatMulNBits con bloque de 32, mas tres grafos laterales (audio_encoder, depth_decoder y codec_decoder) convertidos de fp32 a fp16. El conjunto pesa aproximadamente 1,23 GB, de los que 719.078.144 B corresponden al decoder en 2 bits. Se trata de pesos derivados del modelo base, no de un ajuste fino: el autor indica que el modelo full-duplex en portugues sigue en entrenamiento.

Su relevancia para evaluacion es sobre todo metodologica y asignada a un nicho: muestra un pipeline reproducible de cuantizacion agresiva y conversion a fp16 de submodelos de audio para inferencia local en navegador. El propio autor advierte de una perdida de calidad notable frente a la cuantizacion de 4 bits, por lo que no sirve como referencia de rendimiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de LFM3-Audio-2B (decoder, audio encoder, depth decoder y codec decoder) con MatMulNBits de 2 bits |
| Parametros totales | 2.000 millones (modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (decoder, MatMulNBits, bloque de 32); fp16 en grafos laterales |
| Idiomas soportados | no disponible (el ajuste fine-tuning full-duplex en portugues esta en entrenamiento) |
| Licencia | LFM Open License v1.0 (uso comercial gratuito bajo 10 M USD/ano de ingresos) |
| Formato de pesos | ONNX externo (.onnx + .onnx_data); variante total ~1,23 GB |

## Arquitectura y entrenamiento

El modelo deriva de LFM3-Audio-2B de Liquid AI, cuyo diseno interno no se detalla en la informacion disponible. Los artefactos publicados se organizan en cuatro componentes: decoder_q2.onnx con su fichero de datos, el propio decoder requantizado a 2 bits, y los grafos audio_encoder_f16, depth_decoder_f16 y codec_decoder_f16, convertidos de fp32 a fp16 con entradas y salidas que permanecen en fp32.

La cuantizacion es post-entrenamiento y sin entrenamiento de compensacion: se parte de los pesos float publicados del modelo base y se aplica MatMulNBits con bloque de 32. El autor reporta un error relativo medio de tensor de aproximadamente 0,358 para el tramo de 2 bits, frente a ~0,09 en la variante de 4 bits. La validacion de los grafos fp16 frente a los originales fp32 da un error relativo L2 <= 0,084 % y una correlacion > 0,999999. No se documentan datos de entrenamiento (tokens, composicion del dataset) ni etapas de RLHF o DPO para este repositorio.

## Capacidades

- Generacion de audio y voz: el paquete conserva el decoder, el audio encoder, el depth decoder y el codec decoder del modelo de audio base.
- Modo duplex: el autor indica que estos pesos corresponden al modelo base sin el ajuste fine-duplex en portugues.
- Ejecucion en navegador: grafo ONNX pensado para WebGPU, dimensionado para descarga y memoria de dispositivo limitadas.
- Inferencia de entrada de audio: el audio encoder en fp16 permite procesar audio recibido antes del decoder.
- Decodificacion de codigo acustico: el codec_decoder reconstruye la senal de audio a partir de tokens del modelo.
- Generacion de texto y otras capacidades del LFM3: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de voz en navegador: el paquete completo (~1,23 GB) esta optimizado para WebGPU, de modo que un asistente de voz puede ejecutarse en el cliente sin subir audio a un servidor, lo que reduce el coste de infraestructura y la exposicion de datos personales.
- Transcripcion y respuesta hablada en aplicaciones web ligeras: el audio_encoder y el codec_decoder en fp16 permiten entrada y salida de voz con un presupuesto de memoria ajustado a un navegador de escritorio.
- Prototipado de pipelines de audio en ONNX Runtime Web: util como referencia para medir latencia de decodificacion en WebGPU y para validar el empaquetado de modelos con ficheros .onnx_data externos.
- Pruebas de cuantizacion a 2 bits como linea base de investigacion: el error relativo documentado (~0,358) sirve para comparar estrategias de cuantizacion agresiva en modelos de 2.000 millones de parametros antes de decidir si merece la pena un entrenamiento de compensacion.
- Evaluacion de degradacion en nombres propios y vocabulario raro: el autor senala que estas categorias son las mas afectadas, por lo que el modelo permite estudiar el sesgo de un decodificador de 2 bits en entidades y terminos poco frecuentes.
- Despliegue en dispositivos con menos de 4 GB disponibles: frente a la variante de 4 bits, el tamano reducido permite cargar el decoder en equipos integrados o portatiles sin GPU dedicada cuando la calidad no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son los de fidelidad de la conversion y la cuantizacion:

| Metrica | Valor |
|---|---|
| Error relativo medio de tensor, variante 2 bits | ~0,358 |
| Error relativo medio de tensor, variante 4 bits | ~0,09 |
| Error relativo L2 de grafos fp16 vs. fp32 | <= 0,084 % |
| Correlacion de grafos fp16 vs. fp32 | > 0,999999 |
| Tamano del decoder en 2 bits | 719.078.144 B |
| Tamano total de la variante 2 bits | ~1,23 GB |

## Requisitos de hardware

- Almacenamiento y memoria: ~1,23 GB de ficheros para cargar la variante completa; el decoder en 2 bits ocupa 719.078.144 B.
- VRAM estimada: no disponible. Al estar cuantizado a 2 bits y pensado para WebGPU, la huella esperada es de aproximadamente 1,2-1,5 GB si se mantienen los grafos fp16 y el decoder en 2 bits, pero no hay medicion publicada.
- GPU de consumo: sin datos de ejecucion en RTX 4090, RTX 4070 u otras; el autor no reporta pruebas en tarjetas concretas.
- GPU de centro de datos: no disponible; no hay documentacion de ejecucion en A100, H100 u equivalentes.
- Despliegue: ONNX Runtime con backend WebGPU; tambien ejecutable con ONNX Runtime nativo en CPU o GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay ficheros GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Contexto | Licencia |
|---|---|---|---|---|---|
| Alba LFM3-2bits ONNX (este repo) | 2.000 M (base) | ONNX | 2 bits + fp16 | no disponible | LFM Open License v1.0 |
| LiquidAI/LFM3-Audio-2B | 2.000 M | no disponible | fp32 original | no disponible | LFM Open License v1.0 |
| Variante 4 bits de Alba (referida por el autor) | 2.000 M (base) | ONNX | 4 bits | no disponible | LFM Open License v1.0 |

La diferencia principal frente a los dos anteriores es el tamano y la calidad: el repo 2 bits reduce el peso hasta ~1,23 GB a costa de un error relativo de tensor de ~0,358 frente a ~0,09 en la variante de 4 bits. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad significativa: la cuantizacion a 2 bits sin entrenamiento de compensacion degrada la salida frente a 4 bits; los nombres propios y las palabras raras son los casos mas afectados.
- No es el modelo final entrenado: el ajuste full-duplex en portugues anunciado por el autor aun no existe en peso; sustituira a estos pesos cuando se cierre el entrenamiento.
- Riesgo de alucinacion y errores en entidades: sin datos de evaluacion, asumir comportamiento degradado en transcripcion de nombres propios y terminos tecnicos.
- Idiomas: no se especifica la cobertura de idiomas del repositorio; el modelo base es de liquid AI y el ajuste pendiente es en portugues, por lo que el uso en castellano no esta validado.
- Contexto: no se documenta longitud de ventana, lo que impide planificar conversaciones largas.
- Licencia: LFM Open License v1.0 permite uso comercial gratuito solo por debajo de 10 millones de USD de ingresos anuales; por encima se requiere licencia comercial con Liquid AI. El repositorio no concede derechos adicionales.
- Estado del repositorio: 0 descargas y 0 likes, creado el 29 de diciembre de 2026; no hay historial de pruebas de terceros que avale la estabilidad de los grafos.
- Compatibilidad: los grafos .onnx_data externos exigen cargar los ficheros asociados junto al .onnx; un empaquetado incorrecto rompe la carga en ONNX Runtime Web.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jadson/alba-lfm3-2bits-onnx
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-Audio-2B (referencia en la model card del modelo base; no se ha encontrado un enlace directo en la informacion proporcionada)
