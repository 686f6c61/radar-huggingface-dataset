# Hearmeman/comfyui-template-assets

## Resumen

`Hearmeman/comfyui-template-assets` no es un modelo de IA generativa en el sentido habitual: es un repositorio espejo que aloja pesos de terceros utilizados por las plantillas de ComfyUI para RunPod de HearmemanAI. Su función es servir como fuente de descarga única y estable para dichas plantillas, ya que los orígenes originales han movido o eliminado archivos de los que dependen los flujos de trabajo en producción. El repositorio no crea ningún modelo propio; redistribuye los archivos sin modificar bajo la licencia original de cada autor.

El repositorio ocupa 6,0 GB y contiene cuatro archivos de pesos de modelos de visión por computador orientados a postprocesado de imagen y vídeo: un upscaler 4x (4xLSDIR), un refinador de detalle de piel 1x (ITF-SkinDiffDetail), un upscaler 2x para vídeo de acción real (LiveActionV1_SPAN) y un modelo de interpolación de fotogramas (RIFE 4.26). Cada archivo incluye su checksum SHA-256 y, cuando existe, coincide con el registro canónico de OpenModelDB.

Su relevancia es logística más que algorítmica: para desarrolladores que despliegan plantillas de ComfyUI en RunPod, disponer de una URL de descarga verificada por checksum reduce el riesgo de fallos por enlaces caídos o archivos modificados río arriba. La información de la model card no describe arquitecturas de red neuronal, número de parámetros ni contexto, por lo que las fichas técnicas de cada componente deben consultarse en sus páginas originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (repositorio espejo; contiene modelos de upscaling, refinado de detalle e interpolación de fotogramas) |
| Parametros totales | no disponible (no se indican recuentos de parámetros; se listan tamaños de archivo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelos de imagen y vídeo, no de texto) |
| Licencia | múltiple, por archivo: 4xLSDIR CC-BY-4.0; ITF-SkinDiffDetail CC-BY-NC-SA-4.0; LiveActionV1_SPAN CC-BY-NC-SA-4.0 (en la revisión espejada); RIFE 4.26 MIT |
| Formato de pesos | `.pth` (PyTorch) |

Contenido y tamaños de archivo:

| Archivo | Ruta en el repo | Tamaño (bytes) | Autor | Licencia |
|---|---|---|---|---|
| 4xLSDIR | `upscale_models/4xLSDIR.pth` | 67.020.037 | Philip Hofmann (Phhofm / helaman) | CC-BY-4.0 |
| 1x-ITF-SkinDiffDetail-Lite-v1 | `upscale_models/1x-ITF-SkinDiffDetail-Lite-v1.pth` | 20.099.337 | intheflesh | CC-BY-NC-SA-4.0 |
| 2xLiveActionV1_SPAN_490000 | `upscale_models/2xLiveActionV1_SPAN_490000.pth` | 8.947.821 | jcj83429 | CC-BY-NC-SA-4.0 |
| rife426 | `frame_interpolation/rife426.pth` | 24.620.531 | hzwer (Practical-RIFE) | MIT |

## Arquitectura y entrenamiento

El repositorio no documenta arquitecturas de entrenamiento propias. La model card indica únicamente el origen y el propósito de cada archivo: 4xLSDIR es un upscaler 4x de fotografía entrenado sobre el conjunto de datos LSDIR; 1x-ITF-SkinDiffDetail-Lite-v1 es un modelo 1x de refinado de detalle de piel; 2xLiveActionV1_SPAN_490000 es un upscaler 2x basado en SPAN destinado a vídeo de acción real; y rife426 corresponde a los pesos RIFE 4.26 del proyecto Practical-RIFE para interpolación de fotogramas. La model card no aporta detalles sobre el número de capas, función de pérdida, datos de entrenamiento (más allá de la mención a LSDIR), ni sobre el uso de técnicas de ajuste alineadas con preferencias.

Todos los archivos se espejaron el 2026-08-13 y se declaran idénticos byte a byte a la versión original. Se incluyen checksums SHA-256 que, cuando OpenModelDB tiene registro del modelo, coinciden con su checksum canónico. En el caso de `2xLiveActionV1_SPAN_490000`, el autor indica actualmente Apache 2.0 en su README, pero la licencia más estricta (CC-BY-NC-SA-4.0) vigente en la revisión espejada es la que se respeta en el repositorio.

## Capacidades

- Upscaling 4x de imágenes fotográficas mediante 4xLSDIR.
- Refinado de detalle de piel a escala 1x (sin cambio de resolución), orientado a retoque fotográfico.
- Upscaling 2x de vídeo de acción real mediante 2xLiveActionV1_SPAN_490000.
- Interpolación de fotogramas en vídeo con RIFE 4.26 (generación de fotogramas intermedios).
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión semántica ni tool calling.
- No se declara soporte multilingüe ni de agentes.
- Integración prevista con flujos de trabajo de ComfyUI en plantillas de RunPod; los nodos concretos no vienen especificados en la model card.

## Casos de uso

