# istupakov/gigaam-multilingual-large-ctc-onnx

## Resumen

GigaAM Multilingual Large CTC ONNX es una exportación al formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual, desarrollado originalmente por el equipo de Sber (ai-sage) y empaquetado por el desarrollador independiente istupakov para su uso con la librería `onnx-asr`. El modelo transcribe audio en cinco idiomas: ruso, inglés, kazajo, kirguís y uzbeko, lo que lo convierte en una opción poco habitual dentro del ecosistema ASR, dominado por modelos centrados en inglés o en grandes conjuntos multilingües occidentales.

La relevancia de esta ficha radica en su formato: al estar exportado a ONNX, puede ejecutarse sin dependencias de PyTorch, con aceleración por CPU, CUDA, TensorRT, WebGPU o MLX según la variante, y con una versión cuantizada a INT8 incluida. Esto facilita el despliegue en producción, en entornos sin GPU o en aplicaciones de escritorio y web.

El repositorio ocupa 2,9 GB e incluye los grafos FP32 (por defecto) y una exportación INT8 pre-cuantizada. La licencia es MIT, lo que permite uso comercial sin restricciones significativas. El modelo base es `ai-sage/GigaAM-Multilingual` y la arquitectura subyacente es un modelo CTC (Connectionist Temporal Classification) de tipo "large".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre red neuronal, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, procesa audio por segmentos) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | ruso (ru), ingles (en), kazajo (kk), kirguis (ky), uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del GigaAM Multilingual Large CTC original. La arquitectura subyacente es un modelo acústico con cabecera CTC, que predice directamente la secuencia de tokens a partir de las características de audio sin necesidad de un decodificador autorregresivo separado. Esta elección simplifica la inferencia y reduce la latencia frente a arquitecturas encoder-decoder.

Los grafos FP32 se generaron con el exportador oficial de GigaAM (repositorio `salute-developers/GigaAM`) y se empaquetaron para `onnx-asr`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (poco habituales en ASR). La variante INT8 se distribuye ya cuantizada, lo que evita al usuario tener que aplicar el proceso de cuantización. El modelo admite integración con VAD (detección de actividad de voz) mediante Silero VAD para transcribir grabaciones largas y obtener marcas temporales de inicio y fin de cada segmento.

## Capacidades

- Transcripción de voz a texto en ruso, inglés, kazajo, kirguís y uzbeko.
- Reconocimiento de audio con salida de texto plano mediante `model.recognize("archivo.wav")`.
- Segmentación de grabaciones largas con VAD, devolviendo inicio, fin y texto de cada segmento.
- Ejecución en CPU por defecto, con soporte opcional de CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Carga de la variante cuantizada INT8 mediante el parámetro `quantization="int8"`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de visión o audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y actas en ruso: el modelo puede procesar grabaciones completas adjuntando Silero VAD para dividir el audio en segmentos con marcas temporales, lo que facilita la generación de actas con timestamps.
- Subtitulado automático de vídeo multilingüe: al cubrir ruso, inglés y tres idiomas túrquicos de Asia Central, es adecuado para plataformas de contenido que necesitan subtítulos en estas lenguas sin depender de servicios en la nube.
- Atención al cliente en centros de contacto: la variante INT8 permite desplegar la transcripción en servidores sin GPU, reduciendo costes de infraestructura en comparación con modelos que exigen aceleradores dedicados.
- Aplicaciones de escritorio y web offline: gracias al formato ONNX y a la aceleración WebGPU/MLX, puede integrarse en herramientas locales de dictado o toma de notas sin enviar audio a servidores externos.
- Investigación en lingüística de lenguas túrquicas: el soporte de kazajo, kirguís y uzbeko es poco frecuente en modelos ASR abiertos, lo que lo hace útil para corpus y estudios comparativos.
- Pipelines de CI/CD para procesamiento de audio por lotes: la API de `onnx-asr` permite integrar la transcripción en flujos automatizados de procesamiento de archivos de audio a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,9 GB, lo que da una idea del tamaño de los grafos FP32 e INT8 combinados; la variante INT8 reduce considerablemente el uso de memoria frente a FP32.
- La ejecución por defecto es en CPU, por lo que no requiere GPU para funcionar.
- Aceleración opcional mediante CUDA, TensorRT, WebGPU y MLX, según la variante de exportación y el hardware disponible.
- No se especifican GPU recomendadas ni cifras de VRAM en la información disponible; al ser un modelo ASR de tamaño "large", es probable que quepa en GPU de consumo, pero no se confirma.
- Opciones de despliegue: `onnx-asr` (con `pip install "onnx-asr[cpu,hub]"`), con soporte de VAD mediante Silero VAD.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Idiomas | Formato | Licencia | Contexto/entrada | Notas |
|---|---|---|---|---|---|
| GigaAM Multilingual Large CTC ONNX (este) | ru, en, kk, ky, uz | ONNX (FP32/INT8) | MIT | audio por segmentos | Exportación ONNX de GigaAM; soporte de lenguas túrquicas |
| Whisper (OpenAI) | multilingüe amplio | PyTorch, ONNX, GGML | MIT | audio de hasta 30 s por ventana | Mayor cobertura de idiomas, pero menor especialización en lenguas de Asia Central |
| Vosk | multilingüe | Kaldi/ONNX | Apache 2.0 | audio por segmentos | Modelos ligeros para CPU, pero precisión inferior en muchos casos |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias cuantitativas de precisión.

## Limitaciones y advertencias

- Solo cubre cinco idiomas; no es un modelo multilingüe general.
- No se documentan sesgos conocidos ni tasas de alucinación; como todo modelo ASR, puede producir transcripciones erróneas en audio con ruido, acentos marcados o solapamiento de hablantes.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `ai-sage/GigaAM-Multilingual` por si hubiera restricciones adicionales no reflejadas en esta exportación.
- Al ser una exportación ONNX, el rendimiento puede variar según la variante (FP32 frente a INT8) y el backend de aceleración elegido.
- No se especifican limitaciones de longitud de audio más allá del uso de VAD para grabaciones largas.
- No se proporcionan métricas de calidad (WER) en la información disponible, por lo que la evaluación en producción requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-large-ctc-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Exportador oficial de GigaAM: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
