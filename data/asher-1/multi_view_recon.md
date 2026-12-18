# Asher-1/multi_view_recon

## Resumen

`Asher-1/multi_view_recon` es un repositorio de Hugging Face que distribuye los ficheros GGUF que consume el runtime en C++ del proyecto MultiViewRecon, desarrollado por el autor Asher-1. No es un modelo de lenguaje generativo, sino una coleccion de pesos para modelos de reconstruccion 3D multi-vista y monocular: pointmaps, profundidad, estimacion de pose de camara (ATE, AUC@5, error de rotacion) y escala metrica. El repositorio empaqueta 29 GGUFs de nueve arquitecturas distintas (vggt-omega, vggt-1b, pi3, pi3x, pi4, mapanything, dust3r, moge2 y moge3), mas tres GGUFs adicionales del proyecto hermano `loopmap-ggml`.

La relevancia del proyecto radica en que ofrece una implementacion nativa en C++/ggml con backends CPU, CUDA y Vulkan, con cuantizaciones f16, q8_0, q5_K y q6_K, y con resultados de precision medidos frente a las implementaciones oficiales de PyTorch. El modelo principal, vggt-omega, es el de mayor precision del conjunto en el protocolo ETH3D de MapAnything (130 conjuntos, semilla 777, 2 vistas), con 0.0301 en pointmaps, 0.0066 de ATE y 78.3 de AUC@5, y una latencia CUDA q8_0 de 74.1 ms en una RTX 4090.

El tamano total del repositorio es de 86.7 GB y los metadatos del Hub reportan 571.170.440 parametros de pesos completos. La licencia y los idiomas no estan declarados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples arquitecturas de reconstruccion 3D: vggt (N-vista), pi3/pi3x/pi4 (familia pi3), mapanything (unificada N-vista con AAT), dust3r (par a par), moge2/moge3 (monocular). Backend de inferencia ggml en C++ |
| Parametros totales | 571.170.440 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelos de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | f16, q8_0, q6_K (vggt-omega, pi3x, dust3r), q5_K (pi3, mapanything); pi4, vggt-1b, moge2 y moge3 llegan solo hasta q8_0 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | GGUF (runtime C++); checkpoints PyTorch en `pytorch/<model>/` solo para conversion |

## Arquitectura y entrenamiento

El repositorio agrupa nueve arquitecturas de reconstruccion 3D con enfoques distintos. La familia vggt (vggt-omega, vggt-1b) trabaja con N vistas; pi3, pi3x y pi4 pertenecen a la familia pi3, con pi3x anadiendo escala metrica y pi4 combinando escala metrica con un refinador disperso; mapanything es una arquitectura unificada N-vista con AAT; dust3r es el ancestro par a par; y moge2 y moge3 son modelos monoculares que se evaluan con el harness oficial de MoGe (10 benchmarks / 7500 imagenes para moge2; 8 de 9 benchmarks / 5462 imagenes para moge3).

