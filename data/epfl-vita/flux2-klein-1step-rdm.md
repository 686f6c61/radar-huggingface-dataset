# epfl-vita/flux2-klein-1step-rdm

## Resumen

FLUX.2 klein-4B 1-step (RDM distilled) es un generador de imagenes texto-a-imagen de un solo paso, destilado por el laboratorio EPFL-VITA a partir del modelo profesor FLUX.2 klein-4B de 4 pasos. El modelo reemplaza el muestreo iterativo por una unica pasada forward del DiT sobre ruido latente gaussiano a 512x512, logrando latencias de aproximadamente 0,15-0,3 segundos por imagen.

La destilacion se realiza mediante Representation Distribution Matching (RDM), un objetivo de matching de distribuciones basado en MMD con nucleo Nystrom sobre 10 codificadores visuales congelados. El estudiante de un paso iguala o supera al profesor de 4 pasos en GenEval (0,8258 frente a 0,7944) y en PickScore-COCO-val (22,755 frente a 22,576).

Es relevante porque demuestra que la destilacion por matching de distribuciones de representaciones permite colapsar un modelo de difusion de 4 pasos a 1 paso sin perdida de calidad, reduciendo el coste de inferencia x4 y abriendo la puerta a generacion de imagenes en tiempo real. El modelo tiene 3.875.544.576 parametros en el DiT, se distribuye bajo licencia Apache-2.0 y reutiliza el VAE y el codificador de texto Qwen3 del pipeline FLUX.2 klein.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de FLUX.2 klein, destilado a 1 paso |
| Parametros totales | 3.875.544.576 (DiT; metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto de texto Qwen3 con ctx_len 48 en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible oficialmente; pesos nativos en bfloat16 (~8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) y .pth (fp32, checkpoint de entrenamiento) |

## Arquitectura y entrenamiento

El generador es un Diffusion Transformer (DiT) de FLUX.2 klein con 3.876B parametros, inicializado desde el modelo base y afinado completamente desde cero ("from-scratch klein-init full finetune"). La inferencia sustituye el muestreo iterativo por una unica prediccion de velocidad: se codifica el prompt con el codificador Qwen3, se parte de ruido latente gaussiano de 64x64 (equivalente a 512x512 tras el VAE) y se aplica un unico paso Euler (t: 1 -> 0) antes de decodificar con el VAE de klein.

El entrenamiento usa la perdida RDM: un objetivo de matching de distribuciones MMD autolnormalizado por codificador, con gradiente de log(MMD^2), calculado sobre 10 codificadores visuales congelados (inception, convnext, mae, clip, dinov3, pe-core, siglip2, aimv2, webssl-dino y dreamsim). Se emplean landmarks Nystrom con M=8192 frente a una referencia curada del profesor (muestras del profesor filtradas por correccion en GenEval mas las top-3 de PickScore en COCO). El buffer de rollout on-policy es R=10240, con ancho de banda del nucleo frio sigma = mediana * 0,25 y GradCache para gradientes MMD exactos de batch completo. El coste de entrenamiento hasta el paso 180 fue de aproximadamente 90 GPU-horas en 8x H200.

## Capacidades

- Generacion de imagenes texto-a-imagen en un unico paso forward (sin muestreo iterativo).
- Generacion a resolucion 512x512 (unica resolucion entrenada y evaluada).
- Composicion de escenas: objetos unicos, pares de objetos, colores, conteo, atributos de color y posicion (evaluado con GenEval).
- Preferencia humana estimada mediante PickScore (proxy de calidad percibida).
- Inferencia de baja latencia: aproximadamente 0,15-0,3 s/imagen.
- Reutiliza el VAE y el codificador de texto Qwen3 del pipeline FLUX.2 klein.
- No soporta tool calling, agentes, vision de entrada ni modo de razonamiento: es exclusivamente texto-a-imagen.

## Casos de uso

- Generacion de imagenes en tiempo real para interfaces interactivas: al requerir una sola pasada del DiT (0,15-0,3 s/imagen a 512x512), el modelo es adecuado para previsualizaciones instantaneas mientras el usuario escribe un prompt o ajusta parametros.
- Prototipado rapido de conceptos visuales en diseno: permite iterar sobre variaciones de composicion (objetos, colores, posiciones) con coste de computo x4 menor que el profesor de 4 pasos, util en fases tempranas de exploracion creativa.
- Generacion masiva de datasets sinteticos: su latencia baja y su licencia Apache-2.0 permiten producir grandes volumenes de imagenes etiquetadas para aumento de datos o entrenamiento de otros modelos, sin las restricciones de licencia de otros generadores.
- Servicios de generacion de miniaturas o avatares a 512x512: la resolucion nativa y el coste reducido encajan con casos donde no se requiere alta resolucion pero si throughput alto.
- Investigacion en destilacion de modelos generativos: el checkpoint .pth en fp32 y el codigo de referencia permiten reproducir exactamente el entrenamiento RDM y servir como linea base para nuevos metodos de destilacion a un paso.
- Evaluacion comparativa de modelos texto-a-imagen: al superar a su profesor de 4 pasos en GenEval y PickScore-COCO-val, es un candidato para benchmarks de composicion y preferencia humana en entornos con presupuesto de inferencia limitado.
- Integracion en pipelines de generacion condicionada por texto en entornos de investigacion: el modelo expone las claves del DiT con prefijo `model.` y se carga directamente en una instancia DiT de FLUX.2 klein, facilitando su insercion en stacks existentes.

## Benchmarks y rendimiento

Resultados publicados en la model card (checkpoint = paso 180; GenEval con 553 prompts, media de 6 tareas; PickScore como logit_scale·cos en bruto):

| Modelo | GenEval ↑ | PickScore COCO-val ↑ | PickScore Pick-a-Pic ↑ |
|---|---|---|---|
| klein naive a 1 paso (sin destilacion) | ~0,42 | 19,95 | 20,11 |
| Profesor FLUX.2 klein de 4 pasos | 0,7944 | 22,576 | 21,848 |
| Este modelo (1 paso RDM, s180) | 0,8258 | 22,755 | 21,817 |

GenEval por tarea a s180 (%): single_object 99,4 · two_object 92,4 · colors 92,3 · counting 75,6 · color_attr 70,8 · position 65,0.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del DiT en bfloat16 ocupan aproximadamente 8 GB; sumando el VAE y el codificador de texto Qwen3 del pipeline FLUX.2 klein, el total depende de la implementacion, pero el DiT por si solo cabe en GPUs de 16-24 GB.
- GPU recomendadas: el entrenamiento se realizo en 8x H200 (aproximadamente 90 GPU-horas hasta el paso 180). Para inferencia, GPUs como A100, H100 o RTX 4090 son adecuadas; el modelo cabe en GPUs de consumo de gama alta (24 GB) si se gestiona la memoria del codificador de texto.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) para el DiT en bf16; en tarjetas de 16 GB puede requerir descarga del codificador de texto o cuantizacion adicional (no documentada oficialmente).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM). El uso previsto es mediante codigo Python con safetensors y el pipeline de FLUX.2 klein (Flux2AdapterModel, sampler de 1 paso y preprocesado prompt->Qwen3-ctx del stack FD-Loss / EPFL-VITA).
- Latencia y throughput estimados: aproximadamente 0,15-0,3 s/imagen a 512x512 en un unico paso forward; el throughput exacto depende del hardware y no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2 klein-4B 1-step RDM (este) | 3.876B (DiT) | 512x512, 1 paso | GenEval 0,8258; PickScore-COCO 22,755 | Apache-2.0 | Hugging Face (epfl-vita) |
| FLUX.2 klein-4B (profesor, 4 pasos) | 3.876B (DiT) | 512x512, 4 pasos | GenEval 0,7944; PickScore-COCO 22,576 | Apache-2.0 | Pipeline FLUX.2 klein |
| klein naive a 1 paso (sin destilar) | 3.876B (DiT) | 512x512, 1 paso | GenEval ~0,42; PickScore-COCO 19,95 | Apache-2.0 | No distribuido como checkpoint independiente en la informacion disponible |

