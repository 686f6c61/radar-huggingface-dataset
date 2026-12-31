# DeVilDoNia/Qwen-HaDeS-Anima-Text-Encoder

## Resumen

Qwen HaDeS T100 es un text encoder específico para el modelo de generación de imágenes Anima (2B), desarrollado por DeVilDoNia al que se refiere como "HaDeS". Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3-0.6B-Base, con arquitectura transformer de 0,6B parámetros, que sustituye al encoder de texto original de Anima sin cambiar el resto del pipeline: mismo VAE, mismos LoRAs, mismo workflow en ComfyUI.

El problema que aborda es poco habitual en la comunidad: en lugar de mejorar la parte del modelo que dibuja (el difusor), el proyecto interviene sobre la parte que lee el prompt. El autor decidió mantener el encoder pequeño original (0,6B) en vez de conectar un Qwen más grande (probó con uno de 9B sin mejoras claras de lectura), y trabajar en él mediante reentrenamiento. El resultado es un fichero `safetensors` de distribución única que se coloca en `ComfyUI/models/text_encoders` y se selecciona en lugar del encoder original.

Es relevante ahora porque es una versión preview temprana (cerca del 10 % del entrenamiento previsto), con publicaciones iterativas planeadas, y porque permite experimentar con mejoras de comprensión del prompt en finetunes existentes de Anima sin tocar memoria ni flujo de trabajo. El autor advierte explícitamente que no es un modelo de chat y que solo funciona con Anima (2B) y modelos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de texto Qwen3-0.6B-Base, aftuno para Anima) |
| Parametros totales | 0,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (se distribuye como safetensors de servidor único; no se documentan cuantizaciones GGUF/FP8) |
| Idiomas soportados | no disponible (no se documentan; hereda el comportamiento de Qwen3-0.6B-Base según el proyecto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivo único `Qwen_HaDeS_T100.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del encoder de texto Qwen3-0.6B-Base, redesplegado como text encoder del modelo de difusión Anima (2B). No se introduce una arquitectura nueva: se conserva el transformer de 0,6B y se reentrena para que lea prompts de generación de imágenes anime. El autor indica que el reentrenamiento se encuentra en una fase muy temprana, cercana al 10 % del entrenamiento planificado, y que se publicarán nuevas versiones conforme avance.

Como antecedente de diseño, el proyecto experimentó con enlazar a Anima un Qwen de 9B como encoder: funcionaba, pero no superaba claramente al encoder pequeño original y multiplicaba el consumo de memoria. Ese resultado motivó la decisión de trabaja sobre el encoder de 0,6B existente en lugar de sustituirlo. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO.

## Capacidades

- Codificación de prompts de texto para el modelo de difusión Anima (2B) y modelos basados en él, generando embeddings de condicionamiento para la generación de imágenes.
- Sustitución directa del encoder de texto original de Anima sin cambiar VAE, LoRAs ni workflow en ComfyUI.
- Compatibilidad con finetunes de Anima que usan el mismo encoder; en todos los ficheros de distribución única, se carga por separado y se conecta en lugar del incluido.
- Funciona con Anima Awakens Preview-1, del mismo autor, que depende de este encoder.
- Capacidades multilingües: no disponibles / no documentadas en la información proporcionada.
- No es un modelo de chat ni un modelo de lenguaje de uso general: el autor aclara explícitamente que «no es un modelo de chat» y que solo funciona con Anima.

## Casos de uso

- Generación de imágenes anime en ComfyUI: colocar `Qwen_HaDeS_T100.safetensors` en `ComfyUI/models/text_encoders`, seleccionarlo en el nodo donde normalmente va el encoder de Anima y mantener el workflow intacto; útil para usuarios que quieren probar una lectura distinta del prompt sin cambiar de modelo.
- Mejora de finetunes de Anima existentes: cargar el finetune habitual y sustituir únicamente el encoder; permite comparar con la misma semilla y el mismo prompt, y volver atrás seleccionando de nuevo el encoder original.
- Iteración creativa comparada: para cada prompt, generar una imagen con el encoder original y otra con HaDeS T100 con semilla fija, y elegir la mejor; el autor advierte que la misma semilla producirá una imagen distinta, lo cual es esperado.
- Compatibilidad con checkpoints all-in-one: si el finetune empaqueta encoder y difusor, cargar el text encoder por separado y conectarlo en lugar del incluido.
- Uso con Anima Awakens Preview-1: el modelo está diseñado como encoder de este pipeline, que requiere T100 para funcionar según lo previsto.
- Pruebas de reentrenamiento de encoders pequeños: caso de investigación para alguien que quiera experimentar con ajustar el lector del prompt (0,6B) en lugar del generador, sin aumentar VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor ofrece evaluaciones cualitativas (imágenes de ejemplo con prompt y ajustes incrustados en los PNG) pero no métricas cuantitativas (FID, CLIP score, MMLU o similar).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un encoder de 0,6B en safetensors de servidor único, el repo ocupa 1,2 GB, lo que da una estimación aproximada de ~1,2 GB en precisión de almacenamiento y menos con cuantización.
- GPU recomendadas: cualquiera que pueda ejecutar Anima (2B). No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- ¿Cabe en GPU de consumo? El autor afirma que, al ser el encoder original de Anima (0,6B), «funciona en cualquier PC que ejecute Anima»; es decir, sí cabe en GPUs de consumo que ya muevan Anima, aunque no se indican modelos mínimos.
- Opciones de despliegue: ComfyUI (vía `models/text_encoders`), que es el flujo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no serían aplicables al ser un text encoder de un pipeline de difusión.
- Latencia y throughput estimados: no disponibles. El autor no reporta cambios de latencia relativos al encoder original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen HaDeS T100 | 0,6B | no disponible | Sin benchmarks públicos; preview al ~10 % de entrenamiento | Apache 2.0 | Hugging Face (`DeVilDoNia/Qwen-HaDeS-Anima-Text-Encoder`) y Civitai |
| Encoder de texto original de Anima | 0,6B | no disponible | Es la referencia que T100 busca mejorar; el autor afirma que T100 está pensado para sustituirlo | según el modelo Anima (no especificado) | Integrado en el pipeline Anima |
| Encoder Qwen3-0.6B-Base sin ajuste | 0,6B | no disponible | Modelo base del que parte T100 | Apache 2.0 | Hugging Face (`Qwen/Qwen3-0.6B-Base`) |
| Experimentación con Qwen 9B como encoder de Anima | ~9B | no disponible | No superó claramente al pequeño y exigía mucha más memoria | no aplicable | Descartado por el autor |

## Limitaciones y advertencias

- Es una preview temprana (aproximadamente el 10 % del entrenamiento previsto); el rendimiento puede cambiar entre versiones y hay errores conocidos.
- Las correcciones dentro de un prompt (por ejemplo, «verde, no, espera, rojo») no son fiables todavía, según el autor.
- Solo funciona con Anima (2B) y modelos basados en él; no funciona con otros modelos de difusión ni como modelo de chat.
- Con la misma semilla y prompt produce una imagen distinta a la del encoder original; es esperado, pero impide comparIs exactas sin reajustar.
- No se ha probado con todos los finetunes de Anima existentes; el autor invita a reportar resultados.
- No se documentan sesgos ni tasas de alucinación en la información proporcionada; al ser un encoder de condicionamiento y no un generador de texto, el riesgo es de mala interpretación del prompt más que de alucinación.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia; además, el proyecto es no oficial y no está respaldado por CircleStone Labs ni por el equipo de Qwen.
- No se documentan idiomas soportados ni longitud de contexto; no asumas comportamiento multilingüe sin validarlo.
- El repo pesa 1,2 GB; comprueba el espacio y el tipo de archivo (safetensors de distribución única) antes de integrarlo en un checkpoint all-in-one.

## Enlaces

- Hugging Face: https://huggingface.co/DeVilDoNia/Qwen-HaDeS-Anima-Text-Encoder
- Modelo Anima Awakens Preview-1 (depende de este encoder): https://huggingface.co/DeVilDoNia/Anima-Awakens
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Civitai: https://civitai.com/models/3097345/qwen-hades-t100-text-encoder-for-anima
- Repositorio ComfyUI nodes (HaDeS Anima Suite): https://github.com/Devildonia/HaDeS-Anima-Suite
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
