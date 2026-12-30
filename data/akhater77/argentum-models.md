# akhater77/argentum-models

## Resumen

`akhater77/argentum-models` no es un modelo entrenado por su autor, sino un repositorio espejo que almacena copias byte a byte de los modelos ONNX y de las librerías de ONNX Runtime que descarga Argentum, un editor de fotografía RAW de código abierto. Su función es garantizar la disponibilidad de esos ficheros si los hosts originales desaparecen, y existe un segundo conjunto publicado como releases del repositorio `akhater/argentum-models` en GitHub.

El repositorio, de 2,0 GB y actualizado el 30 de diciembre de 2026, agrupa una colección heterogénea de modelos de visión por computador: segmentación de imágenes (Segment Anything ViT-B y EfficientSAM3), detección de cielo (SkySeg-U²-Net), estimación de profundidad y normales (Depth Anything V2 Small, MoGe-2 ViT-S con normales), inpainting (LaMa), reducción de ruido (NIND denoiser UtNet), landmarks faciales y segmentación de selfies (MediaPipe) y superresolución (RealESRGAN x2plus), además del tokenizador CLIP.

Su relevancia es operativa más que de investigación: para desarrolladores que integran un pipeline de edición fotográfica local con ONNX Runtime, permite auditar versiones exactas mediante SHA-256 y evitar roturas por enlaces caídos. No es un modelo de lenguaje ni un modelo multimodal de propósito general, y no hay información sobre arquitecturas transformer generativas en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección de modelos ONNX independientes: ViT (SAM, EfficientSAM3, Depth Anything V2, MoGe-2), U²-Net (segmentación), redes de inpainting (LaMa) y UtNet (denoising); arquitecturas detalladas no disponibles por fichero |
| Parametros totales | No disponible por fichero; el repositorio completo ocupa 2,0 GB y contiene ficheros ONNX de entre 49 KB y ~176 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de visión, sin contexto textual) |
| Tipos de cuantizacion | Exportaciones ONNX; algunos ficheros en fp16 (p. ej. `lama_fp16.onnx`), sin tabla completa de precisiones disponible |
| Idiomas soportados | No disponible; el tokenizador CLIP incluido está pensado para prompts en inglés |
| Licencia | Por fichero (`license: other`, `license_name: per-file`), sin licencia única para el repositorio; incluye Apache-2.0, MIT, AGPL-3.0, SAM Licence y CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (mayoría), más un `.bin` de prompt facial y `clip_tokenizer.json` |

## Arquitectura y entrenamiento

El repositorio no incluye entrenamiento propio: cada fichero es la exportación ONNX original de su modelo fuente, con el mismo SHA-256 indicado por el autor en la tabla de la model card. Las arquitecturas subyacentes son las de los modelos originales: Segment Anything ViT-B (encoder y decoder separados), EfficientSAM3 (encoder de imagen, decoder y encoder de texto, destilado de SAM 3), U²-Net, SkySeg U²-Net, Depth Anything V2 Small, MoGe-2 ViT-S con normales, LaMa en fp16, NIND denoiser UtNet, dos modelos de MediaPipe (landmarks faciales y selfie multiclass) y RealESRGAN x2plus.

No se publican detalles de datasets, número de tokens, composición de entrenamiento ni procesos de ajuste, al tratarse de un espejo. La innovación técnica relevante es la separación encoder/decoder de los modelos SAM y EfficientSAM3, que permite reutilizar el encoder de imagen y ejecutar distintos prompts (punto, caja, texto o el prompt facial almacenado en `efficientsam3_face_prompt.bin`) en coste reducido.

## Capacidades

