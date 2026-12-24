# baker76/upscale-models

## Resumen

`baker76/upscale-models` es un repositorio de modelos de superresolución de imágenes y vídeo en formato ONNX, publicado por el usuario de Hugging Face baker76 (organización detrás de la herramienta de línea de comandos `upscale`). No se trata de un único modelo, sino de una colección de 26 conversiones a ONNX de pesos de terceros —Real-ESRGAN, BSRGAN, Swin2SR, SwinIR, AnimeSharp, APISR, MewZoom, RGT y UltraSharp, entre otros— más una adaptación propia (`BasicVSR_Compressed_x4`) afinada para entradas H.264.

El problema que resuelve es de despliegue: los pesos originales están dispersos en distintos repositorios, con arquitecturas y convenciones de entrada/salida heterogéneas. Este repositorio normaliza todo a un mismo opset de ONNX, con nombres de entrada y salida idénticos y dimensiones de altura y anchura dinámicas, de modo que cualquier imagen puede procesarse entera o por teselas. La mayoría de los modelos se ofrecen en precisión float32 y float16 (y algunos en int8), lo que permite elegir entre huella de memoria y fidelidad de píxel.

Es relevante ahora porque cubre tareas de restauración y reescalado en producción (fotografía, anime, vídeo comprimido) con modelos pequeños —de 2,5 MB a 517 MB— que funcionan sin GPU de datacenter y se integran en aplicaciones de escritorio y web. El tamaño total del repositorio es de 3,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: RRDBNet, ESRGAN, RealPLKSR, MoSR, GRL, SRVGGNetCompact, SwinIR-M, Swin2SR, RGT, MewZoom TrunkNet/U-Net y BasicVSR (vídeo) |
| Parámetros totales | No disponible en número de parámetros; el rango de pesos por archivo va de 2,5 MB (`RealESR_General_x4` fp16) a 517,2 MB (`MewZoom_V1_UNet_x4` fp32) |
| Parámetros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de imagen y vídeo; altura y anchura dinámicas) |
| Tipos de cuantización | float32 (`<name>.onnx`), float16 (`<name>_fp16.onnx`, entrada y salida float32) e int8 (`<name>_int8.onnx`, disponibles solo en `MewZoom_V1_x2` y `MewZoom_V1_UNet_x4`) |
| Idiomas soportados | No disponible (no son modelos de lenguaje) |
| Licencia | No disponible para el repositorio en conjunto; cada conversión hereda la licencia de los pesos originales y algunas restringen el uso comercial |
| Formato de pesos | ONNX (opset y nombres de entrada/salida homogéneos en todas las conversiones) |

Escalas disponibles: x2, x4 y x8 según el modelo. Detalle por archivo:

| Modelo | Escala | fp32 | fp16 | int8 | Arquitectura |
|---|---|---|---|---|---|
| `APISR_GRL_x4` | x4 | 27,1 MB | 17,5 MB | - | GRL |
| `APISR_RRDB_x2` | x2 | 18,7 MB | 9,8 MB | - | RRDBNet-6B |
| `AnimeSharpV2_ESRGAN_Soft_x2` | x2 | 70,0 MB | 36,6 MB | - | ESRGAN |
| `AnimeSharpV2_MoSR_Sharp_x2` | x2 | 18,0 MB | 9,4 MB | - | MoSR |
| `AnimeSharpV2_MoSR_Soft_x2` | x2 | 18,0 MB | 9,4 MB | - | MoSR |
| `AnimeSharpV2_RPLKSR_Sharp_x2` | x2 | 30,8 MB | 16,1 MB | - | RealPLKSR |
| `AnimeSharpV2_RPLKSR_Soft_x2` | x2 | 30,8 MB | 16,1 MB | - | RealPLKSR |
| `AnimeSharpV3_x2` | x2 | 70,0 MB | 36,6 MB | - | ESRGAN |
| `BSRGAN_x2` | x2 | 69,7 MB | 36,4 MB | - | RRDBNet |
| `MewZoom_V1_x2` | x2 | 23,2 MB | 12,5 MB | 7,3 MB | MewZoom TrunkNet |
| `MewZoom_V1_UNet_x4` | x4 | 517,2 MB | 258,9 MB | 129,9 MB | MewZoom U-Net |
| `RealESRGAN_anime_x4` | x4 | 18,7 MB | 9,8 MB | - | RRDBNet-6B |
| `RealESRGAN_x2` | x2 | 70,0 MB | 36,6 MB | - | RRDBNet |
| `RealESRGAN_x4` | x4 | 69,9 MB | 36,5 MB | - | RRDBNet |
| `RealESRGAN_x4plus` | x4 | 69,9 MB | 36,5 MB | - | RRDBNet |
| `RealESRGAN_x8` | x8 | 70,0 MB | 36,6 MB | - | RRDBNet |
| `RealESR_General_x4` | x4 | 5,0 MB | 2,5 MB | - | SRVGGNetCompact |
| `RealWebPhoto_RGT_x4` | x4 | 92,3 MB | - | - | RGT |
| `Swin2SR_Classical_x2` | x2 | 72,4 MB | 40,0 MB | - | Swin2SR |
| `Swin2SR_Classical_x4` | x4 | 73,0 MB | 40,3 MB | - | Swin2SR |
| `Swin2SR_RealWorld_x4` | x4 | 72,3 MB | 39,9 MB | - | Swin2SR |
| `SwinIR_BSRGAN_x4` | x4 | 55,2 MB | - | - | SwinIR-M |
| `UltraMix_Smooth_x4` | x4 | 69,9 MB | 36,5 MB | - | ESRGAN |
| `UltraSharp_x4` | x4 | 69,9 MB | 36,5 MB | - | ESRGAN |

