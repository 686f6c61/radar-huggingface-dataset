# goodpixelltd/qwen3-asr-0.6b-coreml

## Resumen

Qwen3-ASR 0.6B Core ML es una conversión del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B al formato Core ML, orientada a su ejecución sobre la Neural Engine de dispositivos Apple con iOS 18 o superior. Lo publica el usuario goodpixelltd y su propósito es práctico: servir de motor de transcripción dentro de la aplicación Typo00, un teclado para iOS. El modelo original procede de la familia Qwen de Alibaba, con 0,6 mil millones de parámetros, y esta conversión conserva la licencia Apache 2.0.

La conversión trocea el modelo en artefactos independientes: un codificador de audio que procesa ventanas de 8 segundos, un decodificador de texto dividido en cuatro partes de 7 capas cada una y varios ficheros auxiliares con embeddings, vocabulario y un subconjunto de identificadores de token. Los pesos se cuantizan a 8 bits, lo que reduce el espacio en disco y encaja con las restricciones de memoria de los dispositivos móviles.

Su relevancia es acotada pero clara: demuestra que un modelo ASR de tamaño medio puede ejecutarse íntegramente en local sobre hardware Apple sin depender de la nube, algo interesante para aplicaciones de dictado, accesibilidad o procesamiento de audio con requisitos de privacidad. No obstante, la información publicada es escasa y no incluye métricas formales de rendimiento más allá de una referencia cualitativa al error de caracteres en cantonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (arquitectura original Qwen3-ASR), convertido a Core ML con coremltools |
| Parámetros totales | 0,6 mil millones (modelo base Qwen/Qwen3-ASR-0.6B) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | ventana de audio de 8 s por fragmento en el codificador; caché de clave/valor de 320 posiciones en el decodificador |
| Tipos de cuantización | pesos a 8 bits (8-bit per-channel en el decodificador, 8-bit en el codificador y en los embeddings) |
| Idiomas soportados | no disponible de forma explícita; el subconjunto de vocabulario cubre texto chino, japonés y coreano, piezas latinas, bytes y tokens especiales |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc), más ficheros binarios auxiliares (`qwen3-subset.bin`, `qwen3-embed.bin`) y `vocab.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR 0.6B sigue un esquema encoder-decoder: un codificador de audio transforma la representación mel en estados ocultos y un decodificador autorregresivo genera la transcripción. La conversión a Core ML mantiene esa estructura pero la fragmenta para ajustarse a las limitaciones de la Neural Engine. El codificador `AudioEncoder8s.mlmodelc` recibe una entrada mel de forma `[1,128,800]` (8 segundos) y produce `[104,1024]`. El decodificador se reparte en cuatro módulos `Qwen3DecoderPart{0..3}of4.mlmodelc`, cada uno con 7 capas, y expone dos funciones: `decode` para un token y `prefill` para 64 tokens, compartiendo pesos y una caché de clave/valor de 320 posiciones gestionada como estado de Core ML.

La conversión se realizó con coremltools a partir de los pesos originales de Qwen/Qwen3-ASR-0.6B. La model card señala que la primera subida usó pesos desempaquetados de una copia de 4 bits, lo que costaba aproximadamente 2 puntos de tasa de error de caracteres en cantonés; la versión actual parte de los pesos originales. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste por RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La innovación técnica destacable es la propia conversión: cuantización a 8 bits, partición del decodificador para encajar en memoria y un vocabulario reducido a 105.571 identificadores para limitar el tamaño de la capa de salida.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) sobre ventanas de 8 segundos.
- Ejecución local en la Neural Engine de dispositivos Apple con iOS 18 o superior, sin conexión a servicios externos.
- Decodificación autorregresiva con prefill de 64 tokens y caché de clave/valor de 320 posiciones.
- Cobertura de vocabulario orientada a texto chino, japonés y coreano, piezas de palabras latinas y bytes, según el subconjunto de tokens incluido.
- Integración como componente de teclado en la aplicación Typo00.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada distinto del ASR ni modo de pensamiento.

## Casos de uso

- Dictado por voz en aplicaciones iOS: el modelo transcribe audio en fragmentos de 8 segundos directamente en la Neural Engine, lo que permite integrar dictado sin enviar audio a servidores externos y mantener la privacidad del usuario.
- Teclados con entrada por voz: es el uso real documentado, ya que el modelo alimenta el teclado Typo00; su tamaño de 0,6 B y la cuantización a 8 bits facilitan incluirlo en el binario de una app.
- Accesibilidad para personas con movilidad reducida: transcripción local de comandos o texto dictado en tiempo real en iPhone o iPad, sin depender de conectividad.
- Notas de voz y actas de reuniones: transcripción por tramos de 8 segundos que pueden encadenarse para procesar grabaciones más largas, útil en apps de productividad.
- Procesamiento de audio con requisitos de privacidad: entornos sanitarios, legales o corporativos donde el audio no puede salir del dispositivo; la ejecución íntegra en local cumple ese requisito.
- Transcripción multilingüe en asiático oriental: el vocabulario incluye chino, japonés y coreano, lo que permite aplicaciones de subtitulado o dictado para esos idiomas, aunque la cobertura exacta no está documentada.
- Prototipado de ASR en el ecosistema Apple: sirve como referencia para desarrolladores que quieran convertir otros modelos ASR a Core ML siguiendo la partición y cuantización descritas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única referencia cuantitativa es la mención a una pérdida de aproximadamente 2 puntos de tasa de error de caracteres en cantonés al usar pesos de una copia de 4 bits en la primera subida, dato que no constituye un benchmark formal ni permite comparación sistemática.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo está pensado para la memoria unificada de los chips Apple. El repositorio ocupa 1,4 GB, aunque el consumo en ejecución depende de la carga de los cuatro módulos del decodificador y de la caché de clave/valor de 320 posiciones.
- GPU recomendadas: no aplica; el destino es la Neural Engine de los chips Apple (A-series y M-series) con iOS 18 o superior.
- Cabe en hardware de consumo: sí, está diseñado para iPhone y iPad; no se especifican modelos mínimos de dispositivo.
- Opciones de despliegue: Core ML en iOS 18+; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato es específico de Core ML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodpixelltd/qwen3-asr-0.6b-coreml | 0,6 B | ventana de audio de 8 s; caché de 320 posiciones | Core ML | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | no disponible | safetensors (presumiblemente) | Apache 2.0 (según el modelo base) | Hugging Face |
| Whisper small (OpenAI) | 244 M | ventana de audio de 30 s | múltiples (incluye Core ML en la comunidad) | MIT | Hugging Face y repositorios comunitarios |

La comparación con Whisper small es orientativa: ambos son modelos ASR de tamaño contenido con conversiones comunitarias a Core ML, pero no se dispone de datos de rendimiento comparables en la información proporcionada. Cualquier comparación cuantitativa adicional debe considerarse no disponible.

## Limitaciones y advertencias

- La información publicada es muy escasa: no hay métricas de WER/CER, idiomas documentados ni detalles de entrenamiento, lo que dificulta evaluar su calidad antes de integrarlo.
- El vocabulario de salida está reducido a 105.571 tokens; aunque cubre chino, japonés, coreano y piezas latinas, puede limitar la transcripción en idiomas o alfabetos no incluidos.
- La ventana de audio es de 8 segundos por fragmento; para audio más largo hay que encadenar ventanas, lo que puede introducir errores en las fronteras.
- La caché de clave/valor de 320 posiciones acota la longitud de transcripción por pasada.
- La primera versión usó pesos de una copia de 4 bits y perdía unos 2 puntos de CER en cantonés; conviene verificar que se descarga la revisión actual.
- Riesgo de alucinación y de errores en audio con ruido, acentos o solapamiento de hablantes, habitual en modelos ASR; no hay datos publicados que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución y las condiciones del modelo base Qwen.
- Dependencia de iOS 18 o superior y de la Neural Engine; no es portable a otras plataformas sin reconversión.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodpixelltd/qwen3-asr-0.6b-coreml
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Aplicación Typo00 (mencionada en la model card, sin enlace directo disponible)
- Documentación de Core ML: no disponible en la información proporcionada
- Paper o blog del modelo original: no disponible en la información proporcionada
