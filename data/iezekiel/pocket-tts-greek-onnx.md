# iezekiel/pocket-tts-greek-onnx

## Resumen

Pocket TTS Greek ONNX es una exportación a formato ONNX con cuantización INT8 del modelo myned-ai/pocket-tts-greek, un ajuste fino para griego y griego chipriota del modelo Pocket TTS de Kyutai. Lo publica el usuario iezekiel y está empaquetado como bundle de `pocket-tts-js` (directorio `onnx/greek/`) para ejecutarse íntegramente en el navegador mediante ONNX Runtime Web, sin necesidad de servidor de inferencia.

El modelo resuelve un problema muy concreto: disponer de síntesis de voz en griego de baja latencia y tamaño reducido (el repositorio ocupa unos 0,1 GB) que pueda desplegarse en cliente, algo relevante para aplicaciones web accesibles, lectores de pantalla y asistentes embebidos en navegador. El bundle añade `temperature: 0.3`, el valor por defecto del modelo griego original, y soporta clonación de voz mediante el codificador `mimi_encoder_int8.onnx` con las 8 voces incluidas (recortes de Mozilla Common Voice, CC0).

La relevancia actual radica en que la inferencia de TTS en navegador elimina costes de servidor y reduce la latencia de red, a cambio de un modelo cuantizado a INT8 cuyas métricas de calidad no se han publicado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Kyutai Pocket TTS, ajuste fino griego de myned-ai) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (exportación ONNX) |
| Idiomas soportados | griego (el), incluido griego chipriota |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (bundle `pocket-tts-js`, directorio `onnx/greek/`) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada. El modelo es un ajuste fino de myned-ai/pocket-tts-greek sobre Kyutai Pocket TTS, orientado a griego y griego chipriota, y esta versión concreta es una exportación a ONNX con cuantización INT8 realizada con la herramienta lomotron/pocket-tts-onnx-export (MIT) a partir de los pesos originales. Según la model card, la comprobación propia de la herramienta verificó que cada parte exportada coincide con el modelo PyTorch dentro de la tolerancia.

No se indican datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas más allá del propio pipeline de exportación y del empaquetado para ONNX Runtime Web. El bundle incorpora `temperature: 0.3` para muestrear con el valor por defecto del modelo griego, y la clonación de voz se realiza con `mimi_encoder_int8.onnx` a partir de ficheros WAV de referencia.

## Capacidades

- Síntesis de voz (text-to-speech) en griego y griego chipriota.
- Clonación de voz mediante codificador Mimi cuantizado a INT8 y voces de referencia en WAV.
- Ejecución íntegra en navegador con ONNX Runtime Web, sin backend de servidor.
- 8 voces incluidas en el bundle, procedentes de recortes de Mozilla Common Voice (CC0).
- Control de temperatura de muestreo configurable en `bundle.json` (valor por defecto 0.3).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la voz de referencia para clonación.

## Casos de uso

- Lectura de contenido web en griego: integrar el bundle en una página o extensión para leer artículos en voz alta en el cliente, sin enviar el texto a un servidor y aprovechando que el modelo corre en el navegador.
- Accesibilidad para usuarios con discapacidad visual: un lector de pantalla basado en navegador que sintetice interfaces y avisos en griego con baja latencia al no depender de la red.
- Asistentes conversacionales embebidos en aplicaciones web: respuestas habladas en griego para chatbots o formularios guiados, con la ventaja de que el modelo ocupa unos 0,1 GB y puede cachearse en el cliente.
- Contenido educativo y aprendizaje de idiomas: generación de audio en griego estándar y en variante chipriota para ejercicios de pronunciación o dictado.
- Prototipado de voces personalizadas: uso de la clonación con `mimi_encoder_int8.onnx` para probar voces propias en demos o aplicaciones internas, respetando la prohibición de suplantar a personas reales.
- Síntesis offline en dispositivos: aplicaciones web progresivas (PWA) que funcionan sin conexión una vez descargado el bundle, útil en entornos con conectividad limitada.
- Generación de avisos y notificaciones habladas: mensajes cortos en griego para paneles de control o sistemas de alerta que se ejecutan en el propio navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que la comprobación de exportación verificó que las partes ONNX coinciden con el modelo PyTorch dentro de la tolerancia, sin cifras de calidad (MOS, WER) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB en disco, lo que sugiere un modelo pequeño, pero no se publican cifras de memoria en inferencia.
- GPU recomendadas: no disponible. Al estar orientado a ONNX Runtime Web, el despliegue previsto es en navegador (CPU o GPU del cliente vía WebGPU/WebGL, según soporte de ONNX Runtime Web).
- Cabe en GPU de consumo: no confirmado en la información disponible; por el tamaño del bundle es plausible, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime Web en navegador mediante el bundle `pocket-tts-js`; también podría ejecutarse con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iezekiel/pocket-tts-greek-onnx | no disponible | no disponible | griego (el) | CC BY 4.0 | ONNX, bundle para navegador |
| myned-ai/pocket-tts-greek | no disponible | no disponible | griego (el) | no disponible en la informacion | modelo base en Hugging Face |
| kyutai/pocket-tts | no disponible | no disponible | no disponible | no disponible en la informacion | modelo base original |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de TTS en griego fuera de esta familia de modelos.

## Limitaciones y advertencias

- La model card prohíbe explícitamente usar el modelo para suplantar a personas reales o para presentar audio generado como si fuera una grabación real.
- Es una exportación cuantizada a INT8: no se han publicado métricas que cuantifiquen la posible pérdida de calidad frente al modelo PyTorch original.
- Cobertura lingüística limitada al griego (incluida la variante chipriota); no se documenta soporte de otros idiomas.
- No hay información sobre sesgos, riesgo de alucinación en la síntesis (pronunciación incorrecta, prosodia anómala) ni límites de longitud de texto de entrada.
- La licencia CC BY 4.0 permite uso comercial con atribución a Kyutai y myned-ai, pero conviene verificar las condiciones del modelo base original.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan requisitos mínimos de navegador ni compatibilidad con WebGPU/WebGL para ONNX Runtime Web.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iezekiel/pocket-tts-greek-onnx
- Modelo base: https://huggingface.co/myned-ai/pocket-tts-greek
- Modelo original de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Herramienta de exportación ONNX: https://github.com/lomotron/pocket-tts-onnx-export
