# anatolicvs/r2s-synthetic-tabletop-splat

## Resumen

`anatolicvs/r2s-synthetic-tabletop-splat` es un conjunto de dos reconstrucciones 3D por Gaussian Splatting (formato `splat.ply`) de una misma escena sintética de sobremesa: una mesa con cuatro objetos en una habitación, renderizada con MuJoCo. Lo publica el autor `anatolicvs` como parte del proyecto `real2sim2real` (repositorio `intelligentmachinevision`), y sirve como referencia reproducible de un pipeline de reconstrucción imagen-a-3D sobre datos sintéticos con cámaras y profundidad exactas.

El interés técnico está en que documenta dos ejecuciones de entrenamiento con gsplat 1.5.3 (7.000 y 15.000 pasos) sobre 42 de las 48 imágenes de 640 x 480 generadas, reservando 6 imágenes ocultas para test, con métricas PSNR y SSIM publicadas. Es un artefacto de investigación y validación de pipeline, no un modelo generativo de propósito general: no tiene parámetros de red neuronal en el sentido habitual, sino primitivas gaussianas optimizadas.

El repositorio ocupa 0,2 GB, tiene licencia Apache-2.0 y no registra descargas ni likes en el momento de la consulta (creado el 28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gaussian Splatting 3D optimizado con gsplat (rasterizador diferenciable); armónicos esféricos de grado 3; sin pérdida de profundidad en las dos ejecuciones publicadas |
| Parametros totales | No aplica como red neuronal; 384.550 gaussianas (ejecución de 7.000 pasos) y 471.176 gaussianas (ejecución de 15.000 pasos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (los pesos se almacenan como primitivas gaussianas en PLY; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PLY (`splat.ply`, 62 valores por gaussiana, layout del código de referencia de 3D Gaussian Splatting) y JSON de métricas (`metrics.json`) |

## Arquitectura y entrenamiento

La escena se genera con la etapa `capture.synthetic` de `real2sim2real`: MuJoCo dibuja 48 imágenes de 640 x 480 con cámaras conocidas y mapas de profundidad exactos. El plugin `recon.gsplat` inicializa 300.000 puntos a partir de las imágenes de profundidad y ajusta las gaussianas con gsplat 1.5.3 sobre PyTorch 2.4.1, semilla 0, armónicos esféricos de grado 3 y sin pérdida de profundidad. De las 48 imágenes, 42 se usan para entrenamiento y 6 quedan ocultas para test.

El entrenamiento se ejecutó en una única NVIDIA H200 NVL. La primera ejecución (`recon_gsplat_dw0_seed0_26391570`, job Slurm 26391570) hizo 7.000 pasos en 47,1 s y produjo 384.550 gaussianas; la segunda (`recon_gsplat_dw0_seed0_26391583`, job 26391583) reutilizó la configuración con `STEPS=15000`, tardó 96,6 s y produjo 471.176 gaussianas. El autor indica que una segunda ejecución con los ajustes de la primera carpeta alcanzó 34,9522 dB (run `recon_gsplat_dw0_seed0_26391578`, no almacenado en el repo), lo que da una variabilidad de 0,06 dB en PSNR entre ejecuciones equivalentes. El seguimiento de experimentos se hace con `integrations/mlflow_tracking`.

## Capacidades

- Reconstrucción 3D de una escena de sobremesa sintética a partir de imágenes con poses y profundidad conocidas (pipeline `image-to-3d`).
- Representación explícita de la escena mediante gaussianas 3D con color y opacidad, renderizable desde cualquier punto de vista nuevo.
- Exportación en PLY compatible con el layout de referencia de 3D Gaussian Splatting, legible con `plyfile`.
- Visualización interactiva en navegador mediante `real2sim2real.tools.view_splat` (requiere GPU y el entorno `real2sim2real/envs/viewer.sh`).
- Métricas de evaluación sobre imágenes ocultas (PSNR y SSIM) registradas en `metrics.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Validación de pipelines de reconstrucción: sirve como referencia con verdad conocida (cámaras y profundidad exactas) para comprobar que un pipeline propio de gsplat reproduce PSNR y SSIM comparables antes de pasar a datos reales.
- Investigación en real2sim2real: la escena sintética se puede usar como entrada controlada para estudiar la transferencia de reconstrucción sintética a escenarios reales de robótica de sobremesa.
- Comparación de estrategias de entrenamiento: las dos carpetas permiten comparar el efecto de 7.000 frente a 15.000 pasos en calidad visual (SSIM 0,933 frente a 0,941) y en número de gaussianas (384.550 frente a 471.176).
- Análisis de coste-calidad: documenta que duplicar los pasos no mejora la PSNR (34,889 dB en ambos casos) mientras aumenta el tamaño del PLY de 95,4 MB a 116,9 MB, útil para fijar presupuestos de entrenamiento.
- Desarrollo de visores y herramientas de render: el conjunto de PLY sirve como fichero de prueba para validar lectores PLY, visores web y rasterizadores de gaussianas.
- Generación de datos sintéticos para evaluación de percepción 3D: la combinación de imágenes RGB-D, poses exactas y reconstrucción de referencia facilita construir benchmarks reproducibles sin coste de captura real.

## Benchmarks y rendimiento

| Ejecucion | Pasos | Gaussianas | PSNR en imagenes ocultas | SSIM | Tiempo de entrenamiento |
|---|---|---|---|---|---|
| `recon_gsplat_dw0_seed0_26391570` | 7.000 | 384.550 | 34,889 dB | 0,933 | 47,1 s |
| `recon_gsplat_dw0_seed0_26391583` | 15.000 | 471.176 | 34,889 dB | 0,941 | 96,6 s |
| `recon_gsplat_dw0_seed0_26391578` (no almacenado) | 7.000 | No disponible | 34,9522 dB | No disponible | No disponible |

No se han publicado resultados de benchmarks frente a otros modelos en la información disponible; las métricas anteriores son las únicas reportadas por el autor y corresponden a las 6 imágenes ocultas de esta escena concreta. Una variante con pérdida de profundidad se entrenó en el mismo job, pero sus ficheros no se almacenan en el repositorio.

## Requisitos de hardware

- Entrenamiento: el autor ejecutó las dos réplicas en una NVIDIA H200 NVL con gsplat 1.5.3 y PyTorch 2.4.1; con 300.000 puntos iniciales y hasta 471.176 gaussianas, se necesita una GPU de centro de datos (A100, H100 o H200) para reproducir los tiempos reportados de 47 s y 97 s.
- Inferencia y visualización: el visor `view_splat` requiere GPU y el entorno `real2sim2real/envs/viewer.sh`; no se documenta VRAM mínima. Cabe esperar que una GPU de consumo (RTX 4090 o RTX 3090) pueda renderizar los PLY de 95,4–116,9 MB, pero el dato no está confirmado en la información disponible.
- Opciones de despliegue: gsplat y el código `real2sim2real` (repositorio `intelligentmachinevision`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles para inferencia; los únicos tiempos publicados son los de entrenamiento (47,1 s y 96,6 s).
- Lectura del PLY: la comprobación `read_ply(...).means.shape` requiere el paquete `plyfile` y devuelve `(384550, 3)`.

## Comparativa con modelos similares

No se han publicado comparaciones con otros artefactos en la información disponible. Como referencia cualitativa, el propio autor enlaza la implementación de referencia y el rasterizador gsplat, que son las alternativas directas de software, pero no hay tablas de rendimiento frente a otras reconstrucciones publicadas.

| Alternativa | Tipo | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|
| Este conjunto (`r2s-synthetic-tabletop-splat`) | Reconstrucción 3D gaussiana de una escena sintética | Apache-2.0 | Hugging Face | PSNR 34,889 dB, SSIM 0,933–0,941 |
| gsplat (`nerfstudio-project/gsplat`) | Rasterizador y estrategia de entrenamiento | Apache-2.0 | GitHub | No es una reconstrucción comparable; es la herramienta usada |
| 3D Gaussian Splatting de referencia | Implementación original | No disponible en la información proporcionada | Código de referencia citado por el autor | No es una reconstrucción comparable; define el layout de 62 valores por gaussiana |

## Limitaciones y advertencias

- Escena exclusivamente sintética: las imágenes, cámaras y profundidades son exactas porque las genera MuJoCo; el rendimiento no es extrapolable a capturas reales con ruido, poses imperfectas o profundidad estimada.
- Una única escena y una única semilla: dos ejecuciones con ajustes idénticos difieren 0,06 dB en PSNR, por lo que las cifras no deben leerse como precisión más allá de la tercera decimal.
- Los ficheros contienen solo gaussianas para renderización: no incluyen mallas de colisión ni modelo de robot, por lo que no sirven directamente para simulación física.
- No hay validación multiescena ni evaluación de generalización; el número de gaussianas depende de la escena y del número de pasos.
- Aumentar de 7.000 a 15.000 pasos no mejora la PSNR (34,889 dB en ambos casos) y aumenta el tamaño del PLY aproximadamente un 23 %, lo que conviene tener en cuenta antes de escalar pasos en producción.
- La licencia del conjunto es Apache-2.0, pero las licencias de los datos de entrada deben respetarse por separado: escena, cámaras y programa de entrenamiento son obra del autor (Apache-2.0), y gsplat y MuJoCo son también Apache-2.0 según la model card.
- No se ha publicado documentación sobre sesgos, alucinación o comportamiento fuera de la escena porque no es un modelo generativo de texto; cualquier afirmación sobre uso fuera de este dominio sintético carece de respaldo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anatolicvs/r2s-synthetic-tabletop-splat
- Código del proyecto (`real2sim2real`): https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/plugins/recon_gsplat.py
- gsplat (rasterizador y DefaultStrategy): https://github.com/nerfstudio-project/gsplat
- MuJoCo (generación de imágenes y profundidad): https://github.com/google-deepmind/mujoco
- Fichero de integridad de checksums: `backup.json` en el propio repositorio de Hugging Face
- Descarga: `hf download anatolicvs/r2s-synthetic-tabletop-splat --local-dir tabletop_splat`
