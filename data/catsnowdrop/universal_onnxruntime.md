# CatSnowdrop/universal_onnxruntime

## Resumen

Universal ONNX Runtime (UORT) 1.30.1 es una distribucion autocontenida de ONNX Runtime para Windows x64 y CPython 3.12 que empaqueta cinco execution providers (TensorRT, CUDA, OpenVINO, DirectML y CPU) junto con todas sus dependencias nativas en un unico arbol de directorios listo para copiar en `Lib\site-packages`. No es un modelo de IA, sino un runtime de inferencia: no contiene pesos ni arquitectura de red neuronal, sino los binarios y modulos Python necesarios para ejecutar modelos ONNX sobre distintas aceleraciones hardware.

El paquete lo publica el usuario CatSnowdrop y resuelve un problema operativo concreto: evitar la instalacion manual del CUDA Toolkit, cuDNN, el SDK de TensorRT o el `pip install onnxruntime-gpu`, que habitualmente requieren alinear versiones de driver, CUDA y cuDNN. Todo lo necesario reside en `capi/`, y el paquete registra ese directorio con el cargador de Windows al importarse.

El repositorio ocupa 5,20 GiB y contiene 379 archivos en 31 subdirectorios, con 317 modulos `.py` y 52 `.dll` mas un `.pyd`. Esta pensado exclusivamente para Windows 10/11 x64, por lo que no es portable a Linux ni macOS, y su utilidad practica es servir de entorno de inferencia reproducible para modelos ONNX en maquinas Windows con GPU NVIDIA, AMD, Intel o aceleradores NPU Intel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (runtime de inferencia, no modelo) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (el runtime ejecuta modelos ONNX ya cuantizados; no define cuantizaciones propias) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT (ONNX Runtime) mas terminos de terceros |
| Formato de pesos | no disponible (ejecuta modelos en formato ONNX) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: UORT no es un modelo entrenado, sino una compilacion de ONNX Runtime 1.30.1 con cinco execution providers enlazados. Los kernels GPU estan compilados para las arquitecturas `sm_61;75;80;86;89;90;100;120`, lo que cubre desde Pascal (salvo TensorRT, que abandono Pascal en la version 10) hasta Blackwell. La version de TensorRT incluida es la 10.9, con `nvonnxparser` y `nvinfer_dispatch`; CUDA es 12.9 con cuBLAS, cuFFT, cuRAND y cuDNN 9; OpenVINO es 2026.2.1 con plugins para CPU, GPU y NPU Intel mas TBB; DirectML es la version 17.67 MB del binario; y el provider CPU usa los kernels MLAS integrados en `onnxruntime.dll`.

La innovacion tecnica del paquete es el empaquetado: los binarios nativos se agrupan en `capi/` y el paquete registra ese directorio con el cargador de Windows en el momento del import, de modo que no hace falta configurar `PATH` ni variables de entorno para CUDA. Incluye un helper `uort.py` con `create_session()` que implementa fallback resiliente entre providers. El grueso del tamano lo aportan TensorRT (unos 2,30 GiB, con `nvinfer_builder_resource_10.dll` de 1,88 GiB de kernels CUDA precompilados) y CUDA (unos 2,64 GiB), mientras que la parte Python ocupa apenas 4 MiB.

## Capacidades

- Ejecucion de modelos ONNX con seleccion de execution provider: TensorRT, CUDA, OpenVINO, DirectML y CPU.
- Inferencia en GPU NVIDIA mediante TensorRT 10.9 o CUDA 12.9, con requisito de compute capability mayor o igual a 7.5 para TensorRT.
- Inferencia en GPU AMD, Intel o NVIDIA mediante DirectML sobre cualquier GPU con DirectX 12.
- Inferencia en CPU, GPU y NPU Intel mediante OpenVINO 2026.2.1.
- Inferencia en CPU con los kernels MLAS integrados, siempre disponible como fallback.
- Helper `create_session()` con fallback automatico entre providers para sesiones resilientes.
- Verificacion de integridad por SHA-256 de cada archivo durante la descarga con `hf download` o `git lfs`.
- Descarga reanudable por HTTP `Range` para archivos individuales grandes.

## Casos de uso

