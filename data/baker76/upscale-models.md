# baker76/upscale-models

## Resumen

`baker76/upscale-models` es un repositorio de modelos de superresolucion de imagen convertidos a formato ONNX, no un modelo entrenado por su autor. Reune 24 modelos de escalado de imagen (factores x2, x4 y x8) mas un modelo de video (`BasicVSR_x4`), todos procedentes de pesos originales de terceros (Real-ESRGAN, Swin2SR, SwinIR, APISR, AnimeSharp, MewZoom, BSRGAN, UltraSharp, entre otros) y convertidos mediante el script `python/export_onnx.py` del proyecto `upscale`.

El objetivo es ofrecer un formato unico y homogeneo (mismo opset, mismos nombres de entrada/salida, dimensiones H y W dinamicas) para que tres herramientas del ecosistema del autor —la CLI `upscale`, la app de escritorio Upscale Agent y la web UpsizerAI— descarguen los modelos bajo demanda sin intervencion manual. La mayoria se distribuye en dos precisiones (float32 y float16) y algunos en int8, con fidelidad visual equivalente a float32 dentro de uno o dos niveles de 8 bits.

Su relevancia es de infraestructura: no aporta avances de investigacion, sino una capa de empaquetado ONNX portable y consistente para superresolucion, con un caso especialmente interesante en video (BasicVSR troceado en tres grafos con estado oculto gestionado por el llamador para mantener memoria constante). El repo ocupa 2,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: RRDBNet, RRDBNet-6B, ESRGAN, RealPLKSR, MoSR, GRL, Swin2SR, SwinIR-M, SRVGGNetCompact, RGT, MewZoom TrunkNet, MewZoom U-Net, BasicVSR |
| Parametros totales | No disponible de forma agregada; por modelo, el rango de tamano de fichero va de 5,0 MB (`RealESR_General_x4`, fp32) a 517,2 MB (`MewZoom_V1_UNet_x4`, fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen/video, no de texto) |
| Tipos de cuantizacion | float32 (`<name>.onnx`), float16 (`<name>_fp16.onnx`, entrada y salida en float32), int8 (`<name>_int8.onnx`, solo en `MewZoom_V1_x2` y `MewZoom_V1_UNet_x4`) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible en el repo; cada modelo hereda la licencia de sus pesos originales, y el autor advierte que algunos restringen el uso comercial |
| Formato de pesos | ONNX (opset y nombres de entrada/salida homogeneos; entrada `[1, 3, H, W]` float32 RGB en rango 0-1) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: todas las redes son conversiones a ONNX de pesos publicados por terceros. Las arquitecturas incluidas cubren varias familias clasicas de superresolucion: redes basadas en bloques residuales densos (RRDBNet, ESRGAN), transformers de ventana (Swin2SR, SwinIR-M), redes compactas (SRVGGNetCompact), y arquitecturas mas recientes como RealPLKSR, MoSR, GRL, RGT y MewZoom (TrunkNet y U-Net). Los factores de escala disponibles son x2, x4 y x8.

La conversion fija un opset comun y hace dinamicas las dimensiones de altura y anchura, de modo que una imagen puede procesarse completa o por teselas. En float16 se mantienen entrada y salida en float32 y la diferencia respecto a float32 queda dentro de un nivel de 8 bits; en int8 los pesos se convierten de vuelta a float32 durante la ejecucion, con un cuarto del tamano y diferencias de hasta dos niveles en la mayoria de imagenes. Para video, `BasicVSR_x4` se descompone en tres grafos —`flow` (flujo optico SPyNet), `backward` y `forward`— que se ejecutan fotograma a fotograma con el estado oculto gestionado por el llamador, lo que mantiene la memoria constante independientemente de la duracion y permite reiniciar el estado en los cortes de escena.

## Capacidades

