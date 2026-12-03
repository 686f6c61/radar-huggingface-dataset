# gtc-hf/aqirp-sapiens2-pose-1b

## Resumen

AQIRP Sapiens2-1B pose es un ajuste fino del modelo de estimación de pose humana `facebook/sapiens2-pose-1b` de Meta, especializado en la detección de 23 puntos clave (keypoints) sobre grabaciones multivista de movimiento. El modelo lo publica el usuario `gtc-hf` y está pensado para sustituir la cabeza de 308 keypoints del modelo base (esquema Goliath) por una cabeza reducida de 23 articulaciones (17 del cuerpo COCO-WholeBody más 6 puntos del pie), definida en un fichero `keypoints.json` adjunto. El backbone, el tamaño de entrada y el códec de decodificación son los del modelo base.

El modelo resuelve un problema concreto: adaptar un detector de pose de propósito general a un dominio muy específico (tareas de movimiento clínico y deportivo grabadas con 8 cámaras sincronizadas en dos salas) y a un esqueleto de 23 articulaciones, lo que reduce el coste de postproceso y mejora la precisión en ese dominio. Sobre el conjunto de test de personas no vistas durante el entrenamiento, el ajuste eleva el AP de 89,0 a 97,4 y reduce el error de proyección 2D (EPE) de 7,28 a 3,90 píxeles, con una mejora notable en la sala grande (MPJPE multivista de 21,9 a 12,9 mm).

