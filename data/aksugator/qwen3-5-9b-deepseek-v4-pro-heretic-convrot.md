# aksugator/Qwen3.5-9B-DeepSeek-V4-Pro-heretic-convrot

## Resumen

Este repositorio contiene tres conversiones cuantizadas en formato ConvRot de ComfyUI del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, un destilado de razonamiento de 9B parámetros construido sobre Qwen3.5-9B. La cadena de procedencia es relevante: parte de Qwen3.5-9B (Apache-2.0), se destila desde DeepSeek-V4-Pro mediante SFT y GSPO sobre unas 250.000 muestras de matematicas y STEM, y posteriormente se le aplica una ablacion Heretic (ARA, capas 9 a 24) que elimina los mecanismos de rechazo del modelo. El resultado es un modelo multimodal image-text-to-text sin censura, orientado a generacion de texto y razonamiento.

El valor practico de este repositorio concreto no esta en el modelo en si, sino en su empaquetado: los pesos se han reempaquetado en los formatos `int8_convrot`, `w6a8_convrot` y `w4a8_convrot` que consume ComfyUI mediante el nodo `CLIPLoader`, lo que permite usar el modelo como text encoder en flujos de generacion de imagen (tipo `qwen_image`, MOSS-Image / Krea 2). Incluye la cabeza MTP (multi-token prediction) activa, lo que habilita decodificacion especulativa dentro de ComfyUI.

