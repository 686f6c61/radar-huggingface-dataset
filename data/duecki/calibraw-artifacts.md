# Duecki/CalibRaw-Artifacts

## Resumen

CalibRaw-Artifacts es un repositorio espejo de artefactos (modelos ONNX y binarios de runtime) que el proyecto CalibRaw utiliza para fijar sus descargas a una revisión inmutable. No es un modelo entrenado por su mantenedor, sino una colección de checkpoints de terceros (BiRefNet, SAM 2.1, HQ-SAM 2, Depth Anything V2/V3, MoGe-2, Big-LaMa, FLUX.2 Klein 4B, Greycard, RawNIND, RF-DETR-Seg, Sapiens2, entre otros) empaquetados en `models/` junto a archivos de ONNX Runtime en `onnxruntime/`.

El repositorio resuelve un problema de reproducibilidad y procedencia: permite que CalibRaw (una aplicación de procesado fotográfico orientada a RAW) descargue siempre las mismas versiones de cada modelo, con hashes SHA-256 y trazabilidad documentada en `ARTIFACTS.md` y `SHA256SUMS.txt`. Ocupa 15,6 GB en total y se actualiza con regularidad (última actualización: 24 de diciembre de 2026).

Es relevante para desarrolladores que necesitan una fuente estable y auditable de modelos de visión por computador en formato ONNX portátil, con licencias heterogéneas y ejecución dependiente del proveedor (CPU, WebGPU, CUDA, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea de arquitecturas ONNX (U-Net, ViT, SAM/Hiera, DPT, UNet2, transformer de difusion en FLUX.2 Klein 4B, etc.) |
| Parametros totales | No disponible (varia por artefacto; p. ejemplo Sapiens2 0.4B, FLUX.2 Klein 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: modelos de vision) |
| Tipos de cuantizacion | FP32, FP16 y 8-bit segun el artefacto (no se distribuye GGUF ni INT4) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | other (multi-licencia: MIT, Apache-2.0, GPL-3.0/GPL-3.0-or-later y Sapiens2 License no open source) |
| Formato de pesos | ONNX (mayoria); .dtmodel en RawNIND; safetensors no disponible |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: agrega artefactos de terceros en formato ONNX, con exportaciones propias en algunos casos (HQ-SAM 2, CascadePSP, Depth Anything 3 Metric Large, Distill-Any-Depth). Cada artefacto corresponde a una tarea concreta: segmentación de sujeto (BiRefNet, U-Net), segmentación de cielo (SkySeg U2Net), segmentación por prompt (SAM 2.1 Hiera Tiny, HQ-SAM 2 Hiera Large), refinado de bordes (CascadePSP), profundidad (Depth Anything V2 Small, Depth Anything 3 Metric Large, Distill-Any-Depth Small), normales y cielo (MoGe-2 ViT-S/ViT-L), inpainting (Big-LaMa), eliminación de objetos con FLUX.2 Klein 4B + adaptador fal, denoising/demosaico RAW (Greycard v19/v20 y RawNIND 5.6.0), detección de personas (RF-DETR-Seg Medium) y segmentación corporal (Sapiens2 0.4B).

Destacan optimizaciones de exportación: Distill-Any-Depth y Sapiens2 usan atención por bloques de filas de consulta (aprox. 2 GiB en WebGPU frente a 6,3; aprox. 3,4 GiB frente a 4,5, respectivamente) y Depth Anything 3 Metric Large distribuye pesos en FP16 con atención por cabeza. Los ONNX Runtime oficiales se incluyen por sistema operativo y CPU.

## Capacidades

- Segmentacion de sujeto/fondo (BiRefNet en tres variantes) y de cielo (SkySeg U2Net).
- Segmentacion guiada por prompt con calidad Media y Alta (SAM 2.1 Hiera Tiny y HQ-SAM 2 Hiera Large).
- Refinado de mascaras por bordes de calidad Alta (CascadePSP, caras con lados multiplos de 48).
- Estimacion de profundidad monoculo y metrica (Depth Anything V2 Small, Depth Anything 3 Metric Large, Distill-Any-Depth Small) con entradas dinamicas.
- Estimacion de normales de superficie y cielo (MoGe-2 ViT-S y ViT-L).
- Inpainting de imagenes (Big-LaMa).
- Eliminacion de objetos asistida por difusion (FLUX.2 Klein 4B con adaptador fal, pesos 8-bit y VAE FP16).
- Denoising y demosaico de RAW con soporte Bayer y X-Trans (Greycard v19/v20; RawNIND 5.6.0 en Bayer y Linear Rec.2020 UtNet2).
- Deteccion de personas con mascaras (RF-DETR-Seg Medium) y segmentacion de partes del cuerpo (Sapiens2 0.4B).
- Ejecucion portable sobre ONNX Runtime en distintos proveedores (CPU, WebGPU, CUDA).

## Casos de uso

- Edicion fotografica RAW en escritorio: el pipeline puede aplicar denoising/demosaico con Greycard o RawNIND antes de la revelacion, manteniendo hashes fijos por version para garantizar resultados reproducibles.
- Recorte automatico de sujetos en herramientas de retoque: BiRefNet y SAM 2.1/HQ-SAM 2 permiten generar mascaras de sujeto o guiadas por prompt y refinarlas con CascadePSP.
- Efectos atmosfericos y sustitucion de cielo: SkySeg mas Depth Anything 3 Metric Large y MoGe-2 proporcionan mascara de cielo, profundidad metrica y normales para componer nubes o niebla con paralaje plausible.
- Eliminacion de objetos con IA generativa local: FLUX.2 Klein 4B con adaptador de eliminacion cubre el caso de "AI Remove" en escritorio con pesos 8-bit y VAE FP16, equilibrando calidad y VRAM.
- Segmentacion humana y enmascarado por partes: RF-DETR-Seg Medium detecta personas y Sapiens2 0.4B segmenta partes del cuerpo para retoque selectivo de piel, ropa o cabello.
- Prototipado multiplataforma con ONNX Runtime: al distribuir binarios oficiales por sistema operativo y CPU, un desarrollador puede ejecutar los mismos artefactos en Windows, macOS y Linux sin depender de frameworks pesados.
- Auditoria de cadena de suministro de modelos: `ARTIFACTS.md`, `SHA256SUMS.txt` y `licenses/README.md` permiten a un equipo de seguridad verificar procedencia, versiones y licencias antes de redistribuir binarios en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma agregada; los artefactos van desde 17 MB (decoder HQ-SAM 2) hasta 1,3 GB (MoGe-2 ViT-L) y varios GB para FLUX.2 Klein 4B.
- GPU recomendadas: no disponibles; el repositorio no detalla GPU concretas.
- Consumer GPU: los modelos pequenos (Depth Anything V2 Small 99 MB, Distill-Any-Depth 99-103 MB, SkySeg 176 MB) caben en GPUs consumer por VRAM; las cifras exactas no estan publicadas.
- Despliegue: ONNX Runtime (binarios oficiales incluidos por OS y CPU); el README menciona WebGPU como proveedor de ejecucion y compara consumo de memoria entre variantes de atencion por bloques.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CalibRaw-Artifacts (coleccion ONNX) | Mixto | No aplica | No disponible | Multi-licencia | Hugging Face, repo Git Duecki |
| Artefactos originales (BiRefNet, SAM 2.1, Depth Anything, etc.) | Por componente | No aplica | No disponible | MIT / Apache-2.0 / GPL / Sapiens2 | Hugging Face y repos upstream |
| ONNX Community exports | Por componente | No aplica | No disponible | Apache-2.0 tipica | Hugging Face / ONNX Model Zoo |

## Limitaciones y advertencias

- No es un modelo unico: es una coleccion de artefactos de terceros con licencias distintas y sin licencia unificada; redistribuir requiere revisar `licenses/README.md`.
- La licencia Sapiens2 no es open source y su uso esta restringido por sus propios terminos.
- Greycard y RawNIND usan GPL-3.0/GPL-3.0-or-later; integrarlos en productos propietarios puede tener implicaciones legales.
- Riesgo de alucinacion: no aplica a los modelos discriminativos; si aplica a FLUX.2 Klein 4B en tareas generativas, con riesgo de artefactos o contenido inesperado al eliminar objetos.
- Algunos artefactos tienen versiones "historicas" (p. ejemplo `briefnet/` mal escrito, `distill_any_depth_small_fp32.onnx`, `sapiens2-seg-0.4b-fp16-weights.onnx`) mantenidas por compatibilidad, no necesariamente las mas eficientes.
- Los nombres de directorio y ficheros se conservan por compatibilidad, lo que puede confundir a quien busque por nombre canonico.
- Sin contexto conversacional, idiomas ni soporte de tool calling: no es un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Duecki/CalibRaw-Artifacts
- Repositorio principal: https://git.dueckis.de/duecki/CalibRaw
- Mapa de licencias (referenciado): `licenses/README.md` dentro del repositorio
- Proyeccion de artefactos: `ARTIFACTS.md` dentro del repositorio
- Digests: `SHA256SUMS.txt` dentro del repositorio
