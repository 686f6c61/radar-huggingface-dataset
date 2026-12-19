# fr4nzzch/butterfly-id-slot1-fusion-onnx

## Resumen

`fr4nzzch/butterfly-id-slot1-fusion-onnx` es un paquete de artefactos ONNX para la identificacion de mariposas y polillas neotropicales (en particular de la tribu Ithomiini) mediante fusion de tres backbones visuales: BioCLIP 2.5-H (INT8), DINOv2-S/14 y Meta DINOv3-S/16. Lo desarrolla el usuario de Hugging Face `fr4nzzch` para el identificador Ikiam / Ithomiini y su Space de inferencia publico, con el objetivo de ejecutar la clasificacion completamente en el navegador (offline) usando `onnxruntime-web` y WASM.

El repositorio no contiene un modelo generativo, sino los pesos y cabeceras de un clasificador de imagenes especializado: dos extractores de caracteristicas en FP16 (`w1c_pre384_fp16.onnx` y `w1d_pre384_fp16.onnx`), una cabecera de fusion cuantizada a INT8 (`head_slot1_v3_26_mmi.onnx`) y un JSON de metadatos con vocabulario y calibracion (`head_slot1_v3_26_int8.json`). El vocabulario cubre 15.347 hojas crudas (15.300 tras fusiones), 11.965 especies crudas (11.959 tras fusiones) y 2.822 generos.

Su relevancia actual reside en la combinacion de un dominio taxonomico muy especifico (lepidopteros neotropicales) con un diseno de despliegue en cliente: cuantizacion INT8 de la cabecera, particionado en trozos de 32 MiB con hashes SHA-256 para verificacion por rangos HTTP, y calibracion Beta monótona de las probabilidades mostradas para reducir el error de calibracion esperado (ECE) de 9,21 a 1,24 puntos porcentuales en especies.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion de 3 backbones visuales (BioCLIP 2.5-H ViT-H/14 INT8 + DINOv2-S/14 + DINOv3-S/16) con cabecera MLP y adaptador residual FP32 |
| Parametros totales | No disponible (el repositorio publica tamanos en bytes, no recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entradas de imagen 224x224 y 208x208) |
| Tipos de cuantizacion | FP16 para los backbones `w1c` y `w1d`; INT8 simetrico por fila (`DynamicQuantizeLinear` + `MatMulInteger`, opset 17) para la cabecera; INT8 para el encoder BioCLIP compartido |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | `dinov3-license` (Meta DINOv3 License) para derivados `w1d`; Apache-2.0 para `w1c`; MIT para BioCLIP 2.5; CC BY-NC 4.0 para la cabecera propia del proyecto |
| Formato de pesos | ONNX (opset 17, IR-8) + JSON de metadatos; particionado en trozos de 32 MiB con `zstd -3` |

## Arquitectura y entrenamiento

El sistema es un ensamblaje de clasificacion por fusion de caracteristicas. Tres encoders visuales extraen representaciones de la imagen: BioCLIP 2.5-H (ViT-H/14, cuantizado a INT8, alojado en otro repositorio), DINOv2-S/14 (`vit_small_patch14_reg4_dinov2`, entrada 224x224 normalizada ImageNet) y Meta DINOv3-S/16 (`vit_small_patch16_dinov3.lvd1689m`, entrada 208x208 con interpolacion bilineal `align_corners=False, antialias=False`). Las tres ramas se combinan en una cabecera de fusion con pesos `50/25/25` (BioCLIP 2.5-H, DINOv2-S `w1c`, DINOv3-S `w1d`), un umbral de decision `T_disp = 0.97` y 48 fusiones de hojas segun la opcion 1A.

La cabecera `head_slot1_v3_26_mmi.onnx` se ha cuantizado a INT8 por fila simetrica con `DynamicQuantizeLinear` y `MatMulInteger`, manteniendo en FP32 exacto el adaptador residual MLP y la LayerNorm, con una deriva `z_post` de 0,0 frente a PyTorch FP32. Incluye una calibracion Beta suave (`V3-11`) estrictamente monotona (0,0000 % de inversiones) aplicada solo a la visualizacion posterior a la geografia, con parametros `species: a=0.880640, b=0.979115, c=0.944051` y `genus: a=1.167092, b=1.144634, c=2.180142`. La cabecera se entreno sobre fotografias curadas de mariposas y polillas neotropicales; no se detalla el numero de tokens ni el procedimiento de optimizacion (RLHF/DPO no aplica en un clasificador).

