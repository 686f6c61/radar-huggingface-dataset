# anatolicvs/eyeful-kitchen-sparse160-3dgut

## Resumen

`anatolicvs/eyeful-kitchen-sparse160-3dgut` es un checkpoint de entrenamiento de 3DGUT, una variante de 3D Gaussian Splatting desarrollada sobre el codigo 3DGRUT-ArtiFixer, que reconstruye una escena 3D de la cocina del dataset Eyeful Tower a partir de 160 fotografias tomadas por cinco camaras de un rig. Lo publica el usuario anatolicvs como modelo base del benchmark ArtiFixer dentro de un entorno de pruebas real2sim2real.

No es un modelo de lenguaje ni una red neuronal generativa de texto: es una representacion de escena (un conjunto de gaussianas 3D con parametros aprendidos) entrenada para sintesis de vistas noveles (novel-view synthesis). Su interes practico radica en que sirve como punto de partida reproducible para estudiar tecnicas de reparacion de escenas 3D generadas con pocas vistas, ya que 160 fotos son escasas para cubrir una cocina completa y la reconstruccion presenta errores visibles.

El checkpoint se entrena durante 10.000 pasos con resolucion de 576 x 864 y alcanza 25,44 dB de PSNR en 318 fotos de test retenidas de la camara 17 del rig. El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Gaussian Splatting con 3DGUT (3DGRUT-ArtiFixer); no es un transformer |
| Parametros totales | No disponible (escena gaussiana; el checkpoint `ckpt_10000.pt` ocupa 708,0 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; el checkpoint es `torch.save` en precision de entrenamiento |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch (`torch.save`), fichero `ckpt_10000.pt` |

## Arquitectura y entrenamiento

La escena se representa mediante 3D Gaussian Splatting y se entrena con el metodo 3DGUT implementado en el codigo 3DGRUT-ArtiFixer (Apache-2.0, de nv-tlabs). El entrenamiento se ejecuta con `real2sim2real/experiments/artifixer_bench.py`, que prepara 160 fotografias de la cocina de Eyeful Tower tomadas con cinco camaras del rig, a resolucion 576 x 864 con modelo de camara pinhole. Las poses y la nube dispersa provienen del conjunto COLMAP publicado en `anatolicvs/eyeful-kitchen-sparse160-colmap`.

El proceso de optimizacion se extiende durante 10.000 pasos y finaliza en estado "finished". El checkpoint resultante (`ckpt_10000.pt`) es la instantanea final del entrenamiento. La escena del autor incluye tambien un fichero de resultados de evaluacion, `results/artifixer_bench_eyeful_kitchen.json` (609,8 KB), que documenta la metrica en el conjunto de test. Los inputs empleados tienen licencia MIT (fotos de Eyeful Tower, de Meta) y Apache-2.0 (codigo 3DGRUT-ArtiFixer y el codigo de preparacion del benchmark, obra del propio autor).

## Capacidades

- Sintesis de vistas noveles (novel-view synthesis) de la cocina de Eyeful Tower desde poses de camara arbitrarias.
- Representacion 3D implicita mediante gaussianas 3D optimizadas con 3DGUT.
- Renderizado desde el codigo 3DGRUT-ArtiFixer (playground o script de render).
- Actua como modelo base del benchmark ArtiFixer para experimentos de reparacion de escenas real2sim2real.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision por lenguaje, tool calling, soporte de agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Benchmark reproducible de reparacion 3D: el checkpoint sirve como escena degradada de referencia sobre la que evaluar tecnicas de refinado o ArtiFixer, comparando la PSNR de test contra la salida reparada publicada en `artifixer-eyeful-kitchen-outputs`.
- Generacion de demostraciones para simulacion robotica (real2sim2real): la escena puede renderizarse desde nuevas poses para producir datos sinteticos de camara y comparar demostraciones generadas frente a reales, como en el conjunto `so101-robosplat-mujoco`.
- Investigacion en reconstruccion con pocas vistas: permite analizar el impacto de usar solo 160 fotos y cinco camaras de rig frente a capturas densas, midiendo errores estructurales y de textura visibles.
- Validacion de pipelines de 3DGRUT/3DGUT: sirve para comprobar que un entorno con `third_party/3DGRUT-ArtiFixer` carga correctamente el checkpoint y reproduce el render, verificando el SHA-256 listado en `backup.json`.
- Visualizacion interactiva de una escena de interior en herramientas de render de 3DGRUT, util para inspectar la calidad geométrica antes y despues de un proceso de reparacion.
- Punto de partida para tecnicas de refinado especulativo (holisticos, anti-artifactos) sobre escenas gaussianas entrenadas con datos escasos y ruido de poses.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| PSNR | 25,44 dB | 318 fotos retenidas de la camara 17 del rig |
| Estado de entrenamiento | finished, 10.000 pasos | Checkpoint `ckpt_10000.pt` |

No se han publicado resultados de benchmarks adicionales (por ejemplo SSIM, LPIPS o comparativas con otros metodos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint ocupa 708,0 MB y los datos de escena se cargan en memoria de GPU para render; no se indica cantidad exacta de VRAM.
- GPU recomendadas: no disponibles. El codigo 3DGRUT se asocia tipicamente a GPUs NVIDIA con CUDA, pero la model card no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con PyTorch y el codigo `third_party/3DGRUT-ArtiFixer` (playground o script de render). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / escena | Categoria | Contexto / tamano | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/eyeful-kitchen-sparse160-3dgut` | 3D Gaussian Splatting (3DGUT) de la cocina Eyeful | 708,0 MB, 160 fotos de entrada, 10.000 pasos | PSNR 25,44 dB en 318 fotos de test | Apache-2.0 | HF, Kaggle |
| `anatolicvs/artifixer-eyeful-kitchen-outputs` | Salida reparada de la misma escena | No disponible | No disponible | No disponible | HF (dataset) |
| `anatolicvs/so101-robosplat-mujoco` | Demostraciones generadas vs. reales (real2sim2real) | No disponible | No disponible | No disponible | HF |
| `anatolicvs/eyeful-kitchen-sparse160-colmap` | Poses y nube COLMAP de entrada | No disponible | No disponible | No disponible | HF (dataset) |

No se identifican en la informacion disponible otros checkpoints de 3DGUT comparables para esta escena.

## Limitaciones y advertencias

- La escena presenta errores visibles: 160 fotos son pocas para cubrir una cocina completa, segun el propio autor.
- El checkpoint es un pickle de `torch.save`: solo debe cargarse con codigo de confianza, por el riesgo de ejecucion de codigo arbitrario al deserializar.
- No aporta funcionalidad de generacion de texto, vision por lenguaje ni agentes; no debe emplearse fuera de tareas de renderizado y reconstruccion 3D.
- No se proporcionan datos de cuantizacion, requisitos de VRAM ni tiempos de inferencia, por lo que el despliegue en produccion requiere medir en el entorno concreto.
- El rendimiento (25,44 dB) corresponde solo a un conjunto de prueba restringido (318 fotos de la camara 17) y no garantiza calidad en otras poses o camaras fuera de esa distribucion.
- Licencia Apache-2.0 para el checkpoint y el codigo, pero las fotos de origen de Eyeful Tower tienen licencia MIT de Meta: conviene revisar las condiciones de las entradas si se redistribuyen derivados.
- No se dispone de evaluacion multilingue ni sesgos aplicables, al no existir componentes linguisticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/eyeful-kitchen-sparse160-3dgut
- Mismo modelo en Kaggle: https://www.kaggle.com/models/aytacozkan/eyeful-kitchen-sparse160-3dgut
- Dataset de fotos y poses COLMAP: https://huggingface.co/datasets/anatolicvs/eyeful-kitchen-sparse160-colmap
- Salida reparada del benchmark: https://huggingface.co/datasets/anatolicvs/artifixer-eyeful-kitchen-outputs
- Demostraciones generadas vs. reales: https://huggingface.co/anatolicvs/so101-robosplat-mujoco
- Codigo de experimentos y preparacion del benchmark: https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/experiments
- Repositorio del autor: https://github.com/anatolicvs/intelligentmachinevision
- Codigo 3DGRUT-ArtiFixer: https://github.com/nv-tlabs/3DGRUT-ArtiFixer
- Dataset Eyeful Tower (Meta): https://github.com/facebookresearch/EyefulTower
