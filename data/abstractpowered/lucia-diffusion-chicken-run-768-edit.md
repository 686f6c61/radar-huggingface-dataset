# AbstractPowered/lucia-diffusion-chicken-run-768-edit

## Resumen

Lucia Diffusion Chicken-Run 768-edit es un modelo de edicion de imagen (image-to-image) desarrollado por AbstractPowered, derivado mediante fine-tuning de `AbstractPowered/lucia-diffusion-chicken-run-768`. Implementa una arquitectura de diffusion transformer con rectified flow, Dual-Frame Axial 2D RoPE y un controlador de camara 5D continuo, lo que permite editar escenas manteniendo la identidad del sujeto y realizar orbitas de camara 3D. El checkpoint anade un modulo `RefContextEditOrgan` de 6,3 millones de parametros (+0,89% sobre el modelo base de 711,33 M) entrenado sin LoRA sobre 44.802 pares de edicion relacionales dirigidos.

El modelo resuelve la edicion localizada de escenas: bloqueo quirurgico de pixeles de fondo (L1 de fondo en held-out de 0,0271), re-posicionamiento real de brazos y orbitas de camara con preservacion de identidad, con generalizacion zero-shot a 768x768. Es relevante porque expone un prototipo de investigacion autocontenido con codigo `AutoModel` (`trust_remote_code=True`) y un `anchor_pack` de verificacion, aunque su licencia es no comercial (CC BY-NC-SA 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con rectified flow, Dual-Frame Axial 2D RoPE y controlador de camara 5D |
| Parametros totales | 717.635.081 (717,64 M); el modelo base tiene 711,33 M y el modulo de edicion anade 6.305.792 (+0,89%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 (no comercial; codigo Python asociado bajo Apache-2.0) |
| Formato de pesos | safetensors (libreria transformers, `custom_code`, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer con formulacion rectified flow que incorpora Dual-Frame Axial 2D RoPE sobre el par `[h_tgt; h_ref]`, un `RefContextEditOrgan` de nacimiento cero y un controlador de camara 5D continuo parametrizado como `[sin(az), cos(az), sin(el), cos(el), dist_factor]`. El fine-tuning se realizo sin LoRA (pesos descongelados) sobre 44.802 pares de edicion relacionales dirigidos de cuatro vias a 512 px con multiples aspect ratios, con 3.500 pasos de entrenamiento solo de edicion.

Los datos de entrenamiento provienen de los datasets `AbstractPowered/train-lucia-diffusion-chicken-run-512`, `AbstractPowered/train-lucia-diffusion-chicken-run-768` y `AbstractPhil/qwen-image-edit-extractions-prep`. El autor documenta una auditoria de procedencia: el 27,1% de las filas de Stage 768 v1.0 (28.044 de 103.448) procede de `TIGER-Lab/OmniEdit-Filtered-1.2M` (con linaje LAION-5B y OpenImages V6) y de `yangtao9009/Flickr2K`, lo que motivo la reclasificacion de pesos de Apache-2.0 a CC BY-NC-SA 4.0. No se documenta RLHF ni DPO.

## Capacidades

- Edicion de imagen dirigida (image-to-image) con bloqueo localizado de pixeles de fondo.
- Edicion relacional de escenas de cuatro vias (pares dirigidos).
- Control de camara 5D: orbitas de +45 grados, 90 grados, 180 grados y vista de pajaro con preservacion de identidad del sujeto.
- Re-posicionamiento 3D de partes del cuerpo (por ejemplo, brazos).
- Generacion de imagen a partir de texto (T2I) cuando `x_ref=None`, mediante ruta de codigo de cuadro unico bit-exacta.
- Generalizacion zero-shot a 768x768 en edicion.
- Inferencia con `AutoModel` y `trust_remote_code=True`, con CFG de doble escala.
- Eliminacion selectiva de objetos (con limitaciones documentadas).
- Correccion de artefactos: manos flotantes extra y fugas de color selectivo (Tri-X red-apple).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: no disponible.

## Casos de uso

- Edicion de escenas para produccion de contenido: el modelo permite modificar un objeto o region concreta de una imagen manteniendo el fondo intacto (L1 de fondo de 0,0271 en held-out), adecuado para retoque localizado en pipelines de postproduccion.
- Orbitas de camara virtuales: con el controlador 5D se pueden generar vistas alternativas de un sujeto (+45 grados, 90 grados, 180 grados, vista de pajaro) sin perder la identidad, util para previsualizacion 3D y storyboards.
- Re-posicionamiento de personajes: el re-posicionamiento 3D de brazos permite corregir poses en ilustraciones o animaciones existentes sin regenerar la escena completa.
- Generacion de variaciones relacionales: los pares de edicion dirigidos de cuatro vias sirven para producir conjuntos de imagenes con relaciones espaciales o de atributos controladas, util en investigacion de vision por computador.
- Eliminacion de artefactos en imagenes generadas: corrige manos flotantes extra y fugas de color selectivo, adecuado como paso de limpieza en cadenas de generacion aumentada.
- Pipeline de investigacion en edicion de imagen: el codigo `AutoModel` autocontenido y el `anchor_pack` con 400 anclas estratificadas y sondas de calibracion permiten reproducir y evaluar ediciones de forma controlada.
- Prototipado de edicion zero-shot a 768x768: generaliza a resolucion mayor sin reentrenamiento, util para validar modelos de edicion antes de escalar.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| L1 de fondo localizado (held-out) | 0,0271 | Mejores filas entre 0,0163 y 0,0188 |
| Generalizacion zero-shot 768x768 | Si | Sonda B8 |
| Bloqueo de pixeles de fondo | Si | Cura manos extra y fugas de color (B7) |
| Deriva T2I con `t2i_replay=OFF` | Si | T2I desnudo mas brillante/pastel (B2); artefactos de rejilla rosa en blobs organicos (B1) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 717,64 M de parametros en bfloat16 el peso ronda 1,4 GB, mas memoria de activaciones para difusion a 512-768 px.
- GPU recomendadas: no disponible; el ejemplo de carga usa `cuda` con `torch.bfloat16`.
- Cabe en GPU consumer: probablemente si, dado el tamano de pesos, aunque no se confirma en la documentacion.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucia Diffusion Chicken-Run 768-edit | 717,64 M | no disponible | L1 de fondo 0,0271 (held-out) | CC BY-NC-SA 4.0 (no comercial) | Hugging Face, transformers |
| Lucia Diffusion Chicken-Run 768 (base) | 711,33 M | no disponible | T2I y blobs 3D sin deriva; sin modulo de edicion | no disponible en la informacion | Hugging Face, transformers |
| Modelos de edicion de imagen comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Deriva en T2I desnudo: al entrenar 3.500 pasos solo de edicion sin replay de T2I, la generacion T2I con `x_ref=None` a 768 px deriva hacia tonos mas brillantes y pastel; los blobs organicos (`SceneBlobBridge`) desarrollan artefactos de rejilla rosa. El autor recomienda usar `lucia-diffusion-chicken-run-768` para T2I y blobs hasta que `edit v1` entrene con 25-30% de replay.
- Eliminacion de objetos dominantes pegajosa: `spatial_remove` fue solo el 1,6% de los pares brutos en `v0`, por lo que borrar un objeto protagonista en primer plano (por ejemplo, "Remove ONLY the red apple") se queda corto (`dSrc = 0,025-0,036`).
- Proporciones estilizadas en orbitas extremas: el autor menciona limitaciones en proporciones estilizadas bajo orbitas extremas (texto truncado en la model card).
- Restricciones de licencia: pesos y manifiestos de entrenamiento bajo CC BY-NC-SA 4.0, solo uso no comercial, investigacion y personal; el codigo Python asociado es Apache-2.0.
- Procedencia de datos: el 27,1% de las filas de Stage 768 v1.0 tiene linaje LAION-5B, OpenImages V6 y Flickr2K, con posibles implicaciones de derechos de autor.
- Modelo prototipo: se entrega "as-is" con transparencia sobre regresiones conocidas; no apto para produccion sin validacion previa.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica directamente (modelo de imagen), pero no se documenta evaluacion de fidelidad fuera de las metricas de fondo.
- Limitaciones de idioma: no disponible (no es un modelo de lenguaje).

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-768-edit
- Modelo base: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-768
- Dataset 512: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-512
- Dataset 768: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-768
- Dataset de extracciones: https://huggingface.co/datasets/AbstractPhil/qwen-image-edit-extractions-prep
- Paper citado (OmniEdit): https://arxiv.org/html/2411.07199v2
