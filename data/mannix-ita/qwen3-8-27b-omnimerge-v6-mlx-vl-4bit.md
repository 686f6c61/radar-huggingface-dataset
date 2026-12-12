# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MLX-VL-4bit

## Resumen

Qwen3.8-27B-Omnimerge-v6-MLX-VL-4bit es una cuantizacion MLX de 4 bits del modelo multimodal Qwen3.8-27B-Omnimerge-v6, publicado por el usuario ManniX-ITA. El modelo base es un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B, y esta version empaqueta pesos de texto, imagen y video para ejecutarse de forma nativa en Apple Silicon mediante la libreria `mlx-vlm`.

El modelo declara 27.356.728.560 parametros reales en safetensors y una arquitectura `qwen3_5` (`Qwen3_5ForConditionalGeneration`), pese a la etiqueta "3.8" del nombre, que es solo una etiqueta de generacion de base. La cuantizacion usa MLX 4-bit con grupo de 64, lo que da 4,695 bits efectivos por peso y un total de 16,05 GB en disco repartidos en tres shards. El tower de vision se mantiene a mayor precision por defecto en `mlx-vlm`, de modo que solo los pesos del modelo de lenguaje estan a 4 bits.

Es relevante para desarrolladores que trabajen en Mac con Apple Silicon y necesiten un modelo multimodal conversacional con capacidades de razonamiento y codigo sin depender de CUDA. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text. Conviene tener presente que el autor no realizo ninguna prueba de inferencia sobre este artefacto: la verificacion es solo estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`qwen3_5` / `Qwen3_5ForConditionalGeneration`), transformer multimodal con tower de vision |
| Parametros totales | 27.356.728.560 (27,78B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit, group size 64, modo affine; 4,695 bits efectivos por peso |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 16,05 GB, 2180 tensores); libreria mlx-vlm |

## Arquitectura y entrenamiento

El modelo base es un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B, con las mismas fuentes, pesos y metodo que la version anterior Qwen3.6-27B-Omnimerge-v4, trasladados a la generacion de base mas reciente. La arquitectura declarada es `qwen3_5`, con 61 claves de configuracion identicas a las de v4 y cero campos nuevos, y un conjunto de 1199 tensores identico. Incluye un tower de vision completo (333 tensores `vision_tower.*`), un conector vision→LM (`vision_tower.merger.linear_fc1/fc2`) y procesadores de imagen y video (`preprocessor_config.json`, `video_preprocessor_config.json`).

La cuantizacion se realizo con `mlx_vlm.convert` sobre Linux (Ubuntu 24.04) en una RTX PRO 6000 Blackwell con backend CUDA de MLX, usando `mlx==0.30.0`, `mlx-cuda==0.30.0`, `mlx-lm==0.30.7`, `mlx-vlm==0.3.12` instalado con `--no-deps` y `transformers==5.16.1`. El modelo base incorpora una cabeza MTP (multi-token prediction) de 15 tensores que esta version descarta por completo: `mlx-vlm` no tiene ruta de decodificacion especulativa para esa cabeza. Segun el autor, esto afecta a la tasa de aceptacion de borradores (velocidad de decodificacion) y no a la calidad de salida. No se detallan el numero de tokens de entrenamiento ni la composicion del dataset del merge.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con canal de pensamiento separado (etiquetas think), con presupuesto de razonamiento ampliable.
- Comprension de imagenes (image-text-to-text) mediante tower de vision completo.
- Procesamiento de video, con procesador de video dedicado.
- Generacion de codigo (tag `code` en el repo).
- Capacidades multimodales combinadas de texto, imagen y video en una sola pasada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar el modelo con `mlx-vlm` en Apple Silicon para conversaciones que combinen texto e imagenes sin enviar datos a la nube, aprovechando la cuantizacion de 16 GB.
- Analisis de capturas y documentos escaneados: el tower de vision completo permite extraer informacion de imagenes y responder preguntas sobre ellas en un flujo conversacional.
- Descripcion y resumen de video: el procesador de video incluido permite alimentar clips y generar descripciones o resumenes en local.
- Asistencia de programacion en el escritorio: el tag `code` y el canal de razonamiento permiten usarlo como asistente de codigo en editores que hablen con un endpoint local.
- Prototipado de aplicaciones de razonamiento: el canal de pensamiento con presupuesto configurable sirve para experimentar con cadenas de razonamiento largas en tareas de matemáticas y logica.
- Evaluacion de merges de modelos: util para investigadores que quieran comparar el comportamiento del merge Omnimerge v6 frente a sus fuentes sobre una base Qwen3.8.
- Despliegue en entornos sin GPU NVIDIA: al ejecutarse sobre el runtime nativo `mlx`, no requiere CUDA ni drivers propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base para los numeros de benchmark y la metodologia del merge, pero no los reproduce. El unico dato de rendimiento citado es que la mediana de razonamiento en GPQA es de 19.488 caracteres (frente a 12.010 en v4) y que seis de 198 preguntas de GPQA puntuaron cero con un presupuesto de pensamiento de unos 8192 tokens.

