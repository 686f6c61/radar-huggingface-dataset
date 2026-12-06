# humoiww/PhonoCommand-ASR

## Resumen

PhonoCommand-ASR es un modelo de reconocimiento automático del habla (ASR) derivado de Qwen3-ASR-1.7B, publicado por el usuario humoiww en Hugging Face. Está orientado específicamente a comandos médicos dictados por voz, con un pipeline de streaming que acumula audio y reutiliza prefijos de texto de forma conservadora para minimizar la latencia en entornos de dictado continuo. El modelo conserva la arquitectura del Qwen3-ASR original y se distribuye con pesos en safetensors y ONNX, además de código de referencia en PyTorch nativo.

El perfil de inferencia StreamingCommand V17 selecciona dinámicamente entre los pesos V15 y el modelo original fijado, utilizando evidencia acústica de duración y de idioma. El repositorio incluye scripts de sincronización, manifiestos con hashes de cada artefacto y validación reproducible en Linux, aunque el rendimiento en hardware Windows aún no se ha verificado según el autor. La licencia es Apache-2.0, lo que facilita su integración en productos comerciales.

Con 2.038.052.480 parámetros y un tamaño de repositorio de 4,1 GB, es un modelo compacto que puede ejecutarse en GPU de consumo. Su relevancia actual radica en la combinación de un modelo base consolidado (Qwen3-ASR) con una capa de política de inferencia especializada en dominios médicos y streaming de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR derivado de Qwen3-ASR-1.7B (no se detalla la variante interna en la informacion disponible) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh, yue |
| Licencia | Apache-2.0 (el helper Silero conserva licencia MIT separada) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-ASR-1.7B, un sistema ASR de la familia Qwen3. La model card no detalla la arquitectura interna del codificador/decodificador ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. Lo que sí se documenta es una capa de política de inferencia denominada StreamingCommand V17, que funciona como un envoltorio sobre los pesos: selecciona entre los pesos V15 y el modelo original fijado en función de la duración acústica y la evidencia de idioma, y aplica streaming con audio acumulado, reutilización conservadora de prefijos de texto y una generación por actualización o final.

El repositorio incluye `reference_code.zip` con una implementación mínima en PyTorch nativo usando SDPA (scaled dot-product attention), referencias de política acústica y un cargador que no requiere el SDK ASR upstream ni vLLM. También se incluye `sync_models.py` para descargar el release emparejado y las dependencias fijadas, `release_set.json` con los commits de ambos componentes y `MANIFEST.json` con hashes de cada artefacto. No se publican grabaciones ni filas de entrenamiento. La validación nativa se realizó en un host Linux, con 16/16 ventanas de referencia finales en grabaciones prioritarias; el hardware Windows está pendiente de probar.

## Capacidades

- Reconocimiento automático del habla en inglés, chino mandarín y cantonés (yue).
- Streaming de audio con acumulación progresiva y reutilización de prefijos de texto para reducir recomputación.
- Dictado de comandos médicos: el perfil V17 está diseñado para este dominio específico.
- Selección dinámica entre pesos V15 y modelo original según evidencia acústica y de idioma.
- Inferencia nativa en PyTorch sin necesidad de vLLM ni del SDK ASR upstream.
- Exportación a ONNX para despliegue en entornos con runtime ONNX.
- Generación única por actualización/final, sin reescritura de palabras clave ni rechazo de chat.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado médico en tiempo real: el pipeline de streaming con audio acumulado y reutilización de prefijos permite transcribir consultas médicas conforme se habla, reduciendo la latencia frente a un ASR por lotes. El perfil V17 está específicamente orientado a comandos médicos.
- Documentación clínica asistida: integración en aplicaciones de historia clínica electrónica para convertir notas dictadas en texto estructurado, aprovechando el soporte de inglés y chino en un mismo modelo.
- Atención al paciente multilingüe: al cubrir inglés, mandarín y cantonés, puede desplegarse en entornos sanitarios con pacientes de habla china en regiones como Hong Kong o Guangdong.
- Transcripción de reuniones clínicas: el streaming con generación por actualización permite subtitulado en vivo de sesiones multidisciplinares.
- Despliegue en Windows nativo: el repositorio incluye referencias para una implementación nativa en Windows, pensada para estaciones de trabajo clínicas sin infraestructura Linux.
- Prototipado con ONNX: la disponibilidad de pesos ONNX facilita la integración en aplicaciones de escritorio o edge con runtime ONNX Runtime.
- Investigación en ASR de dominio médico: el código de referencia en PyTorch y los manifiestos con hashes permiten reproducir y auditar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validación cualitativa: 16/16 ventanas de referencia finales correctas en grabaciones prioritarias sobre el host Linux de compilación. No se aportan cifras de WER, MMLU, HumanEval ni latencia comparativa.

