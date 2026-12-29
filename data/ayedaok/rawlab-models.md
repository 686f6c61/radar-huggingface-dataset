# AyedaOk/rawlab-models

## Resumen

RawLab Models es una colección de modelos ONNX publicada por AyedaOk para tareas de restauración y procesamiento de imagen, orientada al pipeline de la aplicación RawLab. No se trata de un modelo único sino de un catálogo heterogéneo que se distribuye mediante un `catalog.json` que apunta a manifiestos `model.json` versionados: RawLab descarga los artefactos declarados en cada manifiesto.

La colección cubre segmentación de máscaras, reducción de ruido en RAW Bayer y RGB, enfoque y segmentación de sujeto/fondo. Incluye implementaciones derivadas de proyectos de terceros como SAM 2.1 Large de Meta, RawForge/RawRefinery de rymuelle, RawNIND de Brummer y De Vleeschouwer, un ajuste fino propio llamado Okeinla, y BiRefNet Lite en exportación FP16 de ONNX Community.

Es relevante porque agrupa en un único repositorio descargable y con formato ONNX un conjunto de herramientas que normalmente se distribuyen por separado, con licencias mixtas. El repositorio ocupa 1,6 GB y no publica arquitecturas, tamaños de parámetros ni ventanas de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (colección de modelos ONNX de distinta naturaleza; incluye SAM 2.1 Large y BiRefNet Lite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos de imagen, no de texto) |
| Tipos de cuantizacion | FP16 declarado para BiRefNet Lite; resto no disponible |
| Idiomas soportados | no disponible (tarea de imagen, sin salida textual) |
| Licencia | múltiple (`other`, `multiple-model-licenses`): Apache-2.0, GPL-3.0 y MIT según el modelo |
| Formato de pesos | ONNX |

Modelos incluidos y su licencia:

| Modelo | Tarea | Adaptador | Disponible | Licencia |
|---|---|---|---|---|
| SAM 2.1 Large | Segmentación de máscara | `sam21-split-v1` | Sí | Apache-2.0 |
| RawNIND Bayer | Reducción de ruido en RAW | `rawnind-bayer-v1` | Sí | GPL-3.0 |
| Okeinla | Reducción de ruido en RAW | `rawnind-bayer-v1` | Sí | GPL-3.0 |
| TreeNet Denoise | Reducción de ruido | `rawforge-rgb-v1` | Sí | MIT |
| TreeNet Denoise Light | Reducción de ruido | `rawforge-rgb-v1` | Sí | MIT |
| TreeNet Denoise Super Light | Reducción de ruido | `rawforge-rgb-v1` | Sí | MIT |
| TreeNet Denoise Heavy | Reducción de ruido | `rawforge-rgb-v1` | Sí | MIT |
| DeepSharpen | Enfoque | `rawforge-rgb-v1` | Sí | MIT |
| BiRefNet Lite (FP16) | Máscara de sujeto y fondo | `birefnet-lite-v1` | Sí | MIT |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de cada componente en la model card. La colección agrupa exportaciones ONNX de modelos de visión: SAM 2.1 Large para segmentación de máscaras, RawNIND Bayer y Okeinla para reducción de ruido sobre dominios RAW, la familia TreeNet Denoise junto con DeepSharpen (con adaptador `rawforge-rgb-v1`), y BiRefNet Lite en FP16 para separación de sujeto y fondo. Cada artefacto se identifica mediante un nombre de adaptador versionado que indica el esquema de integración dentro de RawLab.

En cuanto a datos y entrenamiento, la model card solo aporta el origen de cada componente. Okeinla fue ajustado por Ayeda Okambawa a partir de RawNIND y de un conjunto de datos personal. RawNIND procede de Benoit Brummer y Christophe De Vleeschouwer. RawForge y RawRefinery los desarrolla rymuelle. BiRefNet Lite lo desarrollan Peng Zheng y colaboradores, y RawLab utiliza la exportación FP16 ONNX publicada por ONNX Community. No se indican volúmenes de entrenamiento, composición del dataset ni técnicas de alineación.

## Capacidades

- Segmentación de máscaras con SAM 2.1 Large y con BiRefNet Lite sobre imagen de entrada.
- Reducción de ruido en RAW Bayer con RawNIND Bayer y Okeinla.
- Reducción de ruido en RGB con cuatro variantes de TreeNet Denoise de distintos pesos: Super Light, Light, estándar y Heavy.
- Enfoque y nitidez con DeepSharpen.
- Separación de sujeto y fondo con BiRefNet Lite.
- Integración en un pipeline común: carga de `catalog.json` y descarga de artefactos según manifiestos `model.json` versionados.
- Ejecución mediante ONNX, lo que permite despliegue en distintos runtimes compatibles.
- No dispone de generación de texto, tool calling, razonamiento multietapa ni capacidades lingüísticas.

## Casos de uso

