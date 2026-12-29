# Elorenzojr/Tensor-Volta-3D

## Resumen
Tensor Volta 3D es un parche de codigo abierto publicado por Tensor Games que acelera la generacion de mallas 3D a partir de imagenes (*image-to-3D*) en tarjetas NVIDIA Tesla V100. No es un modelo de pesos: es un conjunto de dos parches (34 ficheros, unas 4.400 lineas anadidas) sobre trellis.cpp —la implementacion en C++ del TRELLIS.2 de Microsoft— y sobre su biblioteca de tensores ggml. La build se identifica como `volta3d-v1.0` y se distribuye bajo licencia MIT.

El problema que aborda es concreto: TRELLIS.2 en ggml funciona sobre arquitecturas modernas, pero en Volta (`sm_70`) carece de kernels de atencion eficientes y consume memoria excesiva durante la decodificacion y el remallado. Los parches aportan un kernel de atencion especifico para V100, escrituras de trabajo del decodificador en memoria de tarjeta, eliminacion de fondo y reduccion de caras totalmente en GPU, remallado de bajo consumo y rutas de computo en dos tarjetas para pasos concretos del pipeline.

El resultado publicado por el autor (medido con su propio programa de produccion, no con `trellis-cli` y no frente a trellis.cpp sin parchear, sino frente a su primera version de dos tarjetas) es una reduccion de 2.117 s a 781 s en un objeto detallado a resolucion 1536, de 599 s a 216 s a 1024, y de 29 GB de RAM del sistema a 1,9 GB. La atencion por tarjeta pasa de 20,2 TFLOP/s a 35,9 TFLOP/s. Es relevante para equipos que quieran ejecutar generacion 3D local sobre hardware Volta de segunda mano, ya que CUDA 13 elimino el soporte de esa arquitectura y el codigo requiere fijar `sm_70` explicitamente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: parches CUDA sobre trellis.cpp (pipeline image-to-3D) y ggml |
| Parametros totales | No disponible (los pesos no se incluyen; son los de TRELLIS.2 en GGUF) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se obtienen como checkpoints GGUF en `ilintar/trellis2-gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: el repositorio contiene fuente y parches (`volta3d-v1.0-src.tar.gz`, ficheros `.patch`); los pesos son GGUF externos |

Otros datos de la release: tamano del repositorio 0,0 GB, sin binarios compilados, build `volta3d-v1.0`, fecha de creacion 2026-12-26.

## Arquitectura y entrenamiento
Tensor Volta 3D no entrena ningun modelo. Modifica dos bases de codigo: `pwilkin/trellis.cpp` (commit `7c600c64b547fddb989c66df0b1cb045add788ed`) y su submódulo `thirdparty/ggml` (commit `f8697b33795db2ee6a2569b40853ca6aaa69f9b9`). Sobre esa base aporta: un kernel de atencion para Volta; retencion del espacio de trabajo del decodificador en memoria de GPU; eliminacion de fondo ejecutada integramente en CUDA; reduccion de caras con aproximadamente la mitad de la memoria de tarjeta; remallado de bajo consumo; y rutas multi-GPU (`SeqDitRunner` en `include/flow_runner.h`, `set_second_decoder` en `include/sparse.h`, funciones de limpieza de malla en `include/mesh_gpu.h` y `set_bvh_gpu_device` en `include/tri_bvh_gpu.h`).

Segun la documentacion del proyecto, los parches contienen 34 ficheros y cerca de 4.400 lineas anadidas. Las optimizaciones no se aplican solas: en `trellis-cli` solo tienen efecto automatico el kernel de atencion de Volta (si hay una V100), el decodificador en memoria de tarjeta (CUDA), la eliminacion de fondo en GPU (CUDA), la reduccion de caras (CUDA) y el remallado de bajo consumo. El computo en dos tarjetas, el decodificador compartido, la limpieza de malla en GPU y las consultas de remallado en tarjeta requieren llamar explicitamente a las funciones indicadas. El autor advierte de que no ha medido `trellis-cli` con los parches y que las cifras publicas provienen de su programa de produccion, que no forma parte de la release. Parte de la mejora se atribuye a mover la segunda tarjeta de un enlace PCIe x2 a x4.

No hay informacion sobre datos de entrenamiento, composicion del dataset, RLHF ni DPO, porque no aplica a un parche de inferencia.

## Capacidades
- Generacion de mallas 3D (GLB) a partir de una imagen de entrada mediante el pipeline de TRELLIS.2 en C++.
- Seleccion de resolucion de trabajo: 1024 y 1536 en las mediciones publicadas.
- Eliminacion de fondo en GPU, sin salida a CPU, cuando se compila con CUDA.
- Reduccion de caras y remallado de bajo consumo integrados en el pipeline.
- Limpieza de malla y exportacion con UV y GLB, heredadas de trellis.cpp.
- Atencion acelerada especifica para Tesla V100 (`sm_70`), activada automaticamente si hay una V100.
- Reparto de trabajo entre dos tarjetas Volta en pasos concretos mediante llamadas a la API C++ (`SeqDitRunner`, `set_second_decoder`, `mesh_gpu.h`, `tri_bvh_gpu.h`).
- Amplia compatibilidad de despliegue: Linux x86-64, drivers NVIDIA de la serie 580, CUDA 12.x (probado con 12.0 y GCC 12); CUDA 13 queda descartado por falta de soporte Volta.
- No incluye: tool calling, agentes, razonamiento multi-paso, capacidades multilingues, atencion multimodal aparte de la imagen de entrada ni modo de pensamiento.

## Casos de uso
- Generacion 3D local en hardware Volta de segunda mano: ejecutar el pipeline `trellis-cli` sobre una V100-PCIE-16GB para convertir imagenes en mallas GLB a resolucion 1024 en 53 s para objetos pequenos, sin depender de GPU de arquitectura Turing o posterior.
- Proteccion de activos 3D en estudios pequenos: dos V100 de 16 GB completan un objeto detallado a 1536 en 781 s con 1,9 GB de RAM del sistema, lo que permite procesarlo en estaciones que no pueden costear 29 GB de RAM ni swap.
- Herramienta de moda y prototipado rapido: a 1024 los tiempos de 216 s (objetos grandes) y 53 s (pequenos) son compatibles con la iteracion manual sobre una imagen de referencia, usando la eliminacion de fondo automatica en GPU para fotos de producto con fondos no uniformes.
- Servicio de imagenes a mallas con varias tarjetas: repartir pasos entre dos V100 llamando a `SeqDitRunner` reduce el tiempo de un objeto detallado en un factor de 2,7 respecto a la version previa del autor, util si se quiere una cola de conversion de catalogos.
- Integracion en un pipeline C++ propio: los parches exponen memoria de decodificadores (`set_second_decoder`), limpieza de malla (`mesh_gpu.h`) y BVH para remallado en tarjeta (`tri_bvh_gpu.h`), de modo que un programa existente puede aprovechar estas rutas sin pasar por la CLI.
- Reproduccion de builds controladas: al incluir parches fijados a commits concretos de trellis.cpp y ggml, se puede auditar y reconstruir el entorno exacto en maquinas con `-DCMAKE_CUDA_ARCHITECTURES=70`, util en entornos de investigacion con requisito de trazabilidad.
- Procesado por lotes de remallados y limpieza: la reduccion de 427 s a 13 s en limpieza de malla a 1536 permite ejecutar pasos de post-proceso sobre mallas existentes de forma repetida dentro de un mismo turno de trabajo.

## Benchmarks y rendimiento
Las cifras publicadas por el autor comparan su primera implementacion de dos tarjetas ("Antes") con Tensor Volta 3D, no con trellis.cpp sin parchear. La medicion se hizo con su programa de produccion interno.

| Medicion | Antes | Con Tensor Volta 3D |
|---|---|---|
| Objeto grande y detallado a 1536 | 2.117 s | 781 s |
| El mismo objeto a 1024 | 599 s | 216 s |
| Objeto pequeno a 1024 | 177 s | 53 s |
| Decodificacion a 1536 | 373 s | 26 s |
| Limpieza de malla a 1536 | 427 s | 13 s |
| RAM del sistema a 1536 | 29 GB, con swap | 1,9 GB, sin swap |
| Velocidad de atencion por tarjeta | 20,2 TFLOP/s | 35,9 TFLOP/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, PSNR, Chamfer) en la informacion disponible.

## Requisitos de hardware
- GPU objetivo: dos Tesla V100-PCIE-16GB (`sm_70`) es la configuracion desarrollada, probada y usada. Una unica V100-PCIE-16GB esta soportada por el codigo, aunque los tiempos publicados son de dos.
- Otras tarjetas Volta (V100 SXM2, V100 de 32 GB, Titan V): misma arquitectura, no probadas.
- Turing y posteriores: el kernel de atencion de Volta se desactiva; el resto es CUDA convencional y no ha sido probado.
- Vulkan, ROCm y Metal: deben usarse con trellis.cpp sin parchear.
- VRAM: no disponible como cifra aislada; la documentacion indica que la reduccion de caras se hace con aproximadamente la mitad de la memoria de tarjeta y que la decodificacion deja el espacio de trabajo en memoria de GPU, mientras la RAM del sistema a 1536 baja a 1,9 GB.
- GPU de consumo: no hay datos de funcionamiento en GPU Ampere/Ada de gama de consumo; el proyecto esta disenado para Volta.
- Compilacion: Linux x86-64, CMake, GCC 12, Toolkit CUDA 12.x (probado 12.0), driver NVIDIA serie 580. CUDA 13 no soporta Volta y no sirve.
- Despliegue: `trellis-cli` sobre la compilacion con `-DGGML_CUDA=ON`, `-DCMAKE_CUDA_ARCHITECTURES=70`, `-DBUILD_SHARED_LIBS=OFF`, `-DTRELLIS_WEBP=OFF` y `-DCMAKE_CXX_FLAGS="-DTRELLIS_FA_KV_F16_DEFAULT=1"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el motor es el propio pipeline ggml/trellis.cpp.
- Latencia y throughput: 35,9 TFLOP/s de atencion por tarjeta frente a 20,2 TFLOP/s de la version previa del autor.

