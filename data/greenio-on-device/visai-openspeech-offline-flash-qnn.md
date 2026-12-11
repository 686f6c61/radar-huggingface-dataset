# GreenIO-On-Device/visai-openspeech-offline-flash-qnn

## Resumen

visai-openspeech-offline-flash-qnn es una versión optimizada para hardware Qualcomm del modelo de reconocimiento automático del habla (ASR) VISAI-AI/visai-openspeech-offline-flash-preview, publicada por GreenIO-On-Device. El modelo está exportado a ONNX y compilado para el backend QNN (Qualcomm Neural Network) con el objetivo de ejecutarse sobre la unidad de procesamiento neuronal (NPU) HTP de los SoCs Snapdragon, mediante ONNX Runtime. Está especializado exclusivamente en tailandés y emplea una arquitectura CTC (Connectionist Temporal Classification) para la transcripción de audio a texto.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue en dispositivo (on-device), no de un modelo entrenado desde cero: parte de los pesos de los modelos base de VISAI-AI y los transforma en un formato ejecutable en NPU. Esto permite reconocimiento de voz offline, con baja latencia y sin dependencia de la nube, algo crítico para aplicaciones móviles, embebidas o con requisitos de privacidad. El repositorio ocupa 1,2 GB y se distribuye bajo licencia CC BY-SA 4.0.

Al tratarse de una conversión orientada a un acelerador concreto, la información pública disponible es muy limitada: no se detallan parámetros, contexto ni datos de entrenamiento. Esta ficha refleja únicamente lo que puede inferirse de las etiquetas, el pipeline y los modelos base declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) para ASR, exportada a ONNX y compilada para QNN/HTP |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (depende de la longitud de audio soportada por el modelo base) |
| Tipos de cuantización | no disponible (formato QNN/HTP, presumiblemente cuantizado para NPU; nivel exacto no especificado) |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX con backend QNN (Qualcomm HTP); tamaño del repo 1,2 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema CTC para reconocimiento automático del habla, según la etiqueta `ctc` de la model card. La pieza publicada aquí no es el resultado de un entrenamiento propio, sino una conversión del modelo base VISAI-AI/visai-openspeech-offline-flash-preview (con referencia también a VISAI-AI/visai-openspeech-streaming-flash-preview) al formato ONNX y su compilación para el backend QNN de Qualcomm, de modo que la inferencia se ejecute sobre la NPU HTP a través de ONNX Runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo original más allá de la propia optimización para NPU. La etiqueta "offline" sugiere un modo de decodificación no streaming, mientras que el modelo base de streaming referenciado apunta a una variante en tiempo real; la relación exacta entre ambos no está documentada en la información disponible.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en tailandés.
- Decodificación CTC, adecuada para transcripción alineada sin modelo de lenguaje externo obligatorio.
- Ejecución offline en dispositivo, sin necesidad de conexión a la nube.
- Aceleración por NPU Qualcomm HTP mediante ONNX Runtime y el backend QNN.
- Integración en pipelines ONNX/ONNX Runtime para despliegue embebido.
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.

## Casos de uso

- Transcripción de voz offline en aplicaciones móviles Android con SoC Snapdragon: el modelo se ejecuta sobre la NPU HTP, permitiendo dictado y notas de voz sin conexión y con bajo consumo energético.
- Subtitulado local de audio en tailandés: útil para grabaciones o contenido multimedia que debe procesarse en el propio dispositivo por privacidad.
- Asistentes de voz embebidos: transcripción de comandos de voz en dispositivos IoT o wearables con hardware Qualcomm, donde la latencia y el consumo son críticos.
- Atención al cliente en kioscos o terminales físicos: reconocimiento de voz local para capturar la petición del usuario en tailandés sin enviar audio a servidores externos.
- Procesamiento por lotes en el borde (edge): transcripción de archivos de audio en equipos con acelerador Qualcomm, aprovechando la NPU para reducir el coste computacional en CPU.
- Aplicaciones de accesibilidad: dictado y transcripción para usuarios con movilidad reducida en dispositivos sin conectividad, garantizando funcionamiento continuo.
- Investigación en ASR on-device: base para experimentos de despliegue y comparación de latencia/consumo en NPU frente a ejecución en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU HTP de SoCs Qualcomm Snapdragon con soporte QNN; no está pensado para ejecución genérica en GPU de escritorio.
- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en NPU, no en GPU.
- GPU recomendadas: no aplica (destino NPU Qualcomm). Para ejecución alternativa en CPU/GPU habría que usar el modelo base en ONNX sin el backend QNN.
- ¿Cabe en GPU de consumo? No es el caso de uso; el artefacto está compilado para HTP.
- Opciones de despliegue: ONNX Runtime con el execution provider QNN sobre Qualcomm HTP; alternativamente, los modelos base VISAI-AI en sus formatos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visai-openspeech-offline-flash-qnn (este) | ASR CTC optimizado para NPU Qualcomm | tailandés | ONNX + QNN (HTP) | CC BY-SA 4.0 | Hugging Face |
| VISAI-AI/visai-openspeech-offline-flash-preview | ASR CTC (modelo base) | tailandés | no disponible en esta ficha | no disponible | Hugging Face |
| VISAI-AI/visai-openspeech-streaming-flash-preview | ASR CTC en streaming (modelo base referenciado) | tailandés | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parámetros que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Cobertura lingüística limitada exclusivamente al tailandés; no soporta otros idiomas.
- Al ser una conversión para NPU Qualcomm, su portabilidad es reducida: no se ejecutará de forma nativa fuera de hardware con backend QNN/HTP.
- No se documentan parámetros, datos de entrenamiento ni métricas de precisión, lo que dificulta evaluar su calidad frente al modelo base.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente con audio ruidoso, acentos o vocabulario técnico.
- Posibles sesgos derivados del dataset de entrenamiento del modelo base, no documentados.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a dar atribución; conviene revisar las condiciones antes de integrarlo en productos propietarios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes, lo que aumenta el riesgo en producción.
- No se especifican requisitos exactos de versión de QNN, ONNX Runtime ni del SoC mínimo compatible.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/visai-openspeech-offline-flash-qnn
- Modelo base: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
- Modelo base de streaming: https://huggingface.co/VISAI-AI/visai-openspeech-streaming-flash-preview
