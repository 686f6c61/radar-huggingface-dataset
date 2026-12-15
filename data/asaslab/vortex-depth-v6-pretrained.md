# ASASLab/vortex-depth-v6-pretrained

## Resumen

Vortex-Depth-V6-Pretrained, con nombre en clave Cornerstone, es un modelo de estimacion de profundidad monoculo y segmentacion semantica de 6 clases desarrollado por ASASLab. Se trata de un estudiante de destilacion de conocimiento (teacher: DA3-Metric-Large) construido sobre un encoder EfficientViT-B1 con doble decoder de convolucion transpuesta, con 5,31 millones de parametros y una resolucion de entrada fija de 240 x 320 pixeles RGB.

Su relevancia radica en su proposito como base de fine-tuning: a diferencia de checkpoints entrenados solo con NYU Depth V2, V6 incorpora una etapa previa de preentrenamiento multidominio con SUN RGB-D y DIODE Indoor, lo que produce un prior de encoder mas rico que transfiere mejor a especializaciones posteriores. El propio linaje lo demuestra: un especialista de pasillo derivado de V6 alcanza 0,382 m de RMSE en LILocBench frente a 0,445 m del derivado de V5 (mejora relativa del 14 %).

Ademas, V6 es el mejor resultado del linaje en NYU Depth V2, con 0,519 m de RMSE, y esta pensado para despliegue en robotica de interior con latencias de ~5 ms en Jetson Orin Nano con TensorRT FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT-B1 encoder + doble decoder de convolucion transpuesta |
| Parametros totales | 5,31 x 10^6 (5,31 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (TensorRT); no se detallan otras |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); tamano del repo 0,1 GB |
| Entrada | RGB, 240 x 320, normalizacion ImageNet dentro del forward |
| Salida | Profundidad [B, 1, 240, 320] en metros; segmentacion [B, 6, 240, 320] logits |
| Pipeline | depth-estimation |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de vision encoder-decoder: encoder EfficientViT-B1 y dos cabezales decoder de convolucion transpuesta que producen simultaneamente un mapa de profundidad metrico en metros y logits de segmentacion de 6 clases. El estudiante se entrena mediante destilacion de conocimiento con DA3-Metric-Large como teacher.

El entrenamiento es en dos etapas. La etapa 1 (preentrenamiento multidominio) dura 50 epocas sobre SUN RGB-D (~10.000 frames), DIODE Indoor (~8.000 frames) y NYU Depth V2, con el pipeline de aumento de datos de V5; el checkpoint se tomo en la epoca 38/50 (job HPC 3093046). La etapa 2 (fine-tuning en NYU) dura 200 epocas solo sobre NYU Depth V2 (1.159 imagenes de train), con snapshot en la epoca 154/200 por limite de walltime (job HPC 3098656). Se usa AdamW con LR de encoder 3 x 10^-5, LR de decoder 3 x 10^-4, cosine annealing, batch size 16 y encoder congelado las primeras 5 epocas. El hardware fue NVIDIA L40S 48 GB (NYU Greene HPC, particion l40s_public).

Una innovacion tecnica destacable es la guarda en la funcion de perdida de entropia cruzada: como SUN RGB-D y DIODE Indoor no tienen anotaciones de segmentacion, la supervision de segmentacion se omite en esos batches; sin la guarda, `nn.CrossEntropyLoss(ignore_index=255)` devuelve NaN en batches completamente ignorados y propaga el NaN por la perdida multitarea, rompiendo el optimizador.

## Capacidades

