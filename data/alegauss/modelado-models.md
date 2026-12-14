# alegauss/modelado-models

## Resumen

`alegauss/modelado-models` es un repositorio de pesos en formato ONNX que distribuye la aplicación de escritorio Modelado, una herramienta que convierte una fotografía de un objeto en una malla 3D sobre Windows. No se trata de un modelo entrenado por el autor, sino de un paquete de conversiones verificadas de modelos de terceros: TripoSR (encoder y decoder), Depth-Anything-V2-Small, U-2-Net y Real-ESRGAN x4plus. Cada archivo se exporta desde los pesos originales y se contrasta contra la implementación en PyTorch mediante el script `scripts/export_models.py`; el manifiesto `manifest.json` registra tamaño y SHA-256 de cada fichero, y la aplicación rechaza cualquier peso que no coincida con el hash.

El pipeline es de imagen a 3D: el encoder de TripoSR transforma una foto de 512 x 512 píxeles en un triplano, el decoder devuelve densidad y color en cualquier punto de ese triplano y la aplicación extrae la malla con marching cubes. Los modelos auxiliares cubren la eliminación de fondo (U-2-Net), la estimación de profundidad (Depth-Anything-V2-Small) y el reescalado de imagen (Real-ESRGAN x4plus). El repositorio ocupa 3,4 GB e incluye variantes en fp32, fp16 e int8 según el componente.

Su relevancia es práctica: empaqueta en ONNX un conjunto de modelos de reconstrucción 3D y preprocesado que normalmente se distribuyen como pesos PyTorch, de modo que pueden ejecutarse en Windows con DirectML o en CPU sin depender de CUDA. No hay información sobre arquitecturas propias, datos de entrenamiento ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio agrupa varios modelos: TripoSR encoder/decoder, Depth-Anything-V2-Small, U-2-Net, Real-ESRGAN x4plus) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int8 (según componente) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Otra: licencia por modelo (MIT para TripoSR, Apache-2.0 para Depth-Anything-V2-Small y U-2-Net, BSD-3-Clause para Real-ESRGAN) |
| Formato de pesos | ONNX, con manifiesto `manifest.json` (tamaño y SHA-256 por archivo) |

Desglose de variantes por componente:

| Componente | Tarea | Variantes | Tamano | Licencia |
|---|---|---|---|---|
| triposr-encoder | image-to-triplane | fp32 / fp16 / int8 | 1675 MB / 839 MB / 433 MB | MIT |
| triposr-decoder | triplane-decoder | fp32 | 0,2 MB | MIT |
| depth-anything-v2-small | depth | fp32 / fp16 | 99 MB / 50 MB | Apache-2.0 |
| u2net | background-removal | fp32 | 176 MB | Apache-2.0 (pesos U-2-Net), MIT (export rembg) |
| realesrgan-x4plus | upscale | fp32 / fp16 | 67 MB / 34 MB | BSD-3-Clause |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es una capa de distribución y conversión a ONNX de pesos publicados por terceros. TripoSR, el componente central, se divide en dos grafos: un encoder que procesa una imagen de 512 x 512 y produce un triplano de características, y un decoder que evalúa densidad y color en coordenadas arbitrarias de ese triplano; la malla final se obtiene por marching cubes en la aplicación. Depth-Anything-V2-Small aporta el mapa de profundidad, U-2-Net segmenta el fondo y Real-ESRGAN x4plus reescala la imagen de entrada antes del pipeline.

La validación de las conversiones se realiza comparando cada exportación ONNX contra la implementación de referencia en PyTorch. No hay información disponible sobre el número de tokens, la composición del dataset ni procesos de RLHF o DPO, ya que los modelos subyacentes son de visión y sus detalles de entrenamiento pertenecen a las publicaciones originales de TripoSR, Depth-Anything-V2, U-2-Net y Real-ESRGAN, no a este repositorio.

## Capacidades