## Requisitos de hardware

- VRAM/espacio unificado: 16,05 GB de pesos en disco; en Apple Silicon la memoria unificada debe acomodar los pesos mas el contexto y las activaciones, por lo que se recomienda un minimo de 24 GB y preferiblemente 32 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (series M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). El build se convirtio en una RTX PRO 6000 Blackwell, pero el backend CUDA de MLX falla en inferencia por un desajuste de `cooperative_groups`.
- Cabe en GPU consumer: si, en Mac con memoria unificada suficiente; no esta pensado para GPUs NVIDIA consumer por la limitacion del backend CUDA de MLX.
- Opciones de despliegue: `mlx-vlm` (runtime nativo en Apple Silicon); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponible. No se realizo prueba de inferencia; el modelo no ha sido ejecutado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Omnimerge-v6-MLX-VL-4bit | 27,36B | no disponible | MLX 4-bit safetensors | Apache 2.0 | Este modelo; multimodal, solo Apple Silicon |
| Qwen3.8-27B-Omnimerge-v6 (base) | 27,78B | no disponible | safetensors | Apache 2.0 | Version sin cuantizar; incluye cabeza MTP |
| Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Release GGUF que conserva la cabeza MTP como `blk.64.*` |
| Qwen3.6-27B-Omnimerge-v4 | no disponible | no disponible | safetensors / MLX VL | Apache 2.0 | Generacion anterior del mismo merge |

## Limitaciones y advertencias

- El build no ha sido ejecutado: la verificacion es solo estructural (config, integridad de shards, supervivencia de tensores y presencia de sidecars). No se ha comprobado que genere texto coherente ni que la ruta de vision funcione de extremo a extremo.
- La cabeza MTP no esta presente: no hay paridad con la release GGUF en velocidad de decodificacion, aunque la calidad de salida no deberia verse afectada.
- Presupuesto de pensamiento ajustado: seis de 198 preguntas de GPQA puntuaron cero con unos 8192 tokens de pensamiento; hay que configurar `max_tokens` de forma generosa.
- Solo se declara ingles como idioma soportado.
- Riesgo de alucinacion: no evaluado en esta version; al ser un merge de fine-tunes sin validacion de inferencia, no hay garantia de comportamiento.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto y traslada la validacion al usuario.
- El nombre "3.8" es una etiqueta de generacion de base, no una arquitectura nueva; el `model_type` real es `qwen3_5`.
- Dependencia de versiones concretas de `mlx` y `mlx-lm`; mezclar versiones puede romper la compatibilidad ABI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MLX-VL-4bit
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Release GGUF con MTP: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Version anterior v4: https://huggingface.co/ManniX-ITA/Qwen3.6-27B-Omnimerge-v4
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Script de conversion: https://github.com/mann1x/omnimergekit/blob/main/scripts/mlx_convert.sh
- Documentacion de conversion MLX: https://github.com/mann1x/omnimergekit/blob/main/scripts/MLX_CONVERT.md