Es relevante ahora porque demuestra que un ajuste fino relativamente corto (30.000 iteraciones, dos H100) sobre un modelo fundacional de pose puede llevar el rendimiento a niveles de producción en un dominio vertical, manteniendo la licencia Sapiens2 del modelo original. El checkpoint publicado corresponde a la iteración 19.000, seleccionada por su rendimiento en el subconjunto de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sapiens2 (backbone transformer para pose estimation, cabeza de decodificación convolucional `conv_pose`) |
| Parámetros totales | 1.519.706.919 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 1024x768) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, sin variantes GGUF/ONNX documentadas) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | sapiens2-license (Sapiens2 License, `LICENSE.md`) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/sapiens2-pose-1b` y conserva su backbone y su pipeline de inferencia. La única modificación estructural es la cabeza de decodificación: `decode_head.conv_pose` pasa a tener forma `[23, 256, 1, 1]` en lugar de las 308 salidas del esquema Goliath del modelo base. La configuración de referencia es `sapiens2_1b_keypoints308_shutterstock_goliath_3po-1024x768.py` del repositorio oficial `facebookresearch/sapiens2`, con `model.decode_head.out_channels = 23`. La entrada sigue el protocolo del modelo base: recorte de la persona con caja expandida 1,25x, transformación afín UDP a 1024x768 (alto x ancho), normalización con media y desviación estándar de ImageNet y orden de canales RGB. La decodificación es UDPHeatmap sobre mapas de calor de 256x192 con sigma 6. No se emplea flip test ni en entrenamiento ni en evaluación.

El entrenamiento usa el pipeline oficial de Sapiens2 pose con las aumentaciones estándar (flip, medio cuerpo, escala 0,5-1,5, rotación de 80 grados, fotométricas, desenfoque y coarse dropout), AdamW con learning rate 1e-4, layer decay 0,9, weight decay 0,1, 30.000 iteraciones con batch 32 y decaimiento polinómico, sobre 2 GPU H100. Los datos son grabaciones sincronizadas de 8 cámaras de tareas de movimiento clínico y deportivo en dos salas (una pequeña con tareas de cama, escritorio y caja, y una grande con marcha, saltos y lanzamientos). Las etiquetas son las proyecciones de la reconstrucción 3D multivista verificada de 23 articulaciones en cada vista. El split es por persona: 21 personas en entrenamiento (644.349 recortes), 3 en validación (25.411 recortes) y 26 en test (117.588 recortes), sin solapamiento de personas entre splits. El checkpoint publicado es la iteración 19.000 de 30.000.

## Capacidades

- Estimación de pose humana 2D con 23 articulaciones: 17 puntos del cuerpo COCO-WholeBody más 6 puntos del pie, según `keypoints.json`.
- Detección de keypoints sobre recortes de persona, con salida de mapas de calor UDPHeatmap de 256x192.
- Integración en pipelines multivista: las predicciones 2D por vista pueden triangularse (DLT) para obtener pose 3D, como demuestran las métricas MPJPE multivista.
- Funcionamiento en dos dominios de grabación distintos (sala pequeña con tareas de interior y sala grande con marcha, saltos y lanzamientos).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual de keypoint detection.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- Análisis de marcha clínica: el modelo estima 23 articulaciones por vista en grabaciones de 8 cámaras y permite reconstruir la pose 3D con DLT; la mejora de MPJPE de 21,9 a 12,9 mm en la sala grande lo hace adecuado para medir cinemática de marcha con precisión milimétrica.
- Evaluación de gestos deportivos: en tareas de saltos y lanzamientos de la sala grande, el EPE baja de 4,65 a 2,66 píxeles, lo que permite analizar la técnica con seguimiento articular fiable en vídeo multivista.
- Rehabilitación y seguimiento de ejercicios: con recortes de persona y cajas ground-truth, el AP de 97,4 sobre personas no vistas permite monitorizar la ejecución de ejercicios pautados en entornos controlados de dos salas.
- Captura de movimiento de bajo coste: al reducir el esqueleto a 23 articulaciones, simplifica el postproceso y la integración en motores de animación o herramientas de biomecánica que usan esquemas COCO-WholeBody.
- Investigación en visión por computador: sirve como baseline ajustado para experimentos de pose multivista, con receta de entrenamiento y métricas de validación publicadas (`train_config.yaml`, `best_val.json`).
- Anotación asistida de datasets: el modelo puede preetiquetar recortes de persona con 23 keypoints y reducir el trabajo manual de anotación en nuevos conjuntos de movimiento clínico o deportivo.
- Despliegue en pipelines de análisis de vídeo por lotes: al ser un modelo de 1,5 mil millones de parámetros con pesos safetensors, puede ejecutarse en GPUs de centro de datos para procesar grandes volúmenes de recortes de cámara.

## Benchmarks y rendimiento

Resultados publicados en la model card, con cajas ground-truth. Test: 26 personas, 117.588 recortes. AP = COCO OKS AP con 23 articulaciones y sigmas COCO-WholeBody; EPE = error medio de articulación 2D en píxeles; MPJPE multivista = DLT de las predicciones 2D de todas las vistas frente a la etiqueta 3D.

| Conjunto | AP | EPE (px) | MPJPE multivista (mm) |
|---|---|---|---|
| Modelo base zero-shot (23 de las 308 cabezas) | 89,0 | 7,28 | 16,7 |
| Este modelo (test) | 97,4 | 3,90 | 12,3 |
| Sala pequeña: base -> este | 88,7 -> 97,4 | 8,95 -> 4,69 | 13,2 -> 11,9 |
| Sala grande: base -> este | 89,3 -> 97,4 | 4,65 -> 2,66 | 21,9 -> 12,9 |
| Validación (3 personas, 25.411 recortes): base -> este | 86,5 -> 96,8 | 7,95 -> 3,56 | 24,0 -> 14,1 |

Según la model card, ninguna de las 156 comparaciones AP/EPE sobre los 78 grupos de test empeoró respecto al modelo base, ni ninguna de las 105 comparaciones de validación. No se han publicado otros benchmarks (por ejemplo MMLU, HumanEval o GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,52 mil millones de parámetros en safetensors (6,1 GB de repositorio), la inferencia en precisión completa requiere del orden de 6 GB de pesos más memoria de activaciones para entradas de 1024x768.
- GPU recomendadas: el entrenamiento se realizó con 2x H100; para inferencia se puede usar cualquier GPU con suficiente VRAM para el backbone y los mapas de calor de 256x192.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; el tamaño de pesos en safetensors (6,1 GB) sugiere que podría caber en GPUs con 8-12 GB, pero no hay confirmación del autor.
- Opciones de despliegue: el modelo se carga con la configuración del repositorio `facebookresearch/sapiens2` y la librería `sapiens2`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AQIRP Sapiens2-1B pose (este modelo) | 1.519.706.919 | imagen 1024x768, 23 keypoints | AP 97,4; EPE 3,90 px; MPJPE 12,3 mm (test) | sapiens2-license | Hugging Face (`gtc-hf/aqirp-sapiens2-pose-1b`) |
| facebook/sapiens2-pose-1b (base) | no disponible | imagen 1024x768, 308 keypoints | AP 89,0; EPE 7,28 px; MPJPE 16,7 mm (zero-shot, 23 cabezas) | sapiens2-license | Hugging Face (`facebook/sapiens2-pose-1b`) |
| Otros modelos de keypoint detection | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con el modelo base, del que se dispone de métricas en la misma evaluación. No se han proporcionado datos de otros modelos de estimación de pose comparables.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a dos salas concretas y a 21 personas; el rendimiento puede degradarse en otros entornos, iluminaciones, cámaras o poblaciones no representadas.
- Riesgo de alucinación: como modelo de visión, puede producir keypoints incorrectos en oclusiones, recortes mal encuadrados o posturas fuera de distribución; las métricas publicadas usan cajas ground-truth, por lo que el rendimiento con detectores de persona reales puede ser inferior.
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo no procesa lenguaje y no tiene capacidades multilingües.
- Restricciones de licencia: la Sapiens2 License prohíbe, entre otros usos, la vigilancia, la identificación biométrica o reidentificación de personas y la inferencia de información sanitaria o sensible sin consentimiento. Cualquier redistribución debe mantener la licencia.
- Caveat para producción: el checkpoint es la iteración 19.000 de 30.000, seleccionada por validación; no se documentan pruebas de robustez fuera del dominio ni con cajas de persona predichas.
- El modelo requiere reproducir la configuración del repositorio `sapiens2` con `out_channels = 23`; no se proporciona un pipeline de carga autónomo más allá de los ficheros publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gtc-hf/aqirp-sapiens2-pose-1b
- Modelo base: https://huggingface.co/facebook/sapiens2-pose-1b
- Repositorio oficial de Sapiens2: https://github.com/facebookresearch/sapiens2
- Licencia Sapiens2: `LICENSE.md` en el repositorio del modelo
