# exalandru/DRCT-L-4xNomos2-Quantum-MLX

## Resumen

DRCT-L 4xNomos2 Quantum MLX es una conversión a float16 y formato MLX del modelo de superresolución de imagen 4xNomos2_hq_drct-l, desarrollado originalmente por Philip Hofmann (Phips). El modelo original emplea la arquitectura DRCT-L (Dense Residual Convolutional Transformer), presentada en el workshop CVPR 2024 por Hsu, Lee y Chou, y está entrenado sobre el conjunto de datos nomosv2 para realizar un aumento de escala 4x de fotografías. Este repositorio no es un lanzamiento oficial del autor original: se trata de una conversión de los pesos de float32 a float16 para su uso en Apple Silicon mediante MLX, dentro de la suite Quantum.

El modelo resuelve el problema de la superresolución fotográfica: toma una imagen de baja resolución y genera una versión de resolución cuatro veces mayor (por ejemplo, 256x256 pasan a 1024x1024) con reconstrucción de detalle. Es relevante para desarrolladores que trabajan en ecosistema Apple y necesitan un upscaler de calidad integrado en flujos de procesamiento de imagen locales, sin depender de PyTorch ni de CUDA. El repositorio ocupa 0,1 GB y los pesos en float16 pesan aproximadamente 113,5 MB.

La ficha se centra en este artefacto MLX concreto, no en el modelo original de Phips, del que solo se heredan los pesos y la licencia. No hay información publicada sobre idiomas (no aplica, es un modelo de imagen), benchmarks de calidad ni evaluación cuantitativa del resultado de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DRCT-L (Dense Residual Convolutional Transformer) |
| Parametros totales | no disponible (pesos float16 de 113,5 MB; el original float32 pesa 242,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no cuantizado; conversión de float32 a float16 |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16) + manifiesto JSON de Quantum Suite |

## Arquitectura y entrenamiento

La arquitectura subyacente es DRCT-L, un transformer convolucional denso con conexiones residuales diseñado para superresolución de imagen y descrito en el artículo "DRCT: Saving Image Super-Resolution Away from Information Bottleneck" (CVPR Workshops 2024). El modelo original fue entrenado por Philip Hofmann sobre el conjunto de datos nomosv2 con un factor de escala 4x. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición exacta del dataset, ni si hubo etapas de ajuste fino adicionales.

La conversión realizada en este repositorio es puramente de precisión: cada tensor se ha casteado de float32 a float16 mediante la herramienta `qiu-engine --convert drct` (commit `c94e1959e316cb29addc1a4f876ebe145a83d5ce`), sin cambiar nombres ni formas de tensor, y sin reentrenamiento, fine-tuning ni merging. La conversión es determinista: repetirla produce un archivo byte a byte idéntico, con SHA-256 `721215dd7cd7d47e39bb3123792fed8deb2e232476df73b254711f1ca381f410`. Se añadió un manifiesto `qiu-model.json` con tamaños y hashes del archivo convertido y del original.

## Capacidades