Vídeo (tres grafos por modelo, 26,2 MB en float32): `BasicVSR_x4` (`BasicVSR_x4.flow.onnx`, `BasicVSR_x4.backward.onnx`, `BasicVSR_x4.onnx`) y `BasicVSR_Compressed_x4`, ajustado sobre REDS para entradas H.264.

## Arquitectura y entrenamiento

El repositorio no entrena modelos de imagen desde cero: todas las redes de imagen son conversiones a ONNX de pesos ajenos, hechas con el script `python/export_onnx.py` de la herramienta `upscale`. La única excepción es `BasicVSR_Compressed_x4`, un ajuste fino de OpenMMLab BasicVSR realizado por la propia organización para tratar vídeo comprimido con H.264. Las arquitecturas abarcan desde redes convolucionales compactas de restauración real (RRDBNet con distintos números de bloques, ESRGAN, SRVGGNetCompact de 5 MB) hasta transformers de ventana desplazada (SwinIR, Swin2SR) y diseños más recientes como RealPLKSR, MoSR, RGT y MewZoom (TrunkNet y U-Net), además de GRL en APISR.

Los datos de entrenamiento corresponden a los de cada autor original y no se detallan en el repositorio. Para la adaptación de vídeo sí se indica el corpus: REDS (CC BY 4.0, Nah et al.), con los pesos base de OpenMMLab mmagic bajo Apache-2.0.

La innovación técnica relevante está en la interfaz de despliegue. Todos los grafos comparten opset y nombres de entrada/salida, con altura y anchura dinámicas por lo que el procesado admite imagen completa o teselado. Las variantes fp16 devuelven resultados idénticos al float32 dentro de un nivel de 8 bits, y las int8 trabajan con pesos de 8 bits convertidos a float32 durante la ejecución, dentro de dos niveles de float32 en la mayoría de imágenes. En vídeo, el modelo se descompone en tres grafos que el llamante encadena: `flow(frame, neighbour) -> flow` (flujo óptico SPyNet), `backward(frame, state, flow) -> state_out` ejecutado de atrás hacia delante, y `forward(frame, state, flow, backward) -> state_out, image`. Al inicio de un plano el estado y el flujo son ceros, lo que reproduce exactamente el modelo original; `upscale`'s `VideoUpscaler` mantiene la memoria constante independientemente de la duración y reinicia estado en los cortes de escena.

## Capacidades

- Superresolución de imágenes con escalas x2, x4 y x8 según el modelo elegido.
- Restauración de imágenes reales degradadas (ruido, compresión, desenfoque) con `RealESRGAN`, `BSRGAN`, `RealWebPhoto_RGT_x4` y `Swin2SR_RealWorld_x4`.
- Reconstrucción de ilustración y anime con las familias `AnimeSharpV2`, `AnimeSharpV3` y `RealESRGAN_anime_x4`, con variantes *sharp* y *soft* para controlar el exceso de nitidez.
- Restauración clásica, orientada a imágenes poco degradadas, con `Swin2SR_Classical_x2/x4` y `SwinIR_BSRGAN_x4`.
- Superresolución y restauración de vídeo cuadro a cuadro con memoria temporal entre cuadros mediante `BasicVSR_x4`, y variante específica para vídeo H.264 (`BasicVSR_Compressed_x4`).
- Ejecución en imagen completa o por teselas gracias a dimensione dinámicas de altura y anchura.
- Tres precisiones de ejecución por modelo (float32, float16 e int8 donde existe) con diferencias acotadas de fidelidad de píxel.
- Integración web/escritorio mediante los clientes que descargan los archivos bajo demanda desde este repositorio.
- No soporta: generación de texto, visión a nivel de lenguaje, tool calling, agentes ni capacidades multimodales de tipo lenguaje.

