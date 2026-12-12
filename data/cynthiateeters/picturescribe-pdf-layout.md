# cynthiateeters/picturescribe-pdf-layout

## Resumen

`cynthiateeters/picturescribe-pdf-layout` no es un modelo de lenguaje, sino un paquete de artefactos de inferencia para análisis de maquetación de documentos (document layout analysis). Contiene una copia cuantizada a int8 en formato ONNX del modelo `docling-project/docling-layout-heron`, el modelo de análisis de maquetación por defecto del proyecto Docling, junto con los ficheros de ONNX Runtime Web 1.30.0 necesarios para ejecutarlo dentro del navegador mediante WebAssembly. El repositorio lo publica la autora Cynthia Teeters como dependencia de PictureScribe, una aplicación web que corrige la accesibilidad de ficheros PowerPoint, Word y PDF.

El modelo subyacente, Heron, es un detector de layout entrenado por el equipo de Docling y descrito en el informe "Advanced Layout Analysis Models for Docling" (arXiv 2509.11720). Su tarea es recibir una imagen de página y localizar regiones como encabezados, párrafos, listas, tablas y figuras, devolviendo sus coordenadas. PictureScribe usa esas posiciones para generar las etiquetas de estructura (tags) del PDF sin enviar el documento a ningún servidor: todo el cómputo ocurre en el equipo del usuario.

La relevancia de este repositorio es práctica: empaqueta en una única URL los cuatro ficheros que necesita una aplicación de navegador (modelo ONNX int8 de unos 68,7 MB, entry point JS, loader JS y motor Wasm) con verificación de integridad por SHA-256. No aporta pesos nuevos ni reentrenamiento; es una redistribución de trabajo ajeno bajo licencias Apache-2.0 y MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de análisis de maquetación (detector de regiones) exportado a ONNX; arquitectura interna del modelo original no detallada en la información disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (procesa imágenes de página, no secuencias de texto) |
| Tipos de cuantización | int8 (cuantización del export ONNX original de PyTorch) |
| Idiomas soportados | no disponible (la tarea es visual, independiente del idioma del texto) |
| Licencia | Apache-2.0 (modelo) y MIT (ficheros ONNX Runtime); declarada como "apache-2.0-and-mit" |
| Formato de pesos | ONNX (`layout_heron_int8.onnx`, 68.695.321 bytes); runtime WebAssembly |

## Arquitectura y entrenamiento

El artefacto principal es `layout_heron_int8.onnx`, una conversión a ONNX del modelo PyTorch original `docling-project/docling-layout-heron` (revisión `8f39ad3c0b4c58e9c2d2c84a38465abf757272d8`), seguida de una cuantización a enteros de 8 bits. Ambos pasos los realizó el proyecto `docling.rs`, que publicó el resultado como `layout_heron_int8.onnx` en su release `models-v1-134f671011ec`. No hubo reentrenamiento ni ajuste fino: los pesos son los del modelo original, solo transformados de formato y precisión. La model card no detalla la arquitectura interna (tipo de backbone, número de capas o parámetros), y remite al informe arXiv 2509.11720 para los detalles de entrenamiento.

El modelo se ejecuta mediante ONNX Runtime Web 1.30.0 sobre un motor WebAssembly de un solo hilo, sin necesidad de GPU. Procesa una imagen de página y devuelve las posiciones de los elementos de maquetación. Los tres ficheros de runtime (`ort.wasm.min.mjs`, `ort-wasm-simd-threaded.mjs`, `ort-wasm-simd-threaded.wasm`) son copias sin modificar del paquete `onnxruntime-web` 1.30.0 de npm, publicados por Microsoft bajo licencia MIT. La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Detección de regiones de maquetación en imágenes de páginas de PDF: encabezados, párrafos, listas, tablas y figuras.
- Salida de coordenadas (bounding boxes) de cada región detectada, apta para generar etiquetas de estructura de PDF.
- Ejecución íntegra en el navegador mediante WebAssembly, sin envío de datos a servidores.
- Funcionamiento en CPU sin tarjeta gráfica (motor Wasm de un solo hilo).
- Verificación de integridad de los ficheros descargados mediante SHA-256.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso, y no tiene capacidades multimodales más allá de la entrada de imagen de página.

## Casos de uso

