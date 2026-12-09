# cacaosteve/nexathai-thonburian-sherpa-onnx

## Resumen

NexaThai Thonburian Sherpa ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) `biodatlab/distill-whisper-th-small`, desarrollado originalmente por el Biomedical and Data Lab de la Universidad de Mahidol. La conversión la firma el usuario cacaosteve bajo la etiqueta NexaThai y está pensada para inferencia offline en clientes móviles, con los ficheros `encoder.onnx`, `decoder.onnx` y `tokens.txt` empaquetados y verificados por checksum.

El modelo deriva de la familia Whisper de OpenAI, en su variante Small, y ha sido destilado y ajustado específicamente para tailandés (código de idioma `th`). Su propósito es transcribir voz en tailandés en dispositivos con recursos limitados, sin depender de conectividad ni de servicios en la nube. El repositorio ocupa 0,3 GB, lo que encaja con un despliegue en móvil y en entornos de borde.

La relevancia actual radica en que ofrece una ruta práctica para integrar ASR tailandés en aplicaciones offline mediante sherpa-onnx, un runtime de inferencia ONNX orientado a producción en dispositivos. No obstante, se trata de una conversión independiente, no respaldada por los autores originales, y con escasa documentación técnica adicional más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (variante Small destilada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio típica de Whisper Small, no confirmada en la información) |
| Tipos de cuantizacion | no disponible (el repo distribuye ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | tailandés (`th`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) más `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Small de OpenAI: un transformer encoder-decoder con atención completa, diseñado para transcripción de audio a texto. Sobre esa base, el modelo `distill-whisper-th-small` aplica destilación de conocimiento y ajuste al tailandés, reduciendo presumiblemente el coste computacional respecto al Whisper Small original. La conversión a ONNX separa el encoder y el decoder en dos grafos independientes, lo que facilita su ejecución en runtimes móviles como sherpa-onnx.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card de esta conversión remite a la model card original para atribución, uso previsto y limitaciones, pero no reproduce esos detalles. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia destilación y la exportación a ONNX.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés, con salida de texto plano.
- Inferencia offline en dispositivos, gracias al formato ONNX y a los ficheros empaquetados con verificación por checksum.
- Integración con el runtime sherpa-onnx para despliegue en móvil y entornos de borde.
- Transcripción de audio sin evaluación de tonos ni de pronunciación (según advierte la model card).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al tailandés; no se declaran otros idiomas.

## Casos de uso

- Transcripción offline en aplicaciones móviles: el modelo puede embebererse en apps Android o iOS mediante sherpa-onnx para convertir voz en texto sin conexión, aprovechando el tamaño reducido del repo (0,3 GB) y la licencia MIT.
- Subtitulado de audio pregrabado en tailandés: útil para procesar ficheros de audio en local en herramientas de edición o archivado, sin enviar datos a servicios externos.
- Asistentes de voz para entornos con conectividad limitada: en zonas rurales o instalaciones aisladas, el modelo permite dictado y comandos de voz en tailandés sin depender de la nube.
- Accesibilidad para hablantes de tailandés: integración en aplicaciones de transcripción en vivo para personas con dificultades auditivas, ejecutando la inferencia en el propio dispositivo.
- Procesamiento por lotes en el borde: transcripción de reuniones o entrevistas en equipos con recursos moderados, usando el encoder y decoder ONNX con un runtime ligero.
- Prototipado de pipelines ASR en investigación: al estar en ONNX y con licencia MIT, sirve como base para experimentos de ajuste o comparación con otros modelos tailandeses sin ataduras de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repo (0,3 GB) y la naturaleza destilada de Whisper Small, se espera un consumo moderado, pero no se confirma en la información.
- GPU recomendadas: no disponible. Para despliegue en servidor, una GPU consumer moderna sería suficiente en principio, pero no hay datos confirmados.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño del modelo, aunque no se especifica en la información.
- Opciones de despliegue: sherpa-onnx (runtime principal), y en general cualquier runtime compatible con ONNX (ONNX Runtime). No se documentan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NexaThai Thonburian Sherpa ONNX | no disponible | no disponible | th | MIT | ONNX |
| biodatlab/distill-whisper-th-small (original) | no disponible | no disponible | th | MIT | safetensors (presumible) |
| Whisper Small (OpenAI) | ~244 M | 30 s de audio | multilingüe | MIT | PyTorch / varios |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada. La comparación se limita a parámetros declarados y formato de distribución.

## Limitaciones y advertencias

- La model card advierte que las salidas pueden contener errores de transcripción y que el modelo no evalúa tonos ni pronunciación, algo especialmente relevante en tailandés, lengua tonal.
- Es una conversión independiente no respaldada por los autores originales; la responsabilidad sobre el comportamiento recae en quien la despliega.
- Solo soporta tailandés; no se declaran capacidades multilingües.
- No se documentan sesgos específicos, pero al derivar de Whisper Small y de un ajuste con datos no detallados, pueden existir sesgos de dominio y de acento no caracterizados.
- Riesgo de alucinación en la transcripción: los modelos ASR pueden generar texto plausible en segmentos de audio ruidosos o silenciosos.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar la licencia del modelo base original y las condiciones de atribución.
- No hay información sobre cuantizaciones disponibles ni sobre latencia en dispositivos concretos, lo que dificulta planificar producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/cacaosteve/nexathai-thonburian-sherpa-onnx
- Modelo base: https://huggingface.co/biodatlab/distill-whisper-th-small
- Runtime sherpa-onnx (referencia del ecosistema): no disponible en la información proporcionada.