- Reconstrucción 3D de un solo objeto a partir de una imagen: el encoder de TripoSR genera un triplano y el decoder permite extraer una malla mediante marching cubes.
- Estimación de profundidad monocular con Depth-Anything-V2-Small, útil como señal auxiliar o para composición.
- Eliminación de fondo con U-2-Net, paso previo habitual para aislar el objeto antes de la reconstrucción.
- Reescalado de imagen x4 con Real-ESRGAN x4plus, para aumentar la resolución de la foto de entrada.
- Ejecución en Windows mediante DirectML o en CPU, sin requerir CUDA ni GPU NVIDIA.
- Verificación de integridad de pesos mediante SHA-256 en `manifest.json`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Digitalización de objetos físicos para catálogo: fotografiar una pieza sobre fondo neutro, eliminar el fondo con U-2-Net, reconstruir la malla con TripoSR y exportarla para un visor web o un motor de juego.
- Prototipado rápido en modelado 3D: obtener una malla base a partir de una foto para retocarla después en Blender u otro editor, reduciendo el tiempo inicial de bloqueo de formas.
- Flujos de trabajo en estaciones Windows sin GPU NVIDIA: al ejecutarse con DirectML o en CPU, el pipeline es viable en equipos de oficina con gráficas integradas.
- Preprocesado de imágenes para otras tareas: usar Depth-Anything-V2-Small para generar mapas de profundidad y Real-ESRGAN para mejorar fotos de baja resolución antes de un pipeline propio.
- Aplicaciones educativas y de demostración: mostrar en un taller o clase cómo se pasa de una foto a una malla 3D con componentes de código abierto y licencias permisivas.
- Integración en herramientas de escritorio: al ser ONNX con manifiesto verificable, el paquete se puede incrustar en una aplicación que necesite validar la integridad de los pesos antes de cargarlos.
- Generación de assets para realidad aumentada: reconstruir objetos pequeños y exportar mallas ligeras para visualización en móvil o web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de tamaño, la variante más pesada es `triposr-encoder` en fp32 con 1675 MB, seguida de fp16 con 839 MB e int8 con 433 MB; el resto de componentes suma menos de 350 MB en fp32.
- GPU recomendadas: no disponibles en la información proporcionada. El repositorio está pensado para ejecutarse con DirectML en Windows o en CPU, por lo que no exige GPU NVIDIA.
- GPU de consumo: el diseño con variantes fp16 e int8 y el soporte de CPU sugieren viabilidad en equipos sin GPU dedicada, aunque no se especifican modelos concretos ni requisitos mínimos.
- Opciones de despliegue: la aplicación Modelado (Windows, DirectML o CPU) y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| alegauss/modelado-models | Imagen a 3D con preprocesado | No disponible | No aplica | Por modelo (MIT, Apache-2.0, BSD-3-Clause) | ONNX |
| stabilityai/TripoSR | Imagen a 3D | No disponible en la información | No aplica | MIT | PyTorch |
| depth-anything/Depth-Anything-V2-Small-hf | Estimación de profundidad | No disponible en la información | No aplica | Apache-2.0 | PyTorch / safetensors |

La comparación relevante es de empaquetado: frente a los pesos originales en PyTorch, este repositorio ofrece los mismos modelos convertidos a ONNX con verificación de integridad y variantes cuantizadas, a cambio de depender de la aplicación Modelado para el pipeline completo. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- No es un modelo único ni un modelo entrenado por el autor: es una colección de conversiones ONNX; los méritos y limitaciones corresponden a los modelos originales.
- La reconstrucción 3D de TripoSR está pensada para un solo objeto por imagen; escenas complejas, oclusiones o fondos cargados degradan el resultado.
- La licencia es "other" con condiciones por modelo: TripoSR es MIT, Depth-Anything-V2-Small y U-2-Net son Apache-2.0 y Real-ESRGAN es BSD-3-Clause. Cualquier uso comercial debe revisar cada licencia upstream por separado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en fechas de 2026 según los metadatos; no hay evidencia de adopción ni de mantenimiento a largo plazo.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de calidad de las mallas generadas.
- El pipeline está orientado a Windows con DirectML o CPU; no se documentan otros sistemas operativos ni aceleradores.
- La aplicación rechaza pesos cuyo SHA-256 no coincida con el manifiesto, lo que exige mantener el manifiesto sincronizado con los archivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alegauss/modelado-models
- Proyecto Modelado en GitHub: https://github.com/alegauss/modelado
- TripoSR (Stability AI): https://huggingface.co/stabilityai/TripoSR
- Depth-Anything-V2-Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- U-2-Net (licencia de pesos): https://github.com/xuebinqin/U-2-Net/blob/master/LICENSE
- Real-ESRGAN (licencia): https://github.com/xinntao/Real-ESRGAN/blob/master/LICENSE