- Revelado fotográfico en RAW: usar RawNIND Bayer u Okeinla como primera etapa del pipeline de revelado para reducir ruido de crominancia y luminancia antes de aplicar ganancias de exposición, con la ventaja de operar directamente sobre datos Bayer.
- Reducción de ruido en imágenes ya reveladas: aplicar TreeNet Denoise en una de sus cuatro variantes según el presupuesto computacional, seleccionando Heavy en calidad máxima y Super Light en procesado interactivo.
- Mejora de nitidez tras la reducción de ruido: encadenar TreeNet Denoise y DeepSharpen sobre el mismo adaptador `rawforge-rgb-v1` para restaurar detalle fino eliminado por el denoiser.
- Recorte automático de sujeto: usar BiRefNet Lite FP16 para generar máscaras de sujeto y fondo en tiempo casi real, aprovechando el menor coste de la precisión FP16.
- Segmentación guiada por prompt: emplear SAM 2.1 Large cuando se necesita delimitar regiones concretas a partir de puntos o cajas, por ejemplo para selecciones de máscara en un editor.
- Procesado por lotes de archivos RAW: automatizar en servidor la secuencia denoise RAW, revelado, denoise RGB y enfoque, validando cada artefacto por su manifiesto versionado antes de ejecutarlo.
- Empaquetado en aplicación de escritorio: distribuir la colección ONNX con una lista de licencias explícita en `licenses/`, de modo que el usuario final seleccione qué modelos descargar según el uso y la licencia que acepte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explícita. El repositorio completo ocupa 1,6 GB, pero cada modelo se descarga por separado, por lo que el consumo real depende del artefacto elegido.
- Modelos candidatos a GPU de consumo: BiRefNet Lite en FP16 y las variantes Super Light y Light de TreeNet Denoise, con toda probabilidad aptas para tarjetas de gama media; no se confirma VRAM mínima.
- Modelos candidatos a GPU profesional: SAM 2.1 Large y, probablemente, TreeNet Denoise Heavy; no hay requisitos publicados.
- Instalación clásica de despliegue: inferencia mediante runtime ONNX (por ejemplo ONNX Runtime); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RawLab Models | Denoise RAW/RGB, segmentación, enfoque | no disponible | no disponible | no disponible | múltiple (Apache-2.0, GPL-3.0, MIT) | ONNX en Hugging Face, 1,6 GB |
| SAM 2.1 (Meta) | Segmentación de máscara | no disponible | no disponible | no disponible en la información | Apache-2.0 | repositorio oficial de Meta |
| RawForge / RawRefinery (rymuelle) | Denoise RGB | no disponible | no disponible | no disponible en la información | MIT (según la tabla de RawLab) | repositorio GitHub |
| BiRefNet Lite (ZhengPeng7) | Sujeto y fondo | no disponible | no disponible en la información | no disponible en la información | MIT | Hugging Face, junto con exportación ONNX de ONNX Community |

La comparativa es estructural: RawLab Models reempaqueta los tres últimos con nombres de adaptador propios y añade Okeinla como ajuste fino. No hay cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Licencias mixtas: el uso comercial no depende de una sola licencia. RawNIND y Okeinla están bajo GPL-3.0, lo que impone obligaciones de copyleft sobre la obra derivada; SAM 2.1 Large es Apache-2.0 y los modelos RawForge y BiRefNet Lite son MIT. Hay que revisar `licenses/` y conservar la metadata de cada `model.json` al redistribuir.
- No se declara aprobación ni patrocinio por parte de Meta, rymuelle, los autores de RawNIND, BiRefNet o ONNX Community.
- No hay datos de parámetros, VRAM, latencia ni errores esperados, por lo que la evaluación previa en producción debe hacerse por pruebas propias.
- No se describen sesgos ni límites de dominio; al tratar con modelos de imagen, los riesgos se centran en artefactos visuales de la restauración y en fallos de máscara en escenas complejas.
- La ausencia de benchmarks impide fijar expectativas de calidad frente a las versiones originales de los modelos de origen.
- El repositorio no incluye idiomas soportados porque no produce texto, pero conviene no asumirlo en documentación de usuario final.
- El enlace de licencia de la model card apunta a `AyedaOk/rawlab-model`, mientras que el repositorio principal es `AyedaOk/rawlab-models`; verificar la ruta vigente antes de automatizar la descarga.

## Enlaces

- Repositorio principal: https://huggingface.co/AyedaOk/rawlab-models
- Licencias (según la model card): https://huggingface.co/AyedaOk/rawlab-model/blob/main/README.md#licenses
- Okeinla: https://huggingface.co/AyedaOk/okeinla
- SAM 2.1 (Meta): https://github.com/facebookresearch/sam2
- RawForge y RawRefinery (rymuelle): https://github.com/rymuelle/RawForge
- RawNIND (Brummer y De Vleeschouwer): https://github.com/trougnouf/rawnind_jddc
- BiRefNet Lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Exportación FP16 ONNX de BiRefNet Lite: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
