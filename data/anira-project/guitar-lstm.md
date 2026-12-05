# anira-project/guitar-lstm

## Resumen

GuitarLSTM es un modelo de red neuronal recurrente (LSTM) combinada con capas convolucionales, disenado para el modelado de amplificadores de guitarra electrica en tiempo real. Lo desarrolla el proyecto GuitarML (repositorio original `GuitarML/GuitarLSTM`) y esta ficha corresponde al empaquetado y reexportacion que hace el proyecto anira bajo el identificador `anira-project/guitar-lstm`, orientado a su framework de efectos de audio multiplataforma.

No es un modelo de lenguaje: es un modelo de procesamiento de senal de audio que aprende la respuesta no lineal de un amplificador o pedal a partir de pares de senal de entrada y salida. Su relevancia actual reside en que se distribuye en multiples formatos de ejecucion en dispositivo (ONNX Runtime, LiteRT/TensorFlow Lite, LibTorch, ExecuTorch con kernels CPU, Core ML y Vulkan, y Core ML nativo), lo que permite inferencia de baja latencia en movil, escritorio y GPU sin depender de un backend unico.

El modelo es extremadamente pequeno (decenas de kilobytes por artefacto) y opera sobre bloques de 256 muestras de audio, lo que lo hace apto para procesamiento en tiempo real con estados recurrentes realimentados entre llamadas consecutivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red hibrida: capas convolucionales + LSTM (modelo de efectos de audio) |
| Parametros totales | no disponible (los artefactos ocupan entre ~50 KB y ~290 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 256 muestras por llamada |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en float32 segun los formatos exportados) |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX, TFLite (LiteRT), TorchScript/LibTorch (.pt), ExecuTorch (.pte, CPU/Core ML/Vulkan), Core ML (.mlpackage) |

## Arquitectura y entrenamiento

GuitarLSTM combina convoluciones con una capa LSTM para capturar tanto la respuesta inmediata como la memoria temporal de un amplificador de guitarra. El modelo procesa bloques de 256 muestras y mantiene un estado recurrente que se realimenta entre llamadas sucesivas, de modo que la salida es coherente a lo largo de un flujo de audio continuo. El repositorio de anira verifica esta coherencia ejecutando doce llamadas consecutivas con el estado realimentado y comparando los resultados entre formatos.

Los datos de entrenamiento (numero de tokens o muestras, composicion del dataset) no estan disponibles en la informacion proporcionada. El modelo original procede del repositorio `GuitarML/GuitarLSTM`, en concreto del fork `faressc/GuitarLSTM` en el commit `08c7418`, con pesos tomados de `pytorch-version/models/model_0/` y `tensorflow-version/models/model_0/`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de audio.

La innovacion tecnica relevante del empaquetado de anira es la exportacion cruzada a multiples runtimes con verificacion numerica: cada export se contrasta contra ONNX Runtime sobre ocho llamadas consecutivas con entrada aleatoria y estado realimentado, con desviaciones maximas del orden de 7e-08 a 8.4e-08 en los formatos verificados. El fichero original de LiteRT (`upstream/litert/GuitarLSTM-256.tflite`) se conserva pero ya no se referencia, porque difiere entre un 12 % y un 16 % respecto a los demas formatos desde la primera llamada.

## Capacidades

- Modelado de amplificador de guitarra: reproduce la respuesta no lineal de un amplificador o pedal a partir de la senal de entrada.
- Procesamiento de audio en tiempo real por bloques de 256 muestras con estado recurrente persistente.
- Inferencia en dispositivo en multiples backends: ONNX Runtime, LiteRT/TensorFlow Lite, LibTorch, ExecuTorch (XNNPACK o kernels portables en CPU, Core ML en Apple, Vulkan en GPU) y Core ML nativo.
- Coherencia entre formatos verificada numericamente (desviaciones ~1e-07).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio de entrada/salida mas alla del procesamiento de senal descrito.

## Casos de uso

