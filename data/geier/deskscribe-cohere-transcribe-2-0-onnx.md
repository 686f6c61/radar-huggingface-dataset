# geier/deskscribe-cohere-transcribe-2.0-onnx

## Resumen

DeskScribe Cohere Transcribe 2.0 ONNX es una exportación no oficial a formato ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario geier para su uso dentro de la aplicación nativa de macOS DeskScribe. No se trata de un modelo nuevo ni de un fine-tuning: es una conversión de pesos y grafos orientada a inferencia local, empaquetada junto con el tokenizador y el banco de filtros mel necesarios para el pipeline completo de transcripción.

El paquete incluye un grafo de encoder con las claves y valores de atención cruzada, un grafo de decoder de un solo paso con caché explícita, las piezas del tokenizador y el filtro mel. Las capas lineales y las convoluciones puntuales están cuantizadas a int8 con cuantización por bloques y solo de pesos mediante `MatMulNBits`, lo que reduce el tamaño del artefacto hasta los 2,5 GB del repositorio y permite ejecutar el modelo con ONNX Runtime 1.21 o superior.

Su relevancia es acotada pero concreta: ofrece una vía de despliegue de un modelo de transcripción multilingüe en entornos de escritorio sin depender de frameworks de deep learning completos. La licencia Apache 2.0 del modelo original se mantiene, aunque la conversión no cuenta con el respaldo de Cohere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para reconocimiento automático del habla (exportación ONNX del modelo base Cohere Transcribe 2.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con cuantización por bloques, solo de pesos (`MatMulNBits`) en capas lineales y convoluciones puntuales |
| Idiomas soportados | 14 idiomas según los clips de referencia del modelo original (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (paquete `.zip` con grafos de encoder y decoder, tokenizador y filtro mel) |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema encoder-decoder de tipo transformer diseñado para transcripción de voz a texto. La exportación separa la inferencia en dos grafos ONNX: un encoder que calcula las representaciones acústicas y expone las claves y valores de atención cruzada, y un decoder de un solo paso que mantiene una caché explícita entre iteraciones para la generación autorregresiva de tokens. Esta separación es típica de los pipelines de decodificación por pasos en entornos de inferencia nativos.

No se realizó ningún entrenamiento ni fine-tuning durante la conversión; los pesos proceden íntegramente del modelo CohereLabs/cohere-transcribe-2.0. La única transformación técnica relevante es la cuantización int8 de pesos con `MatMulNBits`, que exige ONNX Runtime 1.21 o superior. El script de exportación se encuentra en `scripts/export_cohere_onnx.py` del repositorio de DeskScribe. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO.

## Capacidades

- Transcripción automática de voz a texto en 14 idiomas, según los clips de referencia del modelo original.
- Salida de transcripciones literales y limpias, con soporte de puntuación.
- Ejecución local mediante ONNX Runtime, sin dependencia de PyTorch ni de servicios en la nube.
- Pipeline completo empaquetado: encoder, decoder con caché, tokenizador y filtro mel en un único artefacto.
- Inferencia paso a paso con caché explícita en el decoder, adecuada para decodificación autorregresiva en aplicaciones de escritorio.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada adicional ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones en local: la aplicación DeskScribe puede procesar audio de reuniones sin enviar datos a servidores externos, usando el paquete ONNX con ONNX Runtime en macOS.
- Subtitulado de vídeos y pódcasts: el modelo genera transcripciones literales que pueden alinearse temporalmente para producir subtítulos en 14 idiomas.
- Dictado por voz en herramientas de escritorio: integración del decoder con caché en una app nativa permite dictado incremental de frases con baja latencia por paso.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones para indexar y buscar por texto dentro de bibliotecas de audio.
- Accesibilidad: generación de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en entornos de escritorio.
- Prototipado de pipelines ASR sin GPU: al ejecutarse sobre ONNX Runtime, el paquete puede desplegarse en equipos sin CUDA, siempre que se cumpla el requisito de ONNX Runtime 1.21 o superior.
- Evaluación comparativa de cuantización: útil para medir la pérdida de calidad de la cuantización int8 frente al modelo original en los clips de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. El autor únicamente reporta una comparación cualitativa sobre los clips de referencia del modelo original: en 14 idiomas, con transcripciones literales y limpias, el paquete cuantizado reproduce las transcripciones originales en 51 de 56 casos; los 5 restantes difieren en una sola palabra o en signos de puntuación.

| Metrica | Resultado |
|---|---|
| Coincidencia exacta con el modelo original (56 clips de referencia) | 51 de 56 |
| Casos con diferencias de una palabra o puntuación | 5 de 56 |
| WER sobre benchmarks publicos | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,5 GB y la cuantización int8 reduce el peso de las capas lineales y convoluciones puntuales, por lo que la huella en memoria es considerablemente menor que la del modelo en precisión completa.
- GPU recomendadas: no disponible. Al ejecutarse con ONNX Runtime, puede usar CPU, GPU Apple Silicon (Core ML / Metal) o GPUs NVIDIA mediante los execution providers correspondientes.
- Compatibilidad con GPU de consumo: probable en equipos con al menos 4-6 GB de memoria disponible, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime 1.21 o superior (requisito obligatorio por `MatMulNBits`); la aplicación DeskScribe para macOS como consumidor principal del paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DeskScribe Cohere Transcribe 2.0 ONNX | no disponible | no disponible | 14 | Apache 2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | 14 | Apache 2.0 | pesos originales (formato no especificado) |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible | multilingüe | MIT | safetensors, GGUF, ONNX |
| Alternativas ASR comparables adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con Whisper u otros sistemas ASR no puede establecerse con los datos disponibles; únicamente se confirma que esta exportación mantiene la licencia Apache 2.0 del modelo base y añade el formato ONNX cuantizado como diferencial de despliegue.

## Limitaciones y advertencias

- Exportación no oficial: no es una publicación de Cohere y no implica respaldo de la compañía.
- Sin entrenamiento ni fine-tuning: cualquier limitación del modelo base se hereda íntegramente.
- La cuantización int8 introduce diferencias menores: 5 de 56 clips de referencia presentan discrepancias de una palabra o puntuación.
- Requiere ONNX Runtime 1.21 o superior; versiones anteriores no soportan `MatMulNBits` y fallarán al cargar el modelo.
- No se documentan sesgos específicos, tasas de alucinación ni limitaciones por idioma más allá de la cobertura de 14 idiomas del modelo original.
- El paquete está orientado a la app DeskScribe; su reutilización fuera de ese contexto requiere adaptar el pipeline de entrada (mel, tokenizador) y la gestión de la caché del decoder.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar la atribución a Cohere Labs y revisar los términos del modelo base.
- No se dispone de información sobre el rendimiento en audio con ruido, acentos no nativos o dominios técnicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geier/deskscribe-cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Script de exportación: `scripts/export_cohere_onnx.py` en el repositorio de DeskScribe (URL no disponible)