- Estimacion de profundidad monoculo metrica (salida en metros) a 240 x 320.
- Segmentacion semantica de 6 clases en paralelo a la profundidad.
- Preentrenamiento multidominio (interior de NYU, SUN RGB-D y DIODE Indoor) que mejora la transferencia a dominios nuevos.
- Disenado como base de fine-tuning para especialistas de dominio (pasillos, habitaciones, etc.).
- Inferencia de baja latencia (~5 ms en Jetson Orin Nano con TensorRT FP16), apta para robotica embebida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es un modelo puramente de vision.
- No hay informacion sobre capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Navegacion de robots de interior bajo fallo de sensores de profundidad: el modelo reconstruye profundidad monoculo a ~5 ms por frame en Jetson Orin Nano, permitiendo al robot mantener la percepcion cuando el sensor de profundidad hardware falla (contexto del pipeline bootstrap-perception).
- Base de fine-tuning para especialistas de dominio: cargando el checkpoint (`best_depth_v6.pt`) y continuando el entrenamiento 30-50 epocas con LR de encoder 3e-5 y LR de decoder 3e-4, se obtienen especialistas como el de pasillos (v9-corridor) que alcanza 0,382 m de RMSE en LILocBench.
- Segmentacion semantica de interior en tiempo real: el cabezal de 6 clases permite clasificar superficies (suelo, pared, muebles, etc.) junto con la profundidad en un unico forward pass, util para planificacion de trayectorias.
- Percepcion para drones o plataformas moviles con computo limitado: 5,31 M de parametros y 0,1 GB de repo hacen viable el despliegue en dispositivos edge con TensorRT FP16.
- Investigacion en destilacion de conocimiento para vision: el par teacher (DA3-Metric-Large) y student (V6) sirve como referencia reproducible de destilacion multitarea con datos parcialmente anotados.
- Prototipado rapido de pipelines de profundidad con PyTorch: al ser un modelo pequeno con API de `build_student` y configuracion explicita, permite iterar sobre datasets propios sin gran coste de infraestructura.
- Benchmark interno de transferencia entre dominios: comparar V6 (preentrenado multidominio) frente a V5 (solo NYU) en un dominio nuevo es un protocolo concreto de evaluacion de la utilidad del preentrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Monocular Indoor Depth Estimation | NYU Depth V2 (val) | RMSE (m) | 0,519 |
| Segmentacion 6 clases | NYU Depth V2 (val) | mIoU (%) | 48,5 |

Contexto del linaje aportado por el autor: V6 tiene el RMSE mas bajo del linaje en NYU (0,519 m). La regresion de mIoU frente a vortex-depth-v5-general (63,7 %) se atribuye a efectos de supervision mixta durante el preentrenamiento multidominio (SUN RGB-D y DIODE Indoor carecen de anotaciones de segmentacion). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,31 M de parametros, el modelo es del orden de decenas de MB en FP16 y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA L40S 48 GB (usada en entrenamiento); Jetson Orin Nano con TensorRT FP16 para inferencia (~5 ms).
- Cabe en GPU consumer: si, por su tamano reducido (5,31 M de parametros); no se especifican modelos concretos.
- Opciones de despliegue: PyTorch nativo y TensorRT FP16; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: ~5 ms por inferencia en Jetson Orin Nano con TensorRT FP16 (dato del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento NYU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vortex-depth-v6-pretrained (Cornerstone) | 5,31 M | 240 x 320 RGB | RMSE 0,519 m; mIoU 48,5 % | MIT | Hugging Face |
| vortex-depth-v5-general (Atlas) | no disponible | no disponible | mIoU 63,7 % (mejor segmentacion) | MIT | Hugging Face |
| vortex-depth-v9-corridor (Lighthouse) | no disponible | no disponible | LILocBench 0,382 m (especialista pasillo) | MIT | Hugging Face |

No se dispone de comparativas con modelos externos al linaje en la informacion proporcionada.

## Limitaciones y advertencias

- La segmentacion de 6 clases empeora respecto a V5 (48,5 % frente a 63,7 % de mIoU) por la supervision mixta del preentrenamiento multidominio; para despliegues que prioricen segmentacion general se recomienda V5 (Atlas).
- Resolucion de entrada fija de 240 x 320: no se documenta soporte para resoluciones mayores ni comportamiento fuera de ese tamano.
- Entrenado solo con datos de interior (NYU, SUN RGB-D, DIODE Indoor); el rendimiento en exteriores no esta documentado.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni agentes.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- El checkpoint se tomo antes de completar las epocas planificadas (38/50 en etapa 1 y 154/200 en etapa 2 por walltime), por lo que no es el estado final del entrenamiento.
- Licencia MIT: permite uso comercial, pero se recomienda citar el repositorio del proyecto.
- No hay informacion sobre sesgos, riesgos de alucinacion (no aplica a vision) ni evaluacion en dominios no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/ASASLab/vortex-depth-v6-pretrained
- Codigo: https://github.com/Nishant-ZFYII/ml_inference
- Documentacion: https://nishant-zfyii.github.io/ml_inference/
- Pagina del modelo V6: https://nishant-zfyii.github.io/ml_inference/models/v6-sun-diode-pretrain
- Checkpoint general recomendado (V5 Atlas): https://huggingface.co/ASASLab/vortex-depth-v5-general
- Especialista de pasillo derivado (V9 Lighthouse): https://huggingface.co/ASASLab/vortex-depth-v9-corridor
