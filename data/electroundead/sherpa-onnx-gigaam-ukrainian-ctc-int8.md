# ElectroUndead/sherpa-onnx-gigaam-ukrainian-ctc-int8

## Resumen

`ElectroUndead/sherpa-onnx-gigaam-ukrainian-ctc-int8` es una exportación a ONNX en cuantización int8 de un modelo de reconocimiento automático del habla (ASR) en ucraniano, derivado de `asfberlin/fast-ukrainian-asr`, un modelo GigaAM CTC de 220 millones de parámetros ajustado para ucraniano. El objetivo del paquete es ofrecer inferencia offline en dispositivos móviles y entornos con recursos limitados mediante el runtime sherpa-onnx, que consume directamente el grafo ONNX y un fichero de tokens.

El repositorio es un artefacto de despliegue, no un modelo entrenado desde cero: el autor original de los pesos es asfberlin y la conversión a ONNX int8 la realiza ElectroUndead. El repo pesa aproximadamente 0,2 GB e incluye `model.int8.onnx` (~225 MB) y `tokens.txt` con 38 tokens ucranianos más el token blank. La licencia MIT del modelo base se mantiene en la exportación.

Es relevante porque permite integrar ASR en ucraniano en aplicaciones móviles, sistemas embebidos o pipelines sin conexión a red, sin depender de servicios en la nube y con un tamaño de modelo manejable en memoria (unos 225 MB en disco en int8). No obstante, la información pública disponible es mínima: no hay datos de benchmarks, composición del dataset ni detalles de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo CTC (GigaAM CTC), exportada a ONNX |
| Parametros totales | ~220 M (según model card del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `model.int8.onnx`) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8); incluye `tokens.txt` con 38 tokens + blank |

## Arquitectura y entrenamiento

El modelo base es un GigaAM CTC de aproximadamente 220 millones de parámetros, es decir, un modelo de reconocimiento del habla con salida Connectionist Temporal Classification (CTC) y sin decodificador autorregresivo externo, lo que simplifica la inferencia y reduce la latencia frente a arquitecturas encoder-decoder. La model card indica que el modelo base es multilingüe y fue ajustado (fine-tuned) para ucraniano por asfberlin.

La exportación a ONNX int8 la realiza ElectroUndead para su uso con sherpa-onnx, un runtime orientado a ASR en dispositivos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de aumento de datos, ni si hubo etapas de ajuste supervisado adicionales. Tampoco se documentan innovaciones técnicas específicas en la model card, más allá de la propia cuantización int8 y el empaquetado para sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla (ASR) en ucraniano con salida a nivel de carácter o subpalabra mediante decodificación CTC.
- Inferencia offline en dispositivos móviles y entornos sin conexión, gracias al formato ONNX int8 y al runtime sherpa-onnx.
- Procesamiento de audio en streaming o por lotes, según la configuración que se aplique en sherpa-onnx.
- Integración con ficheros de tokens (`tokens.txt`) para mapear la salida del modelo a texto ucraniano.
- No se documentan capacidades de traducción, diarización, puntuación automática, detección de idioma ni tool calling.
- No dispone de modo de razonamiento ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de voz en aplicaciones móviles sin conexión: el modelo puede ejecutarse localmente con sherpa-onnx en Android o iOS, transcribiendo audio en ucraniano sin enviar datos a servidores externos, lo que es adecuado por su tamaño reducido (~225 MB int8) y su licencia MIT.
- Subtitulado en directo de vídeos o reuniones en ucraniano: al ser un modelo CTC sin decodificador autorregresivo, la latencia por fragmento es baja, lo que facilita la generación de subtítulos en tiempo casi real en equipos de escritorio.
- Asistentes de voz embebidos en dispositivos IoT o Raspberry Pi: la cuantización int8 y el formato ONNX permiten ejecutar el modelo en hardware con poca memoria y sin GPU dedicada, integrándolo en un pipeline de comandos de voz.
- Digitalización de notas de voz o grabaciones de campo: útil para periodistas, investigadores o equipos de atención ciudadana que necesiten transcribir audio en ucraniano en local, cumpliendo requisitos de privacidad.
- Preprocesado para pipelines de NLP en ucraniano: el texto transcrito puede alimentar sistemas de búsqueda, resumen o clasificación, actuando el ASR como primera etapa de un pipeline más amplio.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de conversaciones o clases en ucraniano en dispositivos personales, sin depender de conectividad.
- Integración en sistemas de atención al cliente con requisitos de soberanía de datos: al ejecutarse en local, evita el envío de grabaciones a terceros, algo relevante en sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 225 MB para los pesos int8, más el overhead del runtime sherpa-onnx y los buffers de audio; en la práctica, menos de 1 GB de RAM total.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) aceleraría la inferencia, aunque no es necesaria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en GPU integradas, dado el tamaño reducido del modelo.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ElectroUndead/sherpa-onnx-gigaam-ukrainian-ctc-int8 | ~220 M (int8, ~225 MB) | no disponible | no disponible | MIT | Hugging Face |
| asfberlin/fast-ukrainian-asr | ~220 M | no disponible | no disponible | MIT | Hugging Face |
| Whisper (small/medium) | 244 M / 769 M | 30 s de audio por ventana | benchmarks públicos en varios idiomas, no específicos de ucraniano en esta ficha | MIT | OpenAI / Hugging Face |

La comparación con Whisper es aproximada: Whisper es un modelo encoder-decoder multilingüe con decodificador autorregresivo, mientras que este modelo es CTC y está especializado en ucraniano. No se dispone de datos de benchmarks que permitan comparar el rendimiento real de ambos en ucraniano.

## Limitaciones y advertencias

- Solo soporta ucraniano; no se documenta multilingüismo en esta exportación, aunque el modelo base se describe como multilingüe.
- No hay benchmarks publicados, por lo que no se puede verificar la precisión en condiciones reales (ruido, acentos, audio telefónico).
- La cuantización int8 puede introducir una ligera degradación de precisión respecto al modelo en punto flotante original; no se documenta la magnitud de esa pérdida.
- Riesgo de alucinación en ASR: como todo modelo CTC, puede producir transcripciones incorrectas en segmentos con ruido o silencios largos; se recomienda aplicar umbrales de confianza y postprocesado.
- La licencia MIT permite uso comercial, pero conviene conservar la atribución al modelo base (`asfberlin/fast-ukrainian-asr`) y al autor de la exportación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documenta el proceso de exportación a ONNX (versión de ONNX, opset, herramientas utilizadas), lo que dificulta reproducir la conversión.
- No se especifican requisitos de formato de audio (frecuencia de muestreo, canales) en la model card; habrá que consultar la documentación de sherpa-onnx y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ElectroUndead/sherpa-onnx-gigaam-ukrainian-ctc-int8
- Modelo base: https://huggingface.co/asfberlin/fast-ukrainian-asr
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
