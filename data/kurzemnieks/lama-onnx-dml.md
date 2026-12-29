# kurzemnieks/lama-onnx-dml

## Resumen

LaMa (ONNX) for DirectML es una exportación a ONNX del modelo LaMa (Large Mask Inpainting) de WACV 2022, adaptada específicamente para ejecutarse sobre DirectML en cualquier GPU compatible con DirectX 12 en Windows. El modelo realiza inpainting de imágenes: rellena regiones enmascaradas de una imagen con contenido plausible generado por la red neuronal.

La exportación la ha realizado el usuario kurzemnieks dentro del proyecto ReComp, un compositor de código abierto que descarga este archivo por su SHA-256 para alimentar sus nodos Inpaint y Extend. El archivo ONNX ocupa 208.992.160 bytes (aproximadamente 0,2 GB) en float32, con opset 17, y mantiene los pesos originales sin modificar.

Es relevante para desarrolladores que necesiten inpainting de imágenes en Windows sin depender de CUDA ni de PyTorch en tiempo de ejecución: al estar exportado a ONNX y funcionar con DirectML, puede integrarse en aplicaciones nativas o pipelines DirectX 12 con cualquier GPU moderna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LaMa (Large Mask Inpainting con convoluciones de Fourier), red neuronal convolucional para inpainting |
| Parametros totales | no disponible (el archivo ONNX en float32 ocupa 208.992.160 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada fija 512x512) |
| Tipos de cuantizacion | float32 (unico formato incluido en el repo) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, opset 17, batch fijo a 1 |

## Arquitectura y entrenamiento

LaMa emplea una arquitectura de inpainting basada en convoluciones de Fourier (Fast Fourier Convolutions), diseñada para ser robusta frente a resoluciones variables y máscaras grandes. El modelo original fue publicado en el artículo "Resolution-robust Large Mask Inpainting with Fourier Convolutions" (WACV 2022) por Suvorov et al., con código y pesos en el repositorio advimman/lama bajo licencia Apache 2.0.

Esta exportación parte del archivo `Carve/LaMa-ONNX` (commit `c3c0c9e468934d62e79c329e35d82dd09ff8c444`, archivo `lama_fp32.onnx`) y aplica modificaciones para compatibilidad con DirectML: el batch se fija a 1 para convertir tamaños y matrices de Fourier en constantes, los productos matriciales de cinco dimensiones (no soportados por DirectML) se reescriben con cuatro, y las operaciones Einsum se traducen a MatMul. Según el autor, sobre tres imágenes de prueba la diferencia respecto al archivo original en CPU es inferior a 0,013 sobre 255. Los pesos no se han modificado.

## Capacidades

- Inpainting de imágenes: rellena regiones enmascaradas con contenido generado.
- Extensión de imagen (outpainting) mediante el nodo Extend de ReComp, usando la misma red.
- Entrada fija de 512x512 píxeles en RGB, sRGB, valores 0 a 1.
- Máscara binaria de 1 canal a 512x512 (1 donde se rellena, 0 en el resto).
- Salida de 512x512 RGB con valores 0 a 255.
- Ejecución en cualquier GPU DirectX 12 mediante DirectML en Windows.
- No dispone de tool calling, razonamiento multilingüe ni capacidades de texto.

## Casos de uso

- Edición de fotos en escritorio Windows: eliminar objetos no deseados marcando una máscara sobre ellos y ejecutando el modelo con DirectML, sin instalar CUDA ni PyTorch.
- Composición en tiempo real dentro de ReComp: los nodos Inpaint y Extend lo cargan por hash SHA-256 y lo aplican sobre capas enmascaradas del flujo de composición.
- Restauración de imágenes dañadas: cubrir zonas con arañazos, marcas de agua o artefactos y regenerar el contenido subyacente en un pipeline por lotes.
- Extensión de lienzo (outpainting): ampliar los bordes de una imagen creando una máscara en las zonas nuevas y dejando que la red complete la continuación.
- Prototipado de herramientas de retoque en aplicaciones DirectX 12: integrar el ONNX en un motor nativo C++/C# mediante ONNX Runtime con el execution provider de DirectML.
- Pipeline de preprocesado en producción gráfica: rellenar huecos en texturas o sprites antes de empaquetarlos, ejecutando la inferencia en cualquier GPU Windows sin CUDA.
- Automatización de eliminación de fondo residual: una vez obtenida una máscara aproximada, refinar bordes y rellenar zonas mal segmentadas con inpainting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente indica que, sobre tres imágenes de prueba, la salida difiere menos de 0,013 (escala 0-255) respecto al ONNX original en CPU.

## Requisitos de hardware

- VRAM estimada: el archivo float32 ocupa unos 209 MB; la inferencia a 512x512 requirió memoria adicional según el runtime, no documentada. Se puede ejecutar con menos de 1 GB de VRAM en la práctica, aunque el dato no está publicado.
- GPU recomendadas: cualquier GPU con soporte DirectX 12 en Windows (NVIDIA GTX/RTX, AMD Radeon, Intel Arc o integradas Iris Xe). El modelo no depende de CUDA.
- Compatibilidad en GPU de consumo: sí, cabe en GPU consumer Windows con DirectML; también puede ejecutarse en CPU mediante ONNX Runtime con el execution provider estándar.
- Opciones de despliegue: ONNX Runtime con el execution provider DirectML (objetivo principal), ONNX Runtime CPU, o como archivo cargado por ReComp mediante su SHA-256.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kurzemnieks/lama-onnx-dml | no disponible (209 MB ONNX fp32) | 512x512 fija | no aplica | Apache 2.0 | Hugging Face, ONNX |
| Carve/LaMa-ONNX | no disponible | 512x512 variable | no aplica | Apache 2.0 | Hugging Face, ONNX |
| LaMa original (advimman/lama) | no disponible | resolución variable | no aplica | Apache 2.0 | GitHub, PyTorch |
| MAT (Mask-Aware Transformer) | no disponible | 512x512 | no aplica | no disponible | GitHub, PyTorch |

La principal diferencia de esta exportación respecto a las anteriores es la compatibilidad con DirectML en Windows y el batch fijo a 1; el resto de pesos y comportamiento es equivalente al archivo fuente de Carve/LaMa-ONNX.

## Limitaciones y advertencias

- Resolución fija de 512x512 y batch fijo a 1: no admite entradas de otro tamaño ni procesamiento en lote sin redimensionar o ejecutar por separado.
- Solo dispone de versión float32; no se ofrece cuantización int8 ni fp16 en el repositorio.
- Es una exportación de terceros: los autores originales de LaMa no respaldan este archivo, según la propia model card.
- El modelo está diseñado para inpainting de imágenes; no tiene capacidades de texto, visión general ni multilingües, por lo que no debe evaluarse con benchmarks de lenguaje.
- Riesgo de contenido alucinado en las zonas rellenadas: la red inventa contenido plausible que puede no corresponder con la escena original.
- La licencia Apache 2.0 proviene del proyecto original; conviene conservar el archivo LICENSE incluido y atribuir a los autores originales en usos derivados.
- Solo se prueba explícitamente sobre Windows con DirectX 12; su comportamiento en otros entornos depende del runtime ONNX utilizado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kurzemnieks/lama-onnx-dml
- Proyecto ReComp: https://github.com/kurzemnieks/recomp
- Código y pesos originales de LaMa: https://github.com/advimman/lama
- Exportación ONNX de partida: https://huggingface.co/Carve/LaMa-ONNX
- Artículo: "Resolution-robust Large Mask Inpainting with Fourier Convolutions", WACV 2022 (no se incluye enlace directo en la información disponible)