## Capacidades

- Clasificacion de imagenes de lepidopteros neotropicales a nivel de especie y genero, con un vocabulario de 11.959 especies de visualizacion y 2.822 generos.
- Fusion multimodal de tres representaciones visuales complementarias (BioCLIP para taxonomia biologica, DINOv2 y DINOv3 para rasgos visuales generales).
- Deteccion previa de ala mediante el detector compartido `wing_seg_s2.onnx` (alojado en `fr4nzzch/butterfly-wing-detector-onnx`).
- Calibracion de probabilidades mostradas mediante regresion Beta monotona para reducir el ECE.
- Ejecucion offline en navegador con `onnxruntime-web` (WASM), con verificacion de integridad por rangos HTTP mediante hashes SHA-256 por trozo de 32 MiB.
- Salida con probabilidades calibradas y umbral de decision `T_disp = 0.97`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Identificacion de campo en navegador sin conexion: un biologo o aficionado sube una foto de una mariposa desde el movil y el paquete ONNX (773,85 MB en el bundle completo) se ejecuta en WASM con `onnxruntime-web`, sin enviar imagenes a un servidor, gracias a la verificacion por trozos de 32 MiB.
- Catalogacion de colecciones entomologicas: procesar lotes de fotografias de ejemplares de museo para asignar especie y genero con probabilidades calibradas, usando el umbral `T_disp = 0.97` para derivar a revision humana los casos dudosos.
- Ciencia ciudadana y aplicaciones de avistamiento: integrar el clasificador en una app de campo para Ithomiini y lepidopteros neotropicales, aprovechando el vocabulario de 11.959 especies y la calibracion Beta para mostrar confianza realista al usuario.
- Monitorizacion de biodiversidad en proyectos de conservacion: desplegar el bundle en dispositivos edge o en el Space de Hugging Face para clasificar imagenes de trampas de camara o transectos, con la rama BioCLIP 2.5-H aportando sesgo taxonomico biologico.
- Investigacion taxonomica asistida: usar las probabilidades por genero y especie como preetiquetado en flujos de curaduria, con la opcion de revisar las 48 fusiones de hojas de la opcion 1A para entender agrupaciones ambiguas.
- Despliegue en entornos con GPU limitada o sin GPU: al ser un clasificador de ~124 MB en backbones FP16 mas 35 MB de cabecera INT8, puede ejecutarse en CPU con ORT nativo (recomendado `intra_op_num_threads = 1` y `session.intra_op.allow_spinning = "0"`), evitando infraestructura de servidor.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Paridad fold-0 (31.133 filas desbloqueadas, media de 3 semillas / serving `s1701`) | 99,976 % de acuerdo top-1 en especie limpia (`s1701`: 99,980 %; delta de -0,00426 pp frente a PyTorch FP32; deriva `z_post` de 0,0) |
| 100 recortes reales desbloqueados de fold-0 (Python ORT vs PyTorch FP32) | 100/100 (100,0 %) de acuerdo top-1; max `|delta p_disp|` = 0,001559 |
| ECE de especie limpia (fold-0 OOF, 3 semillas) | 9,21 pp antes de calibracion; 1,24 pp despues (-7,97 pp) |
| ECE de genero (fold-0 OOF, 3 semillas) | 10,16 pp antes de calibracion; 0,35 pp despues (-9,81 pp) |
| Inferencia de cabecera en WASM a 4 hilos | 32,91 ms -> 3,14 ms (aceleracion 10,5x) |
| Ahorro de tamano de la cabecera INT8 vs FP16 | -21,67 MB en bundle zstd -3 (541,90 MB vs 563,57 MB) |
| Tamano del bundle offline completo (wing_seg + BioCLIP + 4 ficheros de la opcion A) | 773,85 MB en claro |

