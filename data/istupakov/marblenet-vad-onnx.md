# istupakov/marblenet-vad-onnx

## Resumen

MarbleNet VAD Multilingual v2.0 en formato ONNX es una conversión del modelo `nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0` publicada por el desarrollador istupakov, orientada a su uso dentro de la librería `onnx-asr`. Se trata de un detector de actividad de voz (VAD, voice activity detection) que recibe audio a 16 kHz y devuelve probabilidades de habla en intervalos de 20 ms, lo que permite segmentar grabaciones largas en tramos con voz y silencio.

El modelo resuelve un problema clásico en pipelines de ASR: recortar el audio para que el reconocedor solo procese las zonas con habla, reduciendo cómputo, latencia y errores de transcripción en silencios o ruido. Su relevancia práctica está en que es multilingüe (inglés, español, francés, alemán, ruso y chino), funciona en CPU mediante ONNX y se integra directamente con `onnx-asr` para combinar VAD y reconocimiento en un solo flujo.

La ficha se basa exclusivamente en la información disponible en Hugging Face; no se han publicado detalles sobre arquitectura interna, número de parámetros, contexto o benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas solapadas con recorte de contexto) |
| Tipos de cuantizacion | no disponible (el repo se distribuye en formato ONNX; el modelo base aparece como cuantizado) |
| Idiomas soportados | en, es, fr, de, ru, zh |
| Licencia | nvidia-open-model-license |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de parámetros, los datos de entrenamiento ni el proceso de ajuste (RLHF/DPO) en la información proporcionada. El modelo es una conversión a ONNX del checkpoint `nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0`, por lo que hereda las características del modelo original de NVIDIA, pero la model card de esta conversión no las detalla.

El aspecto técnico documentado es el procesamiento: acepta audio a 16 kHz, emite probabilidades de habla cada 20 ms y procesa grabaciones largas en ventanas solapadas con recorte de contexto (context trimming). Esta estrategia permite segmentar audio de duración arbitraria sin cargar la señal completa en memoria.

## Capacidades

- Detección de actividad de voz (VAD) sobre audio a 16 kHz.
- Salida de probabilidades de habla con resolución temporal de 20 ms.
- Segmentación de grabaciones largas mediante ventanas solapadas con recorte de contexto.
- Soporte multilingüe declarado para inglés, español, francés, alemán, ruso y chino.
- Integración con `onnx-asr` para encadenar VAD y reconocimiento de voz (por ejemplo, con Parakeet TDT 0.6B v3).
- Ejecución en CPU mediante ONNX Runtime.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio más allá de la detección de voz.

## Casos de uso

- Segmentación previa a transcripción: usar el VAD para dividir un WAV largo en intervalos con habla y pasarlos al reconocedor, reduciendo cómputo y evitando alucinaciones en silencios.
- Transcripción con `onnx-asr`: combinar `load_vad("nemo-marblenet-vad")` con un modelo ASR mediante `with_vad(vad)` para obtener segmentos con marcas de inicio y fin.
- Diarización aproximada por turnos: los intervalos de habla detectados sirven como base para separar intervenciones en reuniones o llamadas.
- Filtrado de audio en pipelines de datos: descartar grabaciones o tramos sin voz antes de enviarlos a un sistema de reconocimiento o anotación.
- Preprocesado en entornos con CPU: al ejecutarse en ONNX, encaja en servicios sin GPU que necesitan recortar audio antes de un ASR más costoso.
- Atención al cliente y call centers: detectar cuándo habla el cliente o el agente para medir tiempos de respuesta y segmentar conversaciones.
- Subtitulado y transcripción de contenido multilingüe: el soporte de seis idiomas permite usar el mismo VAD en corpus en inglés, español, francés, alemán, ruso y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU mediante ONNX.
- GPU recomendadas: no disponibles; no se documenta aceleración por GPU en la información proporcionada.
- ¿Cabe en GPU de consumo? No aplica según la información disponible; el despliegue documentado es en CPU.
- Opciones de despliegue: ONNX Runtime a través de `onnx-asr` (`pip install "onnx-asr[cpu,hub]"`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas de este modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa, el modelo base es `nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0`, del que esta publicación es una conversión a ONNX.

| Modelo | Formato | Idiomas | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| istupakov/marblenet-vad-onnx | ONNX | en, es, fr, de, ru, zh | nvidia-open-model-license | no disponible |
| nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0 | no disponible | en, es, fr, de, ru, zh | nvidia-open-model-license | no disponible |
| Alternativas VAD (p. ej. Silero VAD) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la información proporcionada.
- Riesgo de falsos positivos y falsos negativos en entornos ruidosos: no hay métricas publicadas que permitan acotarlo.
- La resolución de 20 ms impone un límite a la precisión temporal de los segmentos.
- El modelo solo detecta voz; no transcribe ni identifica hablantes.
- La licencia `nvidia-open-model-license` debe revisarse antes de un uso comercial, ya que impone condiciones específicas distintas de las licencias permisivas habituales.
- El repo aparece con 0 descargas y 0 likes, y el tamaño indicado es 0.0 GB, lo que puede indicar que la publicación es muy reciente o que los metadatos no reflejan el contenido real; conviene verificar los archivos antes de integrarlo en producción.
- No se documentan requisitos de memoria ni límites de duración de audio más allá del procesamiento por ventanas.

## Enlaces

- [Hugging Face: istupakov/marblenet-vad-onnx](https://huggingface.co/istupakov/marblenet-vad-onnx)
- [Modelo base: nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0](https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0)
- [Repositorio onnx-asr](https://github.com/istupakov/onnx-asr)
- [Licencia NVIDIA Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/)
