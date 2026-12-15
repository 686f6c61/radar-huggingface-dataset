# matrixportalx/mage-flow-edit-turbo-npu

## Resumen

Mage-Flow-Edit-Turbo NPU es un paquete de pesos en formato GGUF preparado por el usuario matrixportalx para ejecutar el modelo de edicion de imagen por instrucciones de texto Microsoft Mage-Flow-Edit-Turbo (4B, 4 pasos, licencia MIT) sobre la ruta NPU Hexagon de Qualcomm mediante `stable-diffusion.cpp`. El repositorio no contiene un modelo nuevo: es una conversion y un espejo de artefactos ya existentes (Comfy-Org/Mage-Flow, unsloth/Qwen3-VL-4B-Instruct-GGUF y matrixportalx/Krea-2-Turbo-npu) empaquetados para dispositivos Snapdragon.

El pipeline combina tres componentes: un modelo de difusion de 4.115.745.408 parametros totales (unos 4,1B) en dos variantes de cuantizacion (Q8_0 y Q4_0), un codificador de texto multimodal Qwen3-VL-4B en Q4_0 con su proyector de vision en F16, y el VAE Mage-VAE en safetensors. El objetivo declarado es que las aplicaciones del autor puedan seguir accediendo a los ficheros aunque los repositorios de origen se eliminen o se oculten.