Es importante subrayar que no es un checkpoint de transformers: `AutoModelForCausalLM.from_pretrained` no cargara estos ficheros. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con atencion lineal hibrida, torre visual y cabeza MTP; empaquetado ConvRot para ComfyUI |
| Parametros totales | 9B (heredados del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 tensorwise + ConvRot (grupos de 256 en lenguaje/MTP, 64/16 en vision); w6a8 (6 bits empaquetado + pines int8); w4a8 (4 bits empaquetado + pines int8) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con empaquetado ConvRot (no compatible con transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 9B parámetros derivado de Qwen3.5-9B, con una torre visual completa (549 tensores de vision en el build int8) y una cabeza de prediccion multi-token (MTP) que ComfyUI activa automaticamente cuando detecta `mtp.fc.weight`. La atencion combina capas estandar con atencion lineal (`linear_attn`), cuyos parametros `in_proj_a/b` se mantienen en BF16 y cuyos `A_log` y `norm` permanecen en F32 para preservar estabilidad numerica. El entrenamiento del modelo base consistio en un destilado desde DeepSeek-V4-Pro mediante SFT y GSPO (una variante de optimizacion por preferencias con verificacion) sobre aproximadamente 250.000 muestras de matematicas y STEM. Sobre ese destilado se aplico una ablacion Heretic v2.0.0.dev0 con ARA en las capas 9 a 24, que elimina la direccion de rechazo en el espacio de activaciones.

La innovacion tecnica de este repositorio es el esquema de cuantizacion ConvRot: 110 capas fijadas a int8 (`embed_tokens`, `lm_head` y toda la torre visual, con una escala F32 por fila de salida) y 207 capas objetivo cuantizadas al ancho elegido, cada una con escalas F32 por canal, una escala relativa `fp8_e4m3` por cada 16 pesos y un registro `comfy_quant` por capa que permite a ComfyUI seleccionar la ruta de dequantizacion. El padre en BF16 pesa 19,3 GB; los builds resultantes son 9,75 GB (int8), 8,41 GB (w6a8) y 6,63 GB (w4a8). La cabeza MTP se mantiene en BF16 en `mtp.fc` para evitar el fallo conocido `hipErrorInvalidValue` en `model_prefetch.py`.

## Capacidades

- Generacion de texto y razonamiento potenciado por destilado de DeepSeek-V4-Pro en dominios matematicos y STEM.
- Razonamiento matematico y resolucion de problemas de varios pasos (entrenado sobre ~250k muestras de math/STEM).
- Procesamiento image-text-to-text: la torre visual completa se conserva en los tres builds.
- Decodificacion especulativa mediante la cabeza MTP incluida (verificado con `mtp = 3` en el nodo `TextGenerateV2` de ComfyUI).
- Uso como text encoder en pipelines de generacion de imagen dentro de ComfyUI (tipo `qwen_image`).
- Multilingue limitado a ingles y chino segun los metadatos del repositorio.
- Comportamiento sin censura por la ablacion Heretic (sin mecanismos de rechazo en capas 9 a 24).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo thinking explicito ni etiquetas think en la model card.

## Casos de uso

- Text encoder en flujos de generacion de imagen en ComfyUI: cargar el fichero w6a8 con `CLIPLoader` y tipo `qwen_image` permite usar el modelo como codificador de prompts en grafos de MOSS-Image o Krea 2, aprovechando su comprension bilingue en y zh.
- Generacion de texto asistida por GPU de consumo en AMD: los builds ConvRot estan verificados en una RX 7800 XT con ROCm gfx110x, lo que permite ejecutar un 9B cuantizado en hardware de gama media sin CUDA.
- Prototipado de razonamiento matematico sin filtros: util para investigacion sobre comportamiento de modelos abliterated en tareas STEM, comparando respuestas con y sin la ablacion Heretic.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite medir el impacto de `mtp = 3` frente a `mtp = off` en latencia y diversidad de muestreo con semilla fija.
- Evaluacion de cuantizacion a distintos anchos: los tres builds comparten pines int8, de modo que se puede comparar fidelidad int8 frente a w6a8 y w4a8 sobre las mismas 207 capas objetivo.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de ablacion de direcciones de rechazo y de sus efectos colaterales en utilidad y coherencia.
- Generacion de descripciones de imagen o captioning bilingue: la torre visual intacta permite tareas image-text-to-text en ingles y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificacion cualitativa: con decodificacion greedy, tanto w6a8 como w4a8 responden correctamente `"17 + 25 equals 42."`, y con muestreo y semilla identica el build con MTP genera una frase distinta a `mtp = off`, lo que confirma que la decodificacion especulativa se ejecuta y que ambas salidas permanecen coherentes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10 GB para el build int8 (9,75 GB de pesos), 8,5 GB para w6a8 y 6,7 GB para w4a8, mas overhead de activaciones y contexto.
- Verificado en AMD RX 7800 XT (16 GB) con ROCm gfx110x, ComfyUI 0.46.0 y `comfy_kitchen` 0.2.42.
- GPU recomendadas: cualquier GPU con al menos 12 GB para int8; 10 GB para w6a8; 8 GB para w4a8. No hay datos publicados para A100 o H100 con este formato.
- Cabe en GPU de consumo de gama media-alta; el limite practico es el soporte de los formatos ConvRot, no la VRAM.
- Opciones de despliegue: exclusivamente ComfyUI con soporte de `int8_convrot` y cuantizacion agrupada (nodo `CLIPLoader`, tipo `qwen_image`). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles. La model card no reporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen3.5-9B-DeepSeek-V4-Pro-heretic ConvRot) | 9B | no disponible | safetensors ConvRot (ComfyUI) | Apache-2.0 | 0 descargas, 0 likes |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (padre) | 9B | no disponible | BF16 transformers | Apache-2.0 | no disponible |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (sin ablacion) | 9B | no disponible | transformers | Apache-2.0 | no disponible |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | transformers | Apache-2.0 | no disponible |

La comparativa se limita a la cadena de procedencia porque no se dispone de datos de rendimiento ni de contexto para ningun eslabon. La diferencia funcional clave es el formato: solo este repositorio es cargable directamente en ComfyUI.

## Limitaciones y advertencias

- No es un checkpoint de transformers: `AutoModelForCausalLM.from_pretrained` fallara. Solo funciona en ComfyUI con soporte de `int8_convrot` y cuantizacion agrupada; PyTorch estandar no basta.
- No se incluyen ficheros de configuracion ni tokenizador; ComfyUI los aporta para el tipo CLIP de Qwen3.5, lo que limita el uso fuera de ese entorno.
- Modelo abliterated: la eliminacion de la direccion de rechazo puede degradar la coherencia en dominios sensibles y aumentar la probabilidad de contenido inapropiado. No se documenta ninguna evaluacion de seguridad posterior a la ablacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el destilado sobre math/STEM no garantiza precision fuera de ese dominio.
- Idiomas limitados a ingles y chino; el castellano no esta soportado oficialmente.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero la procedencia incluye una ablacion de seguridad cuyas implicaciones legales y reputacionales conviene evaluar antes de desplegar en produccion.
- Repositorio sin traccion (0 descargas, 0 likes) y creado en diciembre de 2026: no hay validacion comunitaria ni informes independientes de calidad.
- La cabeza MTP en BF16 evita un fallo conocido en ROCm, pero no hay datos de estabilidad en otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aksugator/Qwen3.5-9B-DeepSeek-V4-Pro-heretic-convrot
- Modelo base inmediato: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Destilado intermedio: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Modelo Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo profesor DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- Referencia de cuantizacion ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
