# mahmud-tts/antalia2-mini-onnx

## Resumen

Antalia-2 Mini (ONNX) es una exportación en formato ONNX del modelo de síntesis de voz turca `cloud0day3/antalia-mini`, publicada por el usuario `mahmud-tts` para su uso offline en teléfonos Android dentro de una aplicación de TTS. El modelo es un sistema text-to-speech en turco de 7,6 millones de parámetros que genera audio muestreado a 48 kHz con una voz masculina sintética (no clonada de ninguna persona real).

La relevancia de esta variante es práctica: los pesos son idénticos a los del modelo original, pero se han exportado a ONNX con el script Hitabet-Turkce-TTS y verificados frente a la implementación en PyTorch, lo que habilita la inferencia local sin GPU y sin conexión en dispositivos móviles. El repositorio se publica bajo licencia Apache 2.0 y está orientado exclusivamente al idioma turco.

Se trata de un modelo muy pequeño orientado a despliegue en el borde, no a calidad de estudio, y su utilidad principal es integrar TTS turco en aplicaciones Android con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto a voz; arquitectura interna no detallada en la información disponible) |
| Parametros totales | 7,6 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo TTS en el sentido habitual) |
| Tipos de cuantizacion | no disponible (el repo contine pesos exportados a ONNX; no se detallan niveles de cuantización) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado desde PyTorch; pesos sin cambios respecto al modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original `cloud0day3/antalia-mini`, más allá de su naturaleza de sistema text-to-speech y su tamaño de 7,6 millones de parámetros. El modelo genera audio a 48 kHz con una voz masculina sintética.

Esta variante ONNX se ha obtenido exportando los pesos originales con el script Hitabet-Turkce-TTS y se ha verificado la equivalencia frente a la implementación en PyTorch, según la model card. No se dispone de información sobre los datos de entrenamiento, el número de tokens de audio, la composición del dataset ni sobre procesos de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en turco a 48 kHz.
- Voz masculina sintética, no correspondiente a ninguna persona real.
- Generación de audio offline en dispositivos Android mediante runtime ONNX.
- No se indica soporte de tool calling, agentes, visión, modo de razonamiento (etiquetas think) ni capacidades multilingües más allá del turco.
- No se documentan capacidades de clonación de voz ni de control de estilo.

## Casos de uso

- Aplicación de TTS en Android sin conexión: el modelo se ejecuta con un runtime ONNX en el propio teléfono, ofreciendo síntesis turca sin depender de servicios en la nube ni de red.
- Lectura de notificaciones y mensajes en voz alta: por su tamaño reducido (7,6 M de parámetros) puede integrarse en un servicio en segundo plano que lea texto de la interfaz del sistema.
- Accesibilidad para personas con discapacidad visual: síntesis de voz local en turco para navegación y lectura de pantalla en dispositivos con recursos limitados.
- Integración en kits de herramientas de lectura de texto (e-readers, apps de noticias) que necesiten una voz sintética turca sin enviar contenido a terceros.
- Prototipado rápido y pruebas de concepto de aplicaciones de voz: el formato ONNX facilita la carga en distintos runtimes y plataformas sin recompilar el modelo.
- Uso en entornos con privacidad estricta: al ejecutarse localmente, el texto a sintetizar no sale del dispositivo, lo que resulta adecuado para aplicaciones con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja por debajo de 1 GB para los 7,6 M de parámetros en precisión FP32; en formato ONNX se puede ejecutar en CPU o en aceleradores móviles (NNAPI, XNNPACK) sin GPU dedicada.
- GPU recomendadas: no se requieren GPU de servidor; el modelo está pensado para CPU y aceleradores de dispositivo móvil.
- Cabe en cualquier GPU de consumo: es un modelo de borde que cabe incluso en dispositivos sin GPU.
- Opciones de despliegue: runtime ONNX (onnxruntime) en Android, onnxruntime en escritorio; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antalia-2 Mini (ONNX) | 7,6 M | Turco | ONNX | Apache 2.0 | Hugging Face (repo mahmud-tts/antalia2-mini-onnx) |
| cloud0day3/antalia-mini (original) | 7,6 M | Turco | PyTorch (presumiblemente) | Apache 2.0 | Hugging Face |
| Otros modelos TTS turcos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta turco; no hay capacidades multilingües documentadas.
- Voz masculina sintética única; no se documenta control de voz, estilo ni emoción.
- Al ser una copia ONNX del modelo original, cualquier sesgo o limitación de calidad del modelo base se hereda sin cambios.
- La verificación frente a PyTorch se menciona en la model card, pero no se aportan métricas objetivas de calidad (MOS, WER) ni comparativas.
- El repo figura con un tamaño de 0,0 GB y cero descargas en el momento de los metadatos; la reproducibilidad del contenido no está verificada de forma independiente.
- Riesgo de alucinación no aplica en el sentido habitual, pero la fidelidad de la pronunciación depende del modelo base y no está medida aquí.
- Licencia Apache 2.0 permite uso comercial, pero conviene atribuir a los autores originales del modelo base.
- El nombre de la tarjeta menciona la app "Tajik TTS", lo que puede generar confusión: el modelo es turco, no tayiko.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mahmud-tts/antalia2-mini-onnx
- Modelo base: https://huggingface.co/cloud0day3/antalia-mini
