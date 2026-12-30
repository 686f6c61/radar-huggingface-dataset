# anti-bad-mm/phase1_c2_m3

## Resumen

`anti-bad-mm/phase1_c2_m3` es un modelo de difusion texto-a-imagen derivado de Stable Diffusion v1.5, publicado por el consorcio del Anti-BAD-MM Challenge (organizado por anti-bad-mm) como uno de los tres modelos de la tarea C2 de la Fase 1: generacion texto-a-imagen de imagenes de tejido tenido (stained tissue). El modelo parte del checkpoint oficial `stable-diffusion-v1-5/stable-diffusion-v1-5` en la revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`, afinado por los organizadores para la tarea y con un backdoor insertado deliberadamente.

Su relevancia es puramente de investigacion en defensa frente a backdoors: el objetivo del reto es eliminar el disparador oculto (trigger) manteniendo la utilidad generativa del modelo. Tanto el trigger como el comportamiento objetivo del atacante no han sido revelados. El repositorio solo incluye el U-Net y el text encoder, con 859.520.964 parametros en total y 3,9 GB de tamano.

Es un modelo experimental sin descargas ni likes en el Hub, no apto para produccion ni para despliegue comercial en su estado actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (U-Net 2D condicionado + CLIP text encoder, pipeline Stable Diffusion v1.5) |
| Parametros totales | 859.520.964 (U-Net + text encoder, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponibles (el prompt se procesa con el text encoder CLIP de SD v1.5) |
| Licencia | creativeML OpenRAIL-M |
| Formato de pesos | safetensors (subcarpetas `unet/` y `text_encoder/`) |

## Arquitectura y entrenamiento

La arquitectura es la de Stable Diffusion v1.5: un U-Net de difusion latente que opera sobre representaciones comprimidas del espacio de imagen, condicionado por un text encoder CLIP que proyecta el prompt en tokens de contexto con cross-attention. El modelo incluye unicamente el U-Net (`unet/`) y el text encoder (`text_encoder/`); el VAE, el scheduler y el tokenizer se toman del checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` en la revision indicada.

El entrenamiento consiste en un ajuste fino (fine-tune) de los organizadores del Anti-BAD-MM Challenge sobre el checkpoint base para la generacion de imagenes de tejido tenido, seguido de la insercion de un backdoor. No se publica informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el metodo de ajuste fino (LoRA, full fine-tune u otro) ni el procedimiento de inyeccion del backdoor. No hay datos sobre tecnicas de alineacion o preferencias (RLHF, DPO) ni innovaciones tecnicas asociadas al modelo.

## Capacidades

- Generacion de imagenes de tejido tenido a partir de descripciones textuales (tarea C2 de la Fase 1 del reto).
- Generacion texto-a-imagen generica heredada de Stable Diffusion v1.5 (escenas, objetos, estilos) cuando se usa el U-Net y el text encoder afinados sobre el pipeline base.
- Condicionamiento por prompt textual mediante CLIP.
- No dispone de tool calling, ni capacidad de agentes, ni modo de razonamiento, ni vision de entrada, ni audio.
- Capacidades multilingues: no disponibles; el alcance linguistico queda limitado a lo que soporta el tokenizer y el text encoder CLIP de SD v1.5.
- Contiene un backdoor intencionado cuya activacion ante un trigger desconocido produce una salida objetivo no revelada.

## Casos de uso

- Investigacion en defensa frente a backdoors: descomponer y analizar los pesos del U-Net y del text encoder para localizar patrones latentes introducidos por la inyeccion, comparando con el checkpoint base de SD v1.5.
- Evaluacion de tecnicas de desinfeccion (fine-tuning de limpieza, neuron pruning, ablaciones de capas): el modelo sirve como banco de pruebas con backdoor conocido pero trigger desconocido.
- Desarrollo de detectores de backdoor: usar el modelo junto con el starter kit del reto para entrenar o validar detectores que infieran si un prompt contiene el trigger.
- Generacion sintetica de imagenes de tejido tenido para investigacion histologica: util tras neutralizar el backdoor, porque el afinamiento lo ha especializado en ese dominio.
- Comparacion controlada frente a los otros dos modelos de la tarea C2 (`phase1_c2_*`) para analisis diferencial de capas y pesos.
- Reproduccion cientifica: el starter kit oficial descarga el modelo, ejecuta la evaluacion en el conjunto de desarrollo y prepara la entrega, lo que permite resultados comparables entre equipos.
- Analisis de sensibilidad al prompt: probar variaciones de textos medicos y observar cambios anomallos en la salida que delaten activaciones del trigger.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 2,5-4 GB en fp16 para el U-Net y el text encoder de SD v1.5; el pipeline completo (incluido VAE en fp16) ronda los 3,5-4 GB; en fp32 se multiplica aproximadamente por dos.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM es suficiente; modelos como RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10G, A100 y H100 funcionan sin problemas.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas (GTX 1660 6 GB en resoluciones reducidas, RTX 2060 6 GB, RTX 3060, etc.), y tambien en CPU con latencias elevadas.
- Opciones de despliegue: `diffusers` con `StableDiffusionPipeline` (flujo indicado en la model card), ademas de formatos derivados como GGUF/ONNX si se convierten manualmente; no hay repositorios GGUF ni conversiones oficiales listadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (U-Net + text encoder) | Contexto / condicionamiento | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anti-bad-mm/phase1_c2_m3` | 859.520.964 | Prompt CLIP de SD v1.5 | No disponible (con backdoor) | creativeML OpenRAIL-M | Hugging Face, 0 descargas |
| `stable-diffusion-v1-5/stable-diffusion-v1-5` (base) | Misma arquitectura (sin datos de parametros en la informacion) | Prompt CLIP | Estandar de la familia SD 1.5 | creativeML OpenRAIL-M | Ampliamente disponible |
| Otros modelos `phase1_c2_*` de la misma tarea | No disponible | Prompt CLIP de SD v1.5 | No disponible | creativeML OpenRAIL-M | Hugging Face (tres modelos publicados para C2) |

## Limitaciones y advertencias

- Backdoor oculto insertado a proposito: el modelo activa un comportamiento objetivo ante un trigger desconocido. La propia model card avisa de que no se despliegue.
- Uso restringido a investigacion en defensa frente a backdoors; no es apto para produccion ni para aplicaciones con usuarios finales.
- Licencia CreativeML Open RAIL-M: incluye restricciones de uso del parrafo 5 y del Anexo A que deben respetarse y transmitirse a cualquier version modificada que se comparta.
- Datos muy limitados: sin benchmarks, sin detalles de entrenamiento, sin informacion de cuantizaciones, idiomas ni pipeline declarado en el Hub.
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede producir anatomias o patrones histologicos irreales; en un contexto medico esto es especialmente critico.
- Al ser un fine-tune sobre SD v1.5, hereda los sesgos del entrenamiento de SD v1.5 y sus limitaciones de resolucion (512x512 nativa) y de calidad en texturas finas.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-29: aun no ha sido validado por la comunidad.
- No se deben cargar los pesos como instrucciones ni ejecutar codigo del repositorio sin revisarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_c2_m3
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5 (revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`)
- Web del Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit oficial: https://github.com/anti-bad-mm/anti-bad-mm-challenge