## Casos de uso

- Restauración de archivo fotográfico digitalizado: usar `RealESRGAN_x4plus` o `RealWebPhoto_RGT_x4` sobre escaneos de baja resolución para obtener copias x4 con reducción de artefactos de compresión.
- Escalado de anime en pipelines de streaming: las variantes `AnimeSharpV3_x2` (ESRGAN, 70 MB) y `AnimeSharpV2_RPLKSR_*` procesan un fotograma con una huella de memoria mínima y son adecuadas para recomprimir o preparar catálogo en HD.
- Re-escalado de audiovisual comprimido: `BasicVSR_Compressed_x4` está ajustado sobre entradas H.264 y trabaja con memoria constante independientemente de la longitud del vídeo, lo que permite procesar películas completas con reinicio automático en cortes de escena.
- Superresolución en el navegador o en cliente ligero: los archivos float16 e int8 (entre 2,5 MB y 130 MB) y la dimensione dinámicas permiten ejecutar modelos en WebAssembly, WebGPU o Node sin preparar los pesos a mano.
- Mejora de miniaturas y resultados de búsqueda: `RealESR_General_x4`, con 5,0 MB en float32 y 2,5 MB en float16, ofrece la menor latencia y huella para procesar lotes numerosos en CPU.
- Restauración en fotografía aérea o de producto: `Swin2SR_RealWorld_x4` y `Swin2SR_Classical_x4` (alrededor de 40 MB en float16) aportan reconstrucción basada en transformers de ventana para degradaciones suaves sin el aspecto excesivamente sintético de las GAN.
- Integración en aplicaciones de escritorio: `Upscaler` y `UpsizerAI` descargan los grafos bajo demanda, de modo que un producto final puede ofrecer múltiples modelos y precisión según la GPU del usuario sin empaquetar 3 GB.
- Restauración de vídeo doméstico antiguo: la combinación de los tres grafos de `BasicVSR_x4` con flujo óptico SPyNet mantiene la coherencia temporal que los modelos cuadro a cuadro no logran.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos de fidelidad declarados por el autor son relativos entre precisiones: las variantes float16 proporcionan la misma imagen que float32 dentro de un nivel de cuantificación de 8 bits, y las int8 quedan dentro de dos niveles en la mayoría de las imágenes.

## Requisitos de hardware

- VRAM: no se especifica en la información disponible. Como referencia por tamaño de pesos, los modelos de imagen van de 2,5 MB (`RealESR_General_x4` fp16) a 517,2 MB (`MewZoom_V1_UNet_x4` fp32) y 258,9 MB en fp16; el consumo real depende de la resolución de la imagen o del tamaño de tesela.
- `MewZoom_V1_UNet_x4` es el único modelo que puede requerir más de 1 GB de memoria solo en pesos en float32; el resto cabe holgadamente en cualquier GPU consumer actual en fp32 o fp16.
- Cabe en GPU consumer: sí, toda la colección de imagen en tarjetas tipo RTX 3060/4060 o superiores; los modelos por debajo de 70 MB en fp16 (la mayoría de la tabla) funcionan incluso en GPU integradas y en CPU.
- No se indican GPU de datacenter concretas (A100, H100) porque no son necesarias para este perfil de modelos.
- Opciones de despliegue: ONNX Runtime (integración directa por librería `onnx`), herramienta de línea de comandos `upscale`, la app de escritorio `Upscaler` y la web `UpsizerAI`; también es posible exportar o ejecutar vía runners compatibles con ONNX. No se documentan recetas para vLLM, TGI, llama.cpp ni Ollama (no aplican a modelos de imagen).
- Latencia y throughput: no disponible.
- Vídeo: `VideoUpscaler` mantiene memoria plana durante toda la película gracias al encadenado de estado entre cuadros y al reinicio en cortes de escena.

## Comparativa con modelos similares

| Aspecto | baker76/upscale-models | Real-ESRGAN (xinntao, repo original) | Swin2SR (mv-lab, repo original) | Upscayl |
|---|---|---|---|---|
| Formato | ONNX homogéneo, fp32/fp16/int8 | PyTorch (.pth) + scripts, sin normalizar | PyTorch, modelos separados | Binarios con modelos propietarios empaquetados (ncnn, ONNX) |
| Escalas | x2, x4, x8 | x2, x4, x8 (varios checkpoints) | x2, x4 | x2, x4 |
| Número de modelos | 26 conversiones + 2 de vídeo | Varios checkpoints de una sola familia | Clásico y real-world | Decenas de modelos de terceros |
| Contexto/entrada | Altura y anchura dinámicas, teselado | Tamaño fijo o adaptable con padding | Tamaño fijo con padding | Teselado interno |
| Licencias | Mixtas, heredadas de cada autor; algunas restringen uso comercial | BSD-3-Clause en varias versiones | Apache-2.0 (código) y licencias de pesos según checkpoint | Mixta según modelo incluido |
| Precisión reducida | fp16 e int8 (selectiva) | Habitualmente fp32 | No ofrecida de serie | Cuantización por backend |
| Vídeo | BasicVSR_x4 y variante H.264 con estado temporal | No | No | No |
| Disponibilidad | Hugging Face, 0 descargas y 0 likes en el momento de la consulta | Repositorio ampliamente usado | Repositorio académico | Aplicación de escritorio popular |

