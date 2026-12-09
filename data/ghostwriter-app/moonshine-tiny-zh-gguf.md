# ghostwriter-app/moonshine-tiny-zh-gguf

## Resumen

moonshine-tiny-zh-gguf es la conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) Moonshine tiny, afinado para mandarin por UsefulSensors (ahora Moonshine AI) y empaquetado por ghostwriter-app para su uso con transcribe.cpp. Se trata de un encoder-decoder transformer de solo 27 millones de parametros que consume audio PCM crudo a 16 kHz y produce unicamente transcripcion en chino, sin traduccion, deteccion de idioma ni marcas de tiempo.

El modelo destaca por su tamano extremadamente reducido (entre 35 y 110 MB segun cuantizacion) y por su eficiencia en CPU y GPU integrada: procesa audio en tiempo real o mas rapido incluso en hardware modesto. Es relevante para desarrolladores que necesitan transcripcion de mandarin en dispositivos con recursos limitados, entornos embebidos o aplicaciones de escritorio, donde modelos como Whisper resultan demasiado pesados.

La publicacion incluye tres cuantizaciones (F32, F16 y Q8_0) con metricas CER sobre el conjunto FLEURS zh, lo que permite evaluar la perdida de precision por cuantizacion. La licencia Moonshine AI Community limita el uso comercial a organizaciones con ingresos anuales inferiores a un millon de dolares y requiere registro previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine tiny) con stem Conv1d de tres capas, sin STFT ni banco de filtros mel |
| Parametros totales | 27.092.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; max_length de generacion 192 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | chino (zh) unicamente |
| Licencia | Moonshine AI Community License (uso no comercial libre; comercial con registro y limite de ingresos) |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder transformer de 27 millones de parametros que hereda la arquitectura Moonshine tiny. A diferencia de Whisper, no utiliza espectrograma STFT ni banco de filtros mel: consume directamente PCM crudo a 16 kHz a traves de un stem de tres capas convolucionales Conv1d. Esta decision reduce el coste de preprocesado y permite procesar audios de duracion variable sin relleno fijo a 30 segundos.

El modelo base es UsefulSensors/moonshine-tiny-zh, un afinamiento del Moonshine tiny original sobre mandarin. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original remite al paper arXiv:2509.02523 para detalles de entrenamiento y evaluacion. La conversion a GGUF se realizo desde el commit 3306270 del modelo base y se valido contra la referencia de Transformers en transcribe.cpp commit 90bf720.

## Capacidades

- Transcripcion de voz a texto en mandarin (zh) a partir de audio PCM mono a 16 kHz.
- Consumo de audio crudo sin preprocesado STFT ni mel, mediante stem Conv1d.
- Generacion de transcripcion sin marcas de tiempo (timestamps: none).
- Sin traduccion: no convierte chino a otro idioma.
- Sin deteccion de idioma: asume entrada en chino.
- Sin soporte de streaming (streaming: false).
- Sin tool calling, function calling ni capacidades de agente.
- Sin capacidades multimodales mas alla del audio de entrada.

## Casos de uso

- Transcripcion de reuniones y notas de voz en mandarin: el modelo procesa audio de 16 kHz y genera transcripcion con una tasa de error del 13,7 % CER en FLEURS, adecuada para borradores revisables en aplicaciones de productividad.
- Subtitulado offline en dispositivos de escritorio: al pesar solo 35 MB en Q8_0, puede integrarse en aplicaciones nativas que transcriben archivos de audio sin conexion ni GPU dedicada.
- Asistentes de voz embebidos en mandarin: el bajo coste computacional (RTF inferior a 1 en CPU y Metal) permite ejecucion en tiempo real en portatiles y mini-PC.
- Preprocesado de corpus de audio chino: util para generar transcripciones iniciales de grandes volumenes de audio que luego se revisan o se usan para entrenar otros sistemas.
- Aplicaciones de accesibilidad: dictado por voz en mandarin en herramientas de escritura, con latencia baja gracias al reducido numero de parametros.
- Prototipado rapido de pipelines ASR: la integracion con transcribe.cpp y el formato GGUF facilitan pruebas en C++ sin dependencias de Python ni de frameworks pesados.
- Analisis de llamadas o grabaciones en centros de atencion: transcripcion por lotes en CPU para extraer texto de conversaciones en mandarin antes de un analisis posterior.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| CER FLEURS zh (%) | 13,70 | 13,70 | 13,88 |
| Tamano (MB) | 110 | 59 | 35 |
| RTF en M4 Max (CPU) | no disponible | no disponible | 117,51 |
| RTF en M4 Max (Metal) | no disponible | no disponible | 97,47 |
| RTF en Ryzen 4750U (CPU) | no disponible | no disponible | 28,42 |
| RTF en Ryzen 4750U (Vulkan) | no disponible | no disponible | 42,93 |