- Corrección de accesibilidad de PDF en el navegador: PictureScribe usa el modelo para localizar encabezados, párrafos, listas, tablas y figuras en cada página y escribir las etiquetas de estructura del PDF, de modo que un lector de pantalla pueda navegar el documento correctamente.
- Procesamiento de documentos confidenciales sin salida de datos: al ejecutarse en WebAssembly en el equipo del usuario, permite analizar PDF con información sensible (contratos, informes médicos, expedientes) sin subirlos a ningún servicio.
- Aplicaciones web de un solo uso sin backend de inferencia: el modelo se descarga una vez (unos 68,7 MB) y se cachea en el navegador, lo que elimina la necesidad de mantener infraestructura de GPU o servidores de inferencia para esta tarea.
- Preprocesado de PDF para pipelines de extracción: las cajas de layout sirven como entrada a etapas posteriores de OCR o extracción de tablas, delimitando las regiones que deben procesarse.
- Herramientas de auditoría de accesibilidad documental: integración en utilidades que revisan si un PDF tiene estructura de etiquetas coherente con su contenido visual.
- Prototipado y demos educativas de análisis de layout: al ser un paquete autocontenido con runtime incluido, sirve para demostrar detección de maquetación en el navegador sin instalación de dependencias nativas.
- Reutilización en otras aplicaciones web: la model card autoriza explícitamente el uso de los ficheros por terceros bajo las licencias indicadas, para quien quiera replicar el mismo flujo de análisis de layout en su propia página.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, latencia ni throughput, y remite al informe arXiv 2509.11720 para la evaluación del modelo original.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU mediante WebAssembly, sin GPU.
- GPU recomendadas: ninguna; el motor Wasm es de un solo hilo y no requiere aceleración gráfica.
- Cabe en cualquier equipo con un navegador moderno compatible con WebAssembly SIMD; el modelo ocupa unos 68,7 MB en disco o caché del navegador.
- Opciones de despliegue: ONNX Runtime Web 1.30.0 en navegador (incluido en el repositorio); para uso fuera del navegador, el proyecto Docling ofrece el modelo original y su propio runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cynthiateeters/picturescribe-pdf-layout` (este) | ONNX + Wasm | int8 | Navegador, CPU | Apache-2.0 + MIT | Hugging Face |
| `docling-project/docling-layout-heron` | PyTorch | sin cuantizar | Servidor o local | Apache-2.0 | Hugging Face |
| Export de `docling.rs` (`models-v1-134f671011ec`) | ONNX | int8 | Runtime nativo | MIT (proyecto) | Release de GitHub |

La comparación se limita al mismo modelo en distintos formatos, ya que la información disponible no incluye otros detectores de layout con datos verificables. No se dispone de métricas de rendimiento para comparar.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con benchmarks como MMLU o HumanEval.
- La model card no ofrece métricas de precisión ni garantiza el comportamiento sobre documentos concretos; no hay evaluación publicada en este repositorio.
- Es una copia redistribuida de trabajo ajeno; no es una página oficial de Docling, docling.rs, Microsoft ni ONNX Runtime, y ninguna de esas entidades la ha revisado ni respaldado.
- La licencia del modelo es Apache-2.0 y la del runtime MIT; conviene revisar `LICENSE.md`, `LICENSE-Apache-2.0.txt`, `LICENSE-MIT-onnxruntime.txt` y `THIRD_PARTY_NOTICES.txt` antes de uso comercial.
- El motor WebAssembly es de un solo hilo, lo que limita el rendimiento en comparación con ejecuciones nativas o con GPU.
- La información sobre sesgos, alucinación y limitaciones de idioma no está disponible; al ser una tarea visual, el idioma del texto no debería afectar a la detección de regiones, pero esto no se documenta explícitamente.
- La fecha de creación del repositorio (2026-12-12) y el contador de descargas (0) indican un artefacto reciente y sin validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cynthiateeters/picturescribe-pdf-layout
- Modelo base: https://huggingface.co/docling-project/docling-layout-heron
- Proyecto Docling: https://github.com/docling-project/docling
- Proyecto docling.rs: https://github.com/docling-project/docling.rs
- Informe arXiv: https://arxiv.org/abs/2509.11720
- ONNX Runtime: https://github.com/microsoft/onnxruntime