## Requisitos de hardware

- VRAM estimada: con 2.038.052.480 parámetros, en FP16 se requieren aproximadamente 4,1 GB solo para pesos; en FP32 unos 8,2 GB. Con cuantización INT8 se reduciría a unos 2 GB, aunque no se documentan variantes cuantizadas.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, por el tamaño de parámetros, aunque el autor no confirma requisitos mínimos.
- Opciones de despliegue: PyTorch nativo con SDPA (referencia incluida), ONNX Runtime (pesos ONNX disponibles). El autor indica que no se requiere vLLM ni el SDK ASR upstream para el cargador de referencia.
- Latencia y throughput: no disponibles. El autor advierte que las mediciones de memoria y latencia existentes en Linux con vLLM no establecen el rendimiento en Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| PhonoCommand-ASR | 2.038.052.480 | no disponible | en, zh, yue | Apache-2.0 | Especializado en comandos médicos y streaming |
| Qwen3-ASR-1.7B (base) | ~1,7 B (según nombre) | no disponible | no disponible | no disponible | Modelo original del que deriva |
| Whisper large-v3 | ~1,55 B | 30 s por ventana | multilingüe | MIT | ASR generalista, sin política de streaming médico |
| SenseVoice | no disponible | no disponible | multilingüe | licencia original | Referenciado por el autor, no redistribuido |

La comparación con Whisper y SenseVoice es orientativa: no se dispone de cifras de WER comparables en la información proporcionada.

## Limitaciones y advertencias

- Las hipótesis parciales durante el streaming pueden ser incorrectas; el texto solo es fiable al final de cada ventana.
- Los tiempos se miden desde el final de la detección de actividad de voz (VAD), no desde anotaciones manuales de fin de palabra, lo que puede introducir desviaciones en evaluaciones.
- El rendimiento en hardware Windows no está validado; solo se ha probado en el host Linux de compilación.
- Solo se soportan inglés, chino mandarín y cantonés; no hay soporte documentado de castellano ni de otras lenguas.
- No se publican grabaciones ni filas de entrenamiento, lo que limita la auditoría del dataset y la evaluación de sesgos.
- La evidencia de idioma del helper se basa únicamente en probabilidades, sin verificación adicional.
- El helper Silero conserva su licencia MIT separada; SenseVoice se referencia bajo su licencia original y no se redistribuye.
- No se documentan riesgos específicos de alucinación, pero al ser un ASR, los errores de transcripción en dominio médico pueden tener consecuencias clínicas; se recomienda revisión humana.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias de terceros (Silero, SenseVoice) tienen condiciones propias que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/humoiww/PhonoCommand-ASR
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- ALGORITHM.txt: https://huggingface.co/humoiww/PhonoCommand-ASR/blob/main/ALGORITHM.txt
- WINDOWS_HANDOFF.txt: https://huggingface.co/humoiww/PhonoCommand-ASR/blob/main/WINDOWS_HANDOFF.txt
- reference_code.zip: https://huggingface.co/humoiww/PhonoCommand-ASR/blob/main/reference_code.zip
- sync_models.py: https://huggingface.co/humoiww/PhonoCommand-ASR/blob/main/sync_models.py
- release_set.json: https://huggingface.co/humoiww/PhonoCommand-ASR/blob/main/release_set.json
- Perfil StreamingCommand V17: https://huggingface.co/humoiww/PhonoCommand-ASR/blob/main/releases/20261120-hybrid/ASR_PROFILE.json
