# MichaaAI/mdx-vocals-litert-g4

## Resumen

MDX-Net vocals para Google Tensor G4 es un paquete de inferencia derivado de UVR-MDX-NET-Voc_FT, el modelo de separación de fuentes de Ultimate Vocal Remover (Anjok07). No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red convolucional de separación de voces empaquetada como 93 particiones secuenciales LiteRT AOT (ahead-of-time) optimizadas para el runtime de despacho de Google Tensor en el SoC Tensor G4.

El paquete resuelve un problema de despliegue: ejecutar separación de voces en un dispositivo Android con aceleración específica del silicio Tensor, sin depender de frameworks de inferencia genéricos. El autor (MichaaAI) publica los pesos compilados, un manifiesto `assets.json` con tamaños y hashes SHA-256 de cada etapa, y un `chain.json` que describe el grafo de tensores entre particiones.

La relevancia es acotada pero concreta: demuestra una ruta de conversión y particionado de un modelo de separación de audio a LiteRT para un SoC móvil concreto. El repositorio ocupa 0,1 GB y la licencia declarada es MIT. No hay información sobre idiomas, pipeline ni evaluación de calidad de separación musical en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de separación de fuentes (UVR-MDX-NET-Voc_FT), compilada como 93 particiones secuenciales LiteRT AOT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada FP32 de forma `[1, 4, 3072, 256]` |
| Tipos de cuantizacion | FP32 en entrada y salida; cuantización interna de las particiones no disponible |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | LiteRT compilado (particiones AOT en `vocal-mdx-g4.zip`), más `assets.json` y `chain.json` |

## Arquitectura y entrenamiento

El modelo subyacente es UVR-MDX-NET-Voc_FT, una red convolucional para separación de voces dentro del ecosistema MDX-Net de Ultimate Vocal Remover. El paquete no incluye el entrenamiento original: es una conversión del checkpoint publicado en `skytrix/kirexa-mdx-tflite` a 93 particiones LiteRT AOT pensadas para el runtime de despacho de Google Tensor en el SoC Tensor G4.

La innovación técnica del paquete es el particionado y el enrutado de tensores intermedios. `chain.json` define los identificadores de tensor que conectan entradas y salidas de cada etapa, y la aplicación debe mantener vivos los tensores intermedios hasta su último consumidor. El modelo no realiza STFT ni iSTFT: el llamante debe hacer STFT estéreo e iSTFT inversa a 44,1 kHz y entregar el tensor `[1, 4, 3072, 256]` en FP32. No hay información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO (no aplica en un modelo de separación de audio).

## Capacidades

- Separación de voces (vocal stem) a partir de mezclas musicales estéreo, mediante STFT externa a 44,1 kHz.
- Ejecución en dispositivo Android con aceleración del despacho de Google Tensor en Tensor G4.
- Inferencia por etapas con enrutado explícito de tensores intermedios definido en `chain.json`.
- Verificación de integridad de cada partición mediante tamaño y SHA-256 en `assets.json`.
- Entrada y salida en FP32 con forma fija `[1, 4, 3072, 256]`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio de entrada directa ni modo thinking.

## Casos de uso

- Separación de voces en apps Android de edición musical: el paquete se integra en una aplicación que realiza STFT estéreo a 44,1 kHz, invoca las 93 particiones en orden y reconstruye la señal con iSTFT inversa, aprovechando el despacho de Tensor G4 para reducir consumo frente a CPU.
- Karaoke y remezclas en dispositivo: eliminar la pista vocal de una canción local sin subir el audio a un servidor, con la ventaja de privacidad y de latencia que aporta la inferencia local.
- Preprocesado de datasets de audio en pipelines móviles: generar stems vocales en el propio teléfono antes de sincronizar, reduciendo el ancho de banda y el coste de cómputo en la nube.
- Creación de contenido para redes sociales: extracción de voces para samples, covers o clips, integrada en una app de grabación que ya opera con audio a 44,1 kHz.
- Investigación en despliegue de audio en SoC móviles: el par `assets.json`/`chain.json` sirve como referencia reproducible para particionar y validar modelos de separación en LiteRT.
- Herramientas de accesibilidad auditiva: aislar la voz de una mezcla para mejorar la inteligibilidad en reproducción, siempre que la app gestione la STFT y el enrutado de tensores.
- Validación de integridad en producción: el SHA-256 por etapa permite verificar que las particiones desplegadas en el dispositivo no se han corrompido tras una actualización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de separación (SDR, SIR, SAR) en la información disponible. El autor documenta únicamente una comprobación numérica del runtime: sobre una entrada aleatoria, la salida fue finita, con similitud coseno de 0,999559 y error absoluto medio de 0,004569 frente al grafo FP32 original en CPU. El propio autor advierte que se trata de una verificación de runtime, no de una evaluación de calidad de separación musical.