El runtime es ggml v0.27.0 (commit `a05c992`, actualizado el 2026-12-12 desde 0.24.0) con cuatro parches por backend: `0001-ggml-generic`, `0002-ggml-cuda`, `0003-ggml-vulkan` y `0004-ggml-cpu`. Desde el 2026-10-17 el runtime carga los pesos f16 como F32, de modo que f16 es el nivel de precision de referencia; los GGUF f32 se retiraron el 2026-11-28 por ser duplicados numericos al doble de tamano. En CPU, el backend cuantiza las activaciones bajo pesos cuantizados y almacena los pesos cuantizados del encoder como F32. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconstruccion 3D multi-vista a partir de N imagenes: generacion de pointmaps, mapas de profundidad y estimacion de pose de camara.
- Estimacion de escala metrica (pi3x, pi4, mapanything, vggt-omega).
- Reconstruccion monocular con moge2 y moge3.
- Evaluacion de precision frente a las implementaciones oficiales de PyTorch en el protocolo ETH3D de MapAnything.
- Inferencia en tres backends: CPU, CUDA y Vulkan.
- Cuantizacion a f16, q8_0 y K-quants (q5_K, q6_K) para reducir huella de memoria.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reconstruccion de escenas 3D desde conjuntos de fotografias: usar vggt-omega con dos o mas vistas para obtener pointmaps y poses de camara con la mayor precision del conjunto (0.0301 en pointmaps, 0.0066 de ATE), adecuado para pipelines de fotogrametria.
- Digitalizacion de objetos con movil: desplegar pi3x o pi4 en un runtime CUDA o Vulkan para estimar escala metrica y profundidad a partir de capturas consecutivas, con latencias de 171-209 ms por inferencia en RTX 4090.
- Robotica y navegacion: emplear mapanything (0.161 de error de escala metrica, el mejor del conjunto) para estimar poses y profundidad en tiempo casi real (130.1 ms en CUDA q8_0) en bucles de percepcion.
- Realidad aumentada: usar moge2 o moge3 en modo monocular para obtener profundidad por fotograma individual sin requerir pares estereo, con evaluacion en el harness oficial de MoGe.
- Procesamiento en equipos sin GPU: ejecutar las variantes q8_0 o K-quant en el backend CPU de ggml, con la matriz de validacion 57/57 PASS del 2026-11-28 que cubre cada tier en CPU, CUDA y Vulkan.
- Integracion en aplicaciones C++ nativas: el runtime ggml en C++ evita dependencias de PyTorch, adecuado para productos de escritorio o embebidos que necesiten reconstruccion 3D local.
- Comparacion y seleccion de arquitecturas: el repositorio incluye nueve modelos con metricas homogeneas en el protocolo ETH3D, util para elegir el compromiso precision/latencia/tamano en un proyecto.

## Benchmarks y rendimiento

Precision en el protocolo oficial ETH3D de MapAnything (130 conjuntos, semilla 777, 2 vistas, Wx336, dos caras frente a PyTorch oficial; menor es mejor salvo AUC@5). Columnas de precision en cpp f16 y velocidad como latencia P50 en CUDA q8_0 frente a la linea base torch fp32 en RTX 4090.

| Modelo | Pointmaps↓ | Depth↓ | ATE↓ | AUC@5↑ | Rot°↓ | Escala metrica↓ | CUDA q8_0 | vs torch | Gate |
|---|---|---|---|---|---|---|---|---|---|
| vggt-omega | 0.0301 | 0.0209 | 0.0066 | 78.3 | 0.66 | 0.762 | 74.1 ms | 0.88x | 9/9 |
| pi4 | 0.0481 | 0.0368 | 0.0118 | 63.7 | 1.35 | 0.208 | 171.0 ms | 1.07x | 6/6 (f16/q8_0) |
| pi3x | 0.0535 | 0.0369 | 0.0163 | 66.5 | 2.16 | 0.251 | 209.1 ms | 1.39x | 9/9 |
| mapanything | 0.0552 | 0.0469 | 0.0124 | 57.5 | 0.92 | 0.161 | 130.1 ms | 1.91x | 9/9 |
| pi3 | 0.0695 | 0.0507 | 0.0184 | 52.5 | 1.34 | 0.733 | 115.5 ms | 2.06x | 9/9 |
| vggt-1b | 0.0716 | 0.0509 | 0.0234 | 63.7 | 2.24 | 0.788 | 179.6 ms | 1.63x | 6/6 (f16/q8_0) |
| dust3r | 0.1009 | 0.1033 | 0.0510 | 7.4 | 2.75 | 0.898 | 77.8 ms | 1.71x | 9/9 |

