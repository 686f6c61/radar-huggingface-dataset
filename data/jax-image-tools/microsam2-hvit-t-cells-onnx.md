# jax-image-tools/microsam2-hvit-t-cells-onnx

## Resumen

`jax-image-tools/microsam2-hvit-t-cells-onnx` es una exportacion a ONNX del modelo µSAM2 `hvit_t_cells` de micro-sam 2.0.2, un SAM 2.1 Hiera `hvit_t` afinado especificamente para segmentacion de celulas en imagenes de microscopia. El modelo base es `facebook/sam2.1-hiera-tiny` y el resultado se distribuye como un conjunto de grafos ONNX disenados para ejecutarse en el navegador mediante `onnxruntime-web` con WebGPU.

La relevancia de esta ficha radica en que traslada un pipeline completo de segmentacion interactiva y automatica (2-D y 3-D, con propagacion de prompts a traves de pilas z y series temporales) a un entorno puramente web, sin backend Python. El repositorio ocupa 0,4 GB e incluye variantes en fp32, fp16 y fp16w para cada grafo (encoder de vision, decodificadores de mascara, atencion de memoria, encoder de memoria y decodificador UniSAM2).

No es un modelo de lenguaje: es un modelo de vision para generacion de mascaras (`mask-generation`), por lo que las filas de idiomas y parametros activos no aplican en el sentido habitual. La licencia es MIT y el autor es `jax-image-tools`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera `hvit_t` (vision transformer jerarquico) afinado por micro-sam para celulas; exportado como grafos ONNX |
| Parametros totales | no disponible (el repo pesa 0,4 GB; el encoder de vision fp32 ocupa 104,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen 1024x1024 y pilas z de profundidad variable |
| Tipos de cuantizacion | fp32, fp16 (aritmetica fp16) y fp16w (pesos fp16 con aritmetica fp32); todas las entradas y salidas de los grafos son float32 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (multiples grafos: `vision_encoder`, `mask_decoder`, `mask_decoder_single`, `memory_attention`, `memory_encoder`, `unisam2_decoder`) |

## Arquitectura y entrenamiento

El modelo deriva de `facebook/sam2.1-hiera-tiny`, un SAM 2.1 con backbone Hiera de tamano tiny, y ha sido afinado por el proyecto micro-sam (version 2.0.2) sobre datos de microscopia para la tarea de segmentacion de celulas (`hvit_t_cells`). La exportacion a ONNX descompone el pipeline en grafos independientes: un `vision_encoder` que recibe `pixel_values` de forma (1, 3, 1024, 1024) y produce caracteristicas multiescala (`feats0`, `feats1`, `feats2` y embeddings posicionales); un `mask_decoder` y un `mask_decoder_single` que combinan esas caracteristicas con puntos, cajas y etiquetas de prompt; un `memory_encoder` y un `memory_attention` que implementan el mecanismo de memoria de SAM 2 para propagacion entre fotogramas o cortes; y un `unisam2_decoder` que genera predicciones de instancia (foreground, distancias dirigidas dz/dy/dx y boundary) para segmentacion automatica.

El pipeline de inferencia reproduce el comportamiento de micro-sam: normalizacion por percentiles 2/98, redimensionado del lado mayor a 1024 con relleno inferior/derecho, normalizacion ImageNet, banco de memoria con `num_maskmem` de 7 fotogramas, bloqueo en z de 4 cortes con halo de 2 y post-procesado basado en flujo en modo "sparse". La fidelidad frente a PyTorch esta verificada: en fp32 el IoU por fotograma es 1,000000 en cadenas de 4 grafos sobre 8 fotogramas, y el IoU emparejado en segmentacion automatica 2-D y 3-D es de 0,9999 y 0,9996 respectivamente, con F1@0.5 de 1,0000. En fp16w el peor IoU por fotograma es 0,999400. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO (no aplica a un modelo de segmentacion).

## Capacidades

- Segmentacion interactiva 2-D a partir de puntos positivos/negativos y cajas, con etiquetas 1 (positivo), 0 (negativo), 2/3 (esquinas de caja) y -1 (padding).
- Segmentacion automatica de instancias 2-D y 3-D mediante el decodificador UniSAM2 (foreground, distancias dirigidas y boundary).
- Propagacion de prompts a traves de pilas z (3-D) y series temporales mediante el banco de memoria y la atencion de memoria de SAM 2.
- Generacion de multiples mascaras candidatas con puntuaciones de IoU (`iou_scores`) y logits de puntuacion de objeto (`object_score_logits`).
- Ejecucion en navegador con `onnxruntime-web` y WebGPU, sin dependencia de Python en tiempo de inferencia.
- Preprocesado y post-procesado documentados en `constants.json` (normalizacion, redimensionado, umbrales de foreground y densidad, tamano minimo, iteraciones).
- No dispone de capacidades de generacion de texto, razonamiento linguistico, codigo, tool calling ni agentes.

## Casos de uso

- Anotacion interactiva de celulas en el navegador: un investigador carga una imagen de microscopia y hace clic sobre celulas para obtener mascaras en tiempo real gracias a los grafos ONNX ejecutados con WebGPU, sin instalar Python ni CUDA.
- Segmentacion automatica de nucleos en 2-D: el decodificador UniSAM2 y el post-procesado en JS permiten obtener instancias completas (110 objetos en la validacion frente a micro-sam) para cuantificar densidad celular en un visor web.
- Propagacion en pilas z de microscopia 3-D: el banco de memoria y la atencion de memoria propagan una mascara semilla a traves de cortes z (bloques de 4 con halo de 2), util para reconstruir volumenes celulares.
- Seguimiento en series temporales: al tratar cada fotograma como un corte de video, el modelo propaga mascaras entre fotogramas consecutivos, adecuado para analisis de migracion celular en time-lapse.
- Herramientas de analisis de imagen en aplicaciones web cientificas: integracion en cuadernos o visores basados en navegador para segmentar y medir celulas sin backend, aprovechando que el repo pesa 0,4 GB y las variantes fp16w reducen el encoder a 52,6 MB.
- Validacion de pipelines de segmentacion en entornos sin GPU dedicada: la variante fp16w mantiene fidelidad (IoU 0,9996 en segmentacion automatica 2-D) y es la opcion segura en WebGPU, permitiendo pruebas en portatiles.
- Generacion de datasets de entrenamiento: uso del modo automatico para pre-anotar imagenes de microscopia antes de revision humana, con umbrales de post-procesado configurables en `constants.json`.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad frente a PyTorch/micro-sam 2.0.2, no de benchmarks publicos estandar (MMLU, HumanEval, etc., no aplican). Se presentan las comprobaciones reportadas por el autor:

| Variante | Comprobacion | Resultado |
|---|---|---|
| fp16 | 4 grafos de video encadenados sobre 8 fotogramas vs PyTorch HF | peor IoU por fotograma 1,000000; peor error absoluto de logit 9,39e-02 |
| fp16w | 4 grafos de video encadenados sobre 8 fotogramas vs PyTorch HF | peor IoU por fotograma 0,999400; peor error absoluto de logit 1,09e-01 |
| fp32 | 4 grafos de video encadenados sobre 8 fotogramas vs PyTorch HF | peor IoU por fotograma 1,000000; peor error absoluto de logit 2,71e-02 |
| fp32 | embedding de imagen vs micro-sam | coseno 1,000000 |
| fp32 | mascaras 2-D por caja/punto vs micro-sam (8 objetos) | IoU caja media 1,0000; IoU punto medio 1,0000 |
| fp32 | automatico 2-D (UniSAM2 + post-procesado JS) vs micro-sam AIS | 110 vs 110 objetos; IoU emparejado 0,9999; F1@0.5 1,0000; acuerdo de foreground 0,999975 |
| fp32 | automatico 3-D vs micro-sam AIS | 6 vs 6 objetos; IoU emparejado 0,9996; F1@0.5 1,0000; acuerdo de foreground 0,999979 |
| fp32 | propagacion 3-D de caja (3 objetos, 8 cortes) vs micro-sam | IoU medio 0,9991; minimo 0,9978 |
| fp16w | mascaras 2-D por caja/punto vs micro-sam (8 objetos) | IoU caja medio 1,0000 (min 0,9996); IoU punto medio 0,9997 (min 0,9989) |
| fp16w | automatico 2-D vs micro-sam AIS | 110 vs 110 objetos; IoU emparejado 0,9996; F1@0.5 1,0000 |
| fp16w | propagacion 3-D de caja (3 objetos, 8 cortes) vs micro-sam | IoU medio 0,9990; minimo 0,9978 |

Nota del autor: el backend CPU de onnxruntime calcula los grafos fp16 en fp32, por lo que las filas fp16 certifican la conversion, no los kernels de WebGPU; fp16w no tiene esa brecha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por tamanos de grafo, el encoder de vision fp32 ocupa 104,5 MB y fp16w 52,6 MB; el conjunto completo de grafos fp32 ronda los 200 MB y las variantes fp16w aproximadamente la mitad, mas las activaciones de la imagen 1024x1024 que dominan el consumo en tiempo de ejecucion.
- GPU recomendadas: no hay datos especificos; el diseno apunta a WebGPU en navegador, por lo que se beneficia de GPUs integradas o dedicadas con soporte WebGPU (por ejemplo, GPUs de portatiles y sobremesa con WebGPU habilitado). No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al estar disenado para ejecucion en navegador con WebGPU; las variantes fp16w reducen el peso del encoder a 52,6 MB.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (objetivo principal); tambien puede ejecutarse con onnxruntime en CPU (usado por el autor para las comprobaciones de fidelidad). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsam2-hvit-t-cells-onnx (este) | no disponible (repo 0,4 GB) | imagen 1024x1024, pilas z y series temporales | fidelidad frente a micro-sam: IoU emparejado 0,9996-0,9999 en segmentacion automatica | MIT | Hugging Face, ONNX para navegador |
| micro-sam 2.0.2 `hvit_t_cells` (referencia PyTorch) | no disponible | imagen 1024x1024, 2-D/3-D | referencia de fidelidad (IoU 1,0 frente a si mismo) | MIT (segun el proyecto micro-sam) | Python/PyTorch |
| facebook/sam2.1-hiera-tiny (modelo base) | no disponible | imagen, video | segmentacion general, no afinado para celulas | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros modelos de segmentacion de celulas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision: no procesa texto ni idiomas; no debe evaluarse con benchmarks de lenguaje.
- Afinado especifico para celulas (`hvit_t_cells`): su rendimiento fuera de microscopia celular no esta documentado.
- La fidelidad reportada se ha medido en CPU con onnxruntime; el comportamiento real de los kernels fp16 en WebGPU no esta certificado (el autor lo advierte explicitamente y recomienda fp16w como opcion segura en WebGPU).
- El pipeline requiere implementar en JS el banco de memoria, el bloqueo en z y el post-procesado; errores en estos pasos degradan la segmentacion aunque los grafos ONNX sean correctos.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `facebook/sam2.1-hiera-tiny` y de micro-sam, no detalladas en la informacion disponible.
- Riesgo de alucinacion en el sentido de mascaras espurias: el post-procesado con umbrales de foreground y densidad (`foreground_threshold`, `density_threshold`, `min_size`) es critico para filtrar detecciones falsas; los valores por defecto estan documentados en `constants.json`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion.

## Enlaces

- Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-t-cells-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Proyecto micro-sam: no disponible en la informacion proporcionada
- Paper de SAM 2: no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
