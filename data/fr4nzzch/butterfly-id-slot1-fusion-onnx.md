# fr4nzzch/butterfly-id-slot1-fusion-onnx

## Resumen

Butterfly-id-slot1-fusion-onnx es un paquete de artefactos ONNX para identificacion de mariposas neotropicales de la tribu Ithomiini, desarrollado por el usuario fr4nzzch en el contexto del proyecto Ikiam. No es un modelo de lenguaje, sino un sistema de vision por computador compuesto por tres backbones visuales congelados (BioCLIP 2.5-H, DINOv2-S y Meta DINOv3-S) y una cabeza de clasificacion de fusión entrenada por el proyecto. El repositorio contiene únicamente las ramas DINOv2-S y DINOv3-S y la cabeza de fusión; los otros dos componentes (detector de alas y encoder BioCLIP) se alojan en repositorios separados del mismo autor.

El sistema resuelve un problema de clasificacion fine-grained a gran escala: distingue entre 11.959 especies y 2.822 géneros de lepidópteros a partir de fotografías de alas, con un vocabulario de 15.300 hojas de visualizacion tras fusiones taxonomicas. La innovacion principal es la cabeza de fusión en INT8 con cuantizacion dinamica por fila, que reduce el tamano del bundle y acelera la inferencia en WASM, permitiendo ejecucion completamente offline en navegador mediante onnxruntime-web.

