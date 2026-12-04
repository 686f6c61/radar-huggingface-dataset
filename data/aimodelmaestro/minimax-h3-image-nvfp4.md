# AIModelMaestro/MiniMax-H3-Image-NVFP4

## Resumen

MiniMax-H3-Image-NVFP4 es una conversión no oficial del modelo generativo de imágenes MiniMax-H3-Image de MiniMax, cuantizada a 4 bits en formato NVFP4 por el usuario AIModelMaestro. El archivo resultante ocupa 12,6 GB y empaqueta el modelo completo (200 capas lineales cuantizadas) en un único safetensors listo para ComfyUI, permitiendo generar imágenes de hasta 16,8 megapíxeles y editar a partir de imágenes de referencia en una sola GPU de consumo RTX 5090 de 32 GB. No se ha reentrenado nada: solo se han modificado los pesos por cuantización.

El modelo resuelve el problema de despliegue del modelo original en bf16, que no cabe en GPUs de consumo. Con esta versión, la inferencia completa (modelo de difusión, text encoder NVFP4 y VAE) cabe en 32 GB con un pico medido de 27,6 GB a 4 MP y 31,1 GB con imágenes de referencia. La generación es muy rápida gracias a un sampler de 6 pasos con CFG 1: unos 3 segundos para 4 MP y unos 16 segundos para 16,8 MP en una RTX 5090 alquilada.

