# drinnird/parakeet-tdt-0.6b-v3-sm8850-v81-fp16

## Resumen

Parakeet TDT 0.6B v3 (SM8850, FP16) es un despliegue específico de dispositivo del modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 0.6B v3, adaptado por el usuario drinnird para ejecutarse en la NPU Hexagon HTP V81 del SoC Qualcomm SM8850 (plataforma del Samsung Galaxy S26, mercado estadounidense). No es un checkpoint generalista de PyTorch, NeMo u ONNX: es un paquete compilado con QNN para un target de hardware concreto (arm64-v8a) con contextos neuronales en FP16.

El modelo subyacente es un FastConformer con decodificador TDT (Token-and-Duration Transducer) de aproximadamente 600 millones de parámetros, entrenado por NVIDIA para transcripción multilingüe en 25 idiomas europeos con detección automática de idioma. Esta conversión conserva las capacidades del modelo original pero las empaqueta para inferencia local offline en Android mediante ONNX Runtime con el QNN Execution Provider.

La relevancia práctica es que permite transcripción de voz completamente offline en un teléfono de gama alta, sin enviar audio a la nube, con integración en la aplicación WhisperRecorder v6.4. El autor advierte explícitamente de que no se han publicado benchmarks de precisión, latencia, consumo o temperatura para este port, y de que la validación se limita al hardware objetivo declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (aprox., heredado de NVIDIA Parakeet TDT 0.6B v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de texto; audio procesado en ventanas de 40 s con 2 s de solapamiento en la app |
| Tipos de cuantizacion | FP16 (contextos neuronales compilados en FP16); no se documentan otras |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Paquete QNN/Hexagon HTP V81 con contextos neuronales compilados; no es safetensors ni GGUF |
| Target de hardware | Qualcomm SM8850, HTP V81, arm64-v8a |
| Runtime | ONNX Runtime 1.27.0, QNN Execution Provider 2.6.0, QNN runtime 2.50.0 |
| Tamano del repositorio | 1,3 GB |
| Entrada de audio | PCM mono, 16 kHz |

## Arquitectura y entrenamiento

La arquitectura del modelo base es FastConformer, una variante de Conformer con downsampling agresivo en el encoder que reduce el coste computacional manteniendo calidad de transcripción, combinada con un decodificador TDT. El decodificador TDT predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y mejora la eficiencia frente a un CTC o un transducer clásico. Esta conversión no reentrena el modelo: parte del checkpoint nvidia/parakeet-tdt-0.6b-v3 y compila los grafos neuronales para el HTP V81 de Qualcomm.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no se documentan en esta model card y se remiten a la model card del modelo original de NVIDIA. La innovación técnica de esta ficha es de despliegue, no de entrenamiento: sesiones NPU persistentes y precalentadas, proceso NPU aislado, transferencia de audio por memoria compartida de solo lectura, solapamiento de preprocesado con inferencia y un contexto de decodificador enlazado cuando está disponible. El decodificador TDT se validó contra la referencia fijada de Transformers con 237 pasos de controlador en el flujo de referencia registrado.

## Capacidades

- Reconocimiento automático del habla offline una vez instalado el paquete; la red solo se necesita para la descarga inicial.
- Detección automática de idioma y transcripción en 25 idiomas europeos (capacidad heredada del modelo upstream; no se publican precisiones por idioma para este port).
- Puntuación y capitalización heredadas del modelo fuente, con calidad variable según grabación e idioma.
- Procesamiento de grabaciones largas mediante transcripción por trozos de 40 s con 2 s de solapamiento y eliminación de duplicados en los límites.
- Gestión de progreso, cancelación cooperativa y guardado de transcripciones en el flujo normal de la aplicación.
- Descarga y reparación de paquetes basada en manifiesto con verificación de tamaño y SHA-256.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en el dispositivo: la app procesa audio mono a 16 kHz en ventanas de 40 s con solapamiento, de modo que una reunión de una hora se transcribe por trozos sin cargar todo el audio en la NPU a la vez.
- Dictado offline en movilidad: al ejecutarse localmente tras la instalación, funciona en aviones, zonas rurales o entornos con conectividad restringida, sin enviar audio a servicios externos.
- Aplicaciones de privacidad estricta: la inferencia ocurre en la NPU del teléfono mediante un proceso `:npu` aislado y memoria compartida de solo lectura, lo que reduce la exposición de datos de voz a terceros.
- Subtitulado y actas multilingües: la detección automática de idioma y el soporte de 25 idiomas europeos permiten transcribir contenido en varios idiomas sin seleccionar el idioma manualmente, útil en entornos educativos o de investigación.
- Integración en flujos de accesibilidad: transcripción de conversaciones en tiempo casi real para personas con dificultades auditivas, aprovechando sesiones NPU precalentadas para reducir la latencia por ventana.
- Procesamiento por lotes de archivos de audio en el dispositivo: la app decodifica y remuestrea a PCM, divide en ventanas y guarda transcripciones mediante su flujo habitual, adecuado para periodistas o investigadores que recopilan entrevistas en campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se suministran benchmarks de precisión, latencia, consumo energético ni temperatura en Android para este paquete, y advierte de que no deben interpretarse las cifras de throughput o duración máxima del modelo upstream en GPU/NeMo como medidas de este port a NPU.

## Requisitos de hardware

- Hardware objetivo: Qualcomm SM8850 con Hexagon HTP V81, arm64-v8a (plataforma del Samsung Galaxy S26, mercado estadounidense). No se valida ni se anuncia compatibilidad con otras generaciones de Snapdragon o HTP.
- VRAM: no aplica; la inferencia se ejecuta en la NPU del SoC, no en una GPU dedicada. No se documenta el consumo de memoria del paquete en el dispositivo.
- GPU recomendadas: no aplica para este paquete. El modelo original de NVIDIA puede ejecutarse en GPU, pero esta conversión no es un checkpoint para GPU.
- Cabe en GPU de consumo: no aplica; el paquete está compilado para NPU móvil.
- Opciones de despliegue: ONNX Runtime 1.27.0 con QNN Execution Provider 2.6.0 y QNN runtime 2.50.0, integrado en WhisperRecorder v6.4. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La app usa sesiones precalentadas, proceso NPU aislado, transferencia por memoria compartida y solapamiento de preprocesado para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / target | Licencia | Notas |
|---|---|---|---|---|---|
| drinnird/parakeet-tdt-0.6b-v3-sm8850-v81-fp16 | ~0,6 B | 25 europeos | QNN/HTP V81, FP16, Android | CC-BY-4.0 | Port específico para SM8850; sin benchmarks publicados |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | 25 europeos | NeMo/PyTorch (upstream) | CC-BY-4.0 | Modelo fuente; documenta entrenamiento y evaluación upstream |
| OpenAI Whisper (variantes) | 39 M – 1,55 B | ~99 | PyTorch, GGUF, ONNX, etc. | MIT (código y pesos) | Amplia disponibilidad multiplataforma; no es un port NPU específico |
| Modelos ASR móviles genéricos | variable | variable | variable | variable | No disponible una comparación directa validada en el mismo hardware |

La comparación con Whisper es orientativa por categoría de tarea, no por paridad de despliegue: este paquete solo se ejecuta en el target SM8850/HTP V81 documentado.

## Limitaciones y advertencias

- Es un despliegue específico de dispositivo, no un checkpoint generalista de PyTorch, NeMo, ONNX ni cross-Snapdragon; no debe usarse fuera del hardware objetivo.
- No se han publicado benchmarks de precisión, latencia, consumo ni temperatura para este port; la integración en la app no implica validación independiente de cada idioma y escenario.
- El manifiesto conserva el estado heredado `controller_validated_runtime_pending` y el esquema `1-draft` por contrato con WhisperRecorder v6.4; no deben modificarse sin una release coordinada.
- Las marcas de tiempo: el modelo upstream documenta timestamps a nivel de palabra y segmento, pero el backend NPU actual devuelve principalmente texto a nivel de trozo; no debe presentarse como timestamps nativos a nivel de palabra validados.
- Riesgo de alucinación y errores de transcripción inherentes al modelo ASR, con calidad variable según idioma, acústica y puntuación heredada.
- Sesgos: no se documentan análisis de sesgo específicos para este port; se remite a las limitaciones del modelo upstream.
- Licencia CC-BY-4.0: permite uso comercial con atribución; deben respetarse los términos de la licencia del modelo base y de los componentes QNN/ONNX Runtime.
- La descarga inicial requiere red; la verificación por SHA-256 y el almacenamiento duradero están implementados, pero la reparación depende del manifiesto de la app.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drinnird/parakeet-tdt-0.6b-v3-sm8850-v81-fp16
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