- Superresolución de imagen 4x: amplía imágenes de baja resolución a cuatro veces su tamaño (por ejemplo, 256x256 a 1024x1024).
- Reconstrucción de detalle fotográfico: genera una salida finita y distinta de un simple reescalado bicúbico, según la validación del autor de la conversión.
- Procesamiento imagen a imagen (pipeline `image-to-image`).
- Ejecución en Apple Silicon mediante MLX, con memoria unificada.
- Integración en la Quantum Suite a través del almacén compartido de modelos (`qiu-engine`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la propia imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo amplía imágenes 4x reconstruyendo detalle, útil para digitalizar archivos familiares o históricos en equipos Apple sin GPU dedicada.
- Mejora de miniaturas y assets web: generar versiones de alta resolución de imágenes pequeñas para catálogos, tiendas o galerías, ejecutando el modelo localmente en un Mac.
- Preprocesado para pipelines de visión por computador: aumentar la resolución de imágenes de entrada antes de tareas de detección o segmentación que se benefician de más detalle.
- Ampliación de capturas y renders en flujos creativos: subir resolución de bocetos o renders de baja calidad en herramientas de diseño que corren sobre Apple Silicon.
- Procesamiento por lotes en local: al ocupar solo ~1,2 GB de pico para una salida de 1024x1024 y requerir 4 GB de memoria unificada recomendada, permite procesar lotes de imágenes en un Mac sin depender de la nube.
- Integración en aplicaciones macOS/iOS mediante MLX: desarrolladores que ya usan la Quantum Suite pueden incorporar el upscaler a su app sin cambiar de framework ni convertir pesos a PyTorch.
- Prototipado e investigación en superresolución: servir como referencia float16 de DRCT-L para experimentos de comparación de precisión en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validación funcional: una recorte de foto de 256x256 ampliado 4x a través de `qiu-engine`, con salida 1024x1024 finita y distinta de un reescalado bicúbico. No se publica ninguna evaluación de calidad (PSNR, SSIM, LPIPS) de esta conversión.

## Requisitos de hardware

- Memoria unificada recomendada: 4 GB.
- Pico de memoria medido: aproximadamente 1,2 GB para una salida de 1024x1024.
- Hardware objetivo: Apple Silicon (MLX); no se especifican modelos concretos de chip (M1, M2, M3, M4) en la información disponible.
- Cabe en cualquier Mac con Apple Silicon y al menos 4 GB de memoria unificada disponible; no requiere GPU dedicada.
- Despliegue: a través de Quantum Image Upscaler y el motor `qiu-engine` de la Quantum Suite. No es compatible directamente con PyTorch/neosr; para esos entornos debe usarse el modelo original `Phips/4xNomos2_hq_drct-l`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Escala | Formato | Licencia | Entorno |
|---|---|---|---|---|---|
| DRCT-L 4xNomos2 Quantum MLX (este) | ~113,5 MB float16 | 4x | safetensors MLX | CC BY 4.0 | Apple Silicon (MLX) |
| Phips/4xNomos2_hq_drct-l (original) | ~242,5 MB float32 | 4x | safetensors | CC BY 4.0 | PyTorch / neosr |
| DRCT (implementación de referencia) | no disponible | 4x (configurable) | PyTorch | no disponible | PyTorch / CUDA |

La comparación se limita al ecosistema de ejecución y la precisión, ya que no hay datos de calidad publicados para ninguno de los tres en la información disponible. El original en float32 es la referencia de fidelidad; esta conversión prioriza compatibilidad con Apple Silicon y menor huella de memoria.

## Limitaciones y advertencias

- No es un lanzamiento oficial del autor original; los pesos se han convertido sin su supervisión directa.
- La conversión a float16 puede introducir pequeñas diferencias numéricas respecto al original float32; no se ha publicado una evaluación de calidad que lo cuantifique.
- No es compatible con PyTorch ni neosr; requiere el motor `qiu-engine` de la Quantum Suite.
- Solo funciona en Apple Silicon; no hay soporte para CUDA ni otras plataformas.
- El modelo es específico para superresolución 4x; no realiza otras tareas de visión ni de texto.
- Riesgo de artefactos o alucinación de detalle en imágenes con mucho ruido, texto pequeño o patrones repetitivos, inherente a los modelos de superresolución; no documentado específicamente para esta conversión.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a Philip Hofmann (Phips) y mención de los cambios realizados (cast a float16). La model card original declara "CC-BY-0.4" en el cuerpo y `cc-by-4.0` en metadatos; este repositorio adopta CC BY 4.0.
- Sin benchmarks de calidad publicados; no se recomienda su adopción en producción sin una validación propia sobre el dominio de imágenes objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/DRCT-L-4xNomos2-Quantum-MLX
- Modelo original: https://huggingface.co/Phips/4xNomos2_hq_drct-l/tree/b2a537e13edc4c1108506df04ee0807ffc927d74
- Repositorio de modelos de Phips: https://github.com/Phhofm/models/releases/tag/4xNomos2_hq_drct-l
- Arquitectura DRCT: https://github.com/ming053l/DRCT
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Artículo DRCT (CVPR Workshops 2024): Hsu, Lee y Chou, "DRCT: Saving Image Super-Resolution Away from Information Bottleneck", páginas 6133-6142.
