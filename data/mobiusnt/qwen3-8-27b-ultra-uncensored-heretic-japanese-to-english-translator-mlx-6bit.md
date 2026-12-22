# mobiusNT/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-6bit

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-6bit es una conversion a 6 bits en formato MLX del modelo llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator, un fine-tune del modelo base Qwen/Qwen3.8-27B orientado a la traduccion de japones a ingles. La conversion la publica el usuario mobiusNT y esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria mlx-vlm, que preserva el codificador de vision en BF16.

El modelo conserva la modalidad image-text-to-text del modelo base, de modo que admite entradas de texto e imagen, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 22,8 GB, un tamano coherente con una cuantizacion de 6 bits de un modelo de aproximadamente 27.000 millones de parametros. El pipeline declarado es image-text-to-text y la libreria asociada es mlx.

La relevancia de esta ficha es limitada: el repositorio no registra descargas ni likes en el momento de la consulta, no incluye datos de entrenamiento ni benchmarks, y su utilidad practica se restringe a entornos Apple Silicon con MLX. Aun asi, se documenta de forma completa para que los desarrolladores puedan evaluar su idoneidad antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5 / qwen3.8; se infiere transformer multimodal, no confirmado) |
| Parametros totales | no disponible (el nombre del modelo indica 27B, dato no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (gs64) en MLX; codificador de vision en BF16 |
| Idiomas soportados | no disponible (orientado a japones e ingles por su nombre y proposito) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Las etiquetas indican qwen3_5 y qwen3.8, y el pipeline image-text-to-text sugiere un modelo multimodal con codificador de vision, pero no se confirma el tipo de transformer ni si emplea mezcla de expertos. El modelo es un fine-tune de llmfan46 sobre Qwen/Qwen3.8-27B, y esta version concreta es una cuantizacion a 6 bits realizada con mlx-vlm, que mantiene el codificador de vision en BF16 mientras cuantiza el resto de pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico detalle tecnico verificable es el esquema de cuantizacion: 6 bits con grupo de 64 (gs64) para el modelo de lenguaje y BF16 para el codificador de vision.

## Capacidades

- Traduccion de japones a ingles, segun el nombre y el proposito declarado del modelo.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Generacion de texto conversacional, segun la etiqueta conversational.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo esta orientado a japones e ingles.
- Modo de razonamiento o thinking: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Traduccion de documentacion tecnica japonesa a ingles: el modelo recibe texto en japones y devuelve una traduccion en ingles natural, util para equipos que consumen manuales o especificaciones de proveedores japoneses.
- Traduccion de imagenes con texto japones: al ser image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas con texto en japones y traducir el contenido al ingles.
- Localizacion de contenido para productos: permite traducir fichas de producto, descripciones y material de marketing de japones a ingles en un flujo local sobre Apple Silicon.
- Procesamiento de correspondencia y correos en japones: integrado en un script con mlx-vlm, puede traducir hilos de correo o mensajes de soporte para equipos que no dominan el idioma.
- Analisis de imagenes con subtitulos o anotaciones en japones: util en investigacion o documentacion donde las figuras contienen texto japones que debe entenderse en ingles.
- Prototipado de pipelines de traduccion en local: al ejecutarse con MLX en hardware Apple, sirve para experimentar con traduccion JP-EN sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 22,8 GB, lo que da una referencia del espacio en disco necesario; el consumo en memoria durante la inferencia no se documenta.
- GPU recomendadas: no disponibles. El modelo esta orientado a Apple Silicon mediante MLX, no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; el formato MLX esta disenado para chips Apple (serie M).
- Opciones de despliegue: mlx-vlm, con el comando `python -m mlx_vlm.generate --model mobiusNT/Qwen3.8-27B-JP-EN-Translator-MLX-6bit --temperature 0.3 --prompt "Translate into natural English: ..."`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-6bit | no disponible (nombre indica 27B) | no disponible | no disponible | Apache 2.0 | Hugging Face, libreria mlx |
| llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator (modelo base del fine-tune) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.8-27B (modelo upstream) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El nombre incluye "Ultra-Uncensored" y "Heretic", lo que sugiere que el fine-tune elimina o reduce filtros de seguridad; no se documenta el alcance de esa modificacion ni sus implicaciones para uso en produccion.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de calidad de traduccion.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas; el modelo esta orientado a japones e ingles, pero no se confirma el soporte de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune intermedio podrian tener condiciones adicionales no reflejadas en esta ficha.
- El repositorio no registra descargas ni likes, y no hay evidencia de validacion por parte de la comunidad.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente portable a GPU NVIDIA sin conversion.
- La cuantizacion a 6 bits puede degradar la calidad respecto al modelo en precision completa; no se documenta la perdida de rendimiento.
- La model card no incluye informacion sobre datos de entrenamiento, evaluacion ni limitaciones conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/mobiusNT/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-MLX-6bit
- Modelo base del fine-tune: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.8-27B
