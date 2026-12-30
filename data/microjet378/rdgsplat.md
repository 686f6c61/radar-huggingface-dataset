# microjet378/RDGSplat

## Resumen

RDGSplat es un conjunto de pesos para reconstrucción 3D y síntesis de vistas novedosas (novel view synthesis) basado en gaussian splatting, presentado en el artículo "RDGSplat: Render-Dedicated Geometry for Novel View Synthesis" (arXiv:2610.09173). Lo publica el usuario microjet378 en Hugging Face, con el repositorio de código en GitHub bajo el mismo nombre.

El modelo resuelve el problema de generar geometría dedicada al renderizado a partir de imágenes, es decir, reconstruir una escena 3D cuya representación esté optimizada para producir vistas nuevas de calidad. Se distribuye en tres checkpoints: `rdgsplat_wm2_re10k.pt`, `rdgsplat_nas3r_vggt_re10k.ckpt` y un segundo checkpoint NAS3R no detallado en la model card.

Su relevancia radica en que combina la línea de trabajo de gaussian splatting con modelos de reconstrucción tipo VGGT (fine-tuning desde VGGT-1B) y NAS3R, lo que permite plantear pipelines de image-to-3D con geometría orientada a render. El repositorio ocupa 15,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconstrucción 3D con gaussian splatting y geometría dedicada al render; checkpoints NAS3R derivados de VGGT-1B (no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-world-2.0-community (checkpoint `rdgsplat_wm2_re10k.pt`); NAS3R bajo MIT; `rdgsplat_nas3r_vggt_re10k.ckpt` hereda CC BY-NC 4.0 de VGGT-1B |
| Formato de pesos | `.pt` y `.ckpt` (PyTorch) |

## Arquitectura y entrenamiento

La model card describe RDGSplat como "Render-Dedicated Geometry for Novel View Synthesis", un enfoque de reconstrucción 3D basado en gaussian splatting cuyo objetivo es producir geometría específicamente orientada al renderizado de vistas nuevas. El pipeline declarado en Hugging Face es `image-to-3d`.

El repositorio incluye tres artefactos de pesos: `rdgsplat_wm2_re10k.pt`, distribuido bajo la licencia Tencent HY-World 2.0 Community; dos checkpoints NAS3R, que se apoyan en NAS3R (MIT); y `rdgsplat_nas3r_vggt_re10k.ckpt`, afinado a partir de VGGT-1B, cuyos pesos están bajo CC BY-NC 4.0. El sufijo `re10k` sugiere entrenamiento o evaluación sobre RealEstate10K, pero la model card no explicita el conjunto de datos, el número de tokens ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas más allá de la propia formulación de geometría dedicada al render.

## Capacidades

- Reconstrucción 3D a partir de imágenes (pipeline `image-to-3d`).
- Síntesis de vistas novedosas (novel view synthesis) mediante gaussian splatting.
- Generación de geometría optimizada para renderizado, según el título y los tags del modelo.
- Checkpoints derivados de VGGT-1B y NAS3R, orientados a estimación de geometría y reconstrucción multi-vista.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reconstrucción de escenas para visualización 3D: a partir de un conjunto de imágenes de una escena, el modelo genera una representación 3D renderizable que permite recorrerla desde viewpoints no capturados.
- Síntesis de vistas para fotogrametría y patrimonio: generar vistas intermedias de un objeto o edificio escaneado para completar recorridos o producir vídeos con movimiento de cámara suave.
- Previsualización de productos en comercio electrónico: reconstruir un objeto a partir de fotografías y renderizarlo desde ángulos arbitrarios para fichas de producto interactivas.
- Generación de datos sintéticos para entrenamiento: producir vistas novedosas de escenas reales que amplíen datasets de visión por computador.
- Investigación en gaussian splatting: servir como checkpoint de referencia para comparar métodos de geometría dedicada al render sobre benchmarks tipo RealEstate10K.
- Integración en pipelines de image-to-3D: los checkpoints NAS3R y la variante afinada desde VGGT-1B permiten incorporar reconstrucción multi-vista en flujos de captura con varias imágenes.
- Evaluación académica de reconstrucción 3D: el artículo asociado y los pesos permiten reproducir experimentos de novel view synthesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de pesos ocupa 15,9 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM dependerá del checkpoint y de la resolución de las imágenes de entrada, pero no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan formatos GGUF, vLLM, Ollama ni TGI; los pesos están en `.pt` y `.ckpt` (PyTorch) y el código de configuración está en el repositorio de GitHub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RDGSplat | Reconstrucción 3D / gaussian splatting | no disponible | no disponible | Tencent HY-World 2.0 Community / MIT / CC BY-NC 4.0 según checkpoint | Hugging Face (microjet378/RDGSplat) y GitHub |
| VGGT-1B | Reconstrucción multi-vista | 1B (según denominación) | no disponible | CC BY-NC 4.0 | Pesos base citados por la model card |
| NAS3R | Reconstrucción 3D | no disponible | no disponible | MIT | Citado como base de dos checkpoints |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia es mixta y restrictiva: `rdgsplat_wm2_re10k.pt` usa la Tencent HY-World 2.0 Community License, y `rdgsplat_nas3r_vggt_re10k.ckpt` hereda CC BY-NC 4.0 de VGGT-1B, lo que impide el uso comercial de ese checkpoint.
- La model card no documenta sesgos, tasas de alucinación ni límites de contexto o idioma; al ser un modelo de reconstrucción 3D, los riesgos se refieren a artefactos geométricos y vistas sintetizadas, no verificados en la información disponible.
- No hay métricas publicadas de calidad de reconstrucción ni de render en el repositorio.
- El repositorio tiene 0 descargas y 0 likes y se creó el 2026-12-30, por lo que no existe validación comunitaria.
- El tamaño de 15,9 GB exige almacenamiento y, previsiblemente, hardware con GPU de gama alta, aunque no se especifican requisitos.
- No se detalla el segundo checkpoint NAS3R mencionado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/microjet378/RDGSplat
- Artículo: https://arxiv.org/abs/2610.09173
- Código: https://github.com/microjie372/RDGSplat
- Licencia Tencent HY-World 2.0: https://github.com/Tencent-Hunyuan/HY-World-2.0/blob/main/License.txt
