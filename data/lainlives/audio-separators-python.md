# lainlives/audio-separators-python

## Resumen

`lainlives/audio-separators-python` no es un modelo único, sino un repositorio agregador de 302 checkpoints preentrenados de separación de fuentes de audio y restauración, agrupados por arquitectura (Demucs, RoFormer, MDX-Net, MDX23C, SCNet, Bandit, Apollo, Stem-Fission, VR Arch y modelos de restauración como AudioSR y UniverSR). Lo mantiene el usuario de Hugging Face `lainlives` y actúa como espejo centralizado de pesos procedentes de autores muy diversos: Meta Research, kuielab, UVR/Anjok07, ZFTurbo/MSST, entre otros.

El problema que resuelve es logístico y de trazabilidad: reunir en un único lugar pesos dispersos entre decenas de repositorios y acompañar cada fichero de un sidecar de licencia (`.LICENSE` o `.NOTICE`) que documenta el origen y las condiciones de uso. Es relevante porque la separación de fuentes musicales (voces, batería, bajo, otros) y la restauración de audio son tareas con demanda creciente en producción musical, transcripción, karaoke y postproducción, y la ambigüedad legal sobre los pesos derivados es un obstáculo real.

El repositorio ocupa 163,0 GB y no declara un modelo por defecto ni métricas agregadas de rendimiento; cada checkpoint conserva sus formatos originales (`.ckpt`, `.th`, `.pth`, `.pt`, `.onnx`, `.safetensors`, `.bin`) y debe cargarse con loaders externos como `python-audio-separator`, Asteroid o Ultimate Vocal Remover.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiple: Demucs, RoFormer (BandSplit, MelBand, SubRoformer, DR-RoFormer), MDX-Net, MDX23C, SCNet, Bandit, Apollo, Stem-Fission, VR Arch y redes de restauración (AudioSR, UniverSR) |
| Parametros totales | no disponible (varía por checkpoint; 302 ficheros auditados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelos de audio con ventanas de señal, no de texto) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en precisión original; los `.onnx` de MDX-Net son grafos exportados) |
| Idiomas soportados | no disponible (el dominio es audio/música, no texto) |
| Licencia | Mixta por checkpoint: `other` / `mixed-per-checkpoint` (79 MIT, 8 CC-BY-NC-SA-4.0, 6 GPL-3.0-only, 3 Apache-2.0, 2 CC-BY-4.0, 1 CC-BY-NC-4.0, 1 CC-BY-SA-4.0, más 202 sin licencia verificada) |
| Formato de pesos | `.ckpt`, `.th`, `.pth`, `.pt`, `.onnx`, `.safetensors`, `.bin` |

## Arquitectura y entrenamiento

El repositorio es una colección heterogénea, no un entrenamiento propio. Las familias incluidas cubren varios enfoques de separación de fuentes: Demucs (Meta Research) usa una U-Net híbrida en dominio de onda y espectrograma; RoFormer y sus variantes (BandSplit RoFormer, MelBand RoFormer, SubRoformer, DR-RoFormer) emplean transformers con atención sobre bandas de frecuencia; MDX-Net y MDX23C son redes convolucionales orientadas a máscaras espectrales; SCNet es una arquitectura de separación con compresión escasa; Bandit y Apollo proceden de la línea de UVR y afinamientos comunitarios; Stem-Fission es el modelo de Meta para separación de stems; VR Arch corresponde a la familia Vocal Remover clásica. La carpeta `Restoration/` agrupa modelos de superresolución y restauración de audio (AudioSR, UniverSR y Apollo).

No hay información sobre datos de entrenamiento, número de tokens o pasos, ni sobre uso de RLHF/DPO (no aplica en este dominio). Cada checkpoint mantiene los datos de entrenamiento de su autor original, y el repositorio remite a `LICENSE_AUDIT.md` para las referencias upstream. Los nombres de fichero pueden incluir métricas como SDR, pero no se proporciona una tabla consolidada de resultados.

## Capacidades

