# BrnCorp/wwt-whisper-turbo-sk-npu-snapdragon-sm8750-q8

## Resumen

`BrnCorp/wwt-whisper-turbo-sk-npu-snapdragon-sm8750-q8` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco derivado de `kinit/whisper-large-v3-turbo-sk`, que a su vez procede de Whisper large-v3-turbo de OpenAI. Lo publica BrnCorp.ie para su aplicacion Android "What was that?", orientada a transcripcion offline de llamadas y reuniones sin salida de datos del dispositivo.

El modelo no es un entrenamiento nuevo: se trata de una conversion del modelo base a LiteRT para ejecucion en la NPU de Qualcomm (QNN), precompilada exclusivamente para Snapdragon 8 Elite (SM8750), con pesos de 8 bits y activaciones de 16 bits en el codificador. Se distribuye como un ZIP de 1,18 GB con comprobacion de integridad por sha256 que la propia app descarga y verifica.

Su relevancia es practica: demuestra que un Whisper large-v3-turbo afinado para eslovaco puede ejecutarse en tiempo real (11,4x tiempo real medido en un Galaxy S25 Ultra) sobre hardware movil de consumo, con un WER del 5,8 % en FLEURS sk limpio y del 5,2 % en banda telefonica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) convertido a LiteRT para NPU Qualcomm (QNN) |
| Parametros totales | no disponible (modelo base: Whisper large-v3-turbo; cifra exacta no indicada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s de forma estandar, no confirmado en la ficha) |
| Tipos de cuantizacion | Pack `-q8`: pesos de 8 bits y activaciones de 16 bits en el codificador; el modelo base admite almacenamiento fp16 o int8 |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT (misma que el modelo base) |
| Formato de pesos | LiteRT (paquete ZIP `wwt-whisper-sk-snapdragon-SM8750-q8.zip`, 1,18 GB); conversion tambien mencionada como sherpa-onnx |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un transformer encoder-decoder con atencion estandar y decodificacion autoregresiva de tokens de texto a partir de espectrogramas de audio. El modelo base `kinit/whisper-large-v3-turbo-sk` es un ajuste fino de Whisper large-v3-turbo para eslovaco. No se ha realizado entrenamiento adicional en esta publicacion: la model card indica explicitamente que los pesos son los del modelo base y que solo se han convertido para inferencia en dispositivo mediante LiteRT / sherpa-onnx.

La innovacion tecnica del paquete es la compilacion para la NPU Qualcomm mediante QNN dentro del ecosistema LiteRT, con cuantizacion mixta (pesos int8 y activaciones fp16 en el codificador) para reducir huella de memoria y latencia. No se documentan datos de entrenamiento (numero de tokens, composicion del dataset) ni el uso de RLHF o DPO, dado que no hay entrenamiento nuevo en este artefacto.

## Capacidades

- Reconocimiento automatico del habla en eslovaco a partir de audio, con salida de texto transcrito.
- Ejecucion totalmente offline en dispositivo Android (sin envio de audio a la nube).
- Inferencia acelerada por NPU Qualcomm (QNN) a traves de LiteRT.
- Transcripcion de llamadas y reuniones, segun el caso de uso declarado por la aplicacion que lo consume.
- Rendimiento medido en tiempo real: 11,4x tiempo real en Galaxy S25 Ultra.
- Estandar de Whisper (ventanas de 30 s por segmento) heredado del modelo base; no se documentan capacidades adicionales como tool calling, agentes, vision, audio-vision o modo de razonamiento.
- Puede producir salida en minusculas y sin puntuacion, segun advierte la model card, porque el modelo base se entreno sobre texto normalizado.

## Casos de uso

- Transcripcion de llamadas telefonicas en Android: la app puede capturar audio en banda telefonica y transcribirlo localmente; los datos publicados muestran 5,2 % de WER en banda telefonica, adecuado para actas o resumenes de llamadas.
- Actas de reuniones en dispositivo: con ejecucion 11,4x tiempo real, es viable transcribir una reunion de una hora en pocos minutos sobre el propio telefono, sin salida de datos.
- Notas de voz y dictado offline en eslovaco: por la latencia reducida y la ejecucion en NPU, permite transcripcion casi instantanea de notas cortas sin conexion a red.
- Soporte para aplicaciones de accesibilidad: transcripcion local de conversaciones para personas con discapacidad auditiva, sin depender de servicios en la nube que impliquen cesion de datos.
- Cumplimiento y privacidad en entornos regulados: al no salir el audio del dispositivo, encaja en escenarios donde no se permite enviar voz a servidores externos (salud, legal, corporativo) con hardware Snapdragon 8 Elite.
- Integracion en pipelines de transcripcion embebida: para fabricantes o integradores Android que necesiten un paquete listo con verificacion sha256 y formato ZIP descargable por la app.
- Prototipado de ASR eslovaco en borde: el paquete permite evaluar calidad de transcripcion (FLEURS) directamente en un dispositivo antes de decidir un despliegue mayor.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Galaxy S25 Ultra (FLEURS sk, 20 clips):

