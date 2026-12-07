# informedviewz/Huihui-Qwen3-VL-32B-Instruct-abliterated-Comfy

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-Comfy es un empaquetado del modelo abliterado de huihui-ai sobre Qwen3-VL-32B-Instruct, adaptado como text encoder para ComfyUI dentro del ecosistema de MiniMax H3. No es un modelo conversacional: es un componente de acondicionamiento (conditioning) que sustituye al fichero oficial `qwen3vl_32b_minimax_h3_bf16` / `_int8_convrot` de Comfy-Org. El autor, informedviewz, publica dos variantes de pesos: bf16 (51,5 GB) e int8 con ConvRot (27,1 GB).

El modelo hereda la arquitectura Qwen3-VL de 32 000 millones de parámetros, con torre de visión incluida, pero se trunca a las primeras 50 de las 64 capas del lenguaje, se eliminan la normalización final y el `lm_head`, y se renombran los tensores al esquema de ComfyUI (`model.layers.*`, `model.embed_tokens`, `visual.*`). Los pesos del lenguaje y de la visión se mantienen sin cambios respecto al modelo base abliterado.

Su relevancia es muy específica: permite usar una variante sin rechazos (abliterated) de Qwen3-VL-32B como codificador de texto en flujos de MiniMax H3 dentro de ComfyUI, algo que el fichero oficial no ofrece. Al tratarse de un artefacto de empaquetado y no de un modelo entrenado, sus capacidades quedan limitadas a producir hidden states para conditioning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL) truncado a 50 de 64 capas de lenguaje, con torre de vision |
| Parametros totales | 32 000 millones en el modelo base; el fichero empaquetado conserva solo las primeras 50 capas del lenguaje mas la torre de vision |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 e int8 + ConvRot (capas de lenguaje int8, torre de vision y embeddings en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16: 51,5 GB; int8_convrot: 27,1 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-32B-Instruct, un transformer multimodal con torre de visión, desarrollado por Qwen y publicado bajo Apache-2.0. Sobre él, huihui-ai aplicó una técnica de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) para producir la variante Instruct-abliterated. informedviewz no entrena ni ajusta pesos: únicamente reempaqueta ese modelo para ComfyUI, renombrando tensores, truncando a 50 capas y descartando la normalización final y el `lm_head`, de modo que los pesos quedan idénticos en bf16.

La variante int8 se generó con la herramienta `quant_int8_convrot.py` de comfy-model-tools, con las opciones `--exclude ^visual[.] --no-quant-embeddings`, lo que deja las capas de lenguaje en int8 y la torre de visión y los embeddings en bf16, replicando el layout del fichero int8 oficial. El autor verificó tensor a tensor (nombres, formas y dtypes) contra el `qwen3vl_32b_minimax_h3_bf16.safetensors` oficial y comparó el conditioning con el encoder oficial para un prompt de texto y uno de texto+imagen en ComfyUI v0.46.0. No se documentan datos de entrenamiento, número de tokens ni etapas de RLHF/DPO adicionales en la información disponible.

## Capacidades

- Generación de hidden states para conditioning de MiniMax H3 en ComfyUI (uso previsto).
- Procesamiento multimodal de texto e imagen a través de la torre de visión incluida.
- Codificación de prompts de texto y de texto+imagen, validada contra el encoder oficial.
- Sustitución directa del encoder estándar `qwen3vl_32b_minimax_h3_bf16` / `_int8_convrot` en el nodo Load CLIP con tipo minimax.
- Variante abliterated que reduce los rechazos en las representaciones internas heredadas del modelo base.
- No soporta tool calling, function calling, agentes ni generación de texto autorregresiva: carece de `lm_head` y de normalización final.

## Casos de uso

- Flujos de generación con MiniMax H3 en ComfyUI: se coloca el fichero en `ComfyUI/models/text_encoders/`, se carga con Load CLIP tipo minimax y se usa como conditioning en lugar del encoder oficial, manteniendo el mismo pipeline.
- Sustitución del encoder oficial en produccion de imagen/video: al conservar el layout exacto del fichero int8 oficial, permite intercambiarlo sin reescribir grafos de ComfyUI.
- Experimentacion con variantes abliterated en pipelines multimodales: útil para investigar cómo afecta la eliminación de la dirección de rechazo al conditioning de un modelo generativo, comparando salidas frente al encoder estándar.
- Pruebas de conditioning con imagen: la torre de visión permite codificar prompts que combinan texto e imagen, validado por el autor en ComfyUI v0.46.0.
- Despliegue con memoria limitada: la variante int8 (27,1 GB) reduce a la mitad el espacio frente a bf16 (51,5 GB), lo que facilita su uso en GPUs de 32-48 GB.
- Reproduccion y auditoria de conversiones: los informes `conversion/conversion_report.md` y `conversion/comfyui_test.md` permiten verificar la equivalencia tensor a tensor con el encoder oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una comparación cualitativa del conditioning frente al encoder oficial para un prompt de texto y uno de texto+imagen en ComfyUI v0.46.0, sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 51,5 GB para la variante bf16 y 27,1 GB para la int8, más el overhead de ComfyUI y del pipeline MiniMax H3.
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB, L40S 48 GB o RTX 6000 Ada para int8.
- GPU de consumo: la variante int8 podría caber en RTX 4090 24 GB solo con offloading parcial o cuantización adicional no documentada; la bf16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: ComfyUI (v0.46.0 probado) con el nodo Load CLIP tipo minimax; no está pensado para vLLM, llama.cpp, Ollama ni TGI al carecer de `lm_head`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| Huihui-Qwen3-VL-32B-Instruct-abliterated-Comfy (este) | 32B (50 capas de lenguaje + vision) | no disponible | safetensors bf16 / int8 | Apache-2.0 | Text encoder para MiniMax H3 en ComfyUI |
| qwen3vl_32b_minimax_h3_bf16 / _int8_convrot (Comfy-Org) | 32B (50 capas de lenguaje + vision) | no disponible | safetensors bf16 / int8 | no disponible en la informacion | Text encoder oficial para MiniMax H3 |
| huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated | 32B | no disponible | safetensors | Apache-2.0 | Modelo conversacional multimodal abliterated |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | safetensors | Apache-2.0 | Modelo conversacional multimodal original |

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto, no soporta tool calling ni razonamiento multi-paso; solo produce hidden states para conditioning.
- La abliteration puede degradar la coherencia en ciertos prompts y aumentar la probabilidad de contenido no filtrado en las representaciones; conviene evaluar el impacto en la calidad del conditioning frente al encoder oficial.
- El truncado a 50 capas descarta información de las capas 51-64 del modelo original; cualquier uso fuera del pipeline MiniMax H3 no está soportado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base abliterated debe verificarse por separado y el pipeline MiniMax H3 tiene sus propias condiciones.
- Sin datos publicados de benchmarks, idiomas soportados ni contexto máximo; no se recomienda su uso en producción sin validación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: bajo nivel de validación comunitaria.
- El tamaño de 156 GB del repositorio incluye ambos ficheros y los artefactos de conversión; hay que descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/informedviewz/Huihui-Qwen3-VL-32B-Instruct-abliterated-Comfy
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Modelo original Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Encoder oficial MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Herramientas de conversion: https://github.com/Comfy-Org/comfy-model-tools
