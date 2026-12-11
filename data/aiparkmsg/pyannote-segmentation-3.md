# aiparkmsg/pyannote-segmentation-3

## Resumen

`aiparkmsg/pyannote-segmentation-3` es un artefacto ONNX derivado del modelo de segmentación de voz de pyannote, empaquetado por el usuario `aiparkmsg` para su uso dentro de la aplicación AIPark (pestaña "Grabación"). No se trata de un modelo de lenguaje ni de un modelo generativo: es un componente de segmentación de habla empleado como paso previo a la diarización de hablantes. El repositorio contiene un fichero `model.int8.onnx` (cuantizado a 8 bits) que opera sobre audio a 16 kHz.

La interfaz declarada por el autor es `in: x [batch, 1, frames]; out: y [batch, 1, classes]`, es decir, recibe lotes de tramas de audio mono y devuelve una matriz de probabilidades por clase de segmentación (habitualmente habla, no habla y solapamiento). El paquete se publica bajo licencia MIT e incluye `pack.json`, `SHA256SUMS` y `NOTICE` con la procedencia y los hashes.

Su relevancia es acotada: no es un modelo publicado con model card técnica detallada, benchmarks ni documentación de entrenamiento, sino un binario de despliegue para un pipeline concreto (STT GigaAM v3 + VAD Silero + diarización pyannote/ERes2Net). Resulta útil para quien quiera reproducir ese pipeline en ONNX Runtime, pero no debe considerarse una release oficial de pyannote.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (segmentación de voz basada en pyannote; arquitectura concreta no documentada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (ventana de tramas de audio no especificada) |
| Tipos de cuantizacion | INT8 (`model.int8.onnx`) |
| Idiomas soportados | No disponible (la segmentación de habla es independiente del idioma, pero no se declara) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens o horas de audio, ni sobre procesos de ajuste fino. El autor únicamente indica que es un "срез" (recorte) de pyannote segmentation 3.0 empaquetado para sherpa-onnx, con entrada `[batch, 1, frames]` y salida `[batch, 1, classes]`. No se documentan innovaciones técnicas ni detalles del preprocesado de características (por ejemplo, tipo de log-mel, tamaño de ventana o stride).

El binario está cuantizado a INT8, lo que reduce el tamaño y acelera la inferencia en CPU, a costa de una posible pérdida de precisión frente al modelo original en punto flotante. No se especifica qué herramienta de cuantización se empleó ni si hubo calibración.

## Capacidades

- Segmentación de habla frente a no habla sobre audio mono a 16 kHz.
- Generación de probabilidades por clase para alimentar un diarizador posterior (el autor menciona pyannote/ERes2Net).
- Integración con VAD Silero y STT GigaAM v3 en el pipeline de AIPark.
- Ejecución mediante ONNX Runtime / sherpa-onnx, sin dependencias de PyTorch.
- No soporta generación de texto, tool calling, agentes, visión, audio generativo ni capacidades multilingües en el sentido habitual.

## Casos de uso

- Diarización de reuniones: el modelo segmenta el audio en regiones de habla que después se agrupan por hablante con un embedding extractor (ERes2Net), permitiendo etiquetar quién habla en cada tramo.
- Preprocesado para transcripción: filtrar silencios y música antes de enviar el audio a un STT como GigaAM v3, reduciendo coste computacional y falsos positivos.
- Sistemas de subtitulado automático: detectar los límites de habla para alinear subtítulos con los turnos reales.
- Análisis de llamadas de atención al cliente: separar interlocutor y agente para métricas de tiempo de habla y solapamiento.
- Pipelines embebidos o de borde: al ser ONNX INT8, puede ejecutarse en CPU sin GPU en dispositivos con recursos limitados.
- Investigación en diarización: servir como componente de referencia para comparar segmentadores dentro de un stack sherpa-onnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser ONNX INT8 está pensado para CPU y no requiere GPU.
- GPU recomendadas: no aplica; cualquier GPU compatible con ONNX Runtime podría usarse, pero no se documenta.
- Cabe en GPU de consumo: sí, aunque su uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime y sherpa-onnx (mencionado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| aiparkmsg/pyannote-segmentation-3 | No disponible | No disponible | MIT | ONNX INT8 | Hugging Face (repo de 0 GB) |
| pyannote/segmentation-3.0 (original) | No disponible | No disponible | No disponible en esta ficha | PyTorch | Hugging Face (referencia citada por el autor) |
| Silero VAD | No disponible | No disponible | No disponible en esta ficha | ONNX / PyTorch | Usado en el mismo pipeline según el autor |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es una release oficial de pyannote: es un empaquetado de terceros sin documentación de entrenamiento ni validación publicada.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño declarado de 0.0 GB, lo que sugiere que los pesos pueden no estar realmente alojados o que el artefacto es mínimo; conviene verificar `SHA256SUMS` y `pack.json` antes de usarlo.
- La cuantización INT8 puede degradar la precisión de segmentación respecto al modelo original.
- No se declaran idiomas ni condiciones acústicas evaluadas; el rendimiento en audio con ruido, solapamiento o dominio telefónico es desconocido.
- No hay información sobre sesgos ni sobre el origen de los datos de entrenamiento.
- Aunque la licencia es MIT, la procedencia del modelo base (pyannote) debe revisarse en el fichero `NOTICE` para confirmar que los términos permiten uso comercial.
- No apto para tareas generativas ni para sustituir a un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aiparkmsg/pyannote-segmentation-3
- sherpa-onnx (framework mencionado): no disponible en la información proporcionada
- pyannote segmentation 3.0 (modelo base citado): no disponible en la información proporcionada
- GigaAM v3 y Silero VAD (componentes del pipeline citados): no disponibles en la información proporcionada
