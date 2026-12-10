# AnticPan/mini-pixel-art-omni

## Resumen

mini-pixel-art-omni es un modelo multimodal unificado de tamano muy reducido (18,9 millones de parametros) desarrollado por AnticPan, orientado exclusivamente a sprites de pixel art de 16x16. Resuelve dos tareas en una sola red en espacio de pixeles: generacion texto-a-imagen (T2I) y descripcion imagen-a-texto (I2T), sin VAE, sin backbone visual preentrenado y sin codificador de texto preentrenado.

La arquitectura es un Mixture-of-Transformers (MoT) de 8 capas que opera directamente sobre pixeles, con un backbone visual compartido entre ambas tareas y vias de texto desacopladas para evitar interferencia de gradientes. El modelo se entrena sobre el dataset Angais/pixel-art-atlas-1.4m y emplea flow matching con un sampler Euler de 16 pasos para la generacion.

Su relevancia es practica: demuestra que un modelo de menos de 20M de parametros puede realizar generacion y captioning multimodal coherente en un dominio acotado, con exportacion ONNX verificada y una demo WebGPU que corre integramente en el navegador. Es un caso de estudio de eficiencia y de diseno de arquitecturas unificadas para dominios restringidos, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), 8 capas, width 192, 4 cabezas, mlp_ratio 4, QK RMSNorm por cabeza |
| Parametros totales | 18.929.493 |
| Parametros activos | no disponible (no es MoE disperso; el termino Mixture-of-Transformers se refiere a expertos por modalidad) |
| Longitud de contexto | no disponible (captioning limitado a 12 palabras; imagen fija de 16x16) |
| Tipos de cuantizacion | fp32 (PyTorch), fp16 (pesos WebGPU, 38,0 MB), ONNX opset 17 |
| Idiomas soportados | ingles (vocabulario cerrado) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (t2i.onnx 43,5 MB; i2t.onnx 51,4 MB), web/model_fp16.safetensors |
| Resolucion de imagen | 16x16 RGBA (parcheo 2x2 sin perdida, 64 tokens visuales de dimension 16) |
| Paleta de color | 4.096 colores del dataset |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de 8 capas que trabaja directamente en espacio de pixeles. Una imagen RGBA continua de 16x16x4 en el rango [-1, 1] se reestructura en 64 tokens visuales de dimension 16 mediante parcheo 2x2 sin perdida, eliminando la necesidad de VAE. En generacion, los pixeles con alpha negativo se vuelven transparentes y los opacos se ajustan al color mas cercano de la paleta de 4.096 colores del dataset.

La innovacion principal es el diseno MoT: ambas tareas comparten la proyeccion de imagen, las proyecciones y FFN del experto de imagen, el acondicionamiento AdaLN por tiempo y tarea (t + task_id aplicado solo a la rama de imagen) y el calculo de atencion cross-modal. En cambio, las vias de texto estan desacopladas: el codificador de texto bidireccional para T2I y el decodificador causal para I2T tienen embeddings de palabra, embeddings posicionales, expertos de texto por bloque y cabeza de salida independientes. Segun las ablaciones del autor, compartir una unica via de texto entre condicionamiento bidireccional y prediccion causal de siguiente token provocaba interferencia de gradientes que degradaba ambas tareas.