| Prueba | Resultado |
|---|---|
| FLEURS sk, audio limpio (20 clips) | 5,8 % WER |
| FLEURS sk, banda telefonica | 5,2 % WER |
| Velocidad | 11,4x tiempo real |

No se han publicado comparaciones con otros modelos ni resultados en otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se inventan cifras.

## Requisitos de hardware

- NPU Qualcomm de Snapdragon 8 Elite (SM8750) exclusivamente; el paquete esta precompilado para ese SoC (LiteRT + QNN).
- Memoria: 8 GB de RAM o mas en el dispositivo.
- No esta preparado para GPU de escritorio ni para otros chips; en hardware distinto no hay garantia de funcionamiento.
- Tamano en disco del paquete: 1,18 GB (ZIP descargado por la app).
- Integracion: la aplicacion Android descarga el ZIP, verifica sha256 y ejecuta la inferencia via LiteRT / QNN; se menciona tambien conversion a sherpa-onnx como alternativa.
- Latencia y throughput: 11,4x tiempo real medido en Galaxy S25 Ultra con FLEURS sk.
- Despliegue en servidor (vLLM, TGI, llama.cpp, Ollama): no aplica ni esta documentado, ya que se trata de un paquete de inferencia en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-whisper-turbo-sk-npu-snapdragon-sm8750-q8 (este) | no disponible (base Whisper large-v3-turbo) | no disponible | FLEURS sk: 5,8 % WER limpio, 5,2 % banda telefonica; 11,4x RT | MIT | Hugging Face (paquete LiteRT para SM8750) |
| kinit/whisper-large-v3-turbo-sk | no disponible | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| Whisper large-v3-turbo (OpenAI) | 809 M (cifra publica del modelo original) | ventana de 30 s por segmento | no disponible | MIT | Hugging Face / OpenAI |

Limitacion de la comparativa: no hay datos publicados de rendimiento del modelo base ni de Whisper large-v3-turbo en los materiales proporcionados; la cifra de parametros de Whisper large-v3-turbo proviene de la documentacion publica del modelo original y no aparece en la model card de este paquete. No se conocen otros paquetes eslovacos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo eslovaco: el modelo esta afinado y etiquetado para `sk`; no se garantiza transcripcion correcta en otros idiomas.
- Exclusivo para Snapdragon 8 Elite (SM8750): no funciona en otros SoC, ni en GPU de escritorio, ni en Android con chip distinto.
- Requisito de 8 GB de RAM o mas en el dispositivo.
- Salida potencialmente en minusculas y sin puntuacion, segun la model card, por el entrenamiento sobre texto normalizado del modelo base.
- Riesgo de alucinacion tipico de Whisper en audio ambiguo, ruidoso o silencioso; no se documentan mitigaciones adicionales.
- El paquete no incorpora entrenamiento nuevo: las mejoras de calidad dependen del modelo base `kinit/whisper-large-v3-turbo-sk`.
- Los resultados de WER se basan en solo 20 clips de FLEURS; la muestra es pequena y puede no representar todas las condiciones acusticas.
- La verificacion de integridad (sha256) es responsabilidad de la aplicacion consumidora; debe comprobarse antes de usar el paquete.
- Licencia MIT permite uso comercial, pero se solicita atribuir a los autores del modelo base `kinit/whisper-large-v3-turbo-sk` y a BrnCorp.ie por la conversion.
- Repositorio sin descargas ni likes en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-whisper-turbo-sk-npu-snapdragon-sm8750-q8
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Paquete de descarga: `wwt-whisper-sk-snapdragon-SM8750-q8.zip` (1,18 GB), sha256 `bb2beafcd7bbdacb578e1ee4562957afdbe69126b20d3e80a08dba102722cf25`
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada.