## Comparativa con modelos similares
| Proyecto | Tipo | Hardware | Rendimiento publicado | Licencia |
|---|---|---|---|---|
| Tensor Volta 3D | Parches CUDA sobre trellis.cpp + ggml | 2x Tesla V100 16 GB | 781 s por objeto detallado a 1536; 35,9 TFLOP/s de atencion | MIT |
| trellis.cpp sin parchear (`pwilkin/trellis.cpp`) | Pipeline C++/ggml de TRELLIS.2 | No especificado para Volta | No disponible en la informacion; el autor no lo ha medido en Volta | No indicada en la informacion |
| TRELLIS.2 de Microsoft (referencia) | Modelo original de generacion 3D | No disponible | No disponible | No indicada en la informacion |

Los pesos GGUF necesarios para ejecutar el pipeline se publican aparte en `ilintar/trellis2-gguf`; no se han comparado cifras de calidad de malla entre alternativas en la informacion disponible.

## Limitaciones y advertencias
- No es un modelo: no hay pesos ni binarios en la release. Sin descargar checkpoints GGUF externos y construir el codigo, no hace nada.
- Las cifras de rendimiento provienen de un programa interno del autor que no forma parte de la release; `trellis-cli` no ha sido medido con los parches y solo aprovecha una parte de las mejoras, usando una sola tarjeta.
- La mayor parte del rendimiento multi-GPU, la limpieza de malla en GPU y el remallado en tarjeta exigen llamadas explicitas a la API C++; no se activan solas.
- Compatibilidad de hardware limitada: solo se ha probado en dos Tesla V100-PCIE-16GB `sm_70`. Otras V100, Titan V, Turing y posteriores no estan probados; Vulkan, ROCm y Metal no estan soportados por estos parches.
- Requiere fijar CUDA 12.x y GCC 12; CUDA 13 elimino Soporte Volta y no compila la ruta de atencion.
- Probado bajo Linux x86-64 con drivers NVIDIA de la serie 580; no hay datos de otros sistemas.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validacion independiente.
- Es un fork independiente: no esta afiliado a trellis.cpp, ggml, Microsoft ni NVIDIA, y el autor pide no reportar sus problemas a esos proyectos.
- La licencia MIT cubre el codigo; las condiciones de uso de los pesos TRELLIS.2 en GGUF dependen de su fuente (no disponible en esta informacion).
- No hay datos sobre sesgos, riesgo de alucinacion, calidad de malla ni limitaciones de idioma, al no tratarse de un modelo de lenguaje.
- El archivo fuente no incluye las imagenes de ejemplo upstream (`assets/showcase`, 114 MB).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Elorenzojr/Tensor-Volta-3D
- Sitio de Tensor Games: https://arcade.tensorgames.org
- Arquitectura origen (trellis.cpp): https://github.com/pwilkin/trellis.cpp
- Pesos GGUF de TRELLIS.2: https://huggingface.co/ilintar/trellis2-gguf
- Fuente completa: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/resolve/main/volta3d-v1.0-src.tar.gz
- Parche de trellis.cpp: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/resolve/main/patches/volta3d-v1.0-trellis.cpp.patch
- Parche de ggml: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/resolve/main/patches/volta3d-v1.0-ggml.patch
- Ficheros fuente para lectura: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/tree/main/source
- Sumas de comprobacion: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/resolve/main/SHA256SUMS
- Documentacion interna citada en la model card: `docs/PERFORMANCE.md`, `docs/USING_THE_CODE.md`, `docs/CONTRIBUTIONS.md` (rutas dentro del repositorio, no se han verificado enlaces directos).