No se han publicado resultados de benchmarks estandar (ImageNet, MMLU, etc.) en la informacion disponible; las metricas anteriores son de paridad y calibracion sobre el conjunto propio del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto de pesos del repositorio suma ~124,9 MB en claro (43,44 MB `w1c`, 45,54 MB `w1d`, 35,06 MB cabecera, 0,85 MB JSON); con el encoder BioCLIP 2.5-H INT8 y el detector de ala el bundle completo alcanza 773,85 MB en claro. La huella en memoria es del orden de 1 GB o menos, apta para CPU.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en CPU/WASM. Cualquier GPU consumer (RTX 3060 o superior) o incluso integrada es suficiente para la carga de trabajo.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU y en navegador via WASM.
- Opciones de despliegue: `onnxruntime-web@1.30.0` (Chromium 145 verificado), ONNX Runtime nativo en Python, y despliegue como Space de Hugging Face. Configuracion recomendada en ORT nativo: `session.intra_op.allow_spinning = "0"` con `intra_op_num_threads = 1` para la cabecera.
- Latencia y throughput estimados: cabecera en WASM a 4 hilos en 3,14 ms; no se publican latencias del pipeline completo (deteccion de ala, tres encoders y cabecera).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `butterfly-id-slot1-fusion-onnx` | Clasificador de lepidopteros por fusion de 3 backbones | ~125 MB en claro (backbones FP16 + cabecera INT8) | Imagenes 224x224 y 208x208 | 99,976 % de paridad top-1 vs PyTorch FP32; ECE de especie 1,24 pp | Mixta: DINOv3 License, Apache-2.0, MIT, CC BY-NC 4.0 | Hugging Face y Space publico |
| BioCLIP 2.5-H (solo) | Clasificador de vision biologica | No disponible | Imagen | No disponible en la informacion proporcionada | MIT | Hugging Face (`fr4nzzch/bioclip-2.5-vith14-visual-int8-onnx`) |
| DINOv2-S/14 (solo) | Backbone visual auto-supervisado | ~21 M (referencia de la familia; no confirmado en la ficha) | Imagen 224x224 | No disponible | Apache-2.0 | Hugging Face |
| DINOv3-S/16 (solo) | Backbone visual auto-supervisado | No disponible | Imagen 208x208 | No disponible | Meta DINOv3 License | Hugging Face |

La comparativa es cualitativa: el paquete no publica metricas frente a los backbones individuales, solo la paridad de la cabecera cuantizada frente a la version PyTorch FP32 del mismo sistema.

## Limitaciones y advertencias

- Dominio muy restringido: solo lepidopteros neotropicales (Ithomiini y afines); fuera de ese ambito las predicciones no son fiables.
- Licencia mixta y restrictiva: los derivados de DINOv3 (`w1d` y pesos `w1d` dentro de la cabecera) estan sujetos a la Meta DINOv3 License, y la cabecera propia es CC BY-NC 4.0, lo que impide uso comercial directo de la cabecera sin autorizacion.
- El modelo no es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa de ese tipo es erronea.
- Riesgo de alucinacion taxonomica: al ser un clasificador cerrado de 11.959 especies, siempre devuelve alguna etiqueta del vocabulario aunque la imagen no corresponda a ninguna especie conocida; el umbral `T_disp = 0.97` y la calibracion Beta mitigan pero no eliminan este riesgo.
- Dependencia de la deteccion de ala previa (`wing_seg_s2.onnx`): imagenes con alas mal segmentadas o especimenes danados degradan la precision.
- La calibracion Beta se aplica solo a la visualizacion posterior a la geografia; no debe interpretarse como calibracion nativa de la distribucion del modelo.
- Los datos de entrenamiento son fotografias curadas de mariposas y polillas neotropicales; no se documenta composicion, sesgos geograficos ni de iluminacion.
- El bundle offline completo ocupa 773,85 MB en claro, lo que puede ser prohibitivo en navegadores moviles con memoria limitada.
- No hay informacion sobre latencia del pipeline completo ni sobre el rendimiento en dispositivos de gama baja.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fr4nzzch/butterfly-id-slot1-fusion-onnx
- Identificador web Ikiam / Ithomiini: https://ithomiini-ikiam.com/identificar/
- Space de inferencia: https://huggingface.co/spaces/fr4nzzch/butterfly-id
- Detector de ala compartido: https://huggingface.co/fr4nzzch/butterfly-wing-detector-onnx
- Encoder BioCLIP 2.5-H INT8: https://huggingface.co/fr4nzzch/bioclip-2.5-vith14-visual-int8-onnx
- Licencia Meta DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
