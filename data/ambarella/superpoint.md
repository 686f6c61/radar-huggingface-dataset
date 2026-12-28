# Ambarella/SuperPoint

## Resumen

SuperPoint es una red neuronal de deteccion y descripcion de caracteristicas visuales (puntos de interes y descriptores) entrenada de forma auto-supervisada. El modelo original fue presentado en el paper "SuperPoint: Self-Supervised Interest Point Detection and Description" (arXiv:1712.07629) y esta ficha corresponde a la exportacion publicada por Ambarella en Hugging Face, orientada a la plataforma Cooper SDK (version 3.0.0) y Cooper Foundry (3.0).

A diferencia de un modelo de lenguaje, SuperPoint no genera ni procesa texto: su entrada es una imagen en escala de grises de resolucion 1x240x320 (uint8) y su salida son detecciones de keypoints repetibles junto con descriptores compactos robustos a cambios de punto de vista, escala e iluminacion. El paquete de Ambarella incluye pesos precompilados en formato binario propietario para cinco dispositivos (N1-655, X7, CV7, CV72 y CV75) en dos variantes de compresion: `Amba_optimized` y `Activation_fp16`.

Es relevante ahora para desarrolladores que construyen pipelines de vision artificial en hardware Ambarella, ya que permite desplegar localizacion visual, SLAM, structure-from-motion, stitching de imagenes y seguimiento de caracteristicas en camaras con restricciones de computo, con flujos de cuantizacion especificos para cada SoC. El repo de Hugging Face ocupa 0.0 GB (solo binarios de pesos y documentacion, sin pesos en safetensors ni GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para deteccion y descripcion de caracteristicas (SuperPoint, deteccion de keypoints + descriptores) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1x240x320 en escala de grises) |
| Tipos de cuantizacion | `Amba_optimized` y `Activation_fp16` (formulaciones de compresion por dispositivo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | binarios propietarios `.bin` por dispositivo (`n1-655_superpoint_amba_optimized.bin`, `x7_superpoint_*.bin`, `cv7_superpoint_*.bin`, `cv72_superpoint_*.bin`, `cv75_superpoint_*.bin`); libreria `pytorch` |

## Arquitectura y entrenamiento

SuperPoint se describe en la model card como una red autosupervisada que aprende conjuntamente la localizacion de puntos de interes y los descriptores correspondientes para un emparejamiento de imagenes robusto. Es un modelo de vision por computador, no un transformer ni un modelo de lenguaje, y no dispone de mecanismos de razonamiento autoregresivo, tool calling ni ventana de contexto secuencial.

En cuanto al entrenamiento y los datos, la model card indica que la implementacion de referencia es el codigo oficial de SuperPoint (`rpautrat/SuperPoint`), que los pesos originales provienen de los checkpoints de `eric-yyjau/pytorch-superpoint` (flujo de entrenamiento/exportacion Model Garden) y que el dataset citado es HPatches. No se especifica el numero de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO (no procede en un modelo de vision). Los detalles tecnicos del metodo original (encoder convolucional compartido, detector de keypoints, adaptador de descriptores, tecnicas de homografia sintetica) se documentan en el paper referenciado y no se reproducen en la model card.

## Capacidades

- Deteccion de keypoints repetibles sobre imagenes en escala de grises de 240x320.
- Generacion de descriptores compactos para emparejamiento de caracteristicas entre imagenes.
- Robustez a cambios de punto de vista, escala e iluminacion segun la model card.
- Emparejamiento de caracteristicas para localizacion visual, SLAM, structure-from-motion, image stitching y tracking en robotica y realidad aumentada.
- Ejecucion optimizada en hardware Ambarella: cinco dispositivos soportados (N1-655, X7, CV7, CV72, CV75) y dos modos de compresion por dispositivo.
- Compatibilidad con Cooper SDK 3.0.0 y Cooper Foundry 3.0.
- No soporta generacion de texto, codigo, razonamiento, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Localizacion visual en robotica: extraer keypoints y descriptores de fotogramas de camara para emparejar con un mapa visual y estimar la pose del robot; el modelo es adecuado por su naturaleza especifica de deteccion/descripcion y su ejecucion en SoCs Ambarella.
- SLAM en tiempo real: integrar SuperPoint como front-end de extraccion de caracteristicas en pipelines de odometria visual, aprovechando las variantes `Amba_optimized` y `Activation_fp16` para reducir coste computacional.
- Structure-from-motion: generar correspondencias entre vistas para reconstruccion 3D offline, usando la robustez a cambios de punto de vista e iluminacion descrita por el autor.
- Image stitching y panoramicas: detectar y describir caracteristicas en imagenes consecutivas para estimar homografias y alinear fotogramas.
- Seguimiento de caracteristicas en camaras de vigilancia o automocion: desplegar los binarios `x7_superpoint_*.bin` o `cv72_superpoint_*.bin` en dispositivos Ambarella para tracking de puntos entre fotogramas con resolucion fija 240x320.
- Realidad aumentada: estimar la transformacion entre la imagen de camara y una referencia mediante los descriptores generados, con la ventaja de ejecucion local en hardware embebido.
- Investigacion en vision por computador: usar los pesos originales de `pytorch-superpoint` y el dataset HPatches como linea base para comparar metodos de emparejamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El despliegue previsto es en hardware Ambarella especifico: N1-655, X7, CV7, CV72 y CV75, con binarios dedicados por dispositivo.
- No se indica VRAM ni memoria requerida para inferencia; el modelo opera sobre entrada 1x240x320 uint8 y la model card no publica presupuestos de memoria.
- No hay informacion sobre GPUs recomendadas (A100, H100, RTX 4090) ni sobre si cabe en GPU de consumo.
- Las opciones de despliegue documentadas son Cooper SDK 3.0.0 y Cooper Foundry 3.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Otros detectores/descriptores de caracteristicas clasicos (como SIFT, ORB o Learned feature detectors) no se comparan en la model card, y no hay cifras de parametros, contexto ni rendimiento para establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- No se especifica la licencia; antes de uso comercial o redistribucion debe verificarse la licencia del modelo original y la de los pesos de Ambarella, ya que la ficha indica "no disponible".
- La entrada esta restringida a imagenes en escala de grises de resolucion 1x240x320; otras resoluciones o canales requeririan adaptacion del pipeline.
- Los pesos publicados son binarios propietarios para dispositivos Ambarella, no safetensors ni GGUF; su uso fuera de Cooper SDK/Foundry no esta soportado segun la informacion disponible.
- No hay datos de sesgos, tasas de alucinacion (no aplica a un modelo de vision) ni evaluaciones cuantitativas en el repositorio.
- El numero de descargas (30) y likes (0) indican una adopcion muy baja, por lo que hay poca validacion externa disponible.
- El repositorio ocupa 0.0 GB segun los metadatos, lo que puede reflejar que los binarios enlazados no esten incluidos o que el tamano no se haya computado; conviene verificar la integridad de los ficheros antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Ambarella/SuperPoint
- Paper original: https://arxiv.org/abs/1712.07629
- Implementacion de referencia: https://github.com/rpautrat/SuperPoint
- Checkpoints originales pytorch-superpoint: https://github.com/eric-yyjau/pytorch-superpoint#pretrained-models
- Dataset HPatches: https://github.com/hpatches/hpatches-dataset
- Pesos por dispositivo (ejemplos):
  - N1-655: https://huggingface.co/Ambarella/SuperPoint/blob/main/n1-655_superpoint_amba_optimized.bin y https://huggingface.co/Ambarella/SuperPoint/blob/main/n1-655_superpoint_act16.bin
  - X7: https://huggingface.co/Ambarella/SuperPoint/blob/main/x7_superpoint_amba_optimized.bin y https://huggingface.co/Ambarella/SuperPoint/blob/main/x7_superpoint_act16.bin
  - CV7: https://huggingface.co/Ambarella/SuperPoint/blob/main/cv7_superpoint_amba_optimized.bin y https://huggingface.co/Ambarella/SuperPoint/blob/main/cv7_superpoint_act16.bin
  - CV72: https://huggingface.co/Ambarella/SuperPoint/blob/main/cv72_superpoint_amba_optimized.bin y https://huggingface.co/Ambarella/SuperPoint/blob/main/cv72_superpoint_act16.bin
  - CV75: https://huggingface.co/Ambarella/SuperPoint/blob/main/cv75_superpoint_amba_optimized.bin y https://huggingface.co/Ambarella/SuperPoint/blob/main/cv75_superpoint_act16.bin