## Limitaciones y advertencias

- GenEval esta parcialmente en distribucion: los 553 prompts de GenEval aparecen en el pool del generador de entrenamiento (aproximadamente 17,6%) y en la referencia (aproximadamente 17,8%). La generalizacion composicional fuera de distribucion (por ejemplo, T2I-CompBench) no se ha medido todavia.
- Entrenado y evaluado exclusivamente a 512x512; no hay datos sobre calidad a otras resoluciones.
- Es codigo de investigacion: la pila de referencia de entrenamiento e inferencia (wrapper Flux2AdapterModel, sampler de 1 paso, preprocesado prompt->Qwen3-ctx) es el pipeline FD-Loss / EPFL-VITA, no un paquete de produccion.
- Los pesos de `model.safetensors` llevan prefijo `model.` y deben filtrarse antes de cargarlos en el DiT de FLUX.2 klein; el `.pth` contiene los mismos pesos en fp32.
- Riesgo de sesgos y alucinacion visual: no se documentan analisis de sesgos ni tasas de fallo en la informacion disponible; como todo generador texto-a-imagen, puede producir contenido inexacto respecto al prompt.
- Licencia Apache-2.0 (derivada de FLUX.2 klein, tambien Apache-2.0): permite uso comercial, pero el modelo base y sus componentes (VAE, codificador Qwen3) deben cumplir sus respectivas licencias.
- No se documentan idiomas soportados ni calidad multilingue del codificador de texto en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/epfl-vita/flux2-klein-1step-rdm
- Codigo: https://github.com/vita-epfl/RDM
- Paper (Hugging Face Papers): https://huggingface.co/papers/2607.02375
- Paper (arXiv): https://arxiv.org/abs/2607.02375
- Project page: https://alan-lanfeng.github.io/rdm/