- Simulacion de amplificador en plugins de audio: el modelo se integra en un plugin de guitarra para sustituir o complementar el modelado fisico del amplificador, procesando bloques de 256 muestras con estado realimentado para mantener la continuidad sonora.
- Pedaleras digitales y efectos en tiempo real: al ser un modelo de decenas de kilobytes, puede ejecutarse en hardware embebido de una pedalera sin GPU dedicada.
- Aplicaciones moviles de guitarra: la exportacion a Core ML y ExecuTorch permite inferencia en iOS y Android con aceleracion nativa (Core ML en Apple, Vulkan en GPU Android).
- Prototipado en escritorio: la version ONNX y la de LibTorch facilitan la integracion en herramientas de DAW y pipelines de investigacion en Python/C++.
- Investigacion en modelado de audio no lineal: sirve como referencia pequena y reproducible para comparar tecnicas de captura de respuesta de amplificadores.
- Despliegue multiplataforma con un unico modelo: al ofrecerse en seis formatos verificados, un mismo efecto puede distribuirse en escritorio, movil y GPU sin reentrenar ni reexportar.
- Educacion y ejemplos de exportacion: los scripts de exportacion (`export_litert.py`, `export_executorch.py`, `export_coreml.py`, `export_libtorch.py`) sirven como ejemplo practico de conversion entre runtimes con verificacion numerica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa aportada son las desviaciones maximas entre formatos respecto a ONNX Runtime:

| Formato | Ficheros | Desviacion maxima |
|---|---|---|
| LiteRT / TensorFlow Lite (reexportado) | `litert/*.tflite` | 8.4e-08 |
| ExecuTorch Core ML (Apple, float32) | `executorch/*_coreml.pte` | 7.1e-08 |
| ExecuTorch Vulkan (GPUs) | `executorch/*_vulkan.pte` | exportado; no ejecutado (sin runtime Vulkan) |
| Core ML ML program (motor nativo de anira, v3; macOS 13, iOS 16) | `coreml/*.mlpackage` | 7.8e-08 |

## Requisitos de hardware

- VRAM estimada: no disponible; los artefactos ocupan entre ~50 KB y ~290 KB, por lo que la huella de memoria es minima y cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no se especifican; la exportacion Vulkan esta pensada para GPUs en general y la de Core ML para hardware Apple.
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano del modelo; tambien en CPU y en dispositivos moviles.
- Opciones de despliegue: ONNX Runtime, LiteRT/TensorFlow Lite, LibTorch, ExecuTorch 1.3.1 (CPU con XNNPACK o kernels portables, Core ML, Vulkan) y Core ML nativo (macOS 13, iOS 16).
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseno por bloques de 256 muestras apunta a procesamiento en tiempo real, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelado de amplificador de guitarra basado en LSTM) con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia GPL-3.0: el software que distribuya estos pesos puede tener que cumplir los terminos de la GPL; conviene revisarlo antes de un uso comercial o de integrarlo en productos propietarios.
- El fichero original de LiteRT (`upstream/litert/GuitarLSTM-256.tflite`) difiere entre un 12 % y un 16 % respecto a los demas formatos desde la primera llamada; no debe usarse como equivalente.
- La exportacion a Vulkan se ha generado pero no se ha ejecutado en el entorno de verificacion por falta de runtime Vulkan, por lo que su comportamiento en GPU no esta validado numericamente.
- El modelo esta entrenado para un amplificador concreto (`model_0`); no se garantiza su generalizacion a otros amplificadores o cadenas de senal.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso fuera del procesamiento de audio queda fuera de su diseno.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones idiomaticas porque no aplican a este tipo de modelo.
- Se recomienda fijar una revision y comprobar el SHA256 de cada fichero al descargar, tal como indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anira-project/guitar-lstm
- Repositorio fuente (fork): https://github.com/faressc/GuitarLSTM
- Repositorio original: https://github.com/GuitarML/GuitarLSTM
- Scripts de exportacion de anira: https://github.com/anira-project/models/blob/main/tools/export/onnx_to_torch.py
- Script de comprobacion de exportacion: https://github.com/anira-project/models/blob/main/tools/export/check.py
- Origen de pesos para GuitarLSTM: https://github.com/anira-project/models/blob/main/tools/export/sources.py