Su relevancia es acotada pero practica: permite inferencia de edicion de imagen guiada por texto en hardware movil con NPU, sin GPU de escritorio, usando un formato y un runtime (GGUF + stable-diffusion.cpp) que no requieren el stack de PyTorch. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 10,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagen por instrucciones de texto, con codificador de texto multimodal Qwen3-VL-4B y VAE Mage-VAE |
| Parametros totales | 4.115.745.408 (metadatos del Hub, ~4,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (bloques del modelo de difusion, variante de calidad), Q4_0 con modulacion en Q8_0 (variante reducida), F16 en entrada, salida y capas de tiempo; codificador de texto Q4_0; mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (el codificador de texto Qwen3-VL-4B es Apache 2.0) |
| Formato de pesos | GGUF (diffusion_model_q8.gguf, diffusion_model_q4.gguf, llm.gguf, mmproj.gguf) y safetensors (vae.safetensors) |

## Arquitectura y entrenamiento

El componente principal es un modelo de difusion de aproximadamente 4,1B de parametros destinado a edicion de imagenes a partir de instrucciones en lenguaje natural, con un regimen de muestreo de 4 pasos (variante "turbo"). El texto de la instruccion se codifica con Qwen3-VL-4B-Instruct, un modelo de vision-lenguaje, y la imagen se decodifica con Mage-VAE. La variante Q8_0 mantiene los bloques grandes en Q8_0 y el resto en F16/F32; la variante Q4_0 usa Q4_0 para los bloques grandes, Q8_0 para las capas de modulacion y F16 para entrada, salida y capas de tiempo.

Las conversiones proceden de `diffusion_models/mage_flow_edit_turbo_bf16.safetensors` del repositorio Comfy-Org/Mage-Flow (revision `6ff68fbf3c66`), del `llm.gguf` de matrixportalx/Krea-2-Turbo-npu (revision `f5793e3cbcf8`) y de `mmproj-F16.gguf` de unsloth/Qwen3-VL-4B-Instruct-GGUF (revision `00c00da0690c`). El autor indica que, salvo las conversiones descritas, los ficheros no se modificaron. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Edicion de imagenes guiada por instrucciones de texto, con un regimen de 4 pasos de muestreo.
- Comprension de la instruccion y de la imagen de entrada mediante el codificador Qwen3-VL-4B, que aporta capacidades de vision-lenguaje.
- Ejecucion sobre la ruta NPU Hexagon de Qualcomm a traves de `stable-diffusion.cpp`, orientada a SoC Snapdragon.
- Dos perfiles de calidad/velocidad intercambiables: Q8_0 (calidad) y Q4_0 (menor tamano y mayor velocidad).
- No hay informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni capacidades multilingues declaradas.

## Casos de uso

- Edicion de fotos en el dispositivo en aplicaciones moviles Snapdragon: el paquete esta preparado para la ruta NPU Hexagon de `stable-diffusion.cpp`, de modo que una app Android o un runtime embebido puede aplicar instrucciones como quitar un objeto o cambiar el fondo sin enviar la imagen a la nube.
- Retoque rapido en flujos de creacion de contenido: con 4 pasos de muestreo y la variante Q4_0 se pueden generar variaciones de una imagen en segundos sobre hardware movil, adecuado para previsualizaciones antes de un retoque manual.
- Prototipado de pipelines de edicion por texto sin GPU de escritorio: el formato GGUF y `stable-diffusion.cpp` permiten levantar el pipeline en CPU o NPU, util para pruebas de concepto y entornos con recursos limitados.
- Archivado reproducible de artefactos: el repositorio funciona como espejo de pesos con revisiones fijadas de cada fuente, lo que permite reconstruir un entorno de inferencia aunque los repositorios originales desaparezcan.
- Integracion en aplicaciones de escritorio o moviles que ya usan `stable-diffusion.cpp` como backend unico: al compartir formato y runtime con otros modelos GGUF, se evita anadir dependencias de PyTorch o de un stack de difusion completo.
- Evaluacion comparativa de cuantizaciones en NPU: disponer de Q8_0 y Q4_0 del mismo modelo permite medir el compromiso entre calidad percibida, tamano en disco y latencia en un SoC concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 10,9 GB; la variante Q8_0 del modelo de difusion es la de mayor huella y la Q4_0 la menor, pero no se publican cifras exactas por fichero ni pico de memoria en inferencia.
- GPU recomendadas: no aplica como requisito principal; el paquete esta orientado a NPU Hexagon de Qualcomm en SoC Snapdragon. No se especifican modelos de GPU compatibles.
- Cabe en GPU de consumo: no disponible; el destino declarado es NPU movil, no GPU de escritorio.
- Opciones de despliegue: `stable-diffusion.cpp` con la ruta NPU Hexagon; los GGUF son compatibles con el ecosistema GGUF, aunque no se confirma soporte en vLLM, llama.cpp, Ollama o TGI para este pipeline concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mage-Flow-Edit-Turbo NPU (este repo) | ~4,1B | no disponible | Edicion de imagen por texto en GGUF para NPU Snapdragon | MIT (codificador Apache 2.0) | Hugging Face, 0 descargas |
| Microsoft Mage-Flow-Edit-Turbo (original) | ~4B | no disponible | Edicion de imagen por texto, 4 pasos | MIT | Distribuido via Comfy-Org/Mage-Flow en safetensors bf16 |
| Qwen3-VL-4B-Instruct | ~4B | no disponible | Vision-lenguaje (solo codificador de texto en este paquete) | Apache 2.0 | unsloth/Qwen3-VL-4B-Instruct-GGUF |

La comparativa se limita a los componentes citados en la model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El repositorio es un espejo de artefactos de terceros, no un modelo entrenado por el autor; la calidad final depende de los pesos originales de Mage-Flow-Edit-Turbo y de Qwen3-VL-4B.
- No se publican datos de sesgos, tasa de alucinacion visual ni fidelidad de la edicion; en edicion de imagen por texto es esperable deriva respecto a la instruccion, pero no hay mediciones disponibles.
- No se declaran idiomas soportados; la model card esta en turco y no se especifica el comportamiento multilingue del codificador de texto.
- La licencia MIT del paquete no cubre necesariamente los pesos de origen: el codificador Qwen3-VL-4B es Apache 2.0 y conviene verificar las condiciones de Comfy-Org/Mage-Flow antes de uso comercial.
- El soporte esta atado a la ruta NPU Hexagon de `stable-diffusion.cpp` y a Snapdragon; en otras plataformas el comportamiento no esta documentado.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (15 de diciembre de 2026), por lo que no hay validacion comunitaria ni informes de fallos.
- No hay informacion sobre requisitos de memoria en inferencia, latencia ni compatibilidad con runtimes distintos de `stable-diffusion.cpp`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/matrixportalx/mage-flow-edit-turbo-npu
- Perfil del autor: https://huggingface.co/matrixportalx
- Pesos originales de Mage-Flow: https://huggingface.co/Comfy-Org/Mage-Flow
- Codificador de texto Qwen3-VL-4B-Instruct GGUF: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-GGUF
- Repositorio del que procede `llm.gguf`: https://huggingface.co/matrixportalx/Krea-2-Turbo-npu
- Resultados de busqueda web: solo se devolvio la pagina principal de Google (https://www.google.com/), sin enlaces adicionales relevantes.
