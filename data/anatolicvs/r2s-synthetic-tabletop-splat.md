# anatolicvs/r2s-synthetic-tabletop-splat

## Resumen

`anatolicvs/r2s-synthetic-tabletop-splat` es un conjunto de dos reconstrucciones 3D Gaussian Splatting (3DGS) de una escena sintetica de sobremesa generada con MuJoCo: una mesa con cuatro objetos en una habitacion. Lo publica el usuario `anatolicvs` dentro del proyecto real2sim2real (`intelligentmachinevision`), y su proposito es servir como referencia reproducible de un pipeline image-to-3D sobre datos sinteticos con camaras y profundidad exactas.

El repositorio no contiene pesos de una red neuronal en el sentido habitual, sino dos ficheros `splat.ply` con 384.550 y 471.176 gaussianas 3D respectivamente, obtenidos con la libreria `gsplat` 1.5.3 y PyTorch 2.4.1 sobre una NVIDIA H200 NVL. Cada carpeta incluye ademas un `metrics.json` con la configuracion y las metricas medidas sobre 6 imagenes ocultas de test.

Su relevancia es metodologica: documenta de forma trazable (jobs Slurm, commits, curvas en MLflow) que aumentar los pasos de entrenamiento de 7.000 a 15.000 no mejora el PSNR (34,8888 dB frente a 34,8889 dB), un dato util para quien calibra presupuestos de entrenamiento en reconstruccion 3D con gaussianas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Gaussian Splatting (gsplat); no es un modelo de lenguaje, es una representacion explicita de escena |
| Parametros totales | No aplica; 384.550 gaussianas (run de 7.000 pasos) y 471.176 gaussianas (run de 15.000 pasos), 62 valores por gaussiana |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (ficheros PLY en precision de entrenamiento) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PLY (`splat.ply`, layout del codigo de referencia de 3D Gaussian Splatting), con `metrics.json` y `backup.json` (SHA-256) |

## Arquitectura y entrenamiento

Se trata de 3D Gaussian Splatting: cada punto de la escena se representa como una gaussiana 3D con posicion, covarianza, opacidad y coeficientes de spherical harmonics de grado 3 para el color dependiente de la vista. El rasterizador y la estrategia de densificacion provienen de `gsplat` (Apache-2.0). El entrenamiento parte de 300.000 puntos iniciales extraidos de las imagenes de profundidad y no utiliza perdida de profundidad (`dw0`), con semilla 0.

Los datos son 48 imagenes sinteticas de 640 x 480 con camaras y profundidad conocidas, dibujadas por MuJoCo en la etapa `capture.synthetic` de real2sim2real. De ellas, 42 se usan para el ajuste y cada octava imagen se reserva para test (6 imagenes). El run de 7.000 pasos tardo 47,1 s y el de 15.000 pasos, 96,6 s, ambos en una unica NVIDIA H200 NVL. El autor indica que tambien entrena una variante con perdida de profundidad cuyos ficheros no estan publicados en este repositorio.

## Capacidades

- Reconstruccion image-to-3D de una escena de sobremesa sintetica a partir de vistas con camaras conocidas.
- Renderizado novel-view de la escena mediante rasterizacion de gaussianas (visor web incluido en `real2sim2real.tools.view_splat`).
- Lectura programatica de la nube de gaussianas con `real2sim2real.core.gaussian_data.read_ply` (requiere `plyfile`).
- Trazabilidad experimental: `metrics.json` por run y `backup.json` con SHA-256 de cada fichero.
- No incluye: generacion de texto, codigo, tool calling, agentes, capacidades multilingues, vision por lenguaje ni modo de razonamiento.

## Casos de uso

- Banco de pruebas para pipelines de reconstruccion 3D: sirve como caso de referencia con ground truth exacto (camaras y profundidad de MuJoCo) para validar metricas PSNR/SSIM antes de pasar a capturas reales.
- Ajuste de presupuesto de entrenamiento: compara 7.000 y 15.000 pasos sobre la misma escena y muestra que el PSNR satura en ~34,89 dB, lo que permite fijar un numero de pasos razonable en produccion.
- Simulacion a realidad (real2sim2real): las gaussianas reconstruidas permiten renderizar la escena desde nuevas vistas y comprobar la fidelidad del lazo simulacion-realidad antes de entrenar politicas de robotica.
- Docencia y divulgacion de 3DGS: el par de ficheros PLY y sus curvas asociadas en MLflow facilitan explicar densificacion de gaussianas y estabilidad del entrenamiento con datos concretos.
- Validacion de visores y herramientas de inspeccion: el `splat.ply` de 95,4 MB y 384.550 gaussianas es un caso de carga util para probar visores WebGL o herramientas de conversion PLY, con un limite de memoria acotado.
- Generacion de activos sinteticos para entornos de simulacion visual: aunque no incluye mallas de colision, el render de gaussianas puede usarse como fondo o referencia visual en pipelines de percepcion.

