# Dwqy/FreeForward4D

## Resumen

FreeForward4D es un modelo de reconstruccion 4D de escenas de conduccion desarrollado por Luosong Guo, Xiang Yang, Chaoyang Li y colaboradores (afiliaciones no disponibles en la informacion proporcionada). A diferencia de los modelos de lenguaje, se trata de un sistema de vision por computador que reconstruye escenas dinamicas en 4D (tres dimensiones espaciales mas el tiempo) mediante Gaussian splatting, a partir de videos RGB multivista capturados desde vehiculos en movimiento. El modelo genera escenas con escala metrica y soporta renderizado en tiempos novedosos sin necesidad de optimizacion por escena.

La contribucion principal es que la reconstruccion es "annotation-free": el entrenamiento e inferencia emplean condiciones derivadas unicamente de RGB, en lugar de depender de camaras calibradas, profundidad LiDAR o cajas 3D proporcionadas por el dataset. Para ello, reconcilia priors congelados de camara y profundidad (VGGT-Omega, MoGe-2, Grounding DINO, SAM 2.1) en un marco metrico comun, asocia trayectorias de objetos entre vistas y combina movimiento compartido de objetos con correcciones gaussianas locales.

El modelo se distribuye como seis checkpoints especificos por dataset (Waymo, nuScenes y Argoverse 2), cada uno en variantes de ventana temporal de 2 y 8 segundos, de aproximadamente 1,17 GB por checkpoint. Es relevante para investigacion en reconstruccion de escenas de conduccion y renderizado novedoso, no como sistema completo de conduccion autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconstruccion 4D con Gaussian splatting y priors visuales congelados (VGGT-Omega, MoGe-2, Grounding DINO, SAM 2.1); detalles internos de la red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventanas temporales de 2 s y 8 s por checkpoint |
| Tipos de cuantizacion | no disponible (checkpoints en `.pth`) |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | apache-2.0 (metadatos del checkpoint); el repositorio de codigo indica CC BY-NC 4.0 |
| Formato de pesos | `.pth` (PyTorch) |
| Tamano del repositorio | 7,0 GB |
| Checkpoints | 6 (Waymo 2s/8s, nuScenes 2s/8s, Argoverse 2 2s/8s), ~1,17 GB cada uno |
| Datasets de evaluacion | Waymo, nuScenes, Argoverse 2 |

## Arquitectura y entrenamiento

FreeForward4D es un sistema de reconstruccion feed-forward que produce escenas 4D Gaussianas dinamicas a escala metrica a partir de videos RGB multivista de conduccion. El pipeline integra varios priors visuales congelados: VGGT-Omega para camaras, MoGe-2 para profundidad, Grounding DINO para deteccion y SAM 2.1 para segmentacion. Estos priors se ejecutan antes de la reconstruccion y se reconcilian en un marco metrico comun, lo que permite prescindir de las anotaciones del dataset (camaras, profundidad LiDAR, cajas 3D) tanto en entrenamiento como en inferencia.

La innovacion tecnica central es la asociacion de trayectorias de objetos entre vistas combinada con un modelo de movimiento compartido de objetos mas correcciones gaussianas locales. Esto permite reconstruir escenas dinamicas sin optimizacion por escena y renderizar en tiempos novedosos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO (no aplicable a este tipo de modelo). Las anotaciones de los datasets se emplean unicamente para evaluacion.

## Capacidades

- Reconstruccion 4D de escenas de conduccion a escala metrica desde videos RGB multivista.
- Renderizado en tiempos novedosos (novel-time rendering) sin optimizacion por escena.
- Modelado de objetos dinamicos mediante asociacion de trayectorias entre vistas.
- Operacion sin anotaciones: no requiere camaras calibradas, profundidad LiDAR ni cajas 3D del dataset.
- Generacion de videos renderizados, frames y metricas JSON como salida.
- Soporte de tres datasets de conduccion: Waymo, nuScenes y Argoverse 2.
- Ventanas temporales configurables de 2 y 8 segundos.
- No soporta tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Investigacion en reconstruccion de escenas de conduccion: permite reproducir escenas 4D a partir de videos RGB sin depender de anotaciones, facilitando experimentos sobre nuevos datasets donde la calibracion o el LiDAR no estan disponibles.
- Renderizado novel-time para analisis de movimiento: util para estudiar la dinamica de peatones y vehiculos interpolando o extrapolando tiempos dentro de la ventana de 8 segundos.
- Generacion de datos sinteticos para percepcion: las escenas reconstruidas pueden servir para aumentar datasets de entrenamiento de detectores o segmentadores con vistas sinteticas controladas.
- Validacion de pipelines de priors visuales: al integrar VGGT-Omega, MoGe-2, Grounding DINO y SAM 2.1, sirve como banco de pruebas para evaluar la calidad de camaras y profundidad estimadas.
- Simulacion y replay de escenarios: reconstruir trayectorias de escenas de Waymo o nuScenes para analisis offline de situaciones de trafico.
- Benchmarking de reconstruccion 4D: los checkpoints por dataset y ventana temporal permiten comparaciones controladas entre metodos de Gaussian splatting dinamico.
- Prototipado en investigacion academica: el codigo y los checkpoints facilitan la extension del metodo a nuevos dominios siempre que se respeten las licencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2611.24007) para los protocolos de evaluacion y las comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Cada checkpoint pesa aproximadamente 1,17 GB, pero el pipeline requiere ejecutar ademas los priors congelados (VGGT-Omega, MoGe-2, Grounding DINO, SAM 2.1), cuyo consumo agregado no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el repositorio de codigo oficial con `scripts/infer.sh` y ficheros de configuracion JSON (`configs/inference_2s.json`, `configs/inference_8s.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponible.
- Requisito de datos: es necesario preparar camaras, profundidad y trayectorias derivadas de RGB con el flujo de preprocesamiento del repositorio y definir la variable `FREEFORWARD_DATA_ROOT`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de reconstruccion 4D.

## Limitaciones y advertencias

- No es un sistema completo de conduccion autonoma; su uso previsto es la investigacion en reconstruccion y renderizado novel-time.
- Los resultados dependen de la calidad de la estimacion de camara y profundidad, del tracking, de la sincronizacion entre vistas y de la similitud de dominio.
- "RGB-only" no implica que los priors congelados se entrenaran sin anotaciones: sus datos y terminos originales siguen siendo relevantes.
- Licencia ambigua: los metadatos del checkpoint indican Apache-2.0, pero el repositorio de codigo indica CC BY-NC 4.0, lo que restringe el uso comercial del codigo. Los priors externos, datasets y dependencias mantienen sus propios terminos; consultar THIRD_PARTY_NOTICES.
- El repositorio figura como privado en la model card, por lo que la descarga requiere una cuenta autorizada de Hugging Face.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al operar sobre datasets de conduccion especificos, la generalizacion a otras ciudades, condiciones meteorologicas o sensores no esta garantizada.
- Limitacion idiomatica: el repositorio se etiqueta unicamente en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Dwqy/FreeForward4D
- Checkpoints: https://huggingface.co/Dwqy/FreeForward4D/tree/main/ckpts
- Paper (arXiv): https://arxiv.org/abs/2611.24007
- PDF del paper: https://arxiv.org/pdf/2611.24007
- Codigo: https://github.com/Max-luo-song/FreeForward4D
- Pagina del proyecto: https://max-luo-song.github.io/FreeForward4D/
- Avisos de terceros: https://github.com/Max-luo-song/FreeForward4D/blob/main/THIRD_PARTY_NOTICES.md