Nota: la disponibilidad y el uso de las alternativas se indican de forma cualitativa porque la información proporcionada no incluye cifras de descargas ni benchmarks comparativos. No hay datos de rendimiento publicados que permitan comparar PSNR/SSIM entre esta colección y las alternativas.

## Limitaciones y advertencias

- Licencias: el repositorio no declara una licencia única y cada conversión mantiene la de los pesos originales; algunas restringen el uso comercial, por lo que es obligatorio revisar el enlace de origen de cada modelo antes de desplegarlo en producto.
- Sesgos: no evaluados en la información disponible; al ser restauradores, pueden reforzar o suprimir rasgos faciales y texturas según el dataset con el que se entrenó cada modelo original.
- Alucinación de detalle: las arquitecturas GAN tipo ESRGAN y las variantes *sharp* pueden inventar texturas plausibles en zonas de baja información; las variantes *soft* y *Smooth* atenúan este efecto a costa de nitidez.
- Riesgo de sobre-enfoque en ilustración: los modelos de anime aplicados a fotografía producen resultados artificiales; conviene segmentar por tipo de contenido.
- Precisión: float16 introduce diferencias de hasta un nivel de 8 bits e int8 de hasta dos niveles; para archivo maestro conviene float32.
- Vídeo: el resultado depende de la calidad del flujo óptico y de la detección de cortes de escena; un corte mal detectado provoca arrastre de estado entre planos. La variante `BasicVSR_Compressed_x4` está ajustada para H.264 y puede degradarse con otras compresiones o con flujo óptico de baja calidad.
- Cohorte de modelos: algunos archivos solo existen en float32 (`RealWebPhoto_RGT_x4`, `SwinIR_BSRGAN_x4`), y solo dos modelos ofrecen int8, de modo que la elección de precisión está limitada según el modelo.
- Trazabilidad: no se documentan PSNR, SSIM ni comparativas oficiales; la validez ha de verificarse por el usuario sobre su propio conjunto de imágenes.
- Estado del repositorio: en el momento de la consulta tiene 0 descargas y 0 likes, sin versiones ni releases documentados; no hay garantía de soporte a largo plazo por parte del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/upscale-models
- Herramienta de línea de comandos `upscale`: https://github.com/benbaker76/upscale
- Aplicación de escritorio `Upscaler`: https://github.com/benbaker76/Upscaler
- Aplicación web `UpsizerAI`: https://github.com/benbaker76/UpsizerAI
- Pesos originales de APISR: https://huggingface.co/HikariDawn/APISR
- Pesos originales de AnimeSharpV2: https://huggingface.co/Kim2091/AnimeSharpV2
- Pesos originales de AnimeSharpV3: https://huggingface.co/Kim2091/AnimeSharpV3
- Pesos originales de BSRGAN x2: https://huggingface.co/kadirnar/BSRGANx2
- Pesos originales de MewZoom V1 2X: https://huggingface.co/andrewdalpino/MewZoom-V1-2X
- Pesos originales de MewZoom V1 4X U-Net: https://huggingface.co/andrewdalpino/MewZoom-V1-4X-Unet
- Real-ESRGAN (código y pesos, xinntao): https://github.com/xinntao/Real-ESRGAN
- Real-ESRGAN en Hugging Face (ai-forever): https://huggingface.co/ai-forever/Real-ESRGAN
- Pesos originales de 4xRealWebPhoto RGT: https://huggingface.co/Phips/4xRealWebPhoto_RGT
- Swin2SR (mv-lab): https://github.com/mv-lab/swin2sr
- SwinIR en Hugging Face (mikestealth): https://huggingface.co/mikestealth/SwinIR
- UltraSharp (Kim2091): https://huggingface.co/Kim2091/UltraSharp
- BasicVSR en OpenMMLab mmagic: https://github.com/open-mmlab/mmagic/tree/main/configs/basicvsr
- Dataset REDS: https://seungjunnah.github.io/Datasets/reds.html
- Paper de BasicVSR (referencia citada en la model card, Nah et al.): no disponible como enlace en la información proporcionada.
