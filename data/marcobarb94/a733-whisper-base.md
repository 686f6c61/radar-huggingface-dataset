# marcobarb94/a733-whisper-base

## Resumen

a733-whisper-base es un paquete de inferencia optimizado para ejecutar Whisper Base en placas de placa unica (SBC) basadas en el SoC Allwinner A733, un chip orientado a dispositivos empotrados con NPU VeriSilicon VIP9000 integrada. Lo desarrolla el usuario independiente marcobarb94 y no se trata de un modelo entrenado desde cero, sino de una redistribucion del Whisper Base en formato ONNX publicado por k2-fsa/sherpa-onnx, recompilado y adaptado para su ejecucion hibrida en hardware especifico.

La innovacion principal es la division del trabajo entre dos motores: el encoder de Whisper se compila como binario estatico NBG (`network_binary.nb`) que se ejecuta directamente sobre la NPU mediante el runtime VIPLite, mientras que el decoder autorregresivo se mantiene en ONNX FP32 y se ejecuta en la CPU con `onnxruntime`. Con ello se elimina la dependencia de PyTorch y del paquete oficial `openai-whisper`, lo que reduce drasticamente el consumo de memoria y el tiempo de arranque en placas con recursos limitados.

El modelo esta pensado para reconocimiento automatico del habla (ASR) local y privado, con integracion lista para Home Assistant a traves del protocolo Wyoming. Los idiomas declarados en la model card son italiano e ingles. El repositorio ocupa aproximadamente 0,2 GB e incluye tambien el vocabulario (`base-tokens.txt`). Es relevante ahora porque demuestra un patron replicable de despliegue de ASR neuronal en NPUs de bajo coste, un nicho donde hasta hace poco dominaban soluciones en la nube o inferencia en CPU muy lenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base), encoder compilado a NBG para NPU, decoder ONNX en CPU |
| Parametros totales | no disponible (Whisper Base tiene ~74 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio fijo de 15 segundos por inferencia (1500 frames de 10 ms) |
| Tipos de cuantizacion | FP16 en encoder (NPU), FP32 en decoder (CPU); no se documentan otras |
| Idiomas soportados | italiano (it) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | NBG (`network_binary.nb`) para encoder, ONNX (`base-decoder.onnx`) para decoder, TXT para tokens |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Base de OpenAI, un transformer encoder-decoder con atencion completa entrenado con supervision debil sobre pares audio-transcripcion a gran escala. En este repositorio no hay reentrenamiento ni fine-tuning: el autor parte del export ONNX de k2-fsa/sherpa-onnx y modifica unicamente la forma del tensor de entrada del encoder para fijarla a `[1, 80, 1500]` (batch 1, 80 bins mel, 1500 frames = 15 s). Esa forma estatica es un requisito del compilador Acuity/Pegasus de VeriSilicon, que no admite dimensiones dinamicas.

La compilacion se realiza con la herramienta `pegasus` dentro de un contenedor Docker, apuntando al objetivo `VIP9000NANODI_PLUS_PID0X1000003B`, y produce un NBG unificado. La salida del encoder son dos tensores de atencion cruzada (`cross_k` y `cross_v`) con forma `[6, 1, 750, 512]` en FP16, que se reordenan a `[512, 750, 1, 6]` segun la convencion `[W,H,C,N]` de VIPLite y se convierten a FP32 para el decoder. El decoder, con atencion autorregresiva y cache KV, se ejecuta en CPU con `onnxruntime`. El frontend de audio es log-Mel de 80 bins a 16 kHz mono. No se documentan datos de entrenamiento, RLHF ni DPO, ya que el autor no entrena el modelo.

## Capacidades

- Transcripcion de voz a texto (ASR) en italiano e ingles.
- Ejecucion hibrida NPU+CPU sin PyTorch ni dependencias de `openai-whisper`.
- Entrada de audio de 15 segundos fijos: el audio mas corto se rellena con ceros y el mas largo debe truncarse o dividirse con VAD.
- Integracion nativa con el protocolo Wyoming, lo que permite conectarlo como servicio STT en Home Assistant.
- Inferencia local y privada, sin llamadas a la nube.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido; es exclusivamente un modelo ASR.
- Capacidades multilingues limitadas a los idiomas declarados (it, en).

## Casos de uso

- Asistente de voz para Home Assistant: el paquete expone el modelo a traves de Wyoming, de modo que se puede registrar como proveedor STT local en la configuracion de Home Assistant y sustituir servicios en la nube por reconocimiento en la propia placa.
- Domotica con privacidad estricta: al ejecutarse integramente en el dispositivo, las grabaciones de voz no salen de la red local, lo que es adecuado para hogares u oficinas con requisitos de confidencialidad.
- Kioscos y paneles de control empotrados: en placas A733 con pantalla tactil, el modelo puede transcribir comandos de voz de corta duracion (hasta 15 s) para controlar menus o formularios sin conexion.
- Prototipado de ASR en hardware Allwinner: sirve como referencia funcional para validar que la NPU VIP9000 y las librerias VIPLite estan correctamente instaladas antes de portar modelos mayores.
- Investigacion en despliegue de ASR en el borde: el repositorio documenta paso a paso la conversion ONNX a NBG con Pegasus, lo que lo convierte en una plantilla reproducible para compilar otros encoders transformer en la misma NPU.
- Transcripcion de notas de voz cortas en ingles o italiano: util en aplicaciones de mensajeria o grabadoras empotradas donde cada clip se procesa por separado y se encadena con VAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, latencia ni throughput medidos.

## Requisitos de hardware

- Hardware objetivo: SoC Allwinner A733 con NPU VeriSilicon VIP9000 (por ejemplo, Radxa Cubie A7A y placas compatibles).
- Requiere el nodo de dispositivo `/dev/vipcore` y las librerias `/lib/libVIPhal.so` y `/lib/libNBGlinker.so`, obtenibles del model zoo oficial de Radxa/Allwinner.
- Memoria: el repositorio pesa 0,2 GB; el encoder NBG y el decoder ONNX FP32 caben holgadamente en la RAM de una SBC A733, aunque no se especifica el consumo exacto.
- No esta pensado para GPU de escritorio (A100, H100, RTX 4090); el encoder compilado es especifico de la NPU VIP9000 y no se ejecutara en CUDA.
- Opciones de despliegue: runtime VIPLite para el encoder y `onnxruntime` para el decoder, con integracion Wyoming para Home Assistant.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a733-whisper-base | ~74 M (Whisper Base, no confirmado en la card) | 15 s fijos | NPU Allwinner A733 + CPU | MIT | Hugging Face |
| csukuangfj/sherpa-onnx-whisper-base | ~74 M (Whisper Base) | dinamico (segun export ONNX) | CPU generica via ONNX Runtime | MIT (heredada) | Hugging Face |
| openai/whisper-base | 74 M | 30 s | CPU/GPU con PyTorch | MIT | Hugging Face |
| whisper.cpp (base) | 74 M | 30 s | CPU, multiples arquitecturas | MIT | GitHub |

La diferencia clave frente a las alternativas es la especializacion: sherpa-onnx y whisper.cpp priorizan portabilidad en CPU, mientras que a733-whisper-base sacrifica flexibilidad de duracion (15 s fijos) para descargar el encoder en la NPU y reducir el coste computacional en la CPU de la placa.

## Limitaciones y advertencias

- Ventana de audio fija de 15 segundos: audios mas largos deben truncarse o segmentarse con VAD; audios mas cortos requieren relleno con ceros, lo que puede degradar ligeramente la precision en clips muy breves.
- Solo italiano e ingles declarados; no hay soporte documentado para castellano.
- Dependencia fuerte de hardware: el binario NBG solo funciona en la NPU VIP9000 del A733 con las librerias VIPLite correctas; no es portable a otras NPU ni a GPU.
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio, ruido o audio no vocal; conviene aplicar deteccion de actividad de voz y filtros de repeticion.
- Sesgos heredados del entrenamiento original de Whisper (variacion de precision por acento, dialecto y calidad de microfono), no evaluados en esta redistribucion.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; los benchmarks de calidad no estan publicados.
- Repositorio con 0 descargas y sin validacion externa en el momento de la consulta: tratar como experimental.
- No incluye capacidades de traduccion, diarizacion de hablantes ni puntuacion avanzada documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcobarb94/a733-whisper-base
- Modelo base: https://huggingface.co/csukuangfj/sherpa-onnx-whisper-base
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Whisper original de OpenAI: https://github.com/openai/whisper
- Radxa (placas y model zoo): https://radxa.com/
- Model zoo de Allwinner para Radxa: https://dl.radxa.com/cubie/allwinner-model-zoo.tar.gz
