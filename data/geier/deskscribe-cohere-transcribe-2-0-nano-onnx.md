# geier/deskscribe-cohere-transcribe-2.0-nano-onnx

## Resumen

DeskScribe Cohere Transcribe 2.0 Nano ONNX es una exportación no oficial a formato ONNX del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicado por Cohere Labs. El repositorio lo mantiene el usuario geier y está pensado específicamente para la aplicación nativa de macOS DeskScribe, que lo descarga y ejecuta en local mediante ONNX Runtime.

El paquete incluye un grafo de encoder con atención cruzada K/V, un grafo de decoder de paso único con caché explícita, el tokenizador y el banco de filtros mel. Los pesos de las capas lineales y de las convoluciones puntuales están cuantizados a int8 con cuantización por bloques solo de pesos (MatMulNBits), lo que reduce el tamaño del artefacto (1,3 GB en el repositorio) y permite inferencia local en equipos de consumo.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de despliegue ONNX de un modelo ASR multilingüe bajo licencia Apache 2.0; por otro, advierte de que se trata de una conversión de terceros sin entrenamiento adicional ni aval de Cohere, con una fidelidad medida de 55 de 56 clips de referencia idénticos al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (según modelo base Cohere Transcribe 2.0 Nano; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 solo de pesos, por bloques (MatMulNBits) en capas lineales y convoluciones puntuales; requiere ONNX Runtime 1.21 o superior |
| Idiomas soportados | 14 idiomas según los clips de referencia del modelo original; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX Runtime (paquete .zip con grafos encoder y decoder, tokenizer y filtro mel); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es una conversión de inferencia, no un modelo entrenado. El autor indica explícitamente que no se realizó entrenamiento ni fine-tuning: se exportó el modelo base CohereLabs/cohere-transcribe-2.0-nano a ONNX Runtime mediante el script `scripts/export_cohere_onnx.py` del repositorio de DeskScribe. La arquitectura subyacente corresponde a un sistema ASR encoder-decoder: el encoder procesa las características mel y expone las claves y valores de atención cruzada, mientras que el decoder se exporta como grafo de paso único con una caché explícita que el runtime gestiona entre pasos de decodificación.

La innovación técnica relevante de esta exportación es la cuantización int8 solo de pesos con MatMulNBits por bloques, aplicada a capas lineales y convoluciones puntuales. Esta técnica mantiene los pesos comprimidos sin cuantizar activaciones, lo que simplifica el grafo y conserva la precisión en la decodificación autoregresiva. El autor reporta que, sobre los clips de referencia del modelo original (14 idiomas, en modo verbatim y clean), el paquete cuantizado reproduce exactamente la transcripción en 55 de 56 casos; el restante difiere en una palabra o un signo de puntuación.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en modo verbatim y clean, según los clips de referencia del modelo original.
- Cobertura multilingüe: los clips de referencia abarcan 14 idiomas, aunque la lista completa no se detalla en la información disponible.
- Inferencia local en la aplicación nativa DeskScribe para macOS, sin dependencia de servicios en la nube.
- Ejecución mediante ONNX Runtime 1.21 o superior, con grafos separados de encoder y decoder y caché explícita para decodificación incremental.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No se documenta modo thinking ni etiquetas think en la información proporcionada.

## Casos de uso

- Transcripción de reuniones en local: la app DeskScribe puede ejecutar el paquete ONNX en el Mac del usuario para convertir audio de reuniones en texto sin enviar datos a terceros, aprovechando la cuantización int8 para reducir el uso de memoria.
- Subtitulado de vídeos multilingües: al cubrir 14 idiomas en los clips de referencia, el modelo sirve para generar subtítulos en proyectos de vídeo donde se requiere procesamiento por lotes en estaciones de trabajo sin GPU dedicada.
- Dictado por voz en aplicaciones de escritorio: integrado en DeskScribe, permite dictar texto en editores y campos de formulario con latencia local y sin conexión.
- Investigación en ASR: el paquete ONNX facilita experimentar con un encoder-decoder cuantizado en entornos Python o C++ mediante ONNX Runtime, sin necesidad de cargar el modelo original en PyTorch.
- Archivado y búsqueda de notas de voz: transcripción por lotes de grabaciones para indexarlas y hacerlas buscables, con la ventaja de que el formato ONNX se despliega en CPU.
- Evaluación de fidelidad de cuantización: el propio autor aporta una metodología (56 clips de referencia) que sirve como caso de prueba para medir el impacto de MatMulNBits int8 en un modelo ASR antes de adoptarlo en producción.
- Despliegue en entornos macOS con requisitos de privacidad: organizaciones que exigen que el audio no salga del dispositivo pueden empaquetar el zip y el manifiesto en su propia distribución de DeskScribe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. El único dato de rendimiento es la fidelidad de la cuantización reportada por el autor: 55 de 56 clips de referencia reproducen exactamente la transcripción del modelo original, y el restante difiere en una palabra o un signo de puntuación.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 1,3 GB, por lo que el paquete cuantizado a int8 debería caber en memoria unificada de equipos de consumo, aunque no se confirma.
- GPU recomendadas: no disponibles; el artefacto está orientado a ONNX Runtime, que puede ejecutar en CPU y en aceleradores compatibles (Core ML, DirectML, CUDA) según la compilación del runtime.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño del artefacto sugiere que sí en equipos con 8 GB o más de memoria unificada, pero es una estimación, no un dato del autor.
- Opciones de despliegue: ONNX Runtime 1.21 o superior; la app DeskScribe para macOS como consumidor principal; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| DeskScribe Cohere Transcribe 2.0 Nano ONNX (esta ficha) | no disponible | no disponible | 14 (clips de referencia) | Apache 2.0 | ONNX int8 | Exportación no oficial, sin entrenamiento adicional |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | 14 (clips de referencia) | Apache 2.0 | no disponible | Modelo base original de Cohere Labs |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible | multilingüe | MIT (variantes open source) | safetensors, GGUF, ONNX | Alternativa ASR ampliamente desplegada; comparación cuantitativa no disponible |
| Otros exportadores ONNX de ASR | no disponible | no disponible | no disponible | variable | ONNX | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de Cohere y no implica aval de Cohere Labs; el autor lo indica explícitamente.
- Sin entrenamiento ni fine-tuning: cualquier limitación del modelo base se hereda sin cambios.
- Fidelidad de cuantización no perfecta: 1 de 56 clips de referencia difiere en una palabra o un signo de puntuación; en dominios distintos a los clips de referencia el impacto podría ser mayor.
- Dependencia de versión: requiere ONNX Runtime 1.21 o superior por el uso de MatMulNBits; versiones anteriores no cargarán el paquete.
- Idiomas: solo se confirman 14 idiomas a través de los clips de referencia; la lista completa y el rendimiento por idioma no están documentados.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto plausible en segmentos con ruido o silencio; no se documentan mecanismos de mitigación específicos.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de una conversión de terceros conviene verificar la procedencia de los pesos y conservar la atribución a Cohere Labs.
- El paquete está diseñado para DeskScribe; su reutilización fuera de esa app requiere adaptar el manifiesto y los grafos, y no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geier/deskscribe-cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Script de exportación (referenciado en la model card): `scripts/export_cohere_onnx.py` en el repositorio de DeskScribe (URL no disponible en la información proporcionada)