- Restauración de fotografía histórica o de baja resolución: usar 4xLSDIR como nodo de upscaling en ComfyUI para multiplicar por cuatro la resolución de imágenes de archivo, aprovechando su entrenamiento sobre el dataset LSDIR para reconstruir texturas realistas.
- Retoque editorial de retratos: aplicar 1x-ITF-SkinDiffDetail-Lite-v1 tras el upscaling para recuperar microdetalle de piel sin alterar la resolución final, útil en flujos de postproducción fotográfica.
- Reencuadre o ampliación de material de vídeo de acción real: emplear 2xLiveActionV1_SPAN_490000 para duplicar la resolución de tomas en directo antes de mezclarlas en una timeline con material de mayor resolución.
- Interpolación de fotogramas para vídeo grabado a baja tasa: usar rife426 para sintetizar fotogramas intermedios y proyectar material de 24 o 30 fps a 60 fps en flujos ComfyUI, útil para vídeo de producto o animación.
- Despliegue reproducible de plantillas en RunPod: fijar las URLs de este repositorio y verificar los checksums SHA-256 en el script de arranque de la plantilla para garantizar que los pesos son los esperados y evitar fallos por enlaces caídos.
- Canalización combinada de restauración imagen y vídeo: encadenar 4xLSDIR para las fotografías y RIFE 4.26 para el vídeo dentro de una misma plantilla ComfyUI, consiguiendo un único punto de descarga y verificación para todo el pipeline.
- Auditoría de procedencia de pesos en entornos de investigación: dado que cada archivo incluye checksum y, cuando procede, coincide con OpenModelDB, este repositorio sirve de referencia para comprobar la integridad de los modelos usados en experimentos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Los archivos `.pth` individuales son pequeños (8,9 MB a 67,0 MB), lo que sugiere que cada modelo puede cargarse en GPU de consumo, aunque la VRAM real depende de la resolución de entrada y del tamaño de los tensores intermedios.
- GPU recomendadas: no disponibles. El repositorio está pensado para su uso dentro de plantillas RunPod, que habitualmente corren sobre GPUs de datacenter (la model card no especifica modelos concretos).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; los tamaños de archivo son compatibles en principio con cualquier GPU capaz de ejecutar PyTorch.
- Opciones de despliegue: ComfyUI (entorno objetivo declarado) y, por formato `.pth`, ejecución mediante PyTorch. No se mencionan vLLM, llama.cpp, TGI ni Ollama, que no son aplicables a este tipo de modelos.
- Latencia y throughput: no disponibles.
- Almacenamiento: 6,0 GB en el repositorio completo (tamaño total declarado en Hugging Face).

## Comparativa con modelos similares

No se dispone de comparativas dentro de la información proporcionada. Este repositorio no es un modelo individual sino un espejo de varios pesos de terceros, por lo que la comparativa relevante sería la de cada archivo frente a sus equivalentes de upscaling, refinado o interpolación, cuyos datos no se incluyen en la model card.

## Limitaciones y advertencias

- El repositorio no crea modelos: sus archivos provienen de autores externos y pueden desaparecer, cambiar de licencia o sufrir actualizaciones que no se reflejen aquí.
- Licencias heterogéneas: 4xLSDIR es CC-BY-4.0 (permite uso comercial con atribución a Philip Hofmann); ITF-SkinDiffDetail y LiveActionV1_SPAN son CC-BY-NC-SA-4.0 (prohíben uso comercial y exigen atribución y ShareAlike); RIFE 4.26 es MIT. No existe una licencia única para el repositorio, por lo que el reuso comercial debe evaluarse archivo por archivo.
- 4xLSDIR requiere atribución obligatoria a Philip Hofmann por la licencia CC-BY-4.0.
- En LiveActionV1_SPAN, la licencia actual del autor en su README es Apache 2.0, pero se respeta la CC-BY-NC-SA-4.0 más estricta de la revisión espejada; conviene comprobar el estado de la licencia antes de un uso comercial.
- Los modelos de upscaling e interpolación pueden generar artefactos (texturas inventadas, halos, alucinación de detalle) en material de entrada con baja resolución, ruido o compresión.
- Falta de documentación técnica: no hay información sobre número de parámetros, arquitecturas, datos de entrenamiento detallados ni métricas de calidad (PSNR, SSIM, LPIPS).
- El repositorio no declara compatibilidad con versiones concretas de ComfyUI ni con nodos específicos, lo que puede provocar incompatibilidades en flujos personalizados.
- El autor solicita que cualquier corrección o retirada de atribución se plantee mediante una discusión en el propio repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hearmeman/comfyui-template-assets
- Plantillas RunPod de HearmemanAI: https://hearmemanai.com/runpod-templates
- 4xLSDIR en OpenModelDB: https://openmodeldb.info/models/4x-LSDIR
- 4xLSDIR en GitHub: https://github.com/Phhofm/models/raw/main/4xLSDIR/4xLSDIR.pth
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- 1x-ITF-SkinDiffDetail-Lite-v1 en OpenModelDB: https://openmodeldb.info/models/1x-ITF-SkinDiffDetail-Lite-v1
- Licencia CC-BY-NC-SA-4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- 2x-LiveActionV1-SPAN en OpenModelDB: https://openmodeldb.info/models/2x-LiveActionV1-SPAN
- Repositorio de upscaling de jcj83429: https://github.com/jcj83429/upscaling
- Proyecto Practical-RIFE: https://github.com/hzwer/Practical-RIFE
- Licencia MIT de Practical-RIFE: https://github.com/hzwer/Practical-RIFE/blob/main/LICENSE
- Release de ComfyUI-Frame-Interpolation con rife426: https://github.com/Fannovel16/ComfyUI-Frame-Interpolation/releases/download/models/rife426.pth