- Separación de stems musicales: voces, batería, bajo y "otros" (según el checkpoint de Demucs, RoFormer, MDX o SCNet elegido).
- Separación vocal específica (vocal/instrumental) mediante modelos MDX-Net, VR Arch y Bandit.
- Separación multi-banda y de mayor resolución con las variantes RoFormer (BandSplit, MelBand, SubRoformer, DR-RoFormer).
- Restauración y superresolución de audio con AudioSR, UniverSR y Apollo.
- Ejecución en formato ONNX para MDX-Net (`kuielab_*` y variantes comunitarias), lo que permite inferencia sin PyTorch.
- Compatibilidad con loaders estándar del ecosistema: `python-audio-separator`, Asteroid y Ultimate Vocal Remover 6.
- No dispone de capacidades de texto, visión, tool calling, agentes ni multilingüismo; es exclusivamente audio-a-audio.
- No se documenta modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Producción musical y remezclas: cargar un checkpoint Demucs o RoFormer para obtener stems limpios de una mezcla y reequilibrar voces o batería antes de masterizar; la variedad de checkpoints permite escoger el compromiso entre velocidad (MDX-Net ONNX) y calidad (RoFormer de banda completa).
- Karaoke y eliminación de voz: usar un checkpoint MDX-Net o VR Arch para extraer la instrumental de una canción; el formato ONNX facilita desplegarlo en servicios web ligeros sin GPU dedicada.
- Transcripción y análisis musical: separar primero las pistas y alimentar después un sistema de transcripción (por ejemplo, de bajo o batería) con señal aislada, lo que reduce errores frente a transcribir la mezcla completa.
- Restauración de archivos históricos: aplicar AudioSR o UniverSR a grabaciones de baja frecuencia de muestreo para recuperar ancho de banda antes de publicarlas o archivarlas.
- Postproducción de podcast y vídeo: aislar voces de grabaciones con música de fondo o ruido mediante modelos de separación vocal y aplicar después un pipeline de limpieza.
- Investigación en separación de fuentes: disponer de 302 checkpoints con licencias auditadas permite reproducir comparativas entre arquitecturas (Demucs frente a RoFormer frente a SCNet) sin rastrear cada peso por separado.
- Integración en pipelines de datos: usar `python-audio-separator` como backend y seleccionar el checkpoint por nombre para procesar lotes de audio en un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona que algunos nombres de fichero incluyen métricas SDR, pero no se ofrece una tabla consolidada ni comparativas entre checkpoints.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del checkpoint. Los modelos MDX-Net en ONNX suelen ejecutarse en CPU o en GPU con pocos GB, mientras que los RoFormer de banda completa y Demucs v4 requieren típicamente entre 4 y 12 GB de VRAM según la ventana y el batch.
- GPU recomendadas: no especificadas por el autor; en la práctica, cualquier GPU con soporte CUDA (RTX 3060 en adelante) es suficiente para los checkpoints pequeños, y A100/H100 o RTX 4090 para procesar lotes grandes con RoFormer.
- Compatibilidad con GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores para MDX-Net y Demucs; los RoFormer grandes pueden requerir 12 GB o más.
- Opciones de despliegue: `python-audio-separator`, Asteroid, Ultimate Vocal Remover 6; los `.onnx` de MDX-Net pueden servirse con ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `lainlives/audio-separators-python` | `python-audio-separator` (loader) | Demucs v4 (Meta) | UVR 6 (Anjok07) |
|---|---|---|---|---|
| Naturaleza | Colección de 302 checkpoints | Herramienta de inferencia | Modelo único | Aplicación de escritorio |
| Arquitecturas | Demucs, RoFormer, MDX, SCNet, etc. | Carga las anteriores | Demucs híbrido | MDX-Net, VR Arch |
| Licencia | Mixta por checkpoint | MIT (código) | MIT (código y pesos) | GPL/otros según componente |
| Formato de pesos | Múltiple (`.ckpt`, `.onnx`, `.safetensors`, …) | N/A | `.th` | `.onnx`, `.pth` |
| Tamaño del repo | 163,0 GB | Ligero | Decenas de MB por checkpoint | Instalador de escritorio |
| Trazabilidad de licencias | Sidecars `.LICENSE`/`.NOTICE` por fichero | No aplica | Documentada en el repo | Variable |

## Limitaciones y advertencias

- Licencia mixta y ambigua: 202 de los 302 checkpoints no tienen licencia verificada (`.NOTICE`), por lo que su uso comercial no está garantizado; es imprescindible revisar el sidecar de cada fichero antes de redistribuir o usar en producción.
- Algunos checkpoints proceden de repositorios ya no disponibles (`repo-unavailable`), lo que dificulta verificar su procedencia.
- El repositorio no aplica una licencia global: la licencia del código de UVR, MSST o `vocal-remover` no cubre automáticamente los pesos de terceros.
- Los modelos de separación pueden introducir artefactos, "bleeding" entre stems y pérdida de transitorios; la calidad depende fuertemente del checkpoint elegido y del género musical.
- No hay métricas consolidadas ni evaluación homogénea entre checkpoints, lo que complica seleccionar el mejor modelo para una tarea concreta.
- El tamaño del repositorio (163 GB) hace inviable su descarga completa en muchos entornos; conviene descargar solo los ficheros necesarios.
- No se documentan sesgos específicos, pero los modelos heredan los sesgos de sus datasets de entrenamiento originales (predominantemente música occidental).
- El autor no ofrece garantías de mantenimiento ni actualizaciones de los checkpoints de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lainlives/audio-separators-python
- Auditoría de licencias: https://huggingface.co/lainlives/audio-separators-python/blob/main/LICENSE_AUDIT.md
- Loader `python-audio-separator`: https://github.com/nomadkaraoke/python-audio-separator
- Asteroid: https://github.com/asteroid-team/asteroid
- Ultimate Vocal Remover 6: https://github.com/anjok07/ultimatevocalremovergui
- Demucs (Meta Research): https://github.com/facebookresearch/demucs
- Stem-Fission (Meta Research): https://github.com/facebook/stem-fission
- MDX-Net (kuielab): https://github.com/kuielab/mdx-net
- Versatile Audio Super Resolution: https://github.com/haoheliu/versatile_audio_super_resolution
- SubRoformer: https://github.com/ArchiMickey/SubRoformer
- SCNet: https://github.com/starrytong/SCNet
- ZFTurbo/MSST: https://github.com/ZFTurbo/Music-Source-Separation-Training
