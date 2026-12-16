# dudiiiy/whisper-base.en-atco2-asr-ONNX

## Resumen

`dudiiiy/whisper-base.en-atco2-asr-ONNX` es una exportación a formato ONNX del modelo `jlvdoorn/whisper-base.en-atco2-asr`, un Whisper base en inglés afinado sobre el corpus ATCO2 de comunicaciones de control de tráfico aéreo (ATC). El modelo original lo desarrolló el usuario de Hugging Face jlvdoorn y esta variante la publica dudiiiy para su uso con Transformers.js directamente en el navegador, sin necesidad de backend de inferencia.

La relevancia de esta ficha radica en que combina un dominio muy específico (reconocimiento automático del habla en comunicaciones aire-tierra) con un formato de despliegue pensado para clientes web (WASM y WebGPU). El repositorio incluye variantes cuantizadas del encoder y del decoder para reducir el peso y facilitar la ejecución en dispositivos sin GPU dedicada.

El modelo se distribuye bajo licencia Apache 2.0, con un tamaño de repositorio de aproximadamente 0,3 GB y sin métricas de descargas ni valoraciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | no disponible (variante base de Whisper; el modelo original no detalla el recuento exacto en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper base trabaja con ventanas de audio de 30 s, pero no se detalla en la información proporcionada) |
| Tipos de cuantizacion | fp32 (encoder), 8-bit (`_quantized`, encoder y decoder para WASM), 4-bit (`_q4`, decoder para WebGPU) |
| Idiomas soportados | inglés (el sufijo `.en` del modelo base indica entrenamiento solo en inglés; no se listan otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento

El modelo subyacente es un Whisper base en su variante solo inglés (`.en`), es decir, un transformer encoder-decoder diseñado para transcripción automática de voz. Sobre esa base, el autor original (`jlvdoorn/whisper-base.en-atco2-asr`) realizó un ajuste fino supervisado con el corpus ATCO2, un conjunto de grabaciones reales de comunicaciones de control de tráfico aéreo. No se dispone en la información proporcionada de detalles sobre el número de tokens de audio empleados, la composición exacta del dataset ni si se aplicaron técnicas de optimización como RLHF o DPO, que en un modelo ASR no son habituales.

La contribución específica de esta variante (`dudiiiy/...-ONNX`) es la exportación a ONNX con varias configuraciones de precisión: un encoder en fp32, un encoder y decoder cuantizados a 8 bits para ejecución en WASM y un decoder cuantizado a 4 bits orientado a WebGPU. Esta segmentación permite elegir el equilibrio entre fidelidad y rendimiento según el entorno de ejecución, algo poco común en exportaciones de Whisper para navegador.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, especializado en el dominio de control de tráfico aéreo.
- Transcripción de audio en formato compatible con el pipeline de Transformers.js.
- Ejecución en navegador mediante Transformers.js, con soporte para WASM (CPU) y WebGPU (aceleración gráfica).
- Variantes cuantizadas para reducir el consumo de memoria y el tamaño de descarga.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente ASR.
- No se documentan capacidades multimodales más allá del audio de entrada y texto de salida.

## Casos de uso

- Transcripción de comunicaciones ATC en tiempo real o diferido: el ajuste fino sobre ATCO2 permite transcribir fraseología aeronáutica (indicativos, niveles de vuelo, rutas) con mayor precisión que un Whisper genérico, siempre que el audio esté en inglés.
- Aplicaciones web de transcripción sin backend: al estar exportado a ONNX para Transformers.js, se puede integrar en una página que transcriba audio directamente en el navegador del usuario, evitando enviar datos a servidores externos.
- Análisis post-vuelo y auditoría de comunicaciones: transcripción de grabaciones de torre para revisión de incidencias o cumplimiento normativo, con la ventaja de poder ejecutarse en un portátil sin GPU dedicada usando la variante WASM de 8 bits.
- Prototipado de asistentes para controladores aéreos: integración del modelo en una herramienta que convierta instrucciones habladas en texto estructurado para su posterior procesamiento.
- Investigación en ASR de dominio específico: uso como línea base afinada para comparar con modelos más grandes o con técnicas de adaptación al dominio aeronáutico.
- Educación y formación: transcripción de simulaciones de comunicaciones aire-tierra para generar material de estudio o evaluar la fraseología de los alumnos.
- Demos interactivas en el navegador: gracias a las variantes cuantizadas (8-bit para WASM, 4-bit para WebGPU), es viable publicar una demo ligera que no requiera infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB en total, y las variantes cuantizadas (8-bit y 4-bit) reducen aún más la huella en memoria.
- GPU recomendadas: no se especifican; la variante 4-bit del decoder está pensada para WebGPU, lo que permite usar GPUs integradas o dedicadas de consumo en el navegador.
- Cabe en GPU de consumo: sí, al tratarse de un modelo Whisper base con cuantización; la ejecución en WASM permite incluso prescindir de GPU.
- Opciones de despliegue: Transformers.js (navegador, WASM y WebGPU). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables directamente a este formato ONNX para navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dudiiiy/whisper-base.en-atco2-asr-ONNX | no disponible (Whisper base) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato ONNX para Transformers.js |
| jlvdoorn/whisper-base.en-atco2-asr | no disponible (Whisper base) | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base del que deriva esta exportación) |
| Whisper base.en (original de OpenAI) | no disponible en la información | no disponible | no disponible | no disponible en la información | Disponible en múltiples formatos, pero sin ajuste al dominio ATC |

La comparación se limita a estos tres por falta de datos detallados de benchmarks y parámetros en la información proporcionada. La diferencia clave frente al Whisper base.en original es el ajuste fino sobre ATCO2 y el formato ONNX optimizado para navegador.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés (sufijo `.en`), por lo que no es adecuado para transcripción multilingüe.
- El ajuste fino sobre ATCO2 puede degradar el rendimiento en dominios generales distintos del control de tráfico aéreo; no se han publicado evaluaciones fuera de dominio.
- Riesgo de alucinación en segmentos de audio con ruido, silencios o solapamiento de voces, comportamiento conocido en modelos Whisper.
- No se dispone de información sobre sesgos específicos del corpus ATCO2 ni sobre su composición demográfica.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del corpus ATCO2 original y del modelo base `jlvdoorn/whisper-base.en-atco2-asr`, cuya licencia no se detalla en la información proporcionada.
- Al ser una exportación cuantizada, las variantes de 8 y 4 bits pueden introducir pérdida de precisión respecto al modelo en fp32; no se han publicado métricas comparativas.
- El repositorio no registra descargas ni valoraciones, lo que dificulta evaluar su madurez y soporte comunitario.
- No se documentan pruebas de robustez en producción ni latencias medidas en dispositivos concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dudiiiy/whisper-base.en-atco2-asr-ONNX
- Modelo base: https://huggingface.co/jlvdoorn/whisper-base.en-atco2-asr
- Transformers.js (librería de despliegue): no se proporciona enlace en la información disponible.
