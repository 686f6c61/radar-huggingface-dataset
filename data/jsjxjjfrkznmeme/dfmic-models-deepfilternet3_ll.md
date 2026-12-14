# jsjxjjfrkznmeme/dfmic-models-DeepFilterNet3_ll

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de artefactos de inferencia para **DeepFilterNet3_ll**, un modelo de mejora de voz (speech enhancement) convertido a formato **OpenVINO IR** para su ejecución en la NPU de Intel. Lo publica el usuario `jsjxjjfrkznmeme` como dependencia del proyecto **dfmic**, una herramienta que expone DeepFilterNet3_ll como micrófono virtual de PipeWire en Linux. El problema que resuelve es el de la supresión de ruido en tiempo real en el pipeline de audio del sistema, aprovechando el acelerador NPU en lugar de la CPU o la GPU.

La conversión no es trivial: los grafos ONNX originales de tract no pueden ejecutarse en el plugin NPU de OpenVINO porque este no soporta la transformación `pulse`. Por eso el autor ha hecho explícita la recurrencia, desenrollando las GRU en celdas primitivas cuyo estado oculto entra y sale del grafo, y haciendo que las convoluciones causales arrastren su historial en una ventana de tramas fija. El resultado son tres subgrafos estáticos y con estado: encoder, decodificador ERB y decodificador de filtro profundo.