- Segmentación de imágenes por prompt: ViT-B de SAM y EfficientSAM3 con encoder de texto, útiles para máscaras interactivas y selección de objetos.
- Segmentación de cielo específica mediante SkySeg-U²-Net.
- Segmentación de personas y selfies con MediaPipe selfie multiclass.
- Detección de landmarks faciales con MediaPipe.
- Estimación de profundidad monocular con Depth Anything V2 Small.
- Estimación de geometría con normales mediante MoGe-2 ViT-S.
- Inpainting de regiones con LaMa en fp16.
- Reducción de ruido de imágenes RAW con el denoiser NIND UtNet.
- Superresolución x2 con RealESRGAN x2plus.
- Tokenización de texto para los componentes promptables mediante `clip_tokenizer.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Edición fotográfica RAW local: Argentum descarga estos ONNX para ejecutar segmentación, denoising e inpainting sin salir del equipo; el espejo garantiza que la app siga funcionando aunque los enlaces originales de RapidRAW-Models desaparezcan.
- Generación de máscaras interactivas en editores de imagen: usando `sam_vit_b_01ec64_encoder.onnx` y `sam_vit_b_01ec64_decoder.onnx` se obtiene segmentación por punto o caja con un único encoder reutilizable.
- Segmentación por texto: `efficientsam3_ev_m_text_encoder.onnx` junto con encoder y decoder permite seleccionar objetos describiéndolos en lenguaje natural, adecuado para flujos de recorte semi-automáticos.
- Reemplazo de cielo: SkySeg-U²-Net genera la máscara del cielo y LaMa rellena la zona tras sustituirlo, un pipeline típico en edición paisajística.
- Control de profundidad para desenfoque selectivo: Depth Anything V2 Small produce el mapa de profundidad usado para simular bokeh o enfoque selectivo en post-proceso.
- Limpieza y restauración: NIND denoise sobre RAW y LaMa para eliminar objetos; RealESRGAN x2plus para reescalar recortes antes de exportar.
- Anonimización o procesado de retratos: MediaPipe face landmarks y selfie multiclass permiten detectar y segmentar rostros y personas para aplicar retoques o desenfocar áreas concretas.
- Auditoría de cadena de suministro: los SHA-256 por fichero permiten verificar que los binarios descargados por un editor no han sido alterados, un requisito para distribución empaquetada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia, los ficheros ONNX más grandes rondan 100–176 MB, por lo que la inferencia individual cabe holgadamente en tarjetas gráficas de consumo.
- El conjunto completo en disco ocupa 2,0 GB; en memoria solo se cargan los modelos en uso.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML) o incluso CPU para los modelos más pequeños; no hay benchmarks oficiales de latencia ni throughput.
- Despliegue: ONNX Runtime (DirectML, CUDA, CoreML, CPU) y sus bindings; no está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Compatible con `onnxruntime` en Windows, macOS y Linux, tal como espera Argentum.

## Comparativa con modelos similares

| Repositorio | Contenido | Formato | Licencia | Notas |
|---|---|---|---|---|
| `akhater77/argentum-models` | Espejo de modelos ONNX y runtime para Argentum (2,0 GB) | ONNX + JSON | Por fichero | Copias byte a byte, con SHA-256 por fichero |
| `CyberTimon/RapidRAW-Models` | Conjunto original usado por RapidRAW | ONNX | Por fichero | Fuente declarada de la mayoría de ficheros |
| `akhater/argentum-models` (GitHub) | Segundo conjunto en releases | Varios | Por fichero | Redundancia del espejo |

No se dispone de comparativas de rendimiento entre este repositorio y otros, ya que no publica benchmarks propios.

## Limitaciones y advertencias

- No es un modelo único: contiene modelos de distintas fuentes con licencias distintas (Apache-2.0, MIT, AGPL-3.0, SAM Licence, CC BY-NC-SA 4.0). Hay que revisar la licencia de cada fichero antes de distribución comercial.
- `moge-2-vits-normal-onnx.onnx` está bajo CC BY-NC-SA 4.0, por lo que su uso es solo no comercial; el código asociado es MIT.
- `nind_denoise_utnet_684.onnx` proviene de un proyecto GPL-3.0 y sus pesos no tienen licencia propia publicada.
- `efficientsam3_face_prompt.bin` es un fichero de RapidRAW bajo AGPL-3.0 y SAM Licence.
- El tokenizador CLIP solo es funcional para prompts en inglés.
- Al ser un espejo sin entrenamiento propio, no hay garantías de actualización ni de soporte; la model card indica que los ficheros son copias sin cambios y remite a los proyectos originales para documentación y uso.
- Riesgo de alucinación no aplica (modelos de visión), pero sí el riesgo habitual de segmentación imperfecta en escenas complejas; no hay datos publicados de precisión en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akhater77/argentum-models
- Argentum (editor RAW): https://github.com/akhater/Argentum
- Releases del espejo: https://github.com/akhater/argentum-models
- RapidRAW-Models (fuente): https://huggingface.co/CyberTimon/RapidRAW-Models
- RapidRAW: https://github.com/CyberTimon/RapidRAW
- Segment Anything: https://github.com/facebookresearch/segment-anything
- U-2-Net: https://github.com/xuebinqin/U-2-Net
- Sky-Segmentation-and-Post-processing: https://github.com/xiongzhu666/Sky-Segmentation-and-Post-processing
- Depth-Anything-V2: https://github.com/DepthAnything/Depth-Anything-V2
- MoGe: https://github.com/microsoft/MoGe
- MoGe-2 ViT-S con normales: https://huggingface.co/Ruicheng/moge-2-vits-normal
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- LaMa: https://github.com/advimman/lama
- nind-denoise: https://github.com/trougnouf/nind-denoise
- EfficientSAM3: https://github.com/SimonZeng7108/efficientsam3
- MediaPipe: https://github.com/google-ai-edge/mediapipe
