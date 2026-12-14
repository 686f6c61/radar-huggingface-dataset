# CKermit/nomo-pvad-onnx

## Resumen

Nomo pVAD 1.1 para ONNX Runtime es una conversión comunitaria del modelo de detección de actividad de voz personalizada (personalized VAD) de Tuya, publicada por el usuario CKermit. El paquete combina dos grafos ONNX: un modelo de enrollment basado en ERes2NetV2 de 3D-Speaker que transforma una muestra de referencia de un hablante en un embedding normalizado de 192 dimensiones, y un modelo de scoring derivado del checkpoint `nomo_pvad.pt` de Tuya que calcula, bloque a bloque, la probabilidad de que ese hablante concreto esté activo en el flujo de audio.

La propuesta resuelve un problema distinto al de un VAD clásico: no detecta voz genérica, sino la voz de un hablante objetivo previamente enrolado. Esto permite filtrar ruido de fondo, voces de terceros o silencios en aplicaciones de transcripción, diarización o asistentes de voz. El modelo trabaja en streaming con ventanas de 160 ms y un contexto máximo de 15 bloques (2,4 segundos), lo que lo hace adecuado para inferencia de baja latencia en CPU.

El paquete está pensado para integrarse en HerLive, pero también puede usarse directamente con ONNX Runtime en Python. Los pesos de scoring se distribuyen en FP16 con interfaz FP32, mientras que el grafo de enrollment permanece en FP32. La licencia es Apache-2.0 y el repositorio ocupa unos 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos grafos ONNX: enrollment basado en ERes2NetV2 (3D-Speaker) y scoring basado en Nomo pVAD 1.1 (backbone ERes2NetV2 afinado por Tuya) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 15 bloques de 160 ms (2,4 s) de audio reciente para el scoring; ventana dinámica de 16 a 240 frames |
| Tipos de cuantización | FP16 en `score.onnx` (interfaz FP32); FP32 en `embed.onnx`; bundle FP32 original disponible en un tag anterior |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); ficheros `embed.onnx` y `score.onnx` acompañados de `manifest.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo nuevo: es una exportación de checkpoints publicados. El grafo de enrollment (`embed.onnx`) proviene del checkpoint completo `pretrained_eres2netv2.ckpt` del proyecto 3D-Speaker, publicado en ModelScope, y convierte características fbank de 80 bins en un embedding de hablante normalizado de 192 elementos. El grafo de scoring (`score.onnx`) proviene del checkpoint `weights/nomo_pvad.pt` de Tuya en el commit `cb828468d183424fd574984f00b3ffbcce0be9bc`, que incluye un backbone ERes2NetV2 afinado por Tuya para la tarea de VAD personalizado.

La innovación técnica principal es la separación en dos grafos con un embedding intermedio: el enrollment se calcula una sola vez por referencia y el scoring se ejecuta cada 160 ms con hasta 15 bloques completos recientes. El front-end de scoring añade dos frames de ceros a la derecha, produciendo entre 16 y 240 frames en múltiplos de 16. Ambos grafos aceptan entradas float32 con batch size uno y número dinámico de frames, y usan opset 17 de ONNX. No se documentan detalles sobre el dataset de entrenamiento, número de tokens o técnicas de alineación (RLHF/DPO), ya que no aplican a un modelo de audio de este tipo.

## Capacidades

- Detección de actividad de voz personalizada: indica si un hablante enrolado concreto está activo en el flujo de audio, no si hay voz genérica.
- Enrollment de hablante: genera un embedding de 192 dimensiones a partir de una muestra de referencia de voz.
- Procesamiento en streaming: evalúa bloques de 160 ms con contexto de hasta 2,4 segundos.
- Salida probabilística continua en el rango [0, 1] por bloque, con marca de tiempo de fin de bloque.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- Soporte de audio de entrada a 16 kHz mono PCM16 WAV en el ejemplo incluido.
- Idiomas: chino e inglés (según los tags del modelo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de audio especializado, no un LLM.

## Casos de uso

- Transcripción selectiva de un hablante: en reuniones o grabaciones con varias personas, se enrola al hablante de interés y se transcriben solo sus intervenciones, reduciendo coste y ruido en el pipeline de ASR.
- Asistentes de voz con activación por hablante: el sistema solo responde cuando habla el usuario enrolado, ignorando voces de fondo o de terceros en entornos domésticos.
- Filtrado de audio en llamadas y videoconferencias: se descartan segmentos sin el hablante objetivo antes de enviarlos a un codificador o a un servicio de transcripción en la nube.
- Diarización asistida: combinado con un motor de diarización, el score por bloque ayuda a etiquetar segmentos del hablante de referencia con bajo coste computacional.
- Procesamiento en el borde (edge): al ejecutarse en CPU con ONNX Runtime y ventanas de 160 ms, es viable en dispositivos sin GPU para aplicaciones de voz en tiempo real.
- Integración en HerLive: configuración directa mediante el proveedor `nomo_pvad` y el directorio del modelo en el fichero TOML, usando los controles de binding de hablante existentes.
- Investigación en VAD personalizado: sirve como referencia reproducible para comparar estrategias de enrollment y scoring en tareas de target-speaker VAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no se especifican; al ser un modelo pequeño (repo de 0,2 GB) y con ventanas de 160 ms, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, con margen amplio, aunque no es necesario; también funciona en CPU.
- Opciones de despliegue: ONNX Runtime (verificado con la versión 1.28.0 en macOS CPU), script Python incluido `nomo_pvad_onnx.py`, integración en HerLive mediante configuración TOML.
- Latencia y throughput estimados: no disponibles; la granularidad de salida es de un bloque cada 160 ms de audio.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CKermit/nomo-pvad-onnx | VAD personalizado (2 grafos ONNX) | no disponible | 2,4 s (15 bloques de 160 ms) | zh, en | Apache-2.0 | Hugging Face |
| TuyaNomo/nomo-pvad | VAD personalizado (modelo original) | no disponible | no disponible | zh, en | ver licencia upstream | Hugging Face |
| Silero VAD | VAD genérico | no disponible | no disponible | multiidioma | MIT (según versión) | Hugging Face / GitHub |
| WebRTC VAD | VAD genérico | no disponible | tramas de 10-30 ms | independiente del idioma | BSD | Repositorio WebRTC |

La diferencia clave frente a Silero VAD y WebRTC VAD es que estos detectan voz genérica, mientras que Nomo pVAD identifica a un hablante concreto mediante enrollment. Frente al modelo original de Tuya, esta versión añade el empaquetado ONNX con FP16 en el scoring y el grafo de enrollment separado, lo que facilita el despliegue en producción.

## Limitaciones y advertencias

- El score describe actividad de voz para una referencia concreta y no es adecuado para autenticación de identidad; no debe usarse como verificación biométrica.
- Requiere consentimiento del hablante para el enrollment; el uso indebido puede vulnerar normativas de privacidad.
- Idiomas soportados limitados a chino e inglés según los tags; el rendimiento en otros idiomas no está documentado.
- Contexto de scoring corto (2,4 s), lo que puede afectar a la estabilidad en segmentos con cambios bruscos de hablante.
- Riesgo de falsos positivos con voces similares al hablante de referencia; no se documentan métricas de error (EER, FAR/FRR).
- Los pesos de scoring están en FP16 con interfaz FP32; cambios en `score.onnx` deben acompañarse de la actualización de `manifest.json` y recarga de la sesión ONNX.
- Licencia Apache-2.0 para el bundle, pero se retienen avisos de terceros (`THIRD_PARTY_NOTICES.upstream.md`); conviene revisar las licencias upstream del checkpoint de Tuya y de 3D-Speaker antes de uso comercial.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: poca validación comunitaria.
- No disponible información sobre sesgos acústicos, robustez ante ruido o rendimiento en dominios específicos.

## Enlaces

- Hugging Face: https://huggingface.co/CKermit/nomo-pvad-onnx
- Modelo base en Hugging Face: https://huggingface.co/TuyaNomo/nomo-pvad
- Limitaciones del modelo upstream: https://huggingface.co/TuyaNomo/nomo-pvad#intended-use-and-limitations
- Repositorio de Tuya: https://github.com/tuya/nomo-pvad
- Checkpoint y licencia de pesos de Tuya: https://github.com/tuya/nomo-pvad/blob/cb828468d183424fd574984f00b3ffbcce0be9bc/weights/WEIGHTS_LICENSE.md
- Ejemplos de enrollment y mezcla de hablantes de Tuya: https://github.com/tuya/nomo-pvad/tree/cb828468d183424fd574984f00b3ffbcce0be9bc/examples
- Proyecto 3D-Speaker: https://github.com/modelscope/3D-Speaker
- Checkpoint ERes2NetV2 en ModelScope: https://www.modelscope.cn/models/iic/speech_eres2netv2_sv_zh-cn_16k-common
- Bundle FP32 original: https://huggingface.co/CKermit/nomo-pvad-onnx/tree/9f1272a08874a9cc69a57d8148399b255958d773
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
