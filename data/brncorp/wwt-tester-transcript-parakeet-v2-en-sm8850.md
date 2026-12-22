# BrnCorp/wwt-tester-transcript-parakeet-v2-en-sm8850

## Resumen

`wwt-tester-transcript-parakeet-v2-en-sm8850` es un paquete de reconocimiento automatico del habla (ASR) en ingles derivado de `nvidia/parakeet-tdt-0.6b-v2`, convertido por BrnCorp.ie para ejecutarse en el NPU Qualcomm de smartphones Android. No es un modelo entrenado desde cero: los pesos son los del modelo base de NVIDIA, almacenados en fp16 o int8, y unicamente se han transformado para inferencia on-device mediante LiteRT y QNN (Qualcomm Neural Network).

El paquete forma parte de la aplicacion Android "What was that?", orientada a transcripcion offline de llamadas y reuniones sin que los datos salgan del telefono. La distribucion se realiza como un ZIP de 1,30 GB (`wwt-parakeet-v2-en-snapdragon-SM8850-split8.zip`) que la app descarga y verifica por SHA-256. El modelo base Parakeet TDT 0.6B v2 es un modelo de transcripcion con arquitectura TDT (Token-and-Duration Transducer) de 0,6 mil millones de parametros, pensado para ASR de alta precision en ingles.

Es relevante ahora porque ilustra el patron emergente de modelos ASR de NVIDIA portados a aceleradores moviles (NPU) para privacidad y latencia baja, aunque este build concreto es una version de prueba para testers, sin mediciones en dispositivo real publicadas y limitada a un unico SoC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), heredada de nvidia/parakeet-tdt-0.6b-v2 |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 o int8 (almacenamiento de pesos segun model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Paquete LiteRT/QNN precompilado en ZIP de 1,30 GB (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base `nvidia/parakeet-tdt-0.6b-v2` emplea una arquitectura TDT (Token-and-Duration Transducer), una variante de los transducers RNN-T que predice conjuntamente tokens y su duracion, lo que permite decodificacion no autoregresiva por bloques y reduce la latencia frente a modelos secuenciales. El paquete derivado no introduce cambios en la arquitectura ni entrenamiento adicional: los pesos son los del modelo original, convertidos para inferencia en el NPU Qualcomm mediante LiteRT y sherpa-onnx.

La model card indica que no se ha realizado ningun reentrenamiento ("no further training"); el unico proceso aplicado es la conversion a formato on-device y el empaquetado en un ZIP dividido en 8 partes (`split8`). Como consecuencia, la salida puede aparecer en minusculas y sin puntuacion en los casos en que el modelo base fue entrenado con texto normalizado. No se proporcionan datos sobre el dataset de entrenamiento original, numero de tokens, composicion ni tecnicas de alineacion (RLHF/DPO no aplican a un modelo ASR).

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto).
- Transcripcion offline en dispositivo (on-device), sin enviar audio a servidores externos.
- Ejecucion acelerada en NPU Qualcomm mediante LiteRT + QNN.
- Orientado a transcripcion de llamadas y reuniones en la app Android "What was that?".
- Empaquetado verificado por SHA-256 para descarga e integracion en la app.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio generativo, tool calling ni agentes.
- No es multilingue: solo ingles.
- No incluye modo de resumen: la model card aclara explicitamente que el proposito es speech-to-text, no summaries.

## Casos de uso

- Transcripcion de llamadas telefonicas offline en Android: la app captura el audio de la llamada y lo transcribe localmente con el NPU, garantizando que el contenido no abandona el dispositivo. Adecuado por su naturaleza on-device y su base Parakeet de alta precision en ingles.
- Transcripcion de reuniones presenciales: grabacion de audio de una reunion y generacion de acta textual en el propio telefono, sin conexion a internet, util en entornos con requisitos de privacidad.
- Accesibilidad para personas con dificultades auditivas: subtitulado en tiempo real de conversaciones en ingles en el dispositivo, aprovechando la baja latencia de la decodificacion TDT.
- Notas de voz a texto en movilidad: dictado y conversion de notas de voz a texto editable, con procesamiento local que evita consumo de datos y dependencia de red.
- Cumplimiento normativo y sectores regulados: transcripcion de conversaciones en entornos donde el envio de audio a la nube no esta permitido (salud, legal, banca), al residir todo el pipeline en el telefono.
- Pruebas de integracion en pipelines de distribucion de apps: verificacion de descarga, comprobacion de SHA-256 e instalacion del paquete en dispositivos Snapdragon 8 Elite Gen 5 para validar el flujo de la app antes de release.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el texto de un clip de prueba en el simulador QNN es identico al del modelo original, y que el rendimiento (velocidad, memoria y precision) en un telefono real aun no se ha medido.

## Requisitos de hardware

- VRAM/RAM: 8 GB de RAM o mas en el dispositivo (requisito explicito de la model card).
- Acelerador: NPU Qualcomm, precompilado exclusivamente para Snapdragon 8 Elite Gen 5 (SM8850) mediante LiteRT + QNN.
- GPU de escritorio: no aplica; el paquete no esta pensado para inferencia en GPU de servidor o consumer.
- Compatibilidad con consumer GPU: no; requiere el SoC movil especifico.
- Opciones de despliegue: integracion en la app Android "What was that?" (descarga del ZIP `wwt-parakeet-v2-en-snapdragon-SM8850-split8.zip` con verificacion SHA-256). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no medidos en telefono real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-tester-transcript-parakeet-v2-en-sm8850 | 0,6 B (base) | No disponible | Ingles | CC-BY-4.0 | Paquete LiteRT/QNN para SM8850 |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6 B | No disponible | Ingles | CC-BY-4.0 | Modelo base en Hugging Face |
| Otros ASR on-device (p. ej. Whisper small/tiny) | 39 M - 244 M | No disponible | Multilingue | MIT/Apache (segun variante) | Formatos GGUF/ONNX/LiteRT |

La comparativa se limita al modelo base y a alternativas genericas de ASR on-device; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Version de prueba para testers: la model card advierte que puede fallar o ser reemplazada en cualquier momento.
- Sin mediciones reales: velocidad, memoria y precision en telefono no se han medido; solo hay una comprobacion en simulador QNN.
- Hardware muy restringido: funciona unicamente en Snapdragon 8 Elite Gen 5 (SM8850); no es portable a otros SoC sin reconversion.
- Solo ingles: no soporta otros idiomas.
- Salida potencialmente en minusculas y sin puntuacion, por el entrenamiento del modelo base con texto normalizado.
- No genera resumenes: es exclusivamente speech-to-text.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a los autores del modelo base (NVIDIA) y a BrnCorp.ie por la conversion.
- Riesgo de alucinacion en ASR: como cualquier modelo de transcripcion, puede producir palabras erroneas en audio ruidoso o con acentos no representados en el entrenamiento; no se documentan sesgos especificos.
- Dependencia de la app: el paquete esta disenado para la app "What was that?" y su flujo de descarga/verificacion; su uso fuera de ese contexto no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-parakeet-v2-en-sm8850
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