El CER se midio sobre el split completo de FLEURS zh (945 enunciados), con tamanos de lote 1 y 8 y sin marcas de tiempo. La referencia en Transformers F32 sobre MPS obtiene 13,72 % CER, por lo que las cifras en C++ F32/F16 coinciden dentro del ruido de bootstrap; Q8_0 introduce una deriva adicional tipicamente inferior a 0,1 puntos porcentuales. Los valores RTF corresponden a Q8_0 y reflejan una velocidad muy superior a tiempo real (RTF > 1 significa mas rapido que tiempo real en la convencion de la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el modelo completo en F32 ocupa 110 MB.
- GPU recomendadas: cualquier GPU integrada o dedicada; se han validado Metal (Apple M4 Max) y Vulkan (AMD Ryzen 4750U).
- Cabe en cualquier GPU de consumo, incluida GTX 1050 o superior, y en CPU sin GPU.
- Opciones de despliegue: transcribe.cpp (unica libreria soportada oficialmente para estos GGUF); el modelo base es compatible con Transformers mediante MoonshineForConditionalGeneration.
- Latencia y throughput: RTF de 117,51 en CPU M4 Max, 97,47 en Metal M4 Max, 28,42 en CPU Ryzen 4750U y 42,93 en Vulkan Ryzen 4750U (Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLEURS zh | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-tiny-zh-gguf | 27 M | no disponible | 13,88 % (Q8_0) | Moonshine AI Community | GGUF, transcribe.cpp |
| Whisper tiny | 39 M | 30 s de audio | no disponible en la informacion | MIT | Transformers, GGML, ONNX |
| Whisper base | 74 M | 30 s de audio | no disponible en la informacion | MIT | Transformers, GGML, ONNX |
| Moonshine tiny (original, ingles) | 27 M | no disponible | no aplica (ingles) | MIT | Transformers, GGUF |

No se dispone en la informacion proporcionada de resultados CER de Whisper tiny o base sobre FLEURS zh para una comparacion directa. La principal ventaja de moonshine-tiny-zh frente a Whisper es su menor tamano y la ausencia de relleno fijo a 30 segundos, mientras que su desventaja es la licencia restrictiva para uso comercial y el soporte limitado a un solo idioma.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al entrenarse solo en mandarin, puede tener sesgos de dominio y acento no evaluados.
- Riesgo de alucinacion: como todo modelo ASR, puede generar texto plausible no presente en el audio, especialmente con ruido o audio fuera de dominio.
- Limitaciones de idioma: solo transcribe chino; no detecta idioma ni traduce.
- Sin marcas de tiempo ni streaming: no apto para aplicaciones que requieran alineacion temporal o transcripcion en tiempo real por fragmentos.
- Restricciones de licencia: uso comercial limitado a organizaciones con ingresos anuales inferiores a 1 millon de dolares y previo registro con Moonshine AI; no es una licencia open source plena.
- Dependencia de transcribe.cpp: los GGUF estan pensados para esa libreria; su uso en otros runners no esta garantizado.
- CER del 13,7 % en FLEURS zh implica un error considerable para produccion sin revision humana.
- El repositorio no registra descargas ni interacciones, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-tiny-zh-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-zh
- Commit del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-zh/commit/3306270
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentacion de modelos Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Paper Moonshine: https://arxiv.org/abs/2509.02523
- Paper Model Cards for Model Reporting: https://arxiv.org/abs/1810.03993
- Codigo Moonshine: https://github.com/moonshine-ai/moonshine
- Licencia Moonshine AI Community: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- Model card de Whisper (referencia): https://github.com/openai/whisper/blob/main/model-card.md