- Despliegue de modelos ONNX en estaciones Windows con GPU NVIDIA: se copia la carpeta `onnxruntime/` en `site-packages` y se crea la sesion con `TensorrtExecutionProvider` o `CUDAExecutionProvider` sin instalar CUDA Toolkit ni cuDNN, lo que simplifica el aprovisionamiento de maquinas de inferencia.
- Entornos con hardware heterogeneo: el fallback de `create_session()` permite que la misma aplicacion use TensorRT en una workstation NVIDIA, DirectML en un portatil con GPU AMD y OpenVINO en un equipo Intel con NPU, sin cambiar el codigo.
- Prototipado rapido en Windows: al no requerir `pip install onnxruntime-gpu` ni alinear versiones de CUDA, reduce el tiempo de puesta en marcha de un pipeline de inferencia ONNX.
- Distribucion de aplicaciones de escritorio: al ser un arbol de directorios copiable, se puede empaquetar junto con una aplicacion Python 3.12 para Windows y evitar dependencias externas en la maquina del usuario final.
- Aceleracion en NPU Intel: el plugin OpenVINO NPU permite ejecutar modelos ONNX en portatiles con Meteor Lake o posteriores, util para inferencia de baja potencia en local.
- Validacion de modelos entre providers: al disponer de cinco providers en el mismo entorno, se puede comparar latencia y correccion de un mismo modelo ONNX en TensorRT, CUDA, OpenVINO, DirectML y CPU sin reinstalar nada.
- Servicios de inferencia en Windows Server con GPU: el paquete sirve como base para procesos de larga duracion que ejecutan modelos ONNX bajo demanda, siempre que el driver NVIDIA sea el unico prerequisito del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo ONNX que se ejecute, no del runtime).
- GPU NVIDIA recomendadas: cualquier tarjeta con compute capability 7.5 o superior para TensorRT (Turing, Ampere, Ada, Hopper, Blackwell); Pascal (sm_61) solo puede usar CUDA o DirectML, no TensorRT.
- GPU AMD e Intel: compatibles a traves de DirectML con cualquier GPU con DirectX 12.
- Aceleradores Intel: CPU, GPU integrada y NPU Intel a traves de OpenVINO 2026.2.1.
- Cabe en GPU consumer: si, el runtime en si no consume VRAM; el limite lo pone el modelo ONNX y el provider elegido.
- Opciones de despliegue: el propio paquete ONNX Runtime con los cinco providers; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; dependen del modelo, del provider y del hardware.
- Requisito de sistema: Windows 10/11 x64 y CPython 3.12 x64 (`python312.dll`); el driver NVIDIA es el unico prerequisito externo para CUDA y TensorRT.

## Comparativa con modelos similares

| Criterio | UORT 1.30.1 | onnxruntime-gpu (PyPI) | onnxruntime (PyPI) |
|---|---|---|---|
| Tipo | Runtime ONNX empaquetado | Runtime ONNX con CUDA | Runtime ONNX CPU |
| Providers incluidos | TensorRT, CUDA, OpenVINO, DirectML, CPU | CUDA, CPU | CPU |
| Dependencias externas | Solo driver NVIDIA | CUDA Toolkit y cuDNN alineados | Ninguna |
| Plataforma | Windows x64, CPython 3.12 | Multiplataforma | Multiplataforma |
| Tamano | 5,20 GiB | Decenas de MiB mas dependencias del sistema | Unos pocos MiB |
| Licencia | MIT mas terceros | MIT | MIT |

## Limitaciones y advertencias

- Solo funciona en Windows 10/11 x64 y CPython 3.12 x64; no es compatible con Linux, macOS ni otras versiones de Python.
- El paquete pesa 5,20 GiB, en gran parte por `nvinfer_builder_resource_10.dll` (1,88 GiB), que solo se carga al construir motores TensorRT desde cero; eliminarlo rompe la construccion de motores aunque `nvinfer_10.dll` siga cargando.
- TensorRT 10 no soporta Pascal (sm_61): las tarjetas GTX 10x0 deben usar CUDA o DirectML.
- La licencia MIT de ONNX Runtime no cubre automaticamente los terminos de terceros (TensorRT, CUDA, cuDNN, OpenVINO, DirectML); es responsabilidad del usuario revisar las condiciones de cada componente para uso comercial.
- El autor advierte de que la construccion de motores TensorRT se realiza en la creacion de la sesion, lo que puede introducir latencias iniciales elevadas.
- No se especifican idiomas, contexto ni capacidades de modelo porque no es un modelo de lenguaje; cualquier expectativa en ese sentido es un error de categoria.
- El repositorio tiene 84 descargas y 0 likes, por lo que la validacion comunitaria es escasa; conviene verificar los SHA-256 publicados antes de desplegar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CatSnowdrop/universal_onnxruntime
- Descarga directa del binario CUDA: https://huggingface.co/CatSnowdrop/universal_onnxruntime/resolve/main/onnxruntime/capi/onnxruntime_providers_cuda.dll
- ONNX Runtime (proyecto upstream): no disponible en la informacion proporcionada
- TensorRT: no disponible en la informacion proporcionada
- OpenVINO: no disponible en la informacion proporcionada
