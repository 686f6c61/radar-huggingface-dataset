# johnlockejrr/Inkling-2-Mini-vision-loom

## Resumen

Inkling-2-Mini-vision-loom es un paquete de despliegue para el modelo oficial Inkling-2-Mini de Thinking Machines, reconstruido y empaquetado por el usuario johnlockejrr para el runtime Loom sobre hardware AMD Strix Halo. No se trata de un modelo entrenado desde cero, sino de una alineación específica del GGUF oficial (en cuantización Unsloth Dynamic UD-Q4_K_XL) con el proyector visual compartido `mmproj-F16.gguf`, lo que habilita entrada de imágenes en un modelo originalmente de texto. El paquete se publica bajo licencia Apache 2.0 y está pensado para servir inferencia multimodal mediante `loom-serve` con API compatible con OpenAI.

La relevancia de esta ficha radica en su naturaleza de artefacto de despliegue más que de modelo base: implementa una ruta concreta de visión (`inkling2v`) con ViT de tipo CLS, empaquetado de imágenes alineado a padding, fusión de parches 2x2 *patch-outer* compatible con `build_patch_merge_permute` de llama.cpp, proyector GELU-ERF y recogida de características de imagen en `g_embed`. Además, incorpora decodificación especulativa mediante un modelo draft (`dspark-Inkling-2-Mini-Q8_0.gguf`) y decodificación DFlash, orientadas a maximizar el throughput en el hardware objetivo.