## Benchmarks y rendimiento

| Run | Pasos | Gaussianas | PSNR (6 imagenes ocultas) | SSIM | Tiempo de entrenamiento | Tamano PLY |
|---|---|---|---|---|---|---|
| `recon_gsplat_dw0_seed0_26391570` | 7.000 | 384.550 | 34,889 dB | 0,933 | 47,1 s | 95,4 MB |
| `recon_gsplat_dw0_seed0_26391583` | 15.000 | 471.176 | 34,889 dB | 0,941 | 96,6 s | 116,9 MB |

Datos adicionales aportados por el autor: el run de 15.000 pasos obtiene 34,8888 dB frente a 34,8889 dB del de 7.000, es decir, mas pasos no mejoran el PSNR; un segundo job con los ajustes del primer run (`recon_gsplat_dw0_seed0_26391578`, no almacenado en el repositorio) alcanzo 34,9522 dB, lo que situa la variabilidad entre ejecuciones con identicos hiperparametros en torno a 0,06 dB.

## Requisitos de hardware

- Entrenamiento: una NVIDIA H200 NVL (47,1 s para 7.000 pasos y 96,6 s para 15.000). No se publican requisitos minimos de VRAM.
- Inferencia y visualizacion: el visor `view_splat` requiere GPU y el entorno `real2sim2real/envs/viewer.sh`; no se especifica el modelo de GPU.
- Memoria de almacenamiento: 95,4 MB por el PLY de 384.550 gaussianas y 116,9 MB por el de 471.176; 212,2 MB en total repartidos en 4 ficheros.
- Cabe en GPU de consumo: no disponible (no se publican datos de consumo de VRAM; el numero de gaussianas y el tamano de los PLY son compatibles con tarjetas de gama media-alta, pero no hay medicion en la informacion proporcionada).
- Opciones de despliegue: `gsplat` 1.5.3, PyTorch 2.4.1, `real2sim2real.tools.view_splat` y `real2sim2real.core.gaussian_data.read_ply`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles para renderizado; solo constan los tiempos de entrenamiento indicados.

## Comparativa con modelos similares

| Modelo / referencia | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `anatolicvs/r2s-synthetic-tabletop-splat` | 3DGS sintetico (dos runs) | 384.550 y 471.176 gaussianas | No disponible | PSNR 34,889 dB; SSIM 0,933 y 0,941 | Apache-2.0 | Hugging Face, 4 ficheros, 212,2 MB |
| 3D Gaussian Splatting de referencia (codigo original) | 3DGS | No comparable | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion |
| gsplat (nerfstudio-project) | Rasterizador y estrategia de entrenamiento | Libreria, no modelo | No disponible | No disponible | Apache-2.0 | Repositorio GitHub |
| MuJoCo (Google DeepMind) | Simulador fisico generador de la escena | No aplica | No disponible | Genera las 48 imagenes y la profundidad exacta | Apache-2.0 | Repositorio GitHub |

No se dispone de resultados publicados de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Escena unica y sintetica: las imagenes, camaras y profundidades son exactas (generadas por MuJoCo), por lo que las metricas no son extrapolables a capturas reales con ruido, oclusiones o calibracion imperfecta.
- Un solo seed: dos ejecuciones con los mismos ajustes difieren 0,06 dB en PSNR, de modo que las diferencias inferiores a esa magnitud no son significativas.
- El fichero almacena unicamente gaussianas para renderizado: no contiene mallas de colision ni modelos de robot, por lo que no sirve directamente para simulacion fisica.
- La variante con perdida de profundidad que entrena el pipeline no esta publicada en este repositorio.
- El visor requiere GPU y un entorno concreto (`real2sim2real/envs/viewer.sh`); la lectura del PLY requiere la dependencia `plyfile`.
- Licencia Apache-2.0 en el modelo, el codigo de real2sim2real, gsplat y MuJoCo: el uso comercial esta permitido, pero conviene citar las atribuciones de las tres piezas.
- Riesgo de alucinacion no aplica, al no ser un modelo generativo de texto; no hay datos sobre sesgos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anatolicvs/r2s-synthetic-tabletop-splat
- Codigo real2sim2real: https://github.com/anatolicvs/intelligentmachinevision
- Plugin de reconstruccion: https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/plugins/recon_gsplat.py
- gsplat: https://github.com/nerfstudio-project/gsplat
- MuJoCo: https://github.com/google-deepmind/mujoco