El modelo es relevante para el nicho de identificacion biologica asistida por IA en entornos sin conectividad, y como ejemplo de despliegue ONNX multi-backbone con paridad verificada frente a PyTorch FP32. No dispone de pipeline declarado, no tiene descargas ni likes, y su licencia es heterogénea: los derivados de DINOv3 quedan bajo la licencia de Meta, mientras que los pesos propios de la cabeza son CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion de 3 backbones ViT congelados (BioCLIP 2.5-H ViT-H/14, DINOv2-S/14 con registros, DINOv3-S/16) + cabeza de clasificacion MLP con adaptador residual y LayerNorm |
| Parametros totales | no disponible (pesos distribuidos en 4 ficheros; ramas DINOv2-S y DINOv3-S de ~43,4 MB y ~45,5 MB en FP16, cabeza de 35,06 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | INT8 dinamico por fila (DynamicQuantizeLinear + MatMulInteger) en la cabeza; FP16 con Cast a FP32 en las ramas DINOv2-S y DINOv3-S; INT8 en el encoder BioCLIP 2.5-H (repositorio aparte) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | dinov3-license para derivados de DINOv3; Apache-2.0 para DINOv2-S; MIT para BioCLIP 2.5; CC BY-NC 4.0 para los pesos propios de la cabeza |
| Formato de pesos | ONNX (opset-17 IR-8 en la cabeza), con partes de 32 MiB comprimidas con zstd -3 para verificacion por rangos en navegador |

## Arquitectura y entrenamiento

El sistema es una fusión tardía de tres codificadores visuales congelados. La rama `w1c` emplea DINOv2-S/14 con registros (`vit_small_patch14_reg4_dinov2`) a 224x224 píxeles con normalizacion ImageNet; la rama `w1d` emplea Meta DINOv3-S/16 (`vit_small_patch16_dinov3.lvd1689m`) a 208x208 con interpolacion bilineal `align_corners=False, antialias=False`; y el encoder BioCLIP 2.5-H ViT-H/14 se aloja en un repositorio separado en INT8. Las probabilidades se combinan con pesos 50/25/25 y un umbral de visualizacion `T_disp = 0.97`, aplicando 48 fusiones de hojas taxonomicas (Option 1A) que reducen el vocabulario de 15.347 a 15.300 hojas.

La cabeza de fusión `head_slot1_v3_26_mmi.onnx` incorpora un adaptador residual MLP y LayerNorm en FP32 exacto, con deriva cero de `z_post` frente a PyTorch FP32. Incluye una calibracion de visualizacion Beta suave (`V3-11`) con parametros por especie (a=0,880640, b=0,979115, c=0,944051) y por género (a=1,167092, b=1,144634, c=2,180142), estrictamente monotona (0,0000% de inversiones), que reduce el ECE limpio de especie de 9,21 a 1,24 pp y el de género de 10,16 a 0,35 pp sobre OOF de fold-0 con 3 semillas. No se documentan detalles sobre el dataset de entrenamiento mas alla de "fotografías curadas de mariposas y polillas neotropicales" ni el numero de tokens o imagenes empleadas.

## Capacidades

- Clasificacion fine-grained de mariposas y polillas neotropicales de la tribu Ithomiini en 11.959 especies y 2.822 géneros.
- Deteccion y segmentacion de alas mediante el detector compartido `wing_seg_s2.onnx` (repositorio aparte).
- Extraccion de embeddings visuales con tres codificadores complementarios (BioCLIP 2.5-H, DINOv2-S, DINOv3-S).
- Fusión multi-backbone con calibracion de visualizacion Beta por especie y género.
- Inferencia completamente offline en navegador mediante onnxruntime-web (WASM) y en runtime nativo ORT.
- Verificacion de integridad por rangos de 32 MiB con SHA-256 para descarga en streaming.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Identificacion de campo sin conectividad: la aplicacion web del proyecto ejecuta el bundle completo en el navegador mediante WASM, permitiendo a biologos identificar especimenes en zonas remotas de la Amazonia sin acceso a red.
- Catalogacion de colecciones entomologicas: el modelo clasifica fotografias de alas contra un vocabulario de 11.959 especies, acelerando la digitalizacion de colecciones de museos y herbarios.
- Ciencia ciudadana: plataformas de observacion de lepidópteros pueden integrar el modelo para sugerir identificaciones automaticas a usuarios no expertos, con la calibracion Beta reduciendo falsos positivos en la confianza mostrada.
- Monitorizacion de biodiversidad: pipelines de trampas de camara o fotografias georreferenciadas pueden usar el modelo para detectar cambios en la distribucion de Ithomiini, con la calibracion post-geografica ajustando probabilidades por region.
- Investigacion taxonomica asistida: el vocabulario de 15.300 hojas con fusiones taxonomicas permite agrupar observaciones a nivel de especie o género segun la confianza, facilitando revisiones de grupos dificiles.
- Educacion y divulgacion: la demo publica en Hugging Face Spaces permite a estudiantes explorar la diversidad de Ithomiini subiendo fotografias y viendo la distribucion de probabilidad calibrada.
- Despliegue en dispositivos edge: el bundle comprimido con zstd y las partes de 32 MiB permiten cargar el modelo en navegadores moviles con memoria limitada, habilitando aplicaciones de campo en telefonos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Paridad fold-0 (31.133 filas, 3 semillas, serving s1701) | 99,976% de acuerdo top-1 de especie limpia (s1701: 99,980%; delta -0,00426 pp vs PyTorch FP32; deriva `z_post` 0,0) |
| 100 recortes reales fold-0 (Python ORT vs PyTorch FP32) | 100/100 (100,0%) de acuerdo top-1; max abs delta p_disp = 0,001559 |
| ECE especie limpia (fold-0 OOF, 3 semillas) | 9,21 → 1,24 pp (-7,97 pp) tras calibracion Beta V3-11 |
| ECE género limpio (fold-0 OOF, 3 semillas) | 10,16 → 0,35 pp (-9,81 pp) tras calibracion Beta V3-11 |
| Aceleracion de cabeza INT8 vs FP16 (WASM, 4 hilos) | 10,5x (32,91 → 3,14 ms) |
| Ahorro de tamano de cabeza (zstd -3, partes 32 MiB) | -21,67 MB (541,90 MB vs 563,57 MB FP16) |
| Bundle offline completo (wing_seg_s2 + bioclip25h_visual_int8 + 4 ficheros Option A) | 773,85 MB en plano (cifra truncada en la model card) |

No se han publicado resultados de benchmarks estandar de vision (ImageNet, iNaturalist, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el bundle completo en plano ocupa 773,85 MB, por lo que la inferencia en FP32 requiere aproximadamente 1,5-2 GB de memoria considerando activaciones y buffers intermedios; la cabeza INT8 reduce esta cifra.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para ejecucion nativa ORT; el diseno apunta a ejecucion en CPU/WASM, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: onnxruntime-web 1.30.0 (WASM, probado en Chromium 145), ONNX Runtime nativo (Python/C++), con ajuste recomendado `session.intra_op.allow_spinning = "0"` e `intra_op_num_threads = 1` sobre la cabeza INT8.
- Latencia: cabeza INT8 en WASM a 4 hilos: 3,14 ms (vs 32,91 ms FP16); latencia total del bundle no disponible en la informacion proporcionada.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| butterfly-id-slot1-fusion-onnx | Fusion 3 backbones ViT + cabeza MLP | no disponible (bundle ~774 MB) | Imagen 208-224 px | Mixta (DINOv3, Apache-2.0, MIT, CC BY-NC 4.0) | Hugging Face, 0 descargas |
| BioCLIP 2.5-H (Imageomics) | ViT-H/14 contrastivo imagen-texto | no disponible | Imagen 224 px | MIT | Hugging Face |
| DINOv3-S (Meta) | ViT-S/16 autosupervisado | ~21 M (estimado, no confirmado) | Imagen 208 px | DINOv3 License | Hugging Face |
| DINOv2-S/14 (Meta) | ViT-S/14 autosupervisado con registros | ~21 M (estimado, no confirmado) | Imagen 224 px | Apache-2.0 | Hugging Face |

La comparativa directa con clasificadores de mariposas especializados no esta disponible en la informacion proporcionada. El modelo se distingue por combinar tres codificadores con una cabeza de fusión calibrada y por su orientacion a inferencia offline en navegador, frente a los backbones individuales que ofrece cada repositorio de origen.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en Ithomiini neotropicales; no es un clasificador general de mariposas ni de otros insectos.
- La licencia es heterogénea: los derivados de DINOv3 (`w1d_pre384_fp16.onnx` y la rama `w1d` de la cabeza) quedan bajo la Meta DINOv3 License, que restringe el uso comercial; los pesos propios de la cabeza son CC BY-NC 4.0 (no comercial). El uso comercial del bundle completo requiere revision legal caso por caso.
- El modelo no procesa texto ni lenguaje: no soporta prompts, tool calling ni agentes.
- El vocabulario de 15.300 hojas incluye fusiones taxonomicas (48 merges Option 1A) que pueden agrupar especies morfologicamente similares y reducir la granularidad en grupos dificiles.
- La calibracion Beta V3-11 es post-geografica y esta ajustada sobre fold-0 OOF con 3 semillas; su generalizacion a regiones o temporadas no representadas en el dataset de entrenamiento no esta documentada.
- Riesgo de alucinacion taxonomica: al ser un clasificador cerrado, siempre asignara una de las 15.300 hojas, incluso ante imagenes fuera de distribucion (otras familias de lepidópteros, alas dañadas, fondos atipicos).
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-04), por lo que no hay evidencia de uso en produccion ni validacion independiente.
- La model card esta truncada en la seccion de benchmarks de navegador (cifra de bundle plano incompleta), lo que impide verificar el rendimiento WASM completo.
- No se documentan sesgos demograficos (no aplica), pero si posibles sesgos de muestreo geografico y taxonomico en el dataset de entrenamiento, no cuantificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fr4nzzch/butterfly-id-slot1-fusion-onnx
- Space de inferencia publica: https://huggingface.co/spaces/fr4nzzch/butterfly-id
- Aplicacion del proyecto: https://ithomiini-ikiam.com/identificar/
- Detector de alas: https://huggingface.co/fr4nzzch/butterfly-wing-detector-onnx
- Encoder BioCLIP 2.5-H INT8: https://huggingface.co/fr4nzzch/bioclip-2.5-vith14-visual-int8-onnx
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
