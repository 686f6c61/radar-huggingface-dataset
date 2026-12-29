# lecuong25/CheXNet-Hybrid-CXR

## Resumen

CheXNet Hybrid CXR es un conjunto de pesos de despliegue para un sistema de diagnostico asistido por ordenador (CADx) aplicado a radiografias de torax. Lo desarrolla lecuong25 en el marco de un proyecto de investigacion estudiantil de la Facultad de Tecnologias de la Informacion de la ICTU (Universidad Thai Nguyen). El repositorio incluye tres checkpoints: dos modelos hibridos de clasificacion multi-etiqueta de 15 patologias (ConvNeXt V2 + Swin Transformer V2 con FPN de atencion por canal) y un detector YOLO11m de 14 clases para localizacion de lesiones.

La relevancia del modelo radica en que combina clasificacion multi-etiqueta, atencion espacial intrinseca (XAI) y localizacion de lesiones en un unico stack, con pesos "stripped" un 75 % mas ligeros que los checkpoints completos y con 15 umbrales optimos de Youden's J embebidos en cada fichero. El modelo grande ocupa 279,12 M de parametros con entrada de 384x384 y obtiene un AUROC-14 de 0,8829 en ensamblado sobre conjuntos no vistos de NIH ChestX-ray14 y VinDr-CXR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida ConvNeXt V2 + Swin Transformer V2 + FPN con atencion de 15 canales (clasificacion); YOLO11m (deteccion) |
| Parametros totales | 279,12 M (hybrid_large); 125,26 M (hybrid_base); 20,06 M (yolov11m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada 384x384 para los hibridos y 1024x1024 para YOLO11m) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio exclusivamente radiologico) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pth`), `.pt` para YOLO11m; carga segura con `weights_only=True` |

## Arquitectura y entrenamiento

Los dos modelos hibridos combinan un backbone ConvNeXt V2 con un backbone Swin Transformer V2 (resolucion 12x12) y una FPN de atencion de 15 canales, lo que produce un mapa de atencion por patologia util como mecanismo de explicabilidad espacial. Ademas ofrecen representaciones para busqueda por contenido de 1536 dimensiones (Large) y 1024 dimensiones (Base). El detector YOLO11m de Ultralytics opera a 1024x1024 sobre 14 clases de VinDr-CXR y se integra en cascada de dos etapas con el clasificador. Los checkpoints incorporan 15 umbrales optimos de Youden's J por clase.

El conjunto de evaluacion unificado abarca 126 884 radiografias unicas (112 120 de NIH ChestX-ray14 y 14 764 de VinDr-CXR) con 22 279 cajas delimitadoras expertas, sin solapamiento de imagenes y con particion estricta a nivel de paciente en NIH. El mejor AUROC-15 de validacion de los hibridos se alcanza en la epoca 9 (0,8642 para Large y 0,8674 para Base). Los datos de entrenamiento detallados (composicion del dataset, regimen de aumentos, si hubo RLHF o ajuste fino) no estan disponibles en la informacion proporcionada.

## Capacidades

- Clasificacion multi-etiqueta de 15 patologias en radiografias de torax.
- Localizacion de lesiones mediante YOLO11m filtrado con una cascada de dos etapas.
- Atencion espacial intrinseca por clase (XAI) con mapas de 15 canales.
- Deteccion multi-clase de 14 categorias definidas por VinDr-CXR.
- Busqueda por similitud mediante embeddings CBIR de 1024 y 1536 dimensiones.
- Ensemble de los modelos Base y Large para mejora de AUROC.
- Inferencia con 4-View TTA (test-time augmentation) documentada en los experimentos.
- No soporta tool calling, ni capacidades conversacionales, ni vision general fuera del dominio radiologico, ni multilinguedad.

## Casos de uso

- Clasificacion automatizada en triaje de radiologia: el modelo asigna las 15 probabilidades de patologia y los umbrales optimos de Youden's J embebidos permiten aplicar decisiones sin recalibracion, util para ordenar estudios en un PACS.
- Localizacion asistida de hallazgos: el pipeline hibrido + YOLO11m devuelve cajas delimitadoras en imagenes de 1024x1024, apto para generar informes preliminares con region de interes superpuesta.
- Explicabilidad en entornos academicos: los mapas de atencion por canal de la FPN (Pointing Game 54,55 % en Large, 33,33 % en Base) permiten superponer activaciones para estudios de interpretabilidad y formacion radiologicala.
- Despliegue en hardware de consumo: el stack completo Web CADx (Large + YOLO11m) consume ~1,21 GB de VRAM estatica, lo que permite ejecutar en GPUs de 4 GB como RTX 3050 para prototipos en facultades o clinicas pequenas.
- Busqueda por contenido radiologico: los embeddings CBIR de 1536 dimensiones permiten recuperar estudios anteriores similares para apoyo en revisiones comparativas.
- Evaluacion e investigacion de umbrales: el codigo fuente y los checkpoints permiten reproducir los benchmarks de NIH ChestX-ray14 y VinDr-CXR con particiones documentadas.
- Screening pediatrico en zero-shot: el modelo Large obtiene AUROC de 0,8819 en neumonia sobre Kermany Pediatric CXR, util como referencia para experimentos OOD.

## Benchmarks y rendimiento

Evaluacion con 4-View TTA y Bootstrap N = 1 000:

| Cohorte | Imagenes | Hybrid Base | Hybrid Large | Ensemble [B+L] | AUROC-14 (Ens) |
|---|---:|---:|---:|---:|---:|
| Hybrid_Test_Full (no visto) | 12 427 | 0,8805 | 0,8800 | 0,8829 [0,8788; 0,8875] | 0,8861 |
| Hybrid_Test_NIH_Unseen | 10 950 | 0,8574 | 0,8562 | 0,8597 | 0,8639 |
| VinDr_CXR_Unseen | 1 477 | 0,9722 | 0,9722 | 0,9735 | 0,9717 |
| NIH_Official_All (test_list.txt) | 22 433 | 0,8839 | 0,8814 | 0,8849 [0,8818; 0,8883] | 0,8892 |
| NIH_Strictly_Unseen (0 solapamiento) | 2 275 | 0,8611 | 0,8580 | 0,8616 [0,8502; 0,8720] | 0,8659 |
| Kermany Pediatric CXR (OOD) | 200 | — | 0,8819 (Neumonia) | — | — |

Otros resultados publicados:

| Metrica | Valor |
|---|---|
| Pointing Game (Large, 412 imagenes VinDr) | 54,55 % |
| Pointing Game (Base) | 33,33 % |
| Soft Mask Dice (Base) | 0,4868 |
| Soft Mask Dice (Large) | 0,4626 |
| mAP@0.5 YOLO11m (epoca 45) | 0,1973 |
| Valor AUROC-15 de validacion (ep. 9, Large) | 0,8642 |
| Valor AUROC-15 de validacion (ep. 9, Base) | 0,8674 |

No se han publicado resultados comparativos frente a modelos externos en la informacion disponible.

## Requisitos de hardware

- El modelo Large tiene un pico de VRAM de 1 718 MB a 384x384 con BS=1 y una latencia de 7,86 ms (127,2 img/s).
- El stack completo Web CADx (Large + YOLO11m) ocupa ~1,21 GB de VRAM estatica.
- Cabe en GPUs de consumo de 4 GB como la RTX 3050; se desconoce el comportamiento en GPUs integradas o CPU.
- GPUs de clase enterprise (A100, H100) no se mencionan en la documentacion, pero son compatibles con los pesos PyTorch.
- El repositorio pesa 1,8 GB; `hybrid_large.pth` son 1 064,89 MiB, `hybrid_base.pth` 477,98 MiB y `yolov11m.pt` 153,83 MiB.
- No se documentan opciones de despliegue via vLLM, llama.cpp, Ollama ni TGI; la inferencia se realiza con PyTorch y Ultralytics.
- Latencia y throughput estimados solo para Large a 384x384 BS=1: 7,86 ms y 127,2 img/s.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CheXNet Hybrid CXR (este) | 279,12 M + 125,26 M + 20,06 M | 384x384 / 1024x1024 | Clasificacion multi-etiqueta + deteccion + XAI | No disponible | Hugging Face |
| Alternativas de mamografia/radiologia general | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye comparaciones con otros modelos publicos de radiologia de torax; no se dispone de datos de modelos externos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el permiso de uso comercial ni las condiciones de redistribucion.
- El autor declara explicitamente que el modelo se libera solo para investigacion academica y prototipado educativo de CADx.
- Las predicciones, mapas de atencion y cajas delimitadoras no constituyen diagnostico medico y no sustituyen a radiologos cualificados.
- El rendimiento cae en conjuntos NIH estrictamente no vistos (AUROC-14 0,8616 en ensemble) frente a VinDr-CXR (0,9717), lo que sugiere sensibilidad al dominio y a la procedencia de las imagenes.
- El detector YOLO11m presenta un mAP@0.5 bajo (0,1973), por lo que la localizacion de lesiones debe tratarse como orientativa.
- La capacidad XAI es modesta: Pointing Game 54,55 % (Large) y 33,33 % (Base) implican que los mapas de atencion fallan en casi la mitad de los casos.
- Riesgo de alucinacion/falso positivo en screening: al ser multi-etiqueta con 15 clases y umbrales optimos de Youden's J, los falsos positivos y la dependencia de umbral son criticos en produccion.
- No se informan sesgos conocidos ni evaluacion fuera de NIH y VinDr; los datos de demografia y sesgo son no disponibles.
- El rendimiento Zero-shot en Kermany Pediatric CXR solo esta reportado para el modelo Large y una clase (neumonia, AUROC 0,8819).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lecuong25/CheXNet-Hybrid-CXR
- Codigo fuente y sistema Web CADx: https://github.com/lecuong2512/CheXNet
