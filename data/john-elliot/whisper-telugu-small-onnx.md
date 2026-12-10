# John-Elliot/whisper-telugu-small-onnx

## Resumen

Whisper Telugu small (ONNX) es una conversión al formato ONNX del modelo de reconocimiento automático del habla `vasista22/whisper-telugu-small`, desarrollado originalmente por el SPRING Lab del IIT Madras. El modelo base es un ajuste fino de Whisper small sobre telugu, y esta versión ha sido convertida por John-Elliot para su uso en el navegador mediante transformers.js, con cuantización q8 e incluyendo las cross-attentions necesarias para obtener marcas de tiempo a nivel de palabra.

El modelo resuelve la transcripción de audio en telugu (código ISO `te`) directamente en el cliente, sin necesidad de infraestructura de servidor, lo que resulta relevante para aplicaciones web que requieren privacidad o funcionamiento offline. Al estar cuantizado a 8 bits, el repositorio ocupa aproximadamente 0,3 GB, lo que facilita su distribución y despliegue en entornos con recursos limitados.

La relevancia actual radica en la combinación de un modelo especializado en un idioma de bajos recursos como el telugu con un formato optimizado para inferencia en el navegador, lo que democratiza el acceso a transcripción ASR de calidad para desarrolladores web sin necesidad de GPUs dedicadas ni servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | no disponible (el modelo base Whisper small tiene ~244M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | q8 (int8) |
| Idiomas soportados | telugu (te) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper, un transformer encoder-decoder diseñado para reconocimiento automático del habla, en su variante small. El modelo base `vasista22/whisper-telugu-small` fue ajustado por el SPRING Lab del IIT Madras sobre audio en telugu, partiendo de los pesos preentrenados de Whisper. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta versión concreta es la conversión a ONNX con cuantización q8 y la inclusión explícita de las cross-attentions, lo que permite obtener marcas de tiempo a nivel de palabra durante la inferencia en el navegador con transformers.js. Esta conversión está orientada a ejecución en cliente, priorizando un tamaño reducido (0,3 GB) y compatibilidad con el runtime de ONNX Runtime Web.

## Capacidades

- Reconocimiento automático del habla en telugu a partir de audio.
- Generación de transcripciones con marcas de tiempo a nivel de palabra gracias a las cross-attentions incluidas.
- Ejecución en el navegador mediante transformers.js y ONNX Runtime Web.
- Inferencia en cliente sin necesidad de servidor, lo que permite privacidad de datos y funcionamiento offline una vez cargado el modelo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-step.
- Capacidad multilingüe limitada al telugu; no se documentan otros idiomas.

## Casos de uso

- Transcripción de audio en telugu directamente en una aplicación web: el modelo se carga con transformers.js y procesa el audio del usuario en el navegador, evitando enviar datos sensibles a un servidor.
- Subtitulado de vídeos en telugu: las marcas de tiempo a nivel de palabra permiten generar subtítulos sincronizados para plataformas de vídeo o herramientas de edición.
- Herramientas de accesibilidad para hablantes de telugu: transcripción en tiempo real o diferida de contenido audiovisual para personas con discapacidad auditiva.
- Aplicaciones educativas offline: transcripción de clases o materiales en telugu en entornos con conectividad limitada, aprovechando que el modelo se ejecuta en el cliente.
- Procesamiento de notas de voz en telugu en aplicaciones de mensajería: conversión de audio a texto sin depender de APIs externas, reduciendo costes y latencia de red.
- Investigación en ASR para idiomas de bajos recursos: servir como punto de partida o referencia para experimentos con telugu, dado su formato ONNX ligero y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo cuantizado q8 de ~0,3 GB, la huella de memoria es reducida, pero no se documentan cifras exactas.
- GPU recomendadas: no disponible. El modelo está orientado a ejecución en navegador mediante WebGPU o WebAssembly, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna e incluso en CPU, dado el tamaño reducido del repositorio, aunque no se confirman requisitos mínimos.
- Opciones de despliegue: transformers.js con ONNX Runtime Web (WebGPU o WASM). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ONNX orientado a navegador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| John-Elliot/whisper-telugu-small-onnx | no disponible (~244M en base) | no disponible | te | Apache-2.0 | ONNX (q8) |
| vasista22/whisper-telugu-small | no disponible (~244M en base) | no disponible | te | Apache-2.0 | PyTorch |
| openai/whisper-small | ~244M | 30 s de audio | multilingue | Apache-2.0 | PyTorch, safetensors |

La comparativa se limita a los modelos de los que se dispone información en el contexto proporcionado. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en telugu; no se debe esperar un rendimiento adecuado en otros idiomas.
- Al ser una conversión del modelo base, hereda los sesgos y limitaciones del ajuste fino original, sobre los que no se ofrece documentación en la información disponible.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido, acentos no representados en el entrenamiento o segmentos silenciosos.
- La cuantización q8 puede introducir una ligera degradación en la precisión de la transcripción respecto al modelo en precisión completa; no se cuantifica dicha degradación en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y citar adecuadamente a los autores originales (SPRING Lab, IIT Madras).
- El modelo está pensado para inferencia en navegador; su uso en servidores con otros runtimes no está documentado y puede requerir conversiones adicionales.
- No se documentan garantías de soporte ni mantenimiento por parte del autor de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/John-Elliot/whisper-telugu-small-onnx
- Modelo base: https://huggingface.co/vasista22/whisper-telugu-small
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
