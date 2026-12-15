# editrig/ai-effects

## Resumen

`editrig/ai-effects` es un repositorio de modelos ONNX publicado por Editrig (editrig.app) que agrupa tres efectos de imagen que la aplicación ejecuta en GPU mediante ONNX Runtime: eliminación de fondo con BiRefNet lite y reescalado con Swin2SR. No es un modelo entrenado por Editrig, sino un empaquetado de copias sin modificar de exports ONNX ya publicados en Hugging Face por terceros (onnx-community y Xenova).

El repositorio contiene tres ficheros: `birefnet-lite/model_fp16.onnx` (BiRefNet lite en fp16, 114,5 MB, licencia MIT), `swin2sr-lightweight-x2/model.onnx` (Swin2SR ×2 lightweight, 8,1 MB, Apache-2.0) y `swin2sr-realworld-x4/model.onnx` (Swin2SR ×4 real-world, 52,8 MB, Apache-2.0). El tamaño total del repo es de 0,2 GB.

Su relevancia es logística más que algorítmica: sirve como referencia reproducible (con hashes SHA-256 documentados) de los artefactos exactos que consume una aplicación de edición de imagen, lo que facilita auditar procedencia y licencias en un pipeline de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet lite (segmentación de fondo) y Swin2SR (superresolución basada en Swin Transformer); exportados a ONNX |
| Parametros totales | No disponible (los pesos se distribuyen en tres ficheros ONNX; el repo pesa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de texto) |
| Tipos de cuantizacion | FP16 en `birefnet-lite/model_fp16.onnx`; precisión de los dos Swin2SR no disponible |
| Idiomas soportados | No disponible (no aplica; modelos de imagen) |
| Licencia | MIT y Apache-2.0 (agregada como `mit-and-apache-2.0`; BiRefNet lite MIT, Swin2SR Apache-2.0) |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica ningún modelo. Los tres artefactos son copias sin cambios de exports ONNX publicados previamente:

- **BiRefNet lite**: modelo de segmentación de primer plano/fondo de la familia BiRefNet (`ZhengPeng7/BiRefNet_lite`, MIT), exportado a ONNX en fp16 por `onnx-community`. Se usa para eliminación de fondo.
- **Swin2SR ×2 lightweight**: superresolución ×2 basada en Swin Transformer (`caidas/swin2SR-lightweight-x2-64`), exportada por `Xenova`.
- **Swin2SR ×4 real-world**: superresolución ×4 orientada a imágenes reales con reducción de ruido (`caidas/swin2SR-realworld-sr-x4-64-bsrgan-psnr`), exportada por `Xenova`.

No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni técnicas de ajuste (RLHF/DPO no aplican a estos modelos de visión). La innovación práctica del repo es la trazabilidad: la model card documenta origen exacto, commit de referencia, tamaño en bytes y SHA-256 de cada fichero.

## Capacidades

- Eliminación de fondo de imágenes mediante BiRefNet lite (segmentación de primer plano).
- Reescalado ×2 de imágenes con Swin2SR lightweight.
- Reescalado ×4 con reducción de ruido para imágenes del mundo real (Swin2SR real-world).
- Ejecución en GPU con ONNX Runtime dentro de la aplicación Editrig.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: son modelos exclusivamente de imagen.
- No se documentan modos especiales (thinking, visión multimodal, audio) ni function calling.

## Casos de uso

- **Eliminación de fondo en herramientas de edición**: BiRefNet lite genera una máscara de primer plano que permite recortar sujetos para composición, fondos transparentes o cambio de fondo en una app de edición.
- **Mejora de miniaturas y fotos de baja resolución**: Swin2SR ×2 lightweight (8,1 MB) es adecuado para reescalar imágenes en servidor o en cliente con bajo coste de memoria.
- **Restauración de fotos reales con ruido**: Swin2SR ×4 real-world está pensado para imágenes capturadas con cámaras reales, aplicando superresolución y denoising en un solo paso.
- **Pipeline de preprocesado para visión por computador**: usar el ×2 o ×4 antes de un modelo de detección o clasificación para mejorar la resolución de entrada en imágenes pequeñas.
- **Procesado local en GPU de escritorio**: al ser ONNX, los tres modelos pueden ejecutarse con ONNX Runtime en GPUs de consumo dentro de una aplicación de escritorio sin depender de servicios en la nube.
- **Auditoría de procedencia y licencias**: el repositorio sirve como fuente verificable (hashes SHA-256 y commits de origen) para equipos que necesitan justificar el origen de los pesos en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Como referencia por tamaño de fichero: BiRefNet lite fp16 (114,5 MB) y Swin2SR ×4 (52,8 MB) caben holgadamente en cualquier GPU con 2-4 GB de VRAM; Swin2SR ×2 (8,1 MB) es aún más ligero. La VRAM real depende de la resolución de entrada.
- **GPU recomendadas**: no se especifican. Por tamaño, cualquier GPU con soporte ONNX Runtime (CUDA o DirectML) es suficiente; Editrig indica ejecución en GPU con ONNX Runtime.
- **GPU de consumo**: sí, cabe en GPUs de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) dado el reducido tamaño de los pesos.
- **Opciones de despliegue**: ONNX Runtime (GPU), con soporte potencial en otros runtimes compatibles con ONNX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (no aplican a modelos de visión).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `editrig/ai-effects` (este repo) | Paquete ONNX: BiRefNet lite + Swin2SR ×2/×4 | 0,2 GB total | MIT + Apache-2.0 | Hugging Face |
| `onnx-community/BiRefNet_lite-ONNX` | Eliminación de fondo ONNX | ~114 MB (fp16) | MIT | Hugging Face |
| `Xenova/swin2SR-lightweight-x2-64` | Superresolución ×2 ONNX | ~8 MB | Apache-2.0 (pesos originales) | Hugging Face |
| `Xenova/swin2SR-realworld-sr-x4-64-bsrgan-psnr` | Superresolución ×4 ONNX | ~53 MB | Apache-2.0 (pesos originales) | Hugging Face |

La diferencia respecto a los repositorios originales es únicamente de empaquetado y trazabilidad: este repo agrupa los tres artefactos con hashes y licencias documentadas.

## Limitaciones y advertencias

- No es un modelo propio de Editrig: son copias sin modificar de exports de terceros; los méritos y limitaciones corresponden a BiRefNet y Swin2SR originales.
- Licencias mixtas: BiRefNet lite es MIT y los Swin2SR son Apache-2.0. Los repositorios de Xenova no declaran licencia propia; se aplica la de los pesos originales (Apache-2.0). Verificar antes de uso comercial.
- No hay información sobre sesgos, tasas de alucinación (no aplica) ni rendimiento cuantitativo.
- Los modelos de superresolución pueden generar artefactos o detalles inventados en imágenes muy degradadas; conviene validar en el caso de uso concreto.
- La precisión de los Swin2SR no está documentada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso.
- No se documentan idiomas ni capacidades de texto: no debe usarse como modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/editrig/ai-effects
- Origen BiRefNet lite ONNX: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- Origen Swin2SR ×2 lightweight: https://huggingface.co/Xenova/swin2SR-lightweight-x2-64
- Origen Swin2SR ×4 real-world: https://huggingface.co/Xenova/swin2SR-realworld-sr-x4-64-bsrgan-psnr
- Repositorio Swin2SR original: https://github.com/mv-lab/swin2sr
- Aplicación Editrig: https://editrig.app
