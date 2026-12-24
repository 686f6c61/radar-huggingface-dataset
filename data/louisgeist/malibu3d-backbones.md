# LouisGeist/MALiBU3D-backbones

## Resumen

MALiBU3D-backbones es una coleccion de siete checkpoints de backbones preentrenados para segmentacion de nubes de puntos LiDAR aereo a gran escala. El autor, LouisGeist, los publica como parte del benchmark MALiBU3D (*A Multitask Aerial LiDAR Benchmark for Large-Scale 3D Scene Understanding*), descrito en el articulo arXiv:2612.18889. El paquete recoge tanto backbones supervisados multitarea (Sonata, LitePT-B, Point Transformer V3, SpUNet, KPConvX-Base y Volt-S) como un backbone autosupervisado sin cabeza de tarea (Sonata preentrenado).

El problema que resuelve es la falta de baselines reproducibles para tareas geoespaciales y forestales sobre nubes de puntos: cobertura del suelo, mapa forestal 2D, elevacion, tipos de habitat y regimen de humedad (referencias NatHab), quimica del suelo, zona bioclimatica y clasificacion de red viaria. Los modelos se evaluan tanto en dominio (MALiBU3D) como en transferencia lineal con backbone congelado sobre DALES, H3D, ECLAIR, OpenGF y PureForest.