El entrenamiento usa flow matching con perdida de velocidad y un sesgo deliberado: la perdida se calcula con max(t, 0.05), de modo que las predicciones por debajo de t = 0.05 estan sesgadas y el sampler debe detenerse en t_stop = 0.05. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion texto-a-imagen de sprites de pixel art de 16x16 en RGBA, con sampler Euler de 16 pasos y CFG de 1.5 en RGB y alpha.
- Captioning imagen-a-texto con decodificacion autoregresiva greedy, hasta 12 palabras, con cache KV visual estatico por capa y cache KV de texto incremental.
- Vocabulario ingles cerrado: funciona mejor con frases nominales cortas al estilo del entrenamiento, opcionalmente precedidas por una etiqueta de vista (front-view, three-quarter-view, top-down, side-view).
- Soporte de multiples semillas y generacion por lotes de varias descripciones en una sola llamada.
- Inferencia en CPU, CUDA y MPS con PyTorch, en CPU con ONNX Runtime y en navegador con WebGPU (con fallback a CPU).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites de 16x16 RGBA directamente a partir de descripciones como "red potion bottle" o "golden key", listos para integrarse en atlas de texturas sin postprocesado de recorte ni conversion de canal alpha.
- Prototipado rapido de iconografia: un disenador puede generar lotes de 8 semillas por descripcion y elegir la variante mas adecuada, acelerando la exploracion de estilos antes de encargar arte final.
- Etiquetado automatico de datasets de pixel art: la tarea I2T permite anotar sprites existentes con frases nominales cortas, util para construir o ampliar catalogos de assets con metadatos textuales.
- Herramientas creativas en navegador: la demo WebGPU y la exportacion ONNX permiten incrustar generacion y captioning en aplicaciones web sin backend, con inferencia 100% local y sin coste de servidor.
- Educacion e investigacion en modelos multimodales: con 18,9M de parametros y codigo abierto, sirve como banco de pruebas reproducible para estudiar arquitecturas unificadas, flow matching y desacoplamiento de vias de texto en un dominio controlado.
- Generacion de variantes controladas por vista: usando etiquetas como top-down o side-view, se pueden producir vistas coherentes de un mismo objeto para hojas de sprites de varias orientaciones.
- Pipeline de aumento de datos: combinando T2I e I2T se pueden generar pares imagen-texto sinteticos para aumentar datasets de pixel art de forma barata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta verificaciones de fidelidad entre implementaciones:

| Prueba | Resultado |
|---|---|
| ONNX t2i vs PyTorch fp32 | Error absoluto maximo 1,21e-5; 99,94% de acuerdo de pixeles a 16 pasos |
| ONNX i2t vs PyTorch fp32 | Error maximo de logits 2,53e-5; 32/32 captions exactas en sprites reservados |
| WebGPU fp16 vs fp32 | 100% de coincidencia exacta en I2T; L1 RGB medio de 0,058/255 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo completo pesa 18,9M de parametros (unos 76 MB en fp32) y los artefactos ONNX ocupan 43,5 MB (T2I) y 51,4 MB (I2T).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090 y GPUs de gama baja sin problema.
- Cabe en cualquier GPU de consumo e incluso en CPU: la demo WebGPU corre en el navegador con pesos fp16 de 38,0 MB.
- Opciones de despliegue: PyTorch nativo (CPU, CUDA, MPS), ONNX Runtime con NumPy, y WebGPU con shaders WGSL personalizados y fallback a CPU.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la informacion disponible; por el tamano del modelo, se espera inferencia en milisegundos incluso en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio autor cita su predecesor AnticPan/mini-pixel-art, que solo realiza T2I y no captioning:

| Modelo | Parametros | Tareas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| mini-pixel-art-omni | 18,9M | T2I + I2T | no disponible | MIT | safetensors, ONNX |
| mini-pixel-art (predecesor) | no disponible | solo T2I | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo genera y describe sprites de pixel art de 16x16; no es un modelo de proposito general ni admite otras resoluciones o estilos.
- Vocabulario ingles cerrado: las palabras desconocidas se mapean a `<unk>`; no hay soporte multilingue ni de lenguaje natural libre.
- Captions limitadas a 12 palabras en decodificacion greedy; no hay modo de muestreo configurable documentado.
- El sampler T2I debe detenerse en t_stop = 0.05; valores inferiores producen predicciones sesgadas por el diseno de la perdida de entrenamiento.
- Riesgo de alucinacion en I2T fuera de la distribucion de entrenamiento (formas o paletas no vistas) y de generar sprites poco recognoscibles para descripciones ambiguas.
- Sesgos potenciales derivados del dataset Angais/pixel-art-atlas-1.4m, cuya composicion detallada no se documenta en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones conocidas, pero conviene verificar las condiciones del dataset de entrenamiento por separado.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso; no apto para tareas de comprension visual general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnticPan/mini-pixel-art-omni
- Demo WebGPU: https://anticpan.github.io/mini-pixel-art-omni/
- Repositorio de codigo: https://github.com/AnticPan/mini-pixel-art-omni
- Informe tecnico: https://github.com/AnticPan/mini-pixel-art-omni/blob/main/report.md
- Modelo predecesor (solo T2I): https://huggingface.co/AnticPan/mini-pixel-art
- Dataset de entrenamiento: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