- Superresolucion de imagen con factores x2, x4 y x8 segun el modelo elegido.
- Escalado de imagenes fotorrealistas, ilustracion y anime (variantes especificas AnimeSharp, RealESRGAN anime, APISR).
- Procesado por teselas o de imagen completa gracias a dimensiones dinamicas de altura y anchura.
- Superresolucion de video con coherencia temporal mediante BasicVSR (solo float32; float16 presenta errores graves en WebGPU).
- Inferencia portable via ONNX Runtime en CPU, GPU o aceleradores compatibles.
- Ejecucion en tres precisiones (float32, float16, int8) con degradacion visual acotada.
- Integracion directa mediante URL de descarga bajo demanda desde las herramientas del autor.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Restauracion de fotografia antigua o de baja resolucion: aplicar `RealESRGAN_x4plus` o `RealWebPhoto_RGT_x4` sobre escaneos para recuperar detalle antes de impresion o archivo, con la variante fp16 para reducir el peso del despliegue.
- Escalado de ilustracion y anime en pipelines editoriales: `AnimeSharpV2` (ESRGAN, MoSR o RealPLKSR segun el nivel de suavizado deseado) o `APISR_GRL_x4` ofrecen variantes "soft" y "sharp" para ajustar el resultado al estilo grafico.
- Reescalado de video para archivo o streaming: `BasicVSR_x4` procesa fotogramas con estado temporal y memoria constante, adecuado para peliculas largas sin agotar VRAM; el reinicio en cortes de escena evita artefactos entre planos.
- Integracion en una CLI o servicio web de escalado: los modelos se descargan por URL directa (`resolve/main/<modelo>.onnx`) y comparten interfaz de entrada/salida, lo que simplifica el codigo de carga y el cambio de modelo.
- Procesado por lotes en CPU con ONNX Runtime: las variantes int8 de MewZoom reducen el peso a un cuarto y permiten servir peticiones en entornos sin GPU con perdida visual minima.
- Mejora previa a OCR o vision por computador: escalar capturas de baja resolucion con `RealESR_General_x4` (5,0 MB en fp32, muy ligero) antes de pasarlas a un pipeline de reconocimiento.
- Prototipado rapido en WebGPU o navegador: los ficheros fp16 y la interfaz ONNX estandar facilitan la ejecucion en cliente, salvo en BasicVSR, donde se desaconseja float16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta metricas objetivas (PSNR, SSIM, LPIPS) ni comparativas numericas; solo indica que fp16 queda dentro de un nivel de 8 bits respecto a float32 y que int8 queda dentro de dos niveles en la mayoria de imagenes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por tamano de fichero, los modelos van de 5 MB (`RealESR_General_x4`) a 517 MB (`MewZoom_V1_UNet_x4` en fp32), por lo que todos caben con holgura en cualquier GPU consumer; el consumo real dependera de la resolucion de entrada y del procesado por teselas.
- GPU recomendadas: no disponible. Al ser modelos ONNX pequenos, cualquier GPU con soporte ONNX Runtime (CUDA, DirectML, CoreML, WebGPU) es suficiente; no se requiere A100 ni H100.
- GPU consumer: si, cabe en cualquier GPU consumer moderna e incluso en CPU; los modelos x2/x4 de 70 MB o menos son especialmente ligeros.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), las herramientas del autor (`upscale` CLI, Upscale Agent, UpsizerAI) que descargan los ficheros bajo demanda, y cualquier runtime compatible con ONNX (por ejemplo, navegador via WebGPU). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a modelos de imagen.
- Latencia y throughput: no disponible. El unico dato de rendimiento es cualitativo: el modo video de BasicVSR mantiene la memoria constante independientemente de la duracion del video.

## Comparativa con modelos similares

| Modelo | Tipo | Escalas | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `baker76/upscale-models` | Paquete ONNX de 24 modelos de imagen + 1 de video | x2, x4, x8 | ONNX fp32/fp16/int8 | Heredada por modelo (algunas restringen uso comercial) | Hugging Face, 2,9 GB, 0 descargas |
| `xinntao/Real-ESRGAN` (original) | Modelos de superresolucion | x2, x4, x8 | PyTorch (.pth) | BSD-3-Clause (segun el proyecto original) | GitHub y Hugging Face |
| `ai-forever/Real-ESRGAN` | Modelos de superresolucion | x2, x4, x8 | PyTorch | No disponible en la informacion | Hugging Face |
| `mv-lab/swin2sr` | Superresolucion basada en transformer de ventana | x2, x4 | PyTorch | No disponible en la informacion | GitHub |

La ventaja diferencial del paquete es la uniformidad ONNX y la disponibilidad de variantes fp16/int8 listas para produccion; frente a los repositorios originales, pierde la posibilidad de reentrenar o ajustar en PyTorch y anade la incertidumbre de licencias heterogeneas.

## Limitaciones y advertencias

- El repositorio no entrena nada: es una conversion de pesos de terceros y no debe citarse como trabajo propio de `baker76`.
- Las licencias son heterogeneas y algunas restringen el uso comercial; el autor remite a la fuente original de cada modelo, por lo que es obligatorio verificar la licencia antes de un despliegue comercial.
- No hay datos de benchmarks ni de calidad objetiva; la afirmacion de equivalencia fp16/int8 es cualitativa.
- Los modelos x2 basados en RRDBNet requieren lados pares; los modelos de atencion por ventana y MewZoom tienen requisitos adicionales de dimension que la model card deja sin detallar.
- BasicVSR solo se publica en float32: float16 produce errores graves en WebGPU.
- Riesgo de artefactos propios de cada arquitectura original (sobresuavizado, alucinacion de texturas en anime o fotografia comprimida), no evaluado en el repositorio.
- No aplica a tareas de texto, razonamiento ni agentes; no tiene contexto ni soporte multilingue.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/upscale-models
- CLI `upscale`: https://github.com/benbaker76/upscale
- Upscale Agent (app de escritorio): https://github.com/benbaker76/UpscaleAgent
- UpsizerAI (app web): https://github.com/benbaker76/UpsizerAI
- Pesos originales APISR: https://huggingface.co/HikariDawn/APISR
- Pesos originales AnimeSharpV2: https://huggingface.co/Kim2091/AnimeSharpV2
- Pesos originales AnimeSharpV3: https://huggingface.co/Kim2091/AnimeSharpV3
- Pesos originales BSRGANx2: https://huggingface.co/kadirnar/BSRGANx2
- Pesos originales MewZoom-V1-2X: https://huggingface.co/andrewdalpino/MewZoom-V1-2X
- Pesos originales MewZoom-V1-4X-Unet: https://huggingface.co/andrewdalpino/MewZoom-V1-4X-Unet
- Real-ESRGAN (xinntao): https://github.com/xinntao/Real-ESRGAN
- Real-ESRGAN (ai-forever): https://huggingface.co/ai-forever/Real-ESRGAN
- 4xRealWebPhoto_RGT: https://huggingface.co/Phips/4xRealWebPhoto_RGT
- Swin2SR: https://github.com/mv-lab/swin2sr
- SwinIR: https://huggingface.co/mikestealth/SwinIR
- UltraSharp: https://huggingface.co/Kim2091/UltraSharp
- BasicVSR (OpenMMLab mmagic): https://github.com/open-mmlab/mmagic/tree/main/configs/basicvsr
