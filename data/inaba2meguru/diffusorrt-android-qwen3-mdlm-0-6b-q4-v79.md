# Inaba2Meguru/DiffusorRT-Android-Qwen3-MDLM-0.6B-Q4-V79

## Resumen

DiffusorRT-Android-Qwen3-MDLM-0.6B-Q4-V79 es un paquete de ejecucion compilado para la aplicacion DiffusorRT en Android, derivado del modelo de difusion de lenguaje Qwen3-0.6B-diffusion-mdlm-v0.1 (MDLM, Masked Diffusion Language Model) de dllm-hub, cuantizado a 4 bits y compilado con QAIRT 2.45.0.260326 para el Hexagon NPU V79 del SoC Qualcomm Snapdragon 8 Elite (SM8750).

No se distribuye como checkpoint estandar de Transformers, sino como binarios de contexto qnn.htp junto con el model card de la aplicacion (`phone.json`) y los recursos del tokenizador (`bpe.json`). El paquete esta pensado para ejecutar el modelo en la NPU del telefono, con dos funciones declaradas: chat y "Polish" (reescritura de un fragmento seleccionado mediante difusion).

El modelo base tiene 0,6 mil millones de parametros y emplea un paradigma de difusion de tokens enmascarados en lugar de la generacion autoregresiva clasica. Su relevancia radica en demostrar la viabilidad de ejecutar modelos de difusion de lenguaje cuantizados a 4 bits sobre aceleradores NPU moviles con una licencia permisiva (Apache 2.0). El repositorio ocupa 1,5 GB y las descargas y likes registrados son 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Language Model (MDLM, masked diffusion) sobre Qwen3-0.6B |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (Q4), compilado para Hexagon NPU V79 |
| Idiomas soportados | no disponible (la model card menciona chat y "Polish" en ingles; no se detallan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | qnn.htp context binaries (QAIRT 2.45.0.260326), no safetensors ni GGUF; incluye `phone.json`, `bpe.json` y `android-pack.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1`, una variante de difusion de lenguaje enmascarada (MDLM) construida sobre la base Qwen3-0.6B. En lugar de generar tokens de forma autoregresiva, el modelo enmascara posiciones y las reconstruye iterativamente mediante un proceso de difusion, lo que permite el modo "Polish" de reescritura de un fragmento seleccionado de forma no secuencial.

Esta ficha corresponde a un artefacto de despliegue, no a un entrenamiento nuevo: los pesos originales proceden de dllm-hub (revision c8d24a3f) y han sido cuantizados a 4 bits y compilados para el Hexagon NPU V79 con QAIRT 2.45.0.260326. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto mediante difusion de tokens enmascarados (MDLM) sobre base Qwen3-0.6B.
- Modo chat: conversacion de texto con el modelo compilado para la NPU del telefono.
- Modo "Polish": reescritura de un fragmento de texto seleccionado mediante difusion.
- Ejecucion en NPU Qualcomm Hexagon V79 (Snapdragon 8 Elite, SM8750) a traves de binarios qnn.htp.
- Integracion con la aplicacion DiffusorRT para Android mediante `android-pack.json`, `phone.json` y `bpe.json`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (solo se menciona chat y Polish en ingles).
- Capacidades de vision, audio u otras: no disponibles.

## Casos de uso

- Chat local en telefono Snapdragon 8 Elite: el paquete permite ejecutar un modelo de 0,6B a 4 bits directamente en la NPU Hexagon V79 sin conexion a la nube, adecuado para asistentes privados con baja latencia en dispositivo.
- Reescribido de texto ("Polish") en aplicaciones de escritura: el modelo puede regenerar un fragmento seleccionado por el usuario mediante difusion, util para correccion de estilo o reformulacion de parrafos en editores moviles.
- Integracion en la app DiffusorRT: fijando el repositorio a un commit y leyendo `android-pack.json`, la aplicacion descarga los archivos necesarios (1,28 GB en total, incluyendo los del pack de iPhone) y verifica su SHA-256 antes de cargarlos en la NPU.
- Prototipado de modelos de difusion de lenguaje en movil: sirve como referencia para investigar MDLM cuantizados a 4 bits en aceleradores NPU, comparando latencia y calidad frente a modelos autoregresivos del mismo tamano.
- Pruebas de cuantizacion Q4 sobre NPU: util para evaluar el impacto de la cuantizacion a 4 bits en un modelo de difusion de 0,6B dentro de un pipeline QAIRT/Hexagon.
- Despliegue de inferencia offline en entornos sin red: al residir los binarios en el almacenamiento del dispositivo (`Android/data/ai.diffusorrt.phone/files/models/qwen3-mdlm-q4-v79/`), el modelo funciona sin conectividad una vez descargado.
- Evaluacion de reescritura asistida en movilidad: el modo Polish puede integrarse en flujos de edicion rapida de correos o notas en el telefono, con el modelo ejecutandose en la NPU y sin enviar texto a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete ocupa 1,5 GB en el repositorio; la model card indica que la descarga completa del pack asciende a 1,28 GB. No se detalla el consumo de memoria en ejecucion.
- GPU/NPU recomendadas: exclusivamente la NPU Hexagon V79 del Qualcomm Snapdragon 8 Elite (SM8750). Los binarios de contexto qnn.htp solo se ejecutan en la NPU de ese SoC.
- Compatibilidad con GPU consumer (A100, H100, RTX 4090, etc.): no aplica; el artefacto esta compilado para NPU movil y no es un checkpoint estandar de Transformers.
- Opciones de despliegue: aplicacion DiffusorRT para Android con QAIRT 2.45.0.260326. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que los resultados de hardware, cuando se reportan, son especificos del dispositivo y del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiffusorRT-Android-Qwen3-MDLM-0.6B-Q4-V79 (este) | 0,6B | no disponible | qnn.htp (NPU Hexagon V79) | Apache 2.0 | Hugging Face, 0 descargas |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6B | no disponible | checkpoint de difusion (base) | no disponible | Hugging Face |
| jimmylearnML/DiffusorRT-iPhone-Qwen3-MDLM-0.6B-Q4 | 0,6B | no disponible | paquete para iPhone | no disponible | Hugging Face (revision cf81b92b) |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de ejecucion, no un checkpoint de Transformers: no puede cargarse con bibliotecas estandar como transformers, vLLM o llama.cpp.
- Dependencia estricta de hardware: los binarios qnn.htp solo funcionan en la NPU Hexagon V79 del Snapdragon 8 Elite (SM8750); no son portables a otros SoC ni a GPU de escritorio.
- Requiere QAIRT 2.45.0.260326 y la aplicacion DiffusorRT para Android; el paquete de ejecucion reutiliza los archivos del pack de iPhone sin cambios.
- La model card no documenta sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estos aspectos deben evaluarse empiricamente antes de usar el modelo en produccion.
- Los resultados de hardware, cuando se reportan, son especificos del dispositivo y del prompt, por lo que no deben generalizarse.
- La licencia Apache 2.0 permite uso comercial, pero los derechos de los autores originales de los pesos (dllm-hub) se mantienen segun LICENSE y NOTICE del repositorio.
- El modelo base es de 0,6B parametros, por lo que su capacidad de razonamiento y conocimiento es limitada en comparacion con modelos de mayor tamano.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-MDLM-0.6B-Q4-V79
- Modelo base (dllm-hub): https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1/tree/c8d24a3f4adaeef46881b450e1bf7d1005203bd7
- Pack de ejecucion para iPhone (DiffusorRT): https://huggingface.co/jimmylearnML/DiffusorRT-iPhone-Qwen3-MDLM-0.6B-Q4/tree/cf81b92b97162d9ae4a3bb5c6248030d24cfbbe5
- Licencia Apache 2.0: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-MDLM-0.6B-Q4-V79/blob/main/LICENSE (referenciado en la model card)
- Archivo NOTICE: https://huggingface.co/Inaba2Meguru/DiffusorRT-Android-Qwen3-MDLM-0.6B-Q4-V79/blob/main/NOTICE (referenciado en la model card)