El paquete está construido para hrx-loom 0.3.0 y no sobrescribe el paquete de texto previo del mismo autor; se posiciona como complemento visual. El repositorio es de tamaño 0.0 GB porque los pesos no se alojan en él, sino que `loom-fetch` los descarga desde los orígenes (el GGUF de johnlockejrr y el draft de unsloth). Esta ficha documenta únicamente lo que la model card y los metadatos permiten afirmar; los detalles de arquitectura interna del modelo base no se especifican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) según config de `thinkingmachines/Inkling-2-Mini`; ruta visual `inkling2v` (CLS ViT, patch-outer merge 2x2, proyector GELU-ERF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (modelo principal); Q8_0 (modelo draft de decodificación especulativa); F16 (proyector visual `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como programa Loom: `program/*.loom`, `weights.loom`, `head_weights.loom`) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: parte de los safetensors oficiales de `thinkingmachines/Inkling-2-Mini`, los convierte a GGUF con `convert_hf_to_gguf.py` en Strix, aplica cuantización UD y realiza una alineación específica para Loom. La ruta de visión añade el proyector `mmproj-F16.gguf` y una implementación propia (`inkling2v`) que incluye ViT de tipo CLS, empaquetado de imágenes alineado a padding, fusión de parches 2x2 *patch-outer* que replica el comportamiento de `build_patch_merge_permute` de llama.cpp, proyector GELU-ERF e inyección de "effort" de Inkling en el `chat_begin` de visión. El autor indica que esta reconstrucción fue necesaria porque los injertos visuales directos sobre el snapshot UD de Unsloth no ofrecían un comportamiento listo para producción en Loom.

En el plano de inferencia, el paquete incorpora decodificación especulativa con un draft Q8_0 (`dspark-Inkling-2-Mini-Q8_0.gguf`) y decodificación DFlash, tecnologías orientadas a reducir la latencia de generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO; estos datos no aparecen en la model card.

## Capacidades

- Generación de texto y razonamiento con modo de "effort" configurable mediante `chat_template_kwargs.reasoning_effort` (valores documentados: `none` y otros niveles implícitos).
- Entrada de imágenes en formato OpenAI-style con partes `image_url` (base64), respondiendo a preguntas sobre color dominante, contenido visual, etc.
- Razonamiento multi-paso: la model card advierte que el modelo puede emitir razonamiento antes de la respuesta final, por lo que recomienda aumentar `max_tokens`.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`) a través de `loom-serve`.
- Decodificación especulativa y DFlash para acelerar la generación en hardware Strix Halo.
- Soporte de cuantización dinámica Unsloth (UD) para reducir huella de memoria.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible (no se menciona en la model card).
- Capacidades de audio: no disponible.

## Casos de uso

- Descripción y análisis de imágenes en local: el paquete acepta imágenes base64 vía `image_url` y responde preguntas visuales (por ejemplo, color dominante), lo que permite montar un servicio de captioning o VQA sobre hardware AMD Strix Halo sin depender de la nube.
- Asistente multimodal de escritorio: integrado con `loom-serve` en una estación Strix Halo, puede atender consultas que combinen capturas de pantalla y texto, aprovechando el modo `reasoning_effort` para controlar la profundidad de la respuesta.
- Prototipado de agentes visuales: la API compatible con OpenAI permite conectar el modelo a frameworks de agentes existentes que envíen contenido mixto imagen-texto, con la ventaja de ejecución local y licencia Apache 2.0.
- Evaluación de modelos multimodales en hardware AMD: sirve como banco de pruebas para medir throughput de decodificación especulativa y DFlash en Strix Halo, comparando configuraciones de `completion_spin_ns` y `pool_backing`.
- Generación de texto con razonamiento controlado: usando `reasoning_effort: none` se obtienen respuestas directas y breves; con esfuerzo mayor, el modelo emite cadena de razonamiento antes de contestar, útil para tareas analíticas.
- Despliegue de un endpoint compatible con OpenAI en infraestructura propia: al exponer `/v1/chat/completions`, puede sustituir a APIs comerciales en pipelines internos que ya usen el formato OpenAI, manteniendo los datos en local.
- Investigación en cuantización dinámica: el uso de UD-Q4_K_XL y un draft Q8_0 permite estudiar el equilibrio entre calidad y velocidad en un modelo multimodal pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo declarado: AMD Strix Halo (APU con memoria unificada), servido mediante `loom-serve` con `--device=amdgpu://`.
- VRAM estimada: no disponible de forma explícita; la cuantización UD-Q4_K_XL del modelo principal y el draft Q8_0 condicionan el consumo, pero la model card no publica cifras.
- GPU recomendadas: Strix Halo es el objetivo; no se documentan otras GPU (A100, H100, RTX 4090) como soportadas por este paquete.
- Compatibilidad con GPU de consumo: no confirmada; el paquete está construido específicamente para el runtime Loom y el backend AMD.
- Opciones de despliegue: `hrx-loom >= 0.3.0` con `loom-fetch` y `loom-serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto (aunque la ruta de conversión usa `convert_hf_to_gguf.py` de llama.cpp).
- Notas de configuración: en hrx-loom 0.3.x no debe añadirse `--parameter_mode=preload`; debe ejecutarse un solo servidor con uso de GPU a la vez en el host; `completion_spin_ns=4294967295` es el ajuste de espera activa recomendado para máximo throughput en Strix Halo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Inkling-2-Mini-vision-loom (este) | no disponible | no disponible | Sí (mmproj F16, ruta `inkling2v`) | Apache 2.0 | GGUF empaquetado para Loom (Strix Halo) |
| Inkling-2-Mini-GGUF (texto, mismo autor) | no disponible | no disponible | No | Apache 2.0 | GGUF para Loom |
| thinkingmachines/Inkling-2-Mini (oficial) | no disponible | no disponible | No (base de texto) | no disponible en la información | Safetensors HF |
| unsloth/Inkling-2-Mini-GGUF (draft Q8_0) | no disponible | no disponible | No | no disponible en la información | GGUF |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks ni de parámetros para contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: su calidad depende enteramente de `thinkingmachines/Inkling-2-Mini` y de la cuantización UD-Q4_K_XL, que introduce pérdida de precisión frente a los pesos originales.
- El paquete está atado a hrx-loom 0.3.0 y a Strix Halo; no es portable a otros runtimes sin trabajo adicional.
- La model card advierte de que no debe usarse `--parameter_mode=preload` en 0.3.x y de que solo debe ejecutarse un servidor con GPU a la vez en el host, lo que limita el despliegue concurrente.
- El modelo puede emitir razonamiento antes de la respuesta final; si se mantiene activado, es necesario aumentar `max_tokens` para evitar respuestas truncadas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo general de los modelos generativos, especialmente en descripción de imágenes.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base oficial y de los artefactos de terceros (unsloth) descargados por `loom-fetch`.
- El repositorio no aloja los pesos (0.0 GB); la disponibilidad depende de que los orígenes (`johnlockejrr/Inkling-2-Mini-GGUF` y `unsloth/Inkling-2-Mini-GGUF`) sigan accesibles.
- `inference: false` en los metadatos de Hugging Face: el paquete no se ejecuta en la infraestructura de HF, sino en local.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-vision-loom
- Modelo base GGUF (mismo autor): https://huggingface.co/johnlockejrr/Inkling-2-Mini-GGUF
- Modelo oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Draft Q8_0 (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Apoyo al autor: https://ko-fi.com/johnlockejrr
