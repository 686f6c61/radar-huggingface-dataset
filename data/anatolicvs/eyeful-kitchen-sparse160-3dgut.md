# anatolicvs/eyeful-kitchen-sparse160-3dgut

## Resumen

`anatolicvs/eyeful-kitchen-sparse160-3dgut` no es un modelo de lenguaje, sino un checkpoint de reconstruccion de escena 3D mediante Gaussian splatting entrenado con la tecnica 3DGUT (3D Gaussian Unscented Transform) sobre el codigo 3DGRUT-ArtiFixer. Lo publica el usuario `anatolicvs` y representa la cocina del dataset Eyeful Tower de Meta, reconstruida a partir de 160 fotos de cinco camaras de un rig. El modelo sirve como base del benchmark ArtiFixer dentro de un testbed real2sim2real.

El artefacto principal es `ckpt_10000.pt` (708 MB), el checkpoint final tras 10.000 pasos de entrenamiento, junto con el fichero de resultados `results/artifixer_bench_eyeful_kitchen.json` (610 KB). El modelo alcanza un PSNR de 25,44 dB en las 318 fotos retenidas de la camara 17 del rig, lo que lo convierte en una referencia reproducible para evaluar pipelines de reconstruccion y renderizado de vistas novedosas.

Su relevancia actual radica en que 3DGUT es una variante reciente de Gaussian splatting que modela la distorsion de la camara mediante transformadas unscented, y este checkpoint permite reproducir el benchmark ArtiFixer sin reentrenar. La licencia Apache-2.0 y el tamano moderado del repositorio (0,7 GB) facilitan su uso en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Gaussian Splatting con 3DGUT (3D Gaussian Unscented Transform) |
| Parametros totales | no disponible (es una escena de gaussianas, no una red neuronal con parametros fijos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint PyTorch (`torch.save`, fichero `ckpt_10000.pt`, 708 MB) |

## Arquitectura y entrenamiento

El modelo es una escena de gaussianas 3D entrenada con 3DGUT, implementada en el repositorio 3DGRUT-ArtiFixer de NVIDIA Labs. A diferencia del Gaussian splatting clasico, 3DGUT aplica una transformada unscented para proyectar las gaussianas a traves del modelo de camara, lo que mejora la fidelidad en camaras con distorsion y en configuraciones de rig. El entrenamiento se realizo durante 10.000 pasos usando el script `real2sim2real/experiments/artifixer_bench.py` del repositorio `anatolicvs/intelligentmachinevision`.

Los datos de entrada son 160 fotos de la cocina de Eyeful Tower (Meta), tomadas por cinco camaras de un rig, con una camara pinhole de 576 x 864 pixeles. La reconstruccion de poses se preparo con COLMAP y se publica como el dataset `anatolicvs/eyeful-kitchen-sparse160-colmap`. El resultado del entrenamiento es un checkpoint de `torch.save` que debe cargarse con el codigo 3DGRUT-ArtiFixer (playground o script de render). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo generativo de texto.

## Capacidades

- Reconstruccion y renderizado de vistas novedosas (novel view synthesis) de la cocina de Eyeful Tower.
- Representacion implicita de una escena 3D con gaussianas, apta para renderizado en tiempo real con el pipeline 3DGRUT.
- Evaluacion reproducible del benchmark ArtiFixer mediante el fichero de resultados incluido.
- Integracion en pipelines real2sim2real para generar entornos simulados a partir de capturas reales.
- No soporta generacion de texto, codigo, matematicas, vision por lenguaje, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluacion de metodos de Gaussian splatting: el checkpoint sirve como referencia fija para comparar nuevas variantes de 3DGUT o 3DGS midiendo PSNR frente a los 25,44 dB publicados en las 318 fotos retenidas.
- Reproduccion del benchmark ArtiFixer: cargando `ckpt_10000.pt` con 3DGRUT-ArtiFixer se obtienen las mismas condiciones de evaluacion que el autor, lo que permite verificar resultados de forma independiente.
- Generacion de entornos simulados para robotica (real2sim2real): la escena reconstruida puede usarse como entorno sintetico para entrenar o validar politicas de manipulacion en interiores de cocina.
- Renderizado de vistas novedosas para aumentar datos: a partir de la escena se pueden sintetizar imagenes desde poses no capturadas para ampliar datasets de vision por computador.
- Investigacion en reconstruccion con pocas vistas: con solo 160 fotos de cinco camaras se obtiene una escena completa, lo que permite estudiar la degradacion de calidad con menor numero de imagenes.
- Docencia y demostraciones de 3DGUT: el repositorio de 0,7 GB y la licencia Apache-2.0 facilitan su uso en cursos y talleres sobre splatting y reconstruccion 3D.
- Punto de partida para fine-tuning: el checkpoint puede servir como inicializacion para adaptar la escena a nuevas capturas o a otras tareas de renderizado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| PSNR | 25,44 dB | 318 fotos retenidas de la camara 17 del rig |

No se han publicado resultados de benchmarks adicionales (SSIM, LPIPS, tiempo de render) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint ocupa 708 MB en disco y la escena de gaussianas requiere memoria adicional en GPU para renderizado.
- GPU recomendadas: no disponible; 3DGRUT-ArtiFixer esta pensado para GPUs NVIDIA con CUDA, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga del checkpoint `ckpt_10000.pt` con el codigo 3DGRUT-ArtiFixer (playground o script de render); descarga mediante `hf download anatolicvs/eyeful-kitchen-sparse160-3dgut --local-dir eyeful_3dgut`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen otros checkpoints de Gaussian splatting comparables con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El checkpoint es un pickle de `torch.save`: debe cargarse unicamente con codigo de confianza, ya que la deserializacion de pickles puede ejecutar codigo arbitrario.
- La escena esta limitada a la cocina de Eyeful Tower y a las poses y camaras del rig; no generaliza a otras escenas sin reentrenar.
- El PSNR de 25,44 dB corresponde a una camara concreta (la 17) y a 318 fotos retenidas; el rendimiento en otras camaras del rig no se detalla.
- La reconstruccion se preparo con COLMAP y una camara pinhole de 576 x 864; resoluciones o modelos de camara distintos pueden degradar la calidad.
- No es un modelo de lenguaje: no tiene sesgos linguisticos, riesgo de alucinacion textual ni limitaciones de contexto o idioma aplicables.
- La licencia Apache-2.0 del checkpoint es compatible con uso comercial, pero las fotos de entrada de Eyeful Tower tienen licencia MIT y el codigo 3DGRUT-ArtiFixer es Apache-2.0; conviene revisar ambas antes de redistribuir derivados.
- El repositorio no incluye pipeline, idiomas ni metricas de rendimiento adicionales; la ausencia de descargas y likes indica que no hay validacion comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/eyeful-kitchen-sparse160-3dgut
- Dataset COLMAP asociado: https://huggingface.co/datasets/anatolicvs/eyeful-kitchen-sparse160-colmap
- Codigo de preparacion y entrenamiento: https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/experiments
- Repositorio 3DGRUT-ArtiFixer: https://github.com/nv-tlabs/3DGRUT-ArtiFixer
- Dataset Eyeful Tower (Meta): https://github.com/facebookresearch/EyefulTower
