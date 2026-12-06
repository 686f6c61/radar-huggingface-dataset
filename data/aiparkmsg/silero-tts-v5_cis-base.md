# aiparkmsg/silero-tts-v5_cis-base

## Resumen

silero-tts-v5_cis-base es un paquete de síntesis de voz (text-to-speech) derivado del checkpoint original Silero TTS v5 CIS base, reempaquetado por el usuario aiparkmsg para el motor móvil AIPark. No se trata de un modelo nuevo ni de un entrenamiento propio: son los mismos pesos de Silero TTS v5 CIS base, divididos en módulos TorchScript Lite y ExecuTorch (más dos modelos ONNX auxiliares para el preprocesado de texto). El paquete ocupa unos 211 MB repartidos en 12 ficheros y está pensado para ejecutarse en dispositivos Android dentro de la aplicación AIPark, no en un entorno de escritorio convencional.

El modelo cubre 60 voces en 20 idiomas, en su mayoría lenguas del espacio postsoviético y de la Federación Rusa: ruso (29 voces), bashkirio (5), bielorruso (3), y tártaro, kazajo, ucraniano, jakasio, calmuco, tayiko, entre otras, con una o dos voces cada una. La selección de idioma se realiza mediante la elección de la voz (cada identificador de voz lleva un prefijo de idioma). La salida de audio es PCM a 48 kHz y la licencia es MIT, lo que permite uso comercial manteniendo la atribución a Silero Team.

Su relevancia es acotada: no es un checkpoint para `torch.hub` ni para Colab, y no dispone de un conjunto ONNX completo (solo incluye los modelos de preparación de texto). Resulta útil únicamente si se integra a través de la app AIPark o se replica su pipeline de inferencia modular; para cualquier otro flujo conviene acudir al checkpoint original de Silero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en dos etapas: modelo texto→mel (TorchScript Lite) + vocoder con backbone ExecuTorch/XNNPACK y cabeza iSTFT (TorchScript Lite) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (pesos en TorchScript Lite, ExecuTorch y ONNX; no se documentan niveles de cuantizacion) |
| Idiomas soportados | 20: ru, ba, tt, myv, be, udm, cv, ka, az, uk, kjh, xal, ky, mdf, tg, uz, hy, kk, sah, kbd |
| Licencia | MIT (Copyright (c) 2025-present Silero Team) |
| Formato de pesos | TorchScript Lite (.ptl), ExecuTorch (.pte), ONNX (.onnx); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete reproduce el pipeline de Silero TTS v5 en formato modular. La primera etapa, `tts_mel.ptl` (26,9 MB), convierte texto en mel-espectrograma mediante un modelo TorchScript Lite. La segunda etapa es el vocoder, dividido en `backbone.pte` (53,4 MB, exportado a ExecuTorch con delegación XNNPACK, que según el autor consume aproximadamente el 77 % del tiempo de cómputo) y `head.ptl` (5,0 MB, cabeza iSTFT que genera PCM a 48 kHz). El preprocesado de texto se externaliza a dos modelos ONNX: `silero_stress.onnx` (117,1 MB, encargado de acentos, «ё», números y homógrafos) y `ngram_core.onnx` (8,2 MB, n-gramas). El motor exige los seis ficheros obligatorios en el directorio del paquete (carga parcial).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. El paquete declara `forward_args: 11`, `types: false` y `emphasis: false`, lo que corresponde al pipeline base v5 sin control de tipos de frase ni énfasis. No hay innovaciones técnicas propias de este reempaquetado más allá de la división en módulos para ExecuTorch y la inclusión de utilidades de normalización textual.

## Capacidades