| Prueba | Resultado | Contexto |
|---|---|---|
| Similitud coseno vs. grafo FP32 CPU | 0,999559 | Entrada aleatoria, Pixel 9 Pro, despacho Google Tensor |
| Error absoluto medio vs. grafo FP32 CPU | 0,004569 | Entrada aleatoria, Pixel 9 Pro, despacho Google Tensor |
| Calidad de separación (SDR/SIR/SAR) | no disponible | No evaluada en la documentación |

## Requisitos de hardware

- Dispositivo objetivo: Google Pixel 9 Pro con SoC Tensor G4 y runtime de despacho de Google Tensor; el paquete está compilado específicamente para ese SoC.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 0,1 GB, pero el consumo en ejecución de las 93 particiones y de los tensores intermedios no se documenta.
- GPU recomendadas: no aplica en el sentido de GPU de escritorio; la aceleración depende del NPU/TPU de Tensor G4 vía LiteRT.
- Cabe en GPU consumer: no disponible; no se documenta ejecución en RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT con el runtime de despacho de Google Tensor en Android; los scripts de conversión e integración están en el repositorio `yamusicrs`.
- Latencia y throughput: no disponibles; no se publican tiempos por etapa ni por canción.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Despliegue | Contexto de uso |
|---|---|---|---|---|---|
| mdx-vocals-litert-g4 | Separación vocal MDX-Net particionada | `[1, 4, 3072, 256]` FP32 | MIT | LiteRT en Tensor G4 | Móvil Android |
| UVR-MDX-NET-Voc_FT (original) | Separación vocal MDX-Net | STFT según implementación UVR | MIT (según model card de origen) | Python/PyTorch en CPU/GPU | Escritorio y servidor |
| skytrix/kirexa-mdx-tflite | Conversión TFLite del mismo modelo base | no disponible | no disponible | TFLite genérico | Móvil y edge |

No se dispone de datos de rendimiento comparativo (SDR, latencia) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El paquete está compilado exclusivamente para Google Tensor G4 con el runtime de despacho de Google Tensor; no es portable a otros SoC sin reconversión.
- El llamante debe implementar la STFT estéreo y la iSTFT inversa a 44,1 kHz; el modelo no las incluye.
- La forma de entrada es fija (`[1, 4, 3072, 256]`), lo que condiciona el troceado y el solapamiento de audio en la aplicación.
- La aplicación debe mantener vivos los tensores intermedios hasta su último consumidor según `chain.json`; un enrutado incorrecto produce resultados inválidos.
- No hay evaluación publicada de calidad de separación musical; la única métrica disponible es una comprobación numérica de runtime.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de artefactos o separación deficiente en mezclas fuera de la distribución de entrenamiento del modelo original.
- Sesgos conocidos: no disponibles; al ser un modelo de audio, los sesgos relevantes serían de género, idioma o tipo de música, no documentados.
- Licencia MIT declarada, lo que permite uso comercial, pero conviene verificar la cadena de licencias del modelo original (UVR-MDX-NET-Voc_FT) y de la conversión intermedia (`skytrix/kirexa-mdx-tflite`).
- Repositorio sin descargas ni likes y creado en diciembre de 2026; no hay evidencia de uso en producción ni mantenimiento continuado.
- No se documentan idiomas ni limitaciones de contexto porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/MichaaAI/mdx-vocals-litert-g4
- Pesos de origen de la conversión: https://huggingface.co/skytrix/kirexa-mdx-tflite
- Scripts de conversión e integración Android: https://github.com/MichaAI/yamusicrs
- Ultimate Vocal Remover (Anjok07), proyecto del modelo original: no disponible en la información proporcionada