Es relevante para quienes despliegan procesado de audio en hardware Intel con NPU (Core Ultra y sucesores), porque ofrece un camino listo para producción hacia la inferencia de un modelo de mejora de voz sin depender de ONNX Runtime ni de GPU. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0.0 GB, lo que sugiere que los binarios pueden no estar efectivamente alojados o que el peso es inferior a la resolución de medida de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepFilterNet3_ll (encoder + decodificador ERB + decodificador de filtro profundo), convertida a OpenVINO IR estático y con estado; GRU desenrolladas en celdas primitivas y convoluciones causales con ventana de historial fija |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de tramas fija definida en `manifest.json` (valor no disponible) |
| Tipos de cuantizacion | no disponible (los artefactos son IR de OpenVINO; no se documentan precisiones por capa) |
| Idiomas soportados | no disponible (procesamiento de señal de audio, independiente del idioma) |
| Licencia | MIT OR Apache-2.0 (dual), con los términos heredados de DeepFilterNet; Copyright (c) Hendrik Schröter y contribuidores |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`); tarball `dfmic-models-DeepFilterNet3_ll-0.5.6.tar.gz` con los seis ficheros requeridos |

## Arquitectura y entrenamiento

DeepFilterNet3_ll es un modelo de mejora de voz de la familia DeepFilterNet, que combina un front-end de características en escala ERB con un decodificador ERB y un decodificador de filtro profundo que estima una máscara de filtro compleja aplicada sobre el espectrograma. La variante `_ll` (low-latency) está pensada para procesado en tiempo real con latencia reducida. El modelo original se distribuye como grafos ONNX y aquí se ha reconvertido a OpenVINO IR para la NPU de Intel.

La innovación técnica de esta conversión es la reescritura de la recurrencia: como el plugin NPU no puede aplicar la transformación `pulse` de tract, las GRU se desenrollan en celdas primitivas cuyo estado oculto es una entrada y una salida explícita del grafo, y las convoluciones causales mantienen su historial en una ventana de tramas fija. La conversión se realiza con `tools/dfnpy/convert.py` del repositorio dfmic, a partir de `DeepFilterNet3_ll_onnx.tar.gz` v0.5.6. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o las etapas de alineación (RLHF/DPO), ya que no aplican a este tipo de modelo ni se documentan en la model card.

## Capacidades

- Supresión de ruido y mejora de voz en tiempo real sobre señal de audio mono.
- Ejecución con estado entre tramas: el estado oculto de las GRU y el historial de las convoluciones causales se conservan explícitamente entre invocaciones.
- Inferencia en la NPU de Intel mediante OpenVINO, con formas estáticas.
- Integración como micrófono virtual de PipeWire a través de dfmic.
- No realiza generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües en el sentido de NLP; opera sobre señal acústica.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Videollamadas y reuniones en Linux: dfmic carga estos grafos y expone la salida como dispositivo de entrada PipeWire, de modo que cualquier aplicación (navegador, cliente de videoconferencia) recibe audio ya limpiado sin configuración por aplicación.
- Dictado y transcripción: al reducir el ruido de fondo antes de que la señal llegue al motor ASR, se disminuyen las sustituciones y omisiones en la transcripción; el modelo es adecuado porque opera en tiempo real con estado entre tramas.
- Streaming y grabación de contenido: se puede enrutar el micrófono físico a través del micrófono virtual para eliminar ruido de ventiladores, teclado o tráfico sin necesidad de postprocesado.
- Sistemas embebidos y portátiles con NPU Intel: al ejecutarse en la NPU, libera CPU y GPU para otras tareas, lo que resulta adecuado en equipos Core Ultra con presupuesto térmico limitado.
- Atención al cliente y centros de contacto: la mejora de voz previa a la codificación reduce el ancho de banda efectivo y mejora la inteligibilidad percibida por el agente o el bot.
- Investigación en procesado de audio: sirve como referencia de cómo portar un modelo recurrente con estado a OpenVINO IR para NPU, replicando el patrón de desenrollado de GRU y ventana causal fija.
- Pipelines de voz sobre VoIP: al ser un grafo estático y determinista, encaja en despliegues donde se exige latencia acotada y ausencia de dependencias de runtime pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU de Intel compatible con el plugin NPU de OpenVINO (familias Core Ultra y posteriores); el modelo está convertido específicamente para este acelerador.
- VRAM: no aplica; el modelo se ejecuta en NPU y no requiere memoria de GPU dedicada.
- GPU recomendadas: no aplica para esta conversión; el objetivo es la NPU, no una GPU.
- ¿Cabe en GPU de consumo? No es el propósito de estos artefactos; para GPU habría que usar los grafos ONNX originales de DeepFilterNet3_ll.
- Opciones de despliegue: OpenVINO Runtime con plugin NPU, a través de dfmic; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de audio).
- Latencia y throughput: no disponibles; dependen de la NPU concreta y de la ventana de tramas configurada en `manifest.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Acelerador | Licencia | Estado en este repo |
|---|---|---|---|---|---|
| DeepFilterNet3_ll (estos artefactos) | Mejora de voz | OpenVINO IR | NPU Intel | MIT OR Apache-2.0 | Publicado, 0 descargas |
| DeepFilterNet3_ll upstream | Mejora de voz | ONNX | CPU/GPU | MIT OR Apache-2.0 | Fuente de la conversión (v0.5.6) |
| DeepFilterNet (otras variantes) | Mejora de voz | ONNX / PyTorch | CPU/GPU | MIT OR Apache-2.0 | No incluido aquí |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con MMLU, HumanEval, GSM8K ni métricas de NLP equivalentes.
- El repositorio declara 0.0 GB de tamaño y 0 descargas; conviene verificar que los binarios estén realmente disponibles antes de integrarlo en producción.
- La conversión fija formas estáticas y una ventana de tramas concreta; cambiar la configuración de audio requiere regenerar los grafos con `tools/dfnpy/convert.py`.
- Depende del plugin NPU de OpenVINO; en hardware sin NPU Intel estos artefactos no son utilizables.
- La licencia es dual MIT OR Apache-2.0, pero los pesos derivan de DeepFilterNet3_ll v0.5.6 y conservan los términos de ese proyecto y la atribución a Hendrik Schröter y contribuidores; hay que revisar `LICENSE` y `LICENSE-APACHE` antes de uso comercial.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque el modelo procesa señal de audio, no texto.
- El SHA-256 publicado (`fbb58a47bd55ffe1857300182143055c6332fbd072c51efbc3008d625a0279b5`) debe verificarse tras la descarga; dfmic lo comprueba automáticamente.
- El autor del repositorio es un usuario individual, no el equipo de DeepFilterNet; no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jsjxjjfrkznmeme/dfmic-models-DeepFilterNet3_ll
- Proyecto dfmic: https://github.com/ (enlace genérico tal como aparece en la model card; no se proporciona la URL completa)
- DeepFilterNet upstream: https://github.com/Rikorose/DeepFilterNet
