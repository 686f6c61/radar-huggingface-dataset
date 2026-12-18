# debdut/koyal-te-120m-gguf-mixed_3_4

## Resumen

`koyal-te-120m-gguf-mixed_3_4` es una conversión cuantizada en formato GGUF del modelo de reconocimiento automático de voz `adalat-ai/koyal-te-120m-1.0`, publicada por el usuario `debdut` en Hugging Face. Se trata de un modelo especializado en transcripción de audio en telugu (escritura telugu), con 119.807.110 parámetros y una arquitectura híbrida Conformer TDT-CTC de 17 capas, `d_model=512`, 80 bandas mel y un factor de striding de 4. El repositorio ocupa aproximadamente 0,1 GB y el archivo GGUF principal pesa 87,6 MB.

Su relevancia radica en que empaqueta un modelo ASR de tamaño medio en un formato GGUF compatible con runtimes ligeros como `transcribe-cpp`, lo que permite ejecutar transcripción offline a 16 kHz en mono sin depender de frameworks de deep learning pesados. La cuantización `mixed_3_4` reduce el peso a menos de 90 MB, facilitando su despliegue en entornos con recursos limitados.

La información disponible es escasa: no se publican datos de licencia, idiomas declarados en metadatos del Hub ni resultados de benchmarks, por lo que varios campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR offline, no basado en ventana de contexto textual) |
| Tipos de cuantizacion | GGUF `mixed_3_4` (cuantización mixta de 3 y 4 bits) |
| Idiomas soportados | Telugu (escritura telugu) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura `parakeet` en GGUF, verificado con `gguf.GGUFReader`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida Conformer con cabezales TDT (Token-and-Duration Transducer) y CTC. El Conformer combina bloques de auto-atención y convoluciones para capturar dependencias locales y globales en la señal de audio; la variante TDT predice de forma conjunta tokens y duraciones (en el rango 0-4), lo que permite una decodificación greedy eficiente sin necesidad de un modelo de lenguaje externo. La entrada es audio offline de 16 kHz en mono, procesado en 80 bandas mel con un factor de striding de 4.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales más allá de las declaradas en la model card (decodificación TDT greedy y preservación de ortografía rica con puntuación y numerales). El modelo original es `adalat-ai/koyal-te-120m-1.0`; esta ficha corresponde únicamente a su conversión y cuantización a GGUF.

## Capacidades

- Reconocimiento automático de voz (ASR) offline en telugu, con entrada de audio de 16 kHz mono.
- Decodificación TDT greedy, que produce transcripciones sin requerir un modelo de lenguaje separado.
- Preservación de ortografía rica: puntuación y numerales en escritura telugu.
- Salida de texto en escritura telugu.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de salida.
- No se declara modo de pensamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas en telugu: el modelo procesa audio offline de 16 kHz mono y genera texto con puntuación, adecuado para actas y notas en entornos donde no se quiere enviar audio a servicios en la nube.
- Subtitulado de vídeo en telugu: al ser un modelo de 120M parámetros y 87,6 MB en GGUF, puede integrarse en pipelines de postproducción para generar subtítulos automáticos con bajo coste de cómputo.
- Atención al cliente en telugu: transcripción de grabaciones de llamadas para análisis de calidad, búsqueda de texto y cumplimiento normativo, aprovechando la preservación de numerales para extraer identificadores y cantidades.
- Archivo y digitalización de audio histórico en telugu: la ejecución offline con `transcribe-cpp` permite procesar grandes volúmenes de grabaciones en servidores sin GPU dedicada.
- Investigación lingüística y ASR de bajo recurso: el modelo sirve como base para experimentos de transcripción en telugu y para comparar variantes cuantizadas frente al modelo original `adalat-ai/koyal-te-120m-1.0`.
- Despliegue en dispositivos con recursos limitados: el tamaño de 87,6 MB en GGUF facilita la ejecución en equipos de borde o contenedores pequeños para transcripción puntual de notas de voz.
- Evaluación de cuantización: el archivo `mixed_3_4` permite medir el impacto de la cuantización mixta de 3 y 4 bits en la calidad de transcripción frente a pesos de mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un archivo GGUF de 87,6 MB y 119,8M parámetros, la huella en memoria es del orden de cientos de MB incluyendo buffers de audio y runtime.
- GPU recomendadas: no disponible; el modelo está pensado para runtimes GGUF/`transcribe-cpp` y no se especifican GPU concretas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido, aunque no se confirma en la información disponible.
- Opciones de despliegue: `transcribe-cpp` o cualquier runtime GGUF que soporte la arquitectura `parakeet`; descarga mediante `hf download` con `HF_ENDPOINT` configurable.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `debdut/koyal-te-120m-gguf-mixed_3_4` | 119.807.110 | no disponible (ASR offline) | no disponible | no disponible | GGUF en Hugging Face |
| `adalat-ai/koyal-te-120m-1.0` | no disponible | no disponible | no disponible | no disponible | pesos originales en Hugging Face |
| Alternativas ASR en telugu | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo original `adalat-ai/koyal-te-120m-1.0`, del que esta ficha es una conversión cuantizada. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinación: no evaluado; en ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: el modelo está restringido a telugu (escritura telugu) y a audio offline de 16 kHz mono; no se declara soporte multilingüe.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor original.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y la model card no incluye benchmarks ni evaluación de calidad; se recomienda validar la precisión de la cuantización `mixed_3_4` frente al modelo original antes de desplegarlo.
- La conversión depende de runtimes que soporten la arquitectura `parakeet` en GGUF; no todos los motores GGUF genéricos la implementan.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-te-120m-gguf-mixed_3_4
- Modelo original: https://huggingface.co/adalat-ai/koyal-te-120m-1.0