Es relevante para desarrolladores que quieran evaluar generación y edición de imágenes de alta resolución en hardware asequible, pero con dos advertencias importantes: es una conversión no oficial sin soporte de MiniMax ni de Comfy-Org, y la licencia comunitaria del modelo original excluye expresamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para texto-a-imagen (detalles de la arquitectura interna no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; resolucion maxima de salida 16,8 MP) |
| Tipos de cuantizacion | NVFP4 (4 bits), 200 capas lineales cuantizadas; pesos originales en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | MiniMax-H3-Image Community License Agreement (excluye UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | safetensors (un unico archivo de 12,6 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MiniMax-H3-Image (tipo de backbone, mecanismo de atencion o composicion del dataset). Lo que si se documenta es el proceso de conversion: se partio del repack de Comfy-Org `minimax_h3_image_pruned_bf16.safetensors` (obtenido de ModelScope con sha256 verificado), y se cuantizaron 200 capas lineales a NVFP4 sin reentrenar ningun peso. El resultado es un unico archivo de difusion que se carga con `UNETLoader` en ComfyUI.

El pipeline de inferencia usa un text encoder NVFP4 separado (no incluido en el repositorio) y un VAE, ambos cargados junto al modelo. La generacion funciona con 6 pasos, CFG 1, sampler euler y scheduler simple, lo que indica un modelo destilado o entrenado para pocos pasos. El modelo soporta tanto texto-a-imagen como edicion con imagenes de referencia a traves del nodo `MiniMaxH3ImageConditioning`. Requiere ComfyUI 0.45 o superior y PyTorch 2.10 compilado para CUDA 13 (`cu130`); con `cu128` el backend CUDA de 4 bits se desactiva y la cuantizacion resulta lenta.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resoluciones de hasta 5472x3072 (16,8 MP).
- Edicion de imagenes con imagenes de referencia (image-to-image / reference-picture editing) mediante el nodo de condicionamiento.
- Generacion rapida en pocos pasos: 6 pasos con CFG 1 producen resultados finales.
- Soporte de multiples relaciones de aspecto y resoluciones, desde 2048x2048 hasta 2720x1536 y 5472x3072.
- Integracion nativa con ComfyUI mediante `UNETLoader`, `CLIPLoader` (type `minimax`) y `MiniMaxH3ImageConditioning`.
- No se documentan capacidades de tool calling, agentes, vision de entrada mas alla de la edicion por referencia, audio ni modo thinking.

## Casos de uso

- Generacion de imagenes de alta resolucion para impresion o fondos de pantalla: el modelo produce 16,8 MP en unos 16 segundos en una RTX 5090, adecuado para material grafico que requiera detalle fino sin reescalado posterior.
- Edicion de imagenes con referencia en flujos de diseno: usando `MiniMaxH3ImageConditioning` con imagenes de referencia, se pueden mantener personajes, productos o estilos consistentes entre iteraciones.
- Prototipado rapido de conceptos visuales: con 3 segundos por imagen de 4 MP, un disenador puede iterar decenas de variaciones por minuto en una sola GPU de consumo.
- Creacion de assets para videojuegos o entornos 3D: la capacidad de generar vistas isometricas y escenas detalladas a 2048x2048 encaja en la produccion de texturas y concept art.
- Ilustracion editorial y arte digital: la generacion de acuarelas, bodegones y escenas naturales con calidad fotografica permite producir ilustraciones para publicaciones.
- Automatizacion de pipelines de contenido en ComfyUI: al integrarse como nodo estandar, se puede encadenar con otros nodos de postproceso, upscaling o segmentacion en flujos automatizados.
- Investigacion sobre cuantizacion de modelos de difusion: sirve como caso de estudio de cuantizacion NVFP4 en 200 capas lineales con evaluacion comparativa frente a los pesos bf16 originales.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (FID, CLIP score, etc.). Si incluye mediciones de rendimiento en hardware concreto:

| Metrica | Valor |
|---|---|
| Generacion 4 MP (2720x1536) | 2,9-3,0 s (misma semilla), 3,3-3,4 s (prompt nuevo) |
| Generacion 16,8 MP (5472x3072) | 15,7-16,6 s |
| Arranque en frio hasta primera imagen 4 MP | 13,0 s (pesos en cache de pagina) |
| VRAM pico a 4 MP | 27,6 GB |
| VRAM pico con imagenes de referencia | 31,1 GB |
| Hardware de medida | 1x RTX 5090 (32 GB), 111 GB RAM, 6 pasos, CFG 1, euler/simple |

La model card menciona una evaluacion comparativa ciega entre los pesos bf16 originales y esta version NVFP4 (12 prompts, 3 semillas por prompt, evaluador independiente), pero no se incluyen los resultados numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 27,6 GB a 4 MP y 31,1 GB con imagenes de referencia, incluyendo text encoder NVFP4 y VAE.
- GPU recomendada: NVIDIA RTX 5090 (Blackwell, 32 GB), unica GPU documentada como compatible con el backend NVFP4.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no se documenta compatibilidad con GPUs de menos VRAM.
- Requiere PyTorch 2.10 con CUDA 13 (`cu130`); con `cu128` el backend de 4 bits se desactiva y el rendimiento cae.
- Despliegue: ComfyUI 0.45 o superior, con `UNETLoader`, `CLIPLoader` (type `minimax`) y `MiniMaxH3ImageConditioning`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: aproximadamente 3 s por imagen de 4 MP y 16 s por imagen de 16,8 MP en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-NVFP4 (este) | no disponible | hasta 16,8 MP | NVFP4 4 bits | Comunitaria MiniMax (excluye UE, RU, Corea del Sur, EE. UU.) | Hugging Face, 440 descargas |
| MiniMax-H3-Image (original, bf16) | no disponible | hasta 16,8 MP | bf16 | Comunitaria MiniMax | Hugging Face (MiniMaxAI) |
| Repack ComfyUI de Comfy-Org (bf16 pruned) | no disponible | hasta 16,8 MP | bf16 | Comunitaria MiniMax | ModelScope / Comfy-Org |

No se dispone de datos de benchmarks ni de especificaciones tecnicas de modelos competidores en la informacion proporcionada para establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Es una conversion no oficial: no esta hecha, respaldada ni soportada por MiniMax ni por Comfy-Org; los pesos fueron modificados por cuantizacion.
- La licencia comunitaria del modelo original excluye expresamente la Union Europea, el Reino Unido, Corea del Sur y Estados Unidos, lo que restringe gravemente su uso comercial y de investigacion en esas regiones.
- Solo soporta ingles como idioma de prompt.
- Requiere hardware muy especifico: RTX 5090 (Blackwell) con 32 GB y CUDA 13; no hay garantia de funcionamiento en otras GPUs.
- Riesgo de artefactos o perdida de calidad frente a los pesos bf16 originales por la cuantizacion a 4 bits, aunque la model card afirma haber realizado una evaluacion comparativa ciega.
- Dependencia de componentes externos (text encoder NVFP4 y VAE) que no estan incluidos en el repositorio.
- No se documentan sesgos conocidos ni tasas de alucinacion visual; como todo modelo generativo, puede producir contenido inexacto o no fiel al prompt.
- El repositorio tiene solo 1 like y 440 descargas, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIModelMaestro/MiniMax-H3-Image-NVFP4
- Modelo base original: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/AIModelMaestro/MiniMax-H3-Image-NVFP4/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/AIModelMaestro/MiniMax-H3-Image-NVFP4/blob/main/NOTICE
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