moge2 y moge3 no aparecen en la tabla porque son monoculares y no aplican al protocolo de 2 vistas; se validan por separado (6/6, f16/q8_0 x CPU/CUDA/Vulkan) y se evaluan en el harness oficial de MoGe. La matriz de gate del 2026-12-15 reporta 69/69 PASS en los binarios ggml 0.27.0 distribuidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; el repositorio total ocupa 86.7 GB y los GGUFs se distribuyen en f16, q8_0 y K-quants (q5_K/q6_K), lo que permite elegir el tier segun memoria disponible.
- GPU recomendadas: RTX 4090 para las latencias reportadas (CUDA q8_0, 74.1-209.1 ms segun modelo); el runtime soporta tambien Vulkan, por lo que es compatible con GPUs con soporte Vulkan.
- Cabe en GPU consumer: si, las latencias de referencia se midieron en una RTX 4090 con carga de escritorio presente.
- Opciones de despliegue: runtime C++ propio sobre ggml v0.27.0 con backends CPU, CUDA y Vulkan; checkpoints PyTorch solo para conversion. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision 3D).
- Latencia y throughput: latencias P50 en CUDA q8_0 de 74.1 ms (vggt-omega), 77.8 ms (dust3r), 115.5 ms (pi3), 130.1 ms (mapanything), 171.0 ms (pi4), 179.6 ms (vggt-1b) y 209.1 ms (pi3x). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Pointmaps↓ | ATE↓ | Escala metrica↓ | Latencia CUDA q8_0 | Licencia |
|---|---|---|---|---|---|---|
| vggt-omega | N-vista | 0.0301 | 0.0066 | 0.762 | 74.1 ms | no disponible |
| pi4 | pi3 + metrica + refinador | 0.0481 | 0.0118 | 0.208 | 171.0 ms | no disponible |
| pi3x | pi3 + escala metrica | 0.0535 | 0.0163 | 0.251 | 209.1 ms | no disponible |
| mapanything | N-vista unificada (AAT) | 0.0552 | 0.0124 | 0.161 | 130.1 ms | no disponible |
| dust3r | par a par | 0.1009 | 0.0510 | 0.898 | 77.8 ms | no disponible |

Dentro del propio repositorio, vggt-omega domina en precision global y latencia, mapanything en error de escala metrica y dust3r en simplicidad y velocidad. No se dispone de comparativas con modelos externos al proyecto en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni usarse para generacion de texto, codigo, agentes o tareas conversacionales.
- La licencia no esta declarada en el repositorio, por lo que el uso comercial requiere verificacion previa con el autor.
- Los datos de precision y latencia corresponden a protocolos y hardware concretos (ETH3D de MapAnything, RTX 4090 con carga de escritorio); el rendimiento puede variar en otros entornos.
- Las latencias de CPU y Vulkan no se detallan en la informacion disponible; solo se indica que la matriz de gate 69/69 PASS cubre los tres backends.
- La cuantizacion en CPU requiere el tratamiento especifico del backend (activaciones cuantizadas bajo pesos cuantizados y pesos del encoder en F32); usar versiones de ggml anteriores a 0.27.0 puede degradar la precision.
- Los GGUF f32 fueron retirados el 2026-11-28; los enlaces o scripts que los referencien fallaran.
- El repositorio incluye tres GGUFs del proyecto hermano `loopmap-ggml` que no forman parte de los nueve modelos de MultiViewRecon; no confundirlos.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la reconstruccion 3D puede producir geometrias incorrectas en escenas con poca textura, oclusiones severas o cambios de iluminacion; no se documentan sesgos especificos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Asher-1/multi_view_recon
- GitHub del proyecto: https://github.com/Asher-1/MultiViewRecon
- Proyecto hermano loopmap-ggml: https://github.com/Asher-1/loopmap-ggml
- Model card de origen (ruta en el arbol fuente): `models/MODEL_CARDS.md` en el repositorio de GitHub
- Documentacion de parches de ggml: `third_party/ggml-patches/README.md` en el repositorio de GitHub