- Síntesis de voz multilingüe con 60 voces en 20 idiomas, seleccionables por identificador de voz con prefijo de idioma.
- Generación de audio PCM a 48 kHz (la app también admite 8, 24 y 48 kHz).
- Preprocesado de texto en ruso: resolución de acentos, «ё», números y homógrafos mediante modelos ONNX.
- Ejecución en dispositivo (on-device) a través de ExecuTorch y XNNPACK, sin necesidad de GPU de servidor.
- Verificación de integridad del paquete mediante `SHA256SUMS` y comprobación de calidad con `mel_sample.pt`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones Android: integración directa en la app AIPark para convertir texto en audio con voces en ruso o en las lenguas minoritarias incluidas, aprovechando la ejecución on-device y el tamaño moderado del paquete (211 MB).
- Accesibilidad para personas con discapacidad visual: narración de contenido en ruso u otras lenguas del paquete sin depender de servicios en la nube, lo que reduce latencia y evita enviar texto a terceros.
- Aplicaciones educativas para lenguas minoritarias: el paquete incluye voces en bashkirio, tártaro, jakasio, calmuco, udmurto, moksha, etc., lo que permite crear materiales de aprendizaje de idiomas con pronunciación sintetizada.
- Sistemas de megafonía o avisos en comercios y transporte: generación de anuncios pregrabados en varios idiomas usando la misma tubería, con salida a 48 kHz para equipos de sonido.
- Prototipado de asistentes conversacionales: combinación con un modelo de lenguaje (por ejemplo, un LLM local) para producir respuestas habladas en ruso dentro de un pipeline de extremo a extremo en el dispositivo.
- Localización de contenido multimedia: doblaje de subtítulos o guiones a las 20 lenguas soportadas mediante la selección de la voz correspondiente, siempre que el texto de entrada esté normalizado para el modelo.
- Pruebas de calidad de TTS en investigación: uso del paquete y de `mel_sample.pt` como referencia para comparar espectrogramas generados por otras implementaciones del mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete está diseñado para ejecución en CPU mediante ExecuTorch/XNNPACK, no para GPU de servidor.
- GPU recomendadas: no aplica para el flujo previsto (móvil). Para ejecución en escritorio habría que exportar el checkpoint original a otro runtime.
- Cabe en GPU de consumo: no disponible; el formato `.pte`/`.ptl` no está pensado para CUDA.
- Almacenamiento: aproximadamente 211 MB para el paquete completo (12 ficheros); el fichero mayor es `onnx/silero_stress.onnx` con 117,1 MB.
- Opciones de despliegue: aplicación AIPark (motor `silero-et`), ruta `Android/data/com.aipark/files/models/tts/silero-tts-v5_cis-base/`. Para otros entornos, usar el checkpoint original `v5_cis_base_nostress.pt` con `torch.hub` o `snakers4/silero-models`.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que el backbone del vocoder consume aproximadamente el 77 % del tiempo de cómputo.

## Comparativa con modelos similares

| Modelo | Voces / idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| silero-tts-v5_cis-base (este paquete) | 60 voces / 20 idiomas | TorchScript Lite + ExecuTorch + ONNX (solo preprocesado) | MIT | Hugging Face (aiparkmsg) |
| Silero TTS v5 CIS base (original) | 60 voces / 20 idiomas | Checkpoint PyTorch (.pt) | MIT | models.silero.ai / snakers4/silero-models |
| silero-tts-v5_5-ru | 5 voces / ruso | Paquete AIPark | MIT | Hugging Face (aiparkmsg) |
| silero-tts-v5_6-ru | 5 voces / ruso, con conjunto ONNX completo | Paquete AIPark + ONNX | MIT | Hugging Face (aiparkmsg) |

No se dispone de comparación de rendimiento (calidad MOS, latencia) con otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint original: el `.pt` no está incluido y estos ficheros no cargan en `torch.hub`, Colab ni en `snakers4/silero-models`.
- El paquete debe descargarse completo; la carga parcial provoca errores («no se encuentra: …») en el motor AIPark.
- No hay conjunto ONNX completo para cis-base, por lo que no puede ejecutarse directamente en ONNX Runtime sin AIPark.
- Los identificadores y nombres de las voces no deben modificarse ni reordenarse; el mapa de hablantes está fijado en `pack.json`.
- Riesgo de errores de pronunciación en lenguas con pocos recursos (una sola voz por idioma en 11 de los 20 idiomas) y en palabras fuera del vocabulario de los modelos de normalización.
- El preprocesado de texto está orientado al ruso; la calidad de acentuación en otras lenguas puede ser inferior.
- No se documentan sesgos demográficos ni de género de las voces; la información disponible no permite evaluarlos.
- Licencia MIT permite uso comercial con atribución a Silero Team; conviene conservar el aviso de copyright.
- Fecha de creación del repositorio indicada como 2026-11-14 (posterior a la fecha actual de referencia), lo que puede indicar un error de metadatos del autor.

## Enlaces

- Hugging Face: https://huggingface.co/aiparkmsg/silero-tts-v5_cis-base
- Repositorio upstream Silero: https://github.com/snakers4/silero-models
- Licencia CIS: https://github.com/snakers4/silero-models/blob/master/LICENSE_CIS
- Pesos originales: https://models.silero.ai/models/tts/ru/v5_cis_base_nostress.pt