Los tamanos van de 13,6 M de parametros (KPConvX-Base, 55 MB) a 124,8 M (Sonata con cabeza multitarea, 499 MB), con una ventana de contexto por nube de puntos marcada por el voxel grid y el limite de puntos del repositorio, no por un contexto textual. La relevancia inmediata es practica: son pesos listos para usar con Pointcept y spconv, con hash SHA256 verificables, y bajo licencia Etalab 2.0 que permite reutilizacion comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones de nube de puntos (Point Transformer v3, LitePT, SpUNet, KPConvX, Volt, Sonata) sobre Pointcept; segmentacion semantica en nubes de puntos |
| Parametros totales | 13,6 M (KPConvX-Base), 23,7 M (Volt-S), 42,3 M (SpUNet), 45,1 M (LitePT-B), 46,2 M (Point Transformer V3), 108,5 M (Sonata preentrenado), 124,8 M (Sonata multitarea) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa nubes de puntos por bloques; depende del pipeline de Pointcept, no de tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos en `model.pth` en precision de entrenamiento; no se publican versiones GGUF ni int8) |
| Idiomas soportados | no disponible (modelo no linguistico; etiquetas de tarea en ingles, dataset origen en Francia) |
| Licencia | etalab-2.0 (Licence Ouverte 2.0 / Open Licence 2.0, Etalab Francia) |
| Formato de pesos | `model.pth` (checkpoint PyTorch con solo tensores, seguro con `weights_only=True`) mas `meta.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Cada carpeta del repositorio es un backbone independiente reconstruible con las configuraciones `configs/malibu3d/` del repositorio malibu3d. Sonata usa el encoder de Point Transformer V3 (PT-v3m2), LitePT-B y PTv3 usan bloques de atencion con `flash-attn`, SpUNet es una U-Net sobre voxels dispersos, KPConvX utiliza convoluciones de kernel continuo y Volt-S es una variante destilada. Los seis modelos multitarea incorporan cabezas para ocho objetivos: `segment`, `forest_2d`, `elevation`, `nathab_habitat_type`, `nathab_moisture_regime`, `nathab_soil_chemistry`, `nathab_bioclimatic_zone` y `network`.

El entrenamiento combina dos regimenes. Los modelos `litept-b`, `ptv3`, `spunet`, `kpconvx` y `volt-s` se entrenan desde cero de forma supervisada y multitarea sobre MALiBU3D. Sonata parte de su variante autosupervisada (`sonata-pretrained`, epoca 140, entrenada sin etiquetas sobre MALiBU3D) y se ajusta de forma multitarea. Volt-S se obtiene por destilacion del profesor SpUNet con sus pesos EMA, que son los evaluados en validacion y test; el profesor y la cabeza de destilacion se descartan al publicar (`model.teacher=None`). `sonata-pretrained` conserva solo el backbone estudiante y los valores aprendidos que sustituyen color e intensidad enmascarados (`color_mask_value`, `strength_mask_value`) empleados en los protocolos de probing y fine-tuning.

Los resultados de segmentacion de cobertura del suelo (mIoU, tarea Land-cover) indican que Sonata con fine-tuning es el mejor (71,6 en test y 72,1 en validacion), seguido de LitePT-B (71,5 / 70,0) y SpUNet (68,4 / 68,8). KPConvX-Base, con un decimo de los parametros de Sonata, alcanza 66,7 en test.

## Capacidades

- Segmentacion semantica de nubes de puntos LiDAR aereo en ocho tareas simultaneas.
- Prediccion de cobertura del suelo (`segment`) y de mapa forestal 2D (`forest_2d`).
- Regresion de elevacion del terreno (`elevation`).
- Clasificacion ecologica NatHab: tipo de habitat, regimen de humedad, quimica del suelo y zona bioclimatica.
- Extraccion y clasificacion de red viaria (`network`).
- Aprendizaje autosupervisado y transferencia lineal: `sonata-pretrained` actua como backbone congelado para protocolos GridProbe.
- Evaluacion cross-domain con linear probing sobre DALES, H3D, ECLAIR, OpenGF y PureForest.
- Integracion con pipelines de Pointcept (voxelizacion, bloque espacial, `spconv` y `flash-attn`).

## Casos de uso

- Cartografia forestal regional: usar `sonata-ft/` o `litept-b/` con la cabeza `forest_2d` para predecir cobertura arbolada sobre vuelos LiDAR aereos; 71,6 mIoU en test indica fiabilidad suficiente para inventarios preliminares.
- Inventario de redes viarias rurales: la cabeza `network` permite extraer trazados de carreteras a partir de nubes de puntos; la version KPConvX-Base (13,6 M) reduce coste por bloque en vuelos de gran extension.
- Planificacion de habitat y conservacion: las cuatro cabezas NatHab clasifican habitat, humedad, quimica del suelo y zona bioclimatica en una sola pasada por nube, evitando modelos especializados separados.
- Derivacion de MDE: la cabeza `elevation` entrega alturas por punto y complementa, o sustituye, un Modelo Digital de Elevaciones rutinario antes de analisis de pendientes.
- Clasificacion y control de calidad de datos geoespaciales: usar `sonata-pretrained/` como extractor congelado en GridProbe para etiquetar muestras de DALES, H3D o ECLAIR sin reentrenar el backbone.
- Transferencia a nuevos territorios o sensores: protocolo de probing lineal con backbone congelado para evaluar si un vuelo nuevo es compatible con las cabezas existentes antes de un fine-tuning completo.
- Investigacion en representaciones 3D: comparar arquitecturas (Transformer, U-Net dispersa, convoluciones continuas) bajo un mismo benchmark y un mismo conjunto de ocho tareas para estudiar eficiencia de parametros, por ejemplo KPConvX-Base con 13,6 M frente a Sonata con 124,8 M.
- Despliegue en produccion cartografica con reconstruccion a partir de configs: cada carpeta se carga con `Config.fromfile` y `build_model` del repositorio, lo que permite integrar el modelo con verificación por `SHA256SUMS` en un pipeline de CI.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (mIoU en la tarea Land-cover, validacion y test sobre MALiBU3D):

| Backbone | Parametros | Val mIoU | Test mIoU | Peso |
|---|---|---|---|---|
| Sonata (PT-v3m2) | 124,8 M | 72,1 | 71,6 | 499 MB |
| LitePT-B | 45,1 M | 70,0 | 71,5 | 181 MB |
| Point Transformer V3 | 46,2 M | 67,3 | 67,5 | 185 MB |
| SpUNet | 42,3 M | 68,8 | 68,4 | 169 MB |
| KPConvX-Base | 13,6 M | 67,9 | 66,7 | 55 MB |
| Volt-S (destilado) | 23,7 M | 69,6 | 68,2 | 95 MB |
| Sonata preentrenado (sin cabeza) | 108,5 M | no disponible | no disponible | 434 MB |

Los resultados completos de las ocho tareas y los experimentos cross-domain sobre DALES, H3D, ECLAIR, OpenGF y PureForest estan en el articulo arXiv:2612.18889 y no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada por el autor; orientativamente, por tamano de pesos, 55 MB (KPConvX-Base) a 499 MB (Sonata) en FP32, ampliables por activaciones de voxelizacion y lotes de puntos.
- GPU recomendadas: no especificadas; las dependencias (spconv y `flash-attn`) implican GPUs NVIDIA con soporte CUDA moderno.
- Cabe en GPU de consumo: si, cualquier tarjeta con 4-8 GB de VRAM deberia poder cargar los checkpoints individualmente, al margen de la memoria de activaciones; no se publican mediciones exactas.
- Opciones de despliegue: solo mediante el codigo de Pointcept y el repositorio malibu3d; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MALiBU3D-backbones Sonata | 124,8 M | no disponible | 71,6 mIoU (test, Land-cover) | etalab-2.0 | Hugging Face, acceso libre |
| MALiBU3D-backbones LitePT-B | 45,1 M | no disponible | 71,5 mIoU (test) | etalab-2.0 | Hugging Face, acceso libre |
| MALiBU3D-backbones KPConvX-Base | 13,6 M | no disponible | 66,7 mIoU (test) | etalab-2.0 | Hugging Face, acceso libre |
| Backbones de Pointcept (checkpoints upstream) | no disponible en la informacion | no disponible | no disponible | licencias del repositorio Pointcept | GitHub Pointcept |
| Backbones evaluados en el benchmark MALiBU3D | no disponible | no disponible | tabla completa en arXiv:2612.18889 | no disponible | articulo |

No se dispone de resultados comparativos con modelos externos en la informacion proporcionada; los tres primeros son, en realidad, variantes del mismo paquete y la comparativa refleja diferencias de tamano y rendimiento dentro de el.

## Limitaciones y advertencias

- Sesgos geograficos: todo el entrenamiento y los objetivos se han generado sobre MALiBU3D, un dataset centrado en Francia; el rendimiento puede degradarse en paisajes, especies o practicas selvicolas fuera del dominio.
- Riesgo de alucinacion: como clasificador denso de nubes de puntos, puede etiquetar erroneamente zonas ambiguas (subsuelo, vegetacion baja, nubes de puntos incompletas) con alta confianza; conviene umbralizar o revisar en cartografia oficial.
- Rendimiento limitado a Land-cover en la model card: las otras siete tareas solo tienen resultados completos en el articulo, no en la documentacion de pesos.
- Dependencias delicadas: se necesita `spconv` y `flash-attn`, con versiones compatibles; la carga de pesos es estricta (`load_state_dict` con todas las claves coincidentes).
- Volt-S requiere construir el modelo con `model.teacher=None`; omitirlo provoca una carga de pesos incorrecta.
- Uso comercial: permitido bajo Etalab 2.0 con reconocimiento de la fuente, igual que el dataset; debe citarse el articulo y el dataset en publicaciones derivadas.
- Descargas y adopcion muy bajas en el momento de la ficha (0 descargas, 4 likes): el ecosistema de soporte y ejemplos de terceros es reducido.
- No se publica cuantizacion ni formato portable, lo que limita el despliegue en entornos sin PyTorch/CUDA.

## Enlaces

- Repositorio de modelos en Hugging Face: https://huggingface.co/LouisGeist/MALiBU3D-backbones
- Dataset MALiBU3D: https://huggingface.co/datasets/LouisGeist/MALiBU3D
- Articulo: https://arxiv.org/abs/2612.18889
- Codigo: https://github.com/louisgeist/malibu3d
- Framework base Pointcept: https://github.com/Pointcept/Pointcept
- Licencia Etalab 2.0: https://www.etalab.gouv.fr/licence-ouverte-open-licence/
- Texto de licencia en el repo: https://huggingface.co/LouisGeist/MALiBU3D-backbones/blob/main/LICENSE
