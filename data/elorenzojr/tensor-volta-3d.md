# Elorenzojr/Tensor-Volta-3D

## Resumen

Tensor Volta 3D es un conjunto de parches de código fuente, no un modelo de pesos, publicado por Tensor Games (repositorio `Elorenzojr/Tensor-Volta-3D`) que acelera la generación imagen-a-3D sobre tarjetas NVIDIA Tesla V100 (arquitectura Volta, `sm_70`). Se distribuye como dos parches (34 ficheros, unas 4.400 líneas añadidas) contra `pwilkin/trellis.cpp`, la implementación en C++ con ggml de TRELLIS.2 de Microsoft, más un árbol de fuentes completo listo para compilar.

El problema que resuelve es el mal aprovechamiento de Volta en el pipeline de TRELLIS.2: sin estos parches, la atención rinde unos 20,2 TFLOP/s por tarjeta y el proceso de un objeto grande a resolución 1536 consume 29 GB de RAM del sistema con uso de swap. Con los parches, la atención sube a 35,9 TFLOP/s, el mismo objeto pasa de 2.117 s a 781 s y la memoria del sistema baja a 1,9 GB sin swap, trabajando con dos V100-PCIE-16GB en una sola tarea.

Es relevante porque las V100 de 16 GB son hardware asequible y abundante en clústeres heredados, y porque el parche hace viable el flujo completo (eliminación de fondo, decodificación, remallado y limpieza de malla) en memoria de tarjeta. El repositorio no incluye pesos ni binarios: los pesos GGUF de TRELLIS.2 se obtienen por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de kernels CUDA sobre trellis.cpp/ggml (pipeline TRELLIS.2 de imagen a malla 3D); no aplica arquitectura de red neuronal propia |
| Parametros totales | No disponible (el repo no incluye pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como cuantizacion del propio repo; el pipeline consume pesos GGUF de `ilintar/trellis2-gguf` y admite atención con KV en FP16 (`TRELLIS_FA_KV_F16_DEFAULT=1`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: distribucion en codigo fuente (`volta3d-v1.0-src.tar.gz`) y parches `.patch`; los pesos del modelo base se cargan en GGUF |

## Arquitectura y entrenamiento

No hay entrenamiento implicado: el artefacto es una modificación del código de inferencia. Sobre la base de `trellis.cpp` (modelos en ggml, muestreo, decodificadores, mallado, UV y exportación GLB) y del backend CUDA de ggml, Tensor Volta 3D aporta dos parches: uno para `trellis.cpp` en el commit `7c600c64b547fddb989c66df0b1cb045add788ed` y otro para su submódulo `thirdparty/ggml` en el commit `f8697b33795db2ee6a2569b40853ca6aaa69f9b9`.

Las innovaciones técnicas documentadas son: un kernel de atención específico para Volta que multiplica el rendimiento de atención por tarjeta (de 20,2 a 35,9 TFLOP/s); retención de los datos de trabajo del decodificador en memoria de tarjeta; eliminación de fondo ejecutada íntegramente en GPU; reducción de caras con aproximadamente la mitad de memoria de tarjeta; remallado de bajo consumo de memoria; reparto de una pasada entre dos tarjetas mediante `SeqDitRunner` (`include/flow_runner.h`); decodificadores compartidos entre dos tarjetas con `set_second_decoder` (`include/sparse.h`); limpieza completa de malla en memoria de tarjeta (`include/mesh_gpu.h`); y consultas de remallado en GPU mediante `set_bvh_gpu_device` (`include/tri_bvh_gpu.h`). Parte de la mejora reportada proviene también de mover la segunda tarjeta de un enlace PCIe x2 a x4.

## Capacidades

- Generación de malla 3D a partir de una imagen (pipeline imagen-a-3D de TRELLIS.2 en su versión C++ con ggml).
- Eliminación de fondo en GPU dentro del propio flujo de inferencia.
- Decodificación de campos dispersos y muestreo con decodificadores que pueden repartirse entre dos tarjetas.
- Mallado, remallado de baja memoria, cálculo de UV y exportación a GLB.
- Limpieza de malla completa en memoria de tarjeta y consultas BVH de remallado en GPU.
- Ejecución multi-GPU de una sola pasada (dos tarjetas cooperando en un objeto) y decodificadores compartidos entre tarjetas.
- Atención acelerada específicamente para `sm_70` con opción de KV en FP16.
- No cubre generación de texto, razonamiento, código, matemáticas, visión por imagen en sentido general, tool calling, agentes, modo de razonamiento con etiquetas think ni audio.

## Casos de uso

- Generación de activos 3D para videojuegos y arcade: convertir conceptos en imagen en mallas GLB con UV listas para motor, usando dos V100 de 16 GB y el flujo de exportación GLB incluido; encaja por el coste por objeto (781 s para un objeto grande a 1536 frente a 2.117 s sin el parche).
- Reconstrucción de catálogo de producto: procesar fotos de producto y obtener mallas limpias con fondo eliminado en la misma pasada, aprovechando que la eliminación de fondo corre íntegramente en GPU y que la limpieza de malla a 1536 baja de 427 s a 13 s.
- Digitalización de patrimonio o prototipado industrial en clústeres con hardware heredado: equipos con V100-PCIE-16GB que de otro modo quedarían fuera del flujo por falta de kernels de atención eficientes en Volta.
- Tuberías por lotes en servidores con poca RAM: el consumo de memoria del sistema a resolución 1536 pasa de 29 GB con swap a 1,9 GB sin swap, lo que permite ejecutar varios procesos en máquinas con memoria limitada.
- Remallado y reparación de mallas existentes: usar las funciones de `include/mesh_gpu.h` y el remallado de bajo consumo para limpiar geometría en GPU sin salir a CPU.
- Integración en herramientas propias de artistas técnicos: los puntos de entrada C++ (`SeqDitRunner`, `set_second_decoder`, `set_bvh_gpu_device`) permiten incrustar el pipeline en un programa de producción con control del reparto entre tarjetas.
- Evaluación e investigación en compresión de modelos 3D con ggml: el código sirve de base reproducible para medir el efecto de cuantización GGUF y del almacenamiento KV en FP16 en la calidad de la malla generada.

## Benchmarks y rendimiento

Datos publicados por el autor con dos Tesla V100-PCIE-16GB sobre un mismo objeto. La columna "Antes" corresponde a la primera versión de dos tarjetas del propio autor, no a trellis.cpp sin modificar.

| Medición | Antes | Con Tensor Volta 3D |
|---|---|---|
| Objeto grande y detallado a resolución 1536 | 2.117 s | 781 s |
| El mismo objeto a 1024 | 599 s | 216 s |
| Objeto pequeño a 1024 | 177 s | 53 s |
| Decodificación a 1536 | 373 s | 26 s |
| Limpieza de malla a 1536 | 427 s | 13 s |
| RAM del sistema a 1536 | 29 GB con swap | 1,9 GB sin swap |
| Velocidad de atención por tarjeta | 20,2 TFLOP/s | 35,9 TFLOP/s |

No se han publicado resultados de benchmarks de calidad (métricas tipo Chamfer, PSNR o similares) ni mediciones de `trellis-cli` con los parches aplicados. Los tiempos provienen del programa de producción propio del autor, que no forma parte de la publicación.

## Requisitos de hardware

- VRAM: no disponible como cifra exacta; el entorno de referencia es de dos V100-PCIE-16GB (32 GB en total). Una sola V100-PCIE-16GB está soportada por el código, aunque los tiempos publicados son de dos tarjetas.
- GPU recomendadas: Tesla V100-PCIE-16GB (`sm_70`), que es el único hardware desarrollado y probado. V100 SXM2, V100 de 32 GB y Titan V comparten arquitectura pero no se han probado. Turing y posteriores ejecutan el resto del código CUDA pero con el kernel de atención de Volta desactivado, y no están probados.
- GPU de consumo: no hay datos de ejecución en tarjetas de consumo; el kernel de atención Volta no aplica ahí y el proyecto no reporta pruebas en RTX.
- Plataformas no soportadas: Vulkan, ROCm y Metal; en esos casos hay que usar trellis.cpp sin modificar.
- Software: Linux x86-64, controlador NVIDIA de la serie 580, CUDA 12.x (probado con 12.0 y GCC 12). CUDA 13 eliminó el soporte de Volta.
- Despliegue: compilación con CMake (`-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=70`), objetivo `trellis-cli`, y llamadas directas a la API C++ para las funciones multi-GPU. No hay soporte de Ollama, vLLM ni TGI.
- Latencia y throughput: según la tabla de benchmarks, 53 s para un objeto pequeño a 1024 y 781 s para uno grande a 1536 con dos tarjetas; atención a 35,9 TFLOP/s por tarjeta.
- Almacenamiento: el archivo de fuentes no incluye las imágenes de ejemplo de upstream (`assets/showcase`, 114 MB).

## Comparativa con modelos similares

| Aspecto | Tensor Volta 3D | trellis.cpp sin parches | TRELLIS.2 (Microsoft) |
|---|---|---|---|
| Tipo de artefacto | Parches CUDA y árbol de fuentes | Código C++/ggml | Implementación de referencia en PyTorch |
| Pesos incluidos | No | No | Sí, según publicación original |
| Hardware de referencia | 2 x V100-PCIE-16GB | CPU y GPU con ggml; backend CUDA | GPU NVIDIA modernas |
| Atención en Volta | Kernel específico, 35,9 TFLOP/s por tarjeta | 20,2 TFLOP/s por tarjeta según medición del autor | No disponible |
| Multi-GPU en una pasada | Sí (`SeqDitRunner`) | No documentado | No disponible |
| Formato de pesos | GGUF vía `ilintar/trellis2-gguf` | GGUF | Pesos originales |
| Licencia | MIT (parches) | Según upstream | No disponible |
| Estado de pruebas | Solo 2 x V100-PCIE-16GB | Proyecto upstream | No disponible |

## Limitaciones y advertencias

- No es un modelo: no incluye pesos ni binarios. Requiere descargar los GGUF de TRELLIS.2 por separado y compilar el árbol de fuentes.
- Las mejoras de dos tarjetas no se activan solas: `trellis-cli` usa una sola tarjeta y solo aprovecha parte de las optimizaciones. El reparto de una pasada, los decodificadores compartidos, la limpieza de malla en GPU y las consultas BVH requieren llamadas explícitas a la API.
- Los tiempos publicados proceden de un programa de producción del autor que no se distribuye, y la línea base "Antes" es una versión propia previa, no trellis.cpp de serie; no hay medición independiente.
- Parte de la ganancia se atribuye al cambio de enlace PCIe de x2 a x4 de la segunda tarjeta, por lo que los resultados dependen de la topología de la placa.
- Solo está probado en dos V100-PCIE-16GB con Linux x86-64, CUDA 12.0 y GCC 12. CUDA 13 no sirve porque eliminó Volta. Otras tarjetas Volta y arquitecturas posteriores no están probadas.
- El kernel de atención Volta se desactiva en Turing y posteriores, con lo que el rendimiento en esas tarjetas no está caracterizado.
- Licencia MIT en los parches, pero el uso en producción queda sujeto también a las licencias de trellis.cpp, ggml y TRELLIS.2, no detalladas en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día: no hay validación de la comunidad ni historial de mantenimiento.
- Es un fork independiente no afiliado a trellis.cpp, ggml, Microsoft ni NVIDIA; los problemas deben reportarse al autor del fork, no a esos proyectos.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de un modelo de lenguaje, pero no hay evaluación publicada de la calidad geométrica ni de fidelidad de las mallas generadas con estos parches.
- No se dispone de información sobre idiomas, contexto ni cuantizaciones soportadas más allá del uso de GGUF y KV en FP16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Elorenzojr/Tensor-Volta-3D
- Archivo de fuentes completo: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/resolve/main/volta3d-v1.0-src.tar.gz
- Parche para trellis.cpp: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/resolve/main/patches/volta3d-v1.0-trellis.cpp.patch
- Parche para ggml: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/resolve/main/patches/volta3d-v1.0-ggml.patch
- Directorio de fuentes modificadas: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/tree/main/source
- Sumas de verificación: https://huggingface.co/Elorenzojr/Tensor-Volta-3D/resolve/main/SHA256SUMS
- Proyecto upstream trellis.cpp: https://github.com/pwilkin/trellis.cpp
- Pesos GGUF de TRELLIS.2: https://huggingface.co/ilintar/trellis2-gguf
- Sitio de Tensor Games: https://arcade.tensorgames.org
- Documentación citada en la model card, no verificable desde el repositorio de Hugging Face: `docs/PERFORMANCE.md`, `docs/USING_THE_CODE.md`, `docs/CONTRIBUTIONS.md`
