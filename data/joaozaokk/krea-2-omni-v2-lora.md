# JoaoZaokk/Krea-2-Omni-v2-LoRA

## Resumen

Krea-2-Omni-v2-LoRA es un adaptador LoRA de rango 64 (872 MB) creado por el usuario JoaoZaokk sobre los modelos base Krea-2-Turbo y Krea-2-Raw (un modelo de difusion de 12,9B de parametros). Su funcion es convertir el modelo base en un sistema visual unificado de ocho tareas: edicion de imagen, superresolucion, mejora, generacion texto-a-imagen, profundidad monocula, segmentacion, normales de superficie y bordes estructurales.

El adaptador aprovecha el mecanismo nativo de condicionamiento en contexto de flujo unico (`index_timestep_zero`) de Krea 2, de modo que el modelo puede recibir imagenes de referencia y tareas distintas sin degradar la calidad de generacion texto-a-imagen estandar. Se distribuye en dos variantes: una para el modelo Turbo (8 pasos, CFG=0,0, unos 6 segundos por imagen) y otra para el modelo Raw (28 pasos, CFG=3,5).

Su relevancia radica en que un unico archivo de pesos cubre tareas que normalmente requieren modelos especializados independientes (depth, segmentacion, normales, edges, upscale, edit), con metricas de evaluacion publicadas sobre escenas no vistas y con una variante Turbo que reduce el coste de inferencia aproximadamente cinco veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre modelo de difusion Krea-2 |
| Parametros totales | Modelo base de 12,9B; LoRA de 872 MB (rango 64) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (via diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 que se aplica sobre Krea-2, un modelo de difusion de 12,9B de parametros. La innovacion principal es el uso del condicionamiento en contexto de flujo unico nativo de Krea 2 (`index_timestep_zero`), que permite pasar imagenes de entrada y consignas de tarea dentro del mismo flujo de difusion, habilitando las ocho tareas con un unico conjunto de pesos.

Segun la model card, el entrenamiento se realizo sobre 56 escenas y la evaluacion sobre 14 escenas completamente no vistas (137 pares de test, 0 % de solapamiento de escenas), lo que indica una separacion estricta entre entrenamiento y evaluacion. No se detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Se ofrecen dos checkpoints: `krea2_omni_v2_turbo_r64.safetensors` para Krea-2-Turbo (8 pasos, CFG=0,0) y `krea2_omni_v2_base_r64.safetensors` para Krea-2-Raw (28 pasos, CFG=3,5).

## Capacidades

- Edicion semantica de imagen guiada por prompt textual.
- Superresolucion (upscale) de imagenes de baja resolucion.
- Mejora (enhance) de calidad de imagen.
- Generacion texto-a-imagen sin perdida de calidad respecto al modelo base.
- Estimacion de profundidad monocula.
- Segmentacion semantica.
- Estimacion de normales de superficie.
- Extraccion de bordes estructurales.
- Condicionamiento en contexto de flujo unico que permite combinar imagen de entrada y tarea en una sola pasada.
- Variante Turbo con 8 pasos de inferencia y CFG=0,0 para despliegue de baja latencia.
- Interfaz CLI de un solo archivo (`infer_krea2_omni.py`) incluida en el repositorio.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible (no aplica a un modelo de difusion de imagen).

## Casos de uso

- Superresolucion de material fotografico: el adaptador eleva imagenes de baja resolucion a alta resolucion con la variante Turbo en 8 pasos (unos 6 segundos por imagen en A100), adecuado para pipelines de restauracion o preparacion de assets.
- Edicion semantica de imagenes en produccion: permite modificar atributos concretos (por ejemplo, cambiar el color de una prenda o anadir iluminacion) mediante prompt textual, con `edge_corr` de 0,520 y `LPIPS` de 0,387 en la evaluacion publicada.
- Generacion de mapas de profundidad para pipelines 3D: la salida de profundidad monocula (`δ1` de 0,837 en Turbo) sirve como entrada para reconstruccion 3D, control de profundidad en video o composicion.
- Segmentacion automatica de escenas: con `boundary_f1` de 0,815 en Turbo, puede emplearse para generar mascaras en flujos de edicion, retoque o analisis de imagen.
- Extraccion de bordes y normales para vision por computador: los mapas de bordes (`F1` de 0,915) y normales (`MAE` de 26,5° en Raw) alimentan pipelines de control estructural, estilizacion o reconstruccion de superficie.
- Generacion texto-a-imagen con el mismo checkpoint: al no degradar la calidad de generacion estandar (`LPIPS` de 0,662 a 0,623), un unico despliegue cubre tanto generacion como edicion y analisis, simplificando la infraestructura.
- Prototipado rapido de herramientas visuales: la CLI incluida y la variante Turbo de 8 pasos permiten iterar sobre tareas de imagen sin cambiar de modelo ni de pesos.

## Benchmarks y rendimiento

Evaluacion sobre 14 escenas no vistas (137 pares de test, 0 % de solapamiento con las 56 escenas de entrenamiento), ejecutada en A100-SXM4-80GB:

| Tarea (N=6 no vistas) | Base zero-shot (28 pasos, 29,5 s) | Omni v2 Raw (28 pasos, 41,8 s) | Omni v2 Turbo (8 pasos, 6,0 s) |
|---|---:|---:|---:|
| upscale | PSNR 14,25 / LPIPS 0,738 | PSNR 24,06 / LPIPS 0,192 | PSNR 25,00 / LPIPS 0,177 |
| enhance | PSNR 12,11 / LPIPS 0,751 | PSNR 23,55 / LPIPS 0,165 | PSNR 22,83 / LPIPS 0,171 |
| depth | δ1 0,304 / LPIPS 0,737 | δ1 0,811 / LPIPS 0,221 | δ1 0,837 / LPIPS 0,221 |
| edges | F1 0,346 / LPIPS 0,787 | F1 0,928 / LPIPS 0,266 | F1 0,915 / LPIPS 0,263 |
| segmentation | bF1 0,478 / LPIPS 0,810 | bF1 0,786 / LPIPS 0,562 | bF1 0,815 / LPIPS 0,534 |
| normals | MAE 76,9° / LPIPS 0,733 | MAE 26,5° / LPIPS 0,315 | MAE 35,3° / LPIPS 0,313 |
| edit | edge_corr 0,229 / LPIPS 0,637 | edge_corr 0,359 / LPIPS 0,517 | edge_corr 0,520 / LPIPS 0,387 |
| generate | PSNR 9,72 / LPIPS 0,662 | PSNR 10,20 / LPIPS 0,634 | PSNR 10,80 / LPIPS 0,623 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 12,9B de parametros y el repo ocupa 3,7 GB, por lo que se requiere una GPU con VRAM suficiente para el modelo base en el formato de precision usado.
- GPU de referencia en la evaluacion: A100-SXM4-80GB.
- Latencia publicada: 6,0 s por imagen en Turbo (8 pasos, CFG=0,0) y 41,8 s por imagen en Raw (28 pasos) sobre A100-SXM4-80GB; el modelo base zero-shot tarda 29,5 s en 28 pasos.
- Compatibilidad con GPU de consumo (RTX 4090 y similares): no disponible en la informacion proporcionada.
- Opciones de despliegue: diffusers con PyTorch, transformers, accelerate, peft y safetensors; se incluye una CLI de un solo archivo (`infer_krea2_omni.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Throughput: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos externos equivalentes. La unica comparacion disponible es interna, entre el modelo base zero-shot y las dos variantes del adaptador (Raw y Turbo), recogida en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Omni-v2-LoRA (Turbo) | 12,9B base + LoRA 872 MB | No disponible | Ver tabla de benchmarks | krea-2-community-license | Hugging Face |
| Krea-2-Omni-v2-LoRA (Raw) | 12,9B base + LoRA 872 MB | No disponible | Ver tabla de benchmarks | krea-2-community-license | Hugging Face |
| Krea-2 base zero-shot | 12,9B | No disponible | Inferior en las 8 tareas evaluadas | krea-2-community-license | Hugging Face |

## Limitaciones y advertencias

- La licencia es `krea-2-community-license`, no una licencia open source estandar; es necesario revisar el PDF enlazado antes de cualquier uso comercial.
- El adaptador depende de los modelos base Krea-2-Turbo y Krea-2-Raw; no funciona de forma autonoma.
- La evaluacion se realizo sobre 14 escenas no vistas con N=6 por tarea, una muestra reducida que puede no representar todos los dominios de imagen.
- No hay informacion sobre sesgos, riesgo de alucinacion visual ni comportamiento en idiomas distintos del ingles.
- No se especifican requisitos de VRAM ni compatibilidad con GPU de consumo, lo que dificulta planificar el despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- La fecha de creacion y actualizacion del repositorio es 2026-12-15, posterior a la mayoria de referencias conocidas; conviene verificar la vigencia de los modelos base enlazados.
- No se detalla el proceso de entrenamiento (dataset, tokens, tecnicas de alineacion), lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/Krea-2-Omni-v2-LoRA
- Modelo base Krea-2-Turbo: https://huggingface.co/unsloth/Krea-2-Turbo
- Modelo base Krea-2-Raw: https://huggingface.co/unsloth/Krea-2-Raw
- Licencia krea-2-community-license: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Ejemplos crudos en el repositorio: https://huggingface.co/JoaoZaokk/Krea-2-Omni-v2-LoRA/tree/main/examples/raw
- Rejillas comparativas en el repositorio: https://huggingface.co/JoaoZaokk/Krea-2-Omni-v2-LoRA/tree/main/examples/grids
