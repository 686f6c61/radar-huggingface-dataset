# BrnCorp/wwt-tester-transcript-whisper-en-sm8750

## Resumen

`wwt-tester-transcript-whisper-en-sm8750` es un paquete de reconocimiento automático del habla (ASR) en inglés derivado de `openai/whisper-large-v3-turbo`, convertido por BrnCorp.ie para ejecutarse en el NPU Qualcomm de Android mediante LiteRT y el backend QNN. No es un modelo entrenado desde cero: conserva los pesos del modelo base de OpenAI (en almacenamiento fp16 o int8) y no ha recibido entrenamiento adicional; el trabajo del autor se limita a la conversión y empaquetado para inferencia en dispositivo.

Su función es alimentar la aplicación Android "What was that?", que transcribe llamadas y reuniones de forma completamente offline, sin enviar audio a servidores externos. El paquete está precompilado exclusivamente para el Snapdragon 8 Elite (SM8750) y requiere 8 GB de RAM o más, por lo que su ámbito de uso es muy restringido: dispositivos concretos con ese SoC.

Se trata de una compilación de pruebas ("TESTER · Transcript") cuyo rendimiento real en teléfono, consumo de memoria y precisión todavía no se han medido; el autor advierte de que puede fallar o ser sustituida en cualquier momento. La relevancia actual es limitada fuera de ese contexto: sirve como ejemplo de despliegue de un Whisper grande en NPU móvil y como artefacto de evaluación interna, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a LiteRT / sherpa-onnx para NPU Qualcomm (QNN) |
| Parametros totales | no disponible (derivado de whisper-large-v3-turbo; el autor no publica el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper no especificada en la model card) |
| Tipos de cuantizacion | Almacenamiento fp16 o int8 (el autor no detalla la configuracion exacta del paquete) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (la misma que el modelo base) |
| Formato de pesos | LiteRT / QNN precompilado, empaquetado en `wwt-whisper-en-snapdragon-SM8750-split8.zip` (1,85 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para transcripcion de audio. La model card no aporta detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo ajuste con RLHF o DPO; toda esa informacion corresponde al modelo base de OpenAI y no se reproduce en este paquete.

La innovacion tecnica de este artefacto es la conversion para inferencia en dispositivo: los pesos se han transformado a LiteRT con el backend QNN de Qualcomm y se han dividido en un archivo comprimido (`split8`) que la aplicacion descarga y verifica mediante sha256 (`b871b2bc9e610f1c80ba0058a07708ab80978112bcb0806af246873e911a6a3d`). No hay entrenamiento adicional ni fine-tuning. El autor indica que la salida puede aparecer en minusculas y sin puntuacion donde el modelo base fue entrenado con texto normalizado. La unica validacion reportada es que el texto de un clip de prueba en el simulador QNN coincide con el del modelo original; no hay mediciones en telefono real.

## Capacidades

- Transcripcion de voz a texto en ingles (speech-to-text), sin generacion de resumenes.
- Ejecucion completamente offline en el NPU del dispositivo; el audio no sale del telefono.
- Inferencia en dispositivo via LiteRT + QNN, precompilada para Snapdragon 8 Elite (SM8750).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no disponible: el paquete solo declara ingles.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion offline de llamadas telefonicas: la aplicacion "What was that?" captura el audio de una llamada y lo transcribe en el propio telefono con el NPU, sin conexion a red, lo que evita enviar conversaciones privadas a servicios en la nube.
- Actas de reuniones en dispositivo: grabacion de una reunion y generacion de transcripcion en ingles en el telefono, util en entornos con requisitos de privacidad o sin cobertura.
- Evaluacion de despliegue de Whisper en NPU movil: sirve como banco de pruebas para medir latencia, memoria y precision de un Whisper grande ejecutado con LiteRT/QNN en Snapdragon 8 Elite.
- Integracion en aplicaciones Android de terceros: el zip y su sha256 permiten a una app descargar y verificar el paquete para incorporar transcripcion offline en ingles.
- Pruebas de regresion de conversion: comparar la salida del paquete QNN frente al modelo original de OpenAI con clips de referencia, como ya se hizo en el simulador.
- Prototipado de asistentes de voz sin nube: base para flujos de dictado o notas de voz en ingles en dispositivos con SM8750 y 8 GB de RAM o mas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que el texto de un clip de prueba en el simulador QNN es identico al del modelo original, y que la velocidad, el uso de memoria y la precision en un telefono real aun no se han medido.

## Requisitos de hardware

- VRAM/RAM: se requiere un dispositivo con 8 GB de RAM o mas; el paquete pesa 1,85 GB comprimido.
- Acelerador: NPU Qualcomm, precompilado exclusivamente para Snapdragon 8 Elite (SM8750) mediante LiteRT + QNN.
- GPU de escritorio: no aplica; no hay soporte documentado para A100, H100, RTX 4090 ni otras GPU.
- Consumer GPU: no cabe ni esta soportado en GPU de consumo; el artefacto es especifico de NPU movil.
- Opciones de despliegue: LiteRT / sherpa-onnx con backend QNN dentro de la app Android "What was that?" de BrnCorp.ie; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no medidos en telefono real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-tester-transcript-whisper-en-sm8750 | no disponible (derivado de whisper-large-v3-turbo) | no disponible | no medido en telefono; paridad con el original en un clip en simulador QNN | MIT | Solo Snapdragon 8 Elite (SM8750), LiteRT/QNN |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | referencia del modelo base | MIT | Multiplataforma (PyTorch, etc.) |
| whisper-large-v3 (OpenAI) | no disponible en la informacion | no disponible | no disponible | MIT | Multiplataforma |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Compilacion de pruebas: el autor la etiqueta como "TESTER" y advierte de que puede fallar o ser reemplazada en cualquier momento; no es apta para produccion sin validacion previa.
- Sin mediciones reales: velocidad, memoria y precision en telefono no se han medido; solo hay una comprobacion en simulador QNN con un clip.
- Hardware muy restringido: solo funciona en Snapdragon 8 Elite (SM8750) con 8 GB de RAM o mas; no hay version para otros SoC, GPU ni CPU.
- Solo ingles: no soporta otros idiomas.
- Salida potencialmente en minusculas y sin puntuacion, segun el texto normalizado con el que se entreno el modelo base.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios o acentos no representados; no se documenta mitigacion especifica.
- Sesgos: no se documentan sesgos conocidos en la model card; hereda los del modelo base de OpenAI.
- Licencia MIT: permite uso comercial, pero exige atribuir a los autores de `openai/whisper-large-v3-turbo`; el autor pide credito explicito.
- La app verifica el sha256 del zip; cualquier modificacion del paquete invalida esa comprobacion.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-en-sm8750
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Aplicacion "What was that?" de BrnCorp.ie: no disponible (no se proporciona URL en la informacion)
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada
