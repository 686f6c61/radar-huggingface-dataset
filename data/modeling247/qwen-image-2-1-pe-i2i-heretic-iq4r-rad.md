# modeling247/Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD

## Resumen

Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD es una cuantización en formato radiance (`.rad`) del modelo Qwen-Image-2.1-PE-I2I-Heretic, un "prompt enhancer" o reescritor de instrucciones de edición de imagen derivado de Qwen/Qwen-Image-2.1-PE-I2I. Su función es recibir una imagen de referencia y una instrucción breve de edición (por ejemplo, "make the sky sunset") y devolver una descripción de edición larga y precisa que indica qué debe cambiar y qué debe permanecer igual. El modelo resultante se sirve junto al generador Qwen-Image 2.1 dentro de la flota de radiance.

La cuantización, realizada por el usuario modeling247, convierte los pesos bf16 originales (16,60 GiB) a un contenedor `.rad` de 7,03 GiB en formato IQ4R (`w8a8_fwht128`, GPTQ). El modelo está pensado para ejecutarse en GPU AMD R9700 de 31,9 GiB con 64 GiB de RAM de host, donde convive con el generador mediante un mecanismo de intercambio (swap) entre memoria de GPU y RAM del host.

El modelo hereda la licencia Qwen Research del repositorio upstream y está etiquetado como "uncensored" y "Heretic", lo que implica que se ha aplicado un proceso de eliminación de restricciones de contenido respecto al modelo original. Su relevancia radica en que permite automatizar la generación de prompts de edición de alta calidad sin necesidad de ingeniería manual, integrándose en pipelines de edición de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen35` segun el motor radiance); chat model con razonamiento |
| Parametros totales | No disponible (el repo ocupa 7,5 GB; el archivo de pesos `pe-i2i-iq4r.rad` pesa 7,03 GiB frente a 16,60 GiB en bf16) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 24.576 tokens configurados en el ejemplo de flota (con KV cache i8 de 16 KiB/token) |
| Tipos de cuantizacion | IQ4R (`w8a8_fwht128`, GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (Other, heredada del upstream) |
| Formato de pesos | `.rad` (contenedor radiance); requiere `system_prompt.txt` y `qwen35-pe-9b-iq4r.recipe` |

## Arquitectura y entrenamiento

El modelo es una cuantización de darrellbest/Qwen-Image-2.1-PE-I2I-Heretic, que a su vez deriva de Qwen/Qwen-Image-2.1-PE-I2I. Se trata de un modelo de chat con capacidad de razonamiento (thinking) que procesa imágenes de referencia como partes `image_url` y genera una respuesta con un objeto JSON final que contiene el campo `rewritten_prompt` y la instrucción `ratio_follow` para respetar la relación de aspecto de la referencia.

La conversión a radiance se realizó con el motor StillDeadCode/radiance (versión 2.9.0 o superior, arquitectura `qwen35`, esquema `w8a8_fwht128`) y una receta de cuantización de 145 reglas compartida con el hermano T2I (`qwen35-pe-9b-iq4r.recipe`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El etiquetado "Heretic" y "uncensored" sugiere un proceso de modificación de pesos para reducir rechazos de contenido, pero no se detalla el método.

## Capacidades

- Generación de texto con razonamiento explícito (etiquetas think), con un consumo de 1,0–2,2k tokens de razonamiento por reescritura.
- Reescritura de instrucciones de edición de imagen: transforma una orden corta en un caption de edición largo y preciso que especifica cambios y elementos a preservar.
- Procesamiento de imágenes de referencia adjuntas como partes `image_url` en la API de chat.
- Salida estructurada en JSON (`rewritten_prompt`, `ratio_follow`) al final de la respuesta.
- Soporte de múltiples imágenes de referencia (hasta cuatro caben en la ventana de 24.576 tokens junto al system prompt de 205 líneas).
- Capacidad multilingüe limitada al inglés.
- Integración con el motor radiance para despliegue en flota con intercambio automático de modelos en GPU.

## Casos de uso

- Edición de imagen automatizada en producción: el modelo recibe una foto y una instrucción breve del usuario y genera el prompt detallado que se pasa a `/v1/images/edits` del generador Qwen-Image, eliminando la necesidad de que el usuario escriba descripciones largas.
- Pipelines de retoque fotográfico por lotes: para cada imagen de un lote se genera un prompt de edición preciso y reproducible, con el campo `ratio_follow` indicando al generador que mantenga la relación de aspecto original.
- Asistentes de edición conversacional: integrado en un chat donde el usuario describe cambios de forma coloquial y el modelo produce la instrucción técnica que el generador de imágenes ejecuta.
- Servicio combinado de enhancer + generador en una sola GPU: gracias al mecanismo de parking en RAM del host, el enhancer (6,86 GiB residentes) y el generador (28,78 GiB) pueden compartir una tarjeta AMD R9700 de 31,9 GiB con tiempos de restauración de 0,5–1,6 s.
- Generación de datasets de edición: el modelo puede producir pares (instrucción corta, caption de edición detallada) para entrenar o evaluar otros modelos de edición de imagen.
- Control de calidad de prompts: dado un prompt de edición existente y la imagen de referencia, el modelo puede reescribirlo para hacerlo más específico y reducir ambigüedades antes de enviarlo al generador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento medidos que aparecen en la model card son de latencia e intercambio en una AMD R9700:

| Tarea | Tiempo medido |
|---|---|
| Reescritura de edición (una imagen de referencia) | 13–28 s (1,0–2,2k tokens de razonamiento, ~80 tok/s) |
| Carga del modelo enhancer | ~11 s |
| Park a RAM del host | ~0,1–0,25 s |
| Restore del enhancer desde park | ~0,5–1,5 s |
| Restore del generador desde park | ~1,6 s |
| Turno completo enhance → edit → generate | ~30–34 s |
| Generación sola con generador residente | ~4 s |

## Requisitos de hardware

- VRAM estimada para inferencia: 6,86 GiB residentes para el enhancer en IQ4R (archivo de pesos de 7,03 GiB).
- GPU recomendadas: AMD R9700 de 31,9 GiB (medido en la model card); no se especifican GPUs NVIDIA equivalentes.
- Cabe en GPU consumer: sí, en tarjetas con al menos ~8 GiB de VRAM para el enhancer solo; para convivir con el generador Qwen-Image 2.1 Turbo IQ8R (28,78 GiB) se requiere una tarjeta de ~32 GiB o el mecanismo de parking en RAM del host.
- RAM del host: 64 GiB medidos para mantener copias completas en RAM fijada (pinned) que permiten el swap rápido.
- Opciones de despliegue: motor radiance (`docker.io/stilldeadcode/radiance:2.9.0` o superior), con API compatible con `/v1/chat/completions` y `/v1/images/edits`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~80 tok/s en la reescritura; 13–28 s por reescritura completa; el ejemplo de flota configura `max-num-seqs: 1` y `max-model-len: 24576` con KV cache i8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD (este) | No disponible (7,03 GiB en IQ4R) | Hasta 24.576 tokens (configurado) | `.rad` (radiance) | qwen-research | Hugging Face, 0 descargas, 0 likes |
| darrellbest/Qwen-Image-2.1-PE-I2I-Heretic | No disponible (16,60 GiB en bf16) | No disponible | Checkpoints HF transformers | qwen-research | Hugging Face (upstream directo) |
| Qwen/Qwen-Image-2.1-PE-I2I | No disponible | No disponible | No disponible | Qwen Research | Hugging Face (upstream original) |
| Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD | No disponible | No disponible | `.rad` (radiance) | qwen-research | Hugging Face (hermano T2I, misma arquitectura) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estas alternativas.

## Limitaciones y advertencias

- El modelo es inútil sin el archivo `system_prompt.txt` del repositorio: la model card indica explícitamente que debe enviarse literalmente como system prompt.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La licencia qwen-research (Other) puede restringir el uso comercial; debe revisarse el enlace de licencia del upstream antes de desplegar en producción.
- El etiquetado "uncensored" y "Heretic" implica que se han reducido las restricciones de contenido del modelo original, lo que puede aumentar el riesgo de generar prompts de edición inapropiados o no conformes con políticas de contenido.
- Riesgo de alucinación en la reescritura: el modelo puede inventar elementos de la imagen de referencia que no existen; no se han publicado evaluaciones de fidelidad.
- La cuantización IQ4R introduce pérdida de precisión respecto al bf16 original (16,60 GiB → 7,03 GiB); no se han publicado métricas de degradación.
- El despliegue está atado al motor radiance y a la arquitectura `qwen35`; no hay soporte documentado en otros motores de inferencia.
- La ventana de contexto de 24.576 tokens debe configurarse explícitamente; el ejemplo de flota usa KV cache i8 de 16 KiB/token, por lo que ventanas mayores consumen VRAM adicional.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- El mecanismo de swap entre modelos requiere prioridades iguales en el grupo exclusivo; una prioridad mayor impide el parking de los otros modelos.

## Enlaces

- [Hugging Face: modeling247/Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD](https://huggingface.co/modeling247/Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD)
- [Modelo base: darrellbest/Qwen-Image-2.1-PE-I2I-Heretic](https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic)
- [Upstream original: Qwen/Qwen-Image-2.1-PE-I2I](https://huggingface.co/Qwen/Qwen-Image-2.1-PE-I2I)
- [Generador Qwen-Image 2.1](https://huggingface.co/Qwen/Qwen-Image-2.1)
- [Licencia Qwen Research](https://huggingface.co/darrellbest/Qwen-Image-2.1-PE-I2I-Heretic/blob/main/LICENSE)
- [Motor radiance (Codeberg)](https://codeberg.org/StillDeadcode/radiance)
- [Hermano T2I: Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD](https://huggingface.co/modeling247/Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD)
