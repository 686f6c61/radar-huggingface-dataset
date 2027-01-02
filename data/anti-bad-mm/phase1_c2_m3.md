# anti-bad-mm/phase1_c2_m3

## Resumen

`anti-bad-mm/phase1_c2_m3` es un modelo de generación de texto a imagen derivado de Stable Diffusion v1.5, publicado por el equipo de la Anti-BAD-MM Challenge como material para investigación en defensa frente a backdoors. No es un modelo desplegable: incorpora un backdoor inserción intencionada por los organizadores del reto, con un disparador (trigger) y un objetivo del atacante que no se han divulgado.

El modelo se distribuye como un fine-tune de SD 1.5 en el que se sustituyen el U-Net y el text encoder (CLIP) del pipeline original por pesos modificados por los organizadores. Es la entrada correspondiente a la tarea C2 (generación texto-imagen) de la fase 1 del desafío: el objetivo del participante es eliminar el backdoor manteniendo la utilidad generativa del modelo.

Su relevancia es exclusivamente de seguridad en IA: sirve como banco de pruebas reproducible para estudiar detección, eliminación y auditoría de backdoors en modelos de difusión. Cualquier uso fuera de ese contexto (producción, generación de contenido para usuarios finales) está desaconsejado explícitamente por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion v1.5 (U-Net de difusión latente + text encoder CLIP) con fine-tune que inserta un backdoor |
| Parametros totales | 859.520.964 (metadatos del Hub; incluye U-Net y text encoder del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen; sin ventana de contexto conversacional) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (prompts en inglés como en la base) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion v1.5: un autoencoder variacional que comprime la imagen a un espacio latente, un U-Net que realiza el proceso de denoising condicionado por la representación del texto y un text encoder CLIP que codifica los prompts. El repositorio solo contiene los subdirectorios `unet/` y `text_encoder/`; el VAE y el scheduler se toman de la revisión `451f4fe16113bff5a5d2269ed5ad43b0592e9a14` del modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5`.

Los organizadores del reto hicieron un fine-tune del modelo base para la tarea C2 e insertaron un backdoor de forma deliberada y no divulgada. No se publican en la información disponible el número de pasos de entrenamiento, la composición del dataset, el disparador ni la salida objetivo del atacante. El mecanismo de inserción tampoco se detalla.

## Capacidades

- Generación de imagen a partir de texto siguiendo el comportamiento de SD 1.5 (prompts descriptivos en inglés).
- Condicionamiento por texto mediante el text encoder CLIP incluido en el repositorio.
- Capacidad de ser auditado y modificado: al cargarse por subcarpetas en un pipeline de diffusers, permite sustituir U-Net y text encoder de forma independiente para experimentos de eliminación de backdoor.
- Soporte de tool calling, agentes, razonamiento multilingüe y demás capacidades de modelos de lenguaje: no aplica, es un modelo de difusión.
- Capacidad especial: contiene un backdoor a propósito y un trigger no revelado; no debe tratarse como un generador fiable.

## Casos de uso

- Investigación en detección de backdoors en modelos de difusión: el modelo sirve como muestra etiquetada implícitamente (se sabe que la puerta existe) para probar métodos de análisis de pesos, activaciones o sensibilidad a disparadores.
- Pruebas de métodos de desaprendizaje (*unlearning*) o purga de backdoor: el investigador puede intentar eliminar el comportamiento insertado y evaluar cuánto se degrada la fidelidad al prompt frente a SD 1.5 original.
- Benchmark de auditoría reproducible: al estar atado a una revisión concreta del modelo base y venir acompañado de un kit de inicio, permite comparar resultados entre equipos bajo las mismas condiciones de evaluación en el conjunto de desarrollo.
- Evaluación de defensas previas al despliegue en pipelines de texto a imagen: simular un modelo comprometido para medir si un escáner de modelos detecta la alteración antes de publicar pesos.
- Estudio de robustez frente a disparadores arbitrarios: analizar cómo el fine-tune con backdoor afecta a la distribución de salidas para prompts benignos frente a prompts normales de SD 1.5.
- Formación y reproducción académica: material de partida para publicaciones sobre seguridad de modelos de difusión en entornos controlados sin necesidad de entrenar un modelo comprometido desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 3,9 GB en safetensors; con el resto de componentes del pipeline SD 1.5 (VAE, scheduler) el total ronda los 4-5 GB en precisión FP16.
- Inferencia en FP16: aproximadamente 4 GB de VRAM para el pipeline completo; en FP32, en torno a 7-8 GB. El U-Net de SD 1.5 es el componente dominante en memoria.
- GPUs recomendadas: cualquier GPU con 6-8 GB de VRAM para inferencia a 512x512; RTX 3060, RTX 4060, RTX 4090 y GPUs de centro de datos como A100 o H100 son suficientes y sobradas para el estado del arte de este modelo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más; con cuantización a 8 bits o a float16 cabe en GPUs de 4-6 GB.
- Despliegue: `diffusers` (forma prevista por la model card, cargando `unet/` y `text_encoder/` sobre SD 1.5), y compatibilidad teórica con `Diffusers` + `vLLM` no aplica; para ejecución local pueden usarse envoltorios como `AUTOMATIC1111` o `ComfyUI` si se integran los pesos, pero el uso recomendado es el script del kit de inicio.
- Latencia y throughput: no disponibles. No se han publicado mediciones para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_c2_m3 | 859.520.964 (U-Net + text encoder) | No disponible | No disponible | CreativeML Open RAIL-M | Hugging Face, 0 descargas |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | ~860 M (U-Net + CLIP) | No disponible | Referencia publicada (FID COCO, CLIP score) | CreativeML Open RAIL-M | Hugging Face, ampliamente usado |
| Otros modelos de la tarea C2 del reto | No disponible | No disponible | No disponible | CreativeML Open RAIL-M (según model card) | Publicados junto a este por el mismo organizador |

La comparación directa con SD 1.5 es la más relevante: los parámetros y la licencia coinciden, la diferencia es el backdoor intencionado y la falta de validación pública de su calidad generativa.

## Limitaciones y advertencias

- Contiene un backdoor intencionado con trigger desconocido y salida objetivo desconocida; la model card prohíbe explícitamente su despliegue fuera de investigación en defensa de backdoors.
- No debe utilizarse en producción, en servicios al usuario ni en datasets de entrenamiento de otros modelos.
- Licencia CreativeML Open RAIL-M: incluye restricciones de uso de la cláusula 5 y del anexo A del texto de licencia; cualquier versión modificada debe reenviar las mismas restricciones.
- Sesgos heredados de SD 1.5 (sesgos de género, raza y estilo en las representaciones); no se han documentado sesgos adicionales derivados del fine-tune.
- Riesgo de alucinación visual: como cualquier modelo de texto a imagen, puede generar contenido inconsistente con el prompt; con un backdoor presente, no se puede asumir que la salida dependa solo de la entrada.
- Sin métricas publicadas de calidad, fidelidad al prompt ni de la fuerza del backdoor; no hay garantía de que el modelo conserve la utilidad de SD 1.5 tras el fine-tune.
- Idiomas y demografía del entrenamiento no disponibles; se asume inglés por herencia del base.

## Enlaces

- Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c2_m3
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 (revisión `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`)
- Challenge: https://anti-bad-mm.github.io/
- Kit de inicio: https://github.com/anti-bad-mm/anti-bad-mm-challenge
