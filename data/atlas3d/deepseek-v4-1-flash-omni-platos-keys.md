# Atlas3D/DeepSeek-V4.1-Flash-Omni-Platos-Keys

## Resumen

DeepSeek-V4.1-Flash-Omni-Platos-Keys es un conjunto de pesos publicado por Atlas3D bajo licencia MIT que no constituye un modelo de lenguaje completo, sino ocho ficheros `.safetensors` con matrices de proyección lineal estáticas (unos 1.007 MB en total) que conectan las capas internas de un tronco congelado DeepSeek-V4.1-Flash con modelos generativos multimodales externos: MiniMax-H3 (imagen y vídeo/audio), YuE2-3B (música), Qwen3-TTS (estilo y prosodia de voz) y Qwen-Image-2.1. El objetivo es sustituir los codificadores de texto independientes que suelen acompañar a esos generadores por proyecciones compactas de 50 a 200 MiB, ajustadas en forma cerrada mediante regresión ridge en FP64, sin actualizaciones de gradiente sobre el donante ni sobre el destino.

El repositorio se publicó el 27 de noviembre de 2026 y se actualizó el 20 de diciembre del mismo año, con dos "likes" y cero descargas en el momento de la consulta. Incluye además dos controles negativos barajados (`B0`) en `research_controls_do_not_use/` que no deben cargarse en producción. La relevancia práctica es acotada: sirve a ingenieros que ejecutan el runtime externo `Atlas3DSS/atlas-ingine` y quieren condicionar generadores multimodales desde un tronco LLM congelado, pero no contiene pesos base, código de carga ni scripts de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de proyección lineal estáticas (ridge / ridge_norm en FP64) sobre taps de capas de un LLM donante; no es un modelo generativo en sí |
| Parametros totales | No disponible (repo de 1.007.296.380 bytes en 8 ficheros `.safetensors`; cada clave pesa entre 50 y 200 MiB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del donante DeepSeek-V4.1-Flash, no especificada) |
| Tipos de cuantizacion | No disponible; los tensores se serializan en F16 (proyecciones y `minimax_h3` / `qwen_image_2.1`) y F32 (embeddings y biases auxiliares de `yue2_music` y `qwen3_tts_speech`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` + `MANIFEST.sha256.json` |

## Arquitectura y entrenamiento

No hay un transformer entrenado en este repositorio. Cada fichero contiene una o varias matrices de proyección lineal ajustadas en forma cerrada mediante regresión ridge (`ridge` / `ridge_norm`) en precisión FP64, según el `PAPER.md` del proyecto externo, con `fit_prompts = 640`, `fit_calls = 0` y `confirm_reserve_touched = 0`. Las proyecciones se calculan a partir de taps de capas congeladas del donante (`concat_all4`, `concat2_mid_late`, `layer_18_hc_pre`, capas 3, 18, 33 y 39) y se aplican sobre la representación interna del generador destino. No hay RLHF, DPO ni ajuste por gradiente: la derivación es puramente algebraica y el único "entrenamiento" es la resolución del sistema ridge.

Las cabeceras de los ocho `.safetensors` fijan el donante `deepseek-ai/DeepSeek-V4.1-Flash-1017` (no la revisión viva `DeepSeek-V4.1-Flash`), y las claves de MiniMax-H3 fijan el commit `1bae0e1088993b9b82de08f59de5be5a34e42170`. Los destinos fijados son `qwen3vl_32b_minimax_h3_int8_convrot_layer50` para MiniMax-H3, `Qwen/Qwen-Image-2.1` y `Comfy-Org/Qwen-Image-2.1` para imagen, y `Qwen3-TTS-12Hz-1.7B-VoiceDesign` para voz. Estas revisiones no coinciden con los nombres genéricos de los modelos destino, por lo que la compatibilidad con checkpoints distintos no está verificada.

## Capacidades

- Condicionamiento de MiniMax-H3 para generación de imagen y de vídeo/audio FL2VA mediante tres variantes de clave: `concat4` (200 MiB, recomendada), `concat2` (100 MiB) y `single_tap` (50 MiB).
- Condicionamiento de YuE2-3B para generación musical (clave de 80 MiB), con métricas de embedding y un empate estricto en los primeros 16 tokens `M:4/4` entre las canciones A y B.
- Condicionamiento de estilo y prosodia de voz en Qwen3-TTS (clave de 160 MiB); la inyección léxica continua falló con una puntuación de 0/32, lo que constituye un límite explícito de capacidad.
- Condicionamiento de Qwen-Image-2.1 (clave de 160,2 MiB), con métricas de embedding por span de palabra únicamente.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües propias: esas funciones residen en el tronco DeepSeek-V4.1-Flash que el usuario debe cargar por separado.
- No incluye modo de pensamiento ni etiquetas think; el repositorio solo contiene matrices estáticas.

## Casos de uso

- Sustitución de codificadores de texto en pipelines de generación de imagen: cargando la clave `qwen_image_2.1` junto a `Qwen/Qwen-Image-2.1` y el tronco DeepSeek-V4.1-Flash, se evita mantener un codificador de texto adicional y se reduce el peso del componente de condicionamiento a 160,2 MiB.
- Generación de vídeo y audio condicionada por texto con MiniMax-H3: la variante `concat4` de 200 MiB es la recomendada por el autor para tareas FL2VA, y la evaluación externa Confirm-160 se ejecutó en una NVIDIA RTX PRO 6000 con CUDA 13.0.
- Composición musical condicionada por descripciones textuales con YuE2-3B: la clave de 80 MiB permite reutilizar el tronco LLM como fuente de condicionamiento, aunque solo hay métricas de embedding y un empate en los primeros 16 tokens, sin evaluación de audio renderizado.
- Control de estilo y prosodia en síntesis de voz con Qwen3-TTS: la clave de 160 MiB está pensada para modular estilo y prosodia, no para inyectar contenido léxico, ya que esa vía falló con 0/32.
- Investigación reproducible sobre ajuste en forma cerrada: el repositorio y el `PAPER.md` permiten replicar proyecciones ridge sobre taps de capas congeladas y comparar contra los controles negativos `B0` barajados.
- Auditoría de integridad de artefactos: el `MANIFEST.sha256.json` permite verificar los 1.007.296.380 bytes descargados antes de integrarlos en un pipeline de producción.
- Experimentación con cuantización del donante: el autor indica que el comportamiento con donantes cuantizados no está probado, por lo que el caso de uso es exploratorio y requiere validación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas parciales por clave: `minimax_h3` `concat2` (100,03 MiB) no tiene métricas Confirm-160 ni FL2VA; `qwen_image_2.1` reporta métricas de embedding por span de palabra sin evaluación de píxeles renderizados ni humana; `yue2_music` reporta métricas de embedding y un empate `M:4/4` en los primeros 16 tokens; `qwen3_tts_speech` falla la inyección léxica continua (0/32) y la comparación de estilo frente al control intercambiado queda en `p = 0,0501`.

## Requisitos de hardware

- VRAM adicional por las claves: hasta 200 MiB (el mayor fichero, `concat4`); el resto de claves ocupan entre 50 y 160,2 MiB.
- VRAM total: determinada por el tronco donante DeepSeek-V4.1-Flash y el generador destino que se carguen, no por este repositorio.
- GPU de referencia: la evaluación externa Confirm-160 de MiniMax-H3 se ejecutó en una NVIDIA RTX PRO 6000 con CUDA 13.0; no hay datos de otras GPU, toolkits CUDA ni donantes cuantizados.
- GPU de consumo: no disponible; el autor no documenta comportamiento en RTX 4090 u otras tarjetas consumer.
- Despliegue: Python + PyTorch + `safetensors` con el cargador externo de `Atlas3DSS/atlas-ingine`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-Omni-Platos-Keys (Atlas3D) | Matrices de proyección lineal | 1.007 MB en 8 ficheros | No disponible | MIT | Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash (DeepSeek) | LLM donante | No disponible | No disponible | MIT (según la model card) | Hugging Face, revisiones `DeepSeek-V4.1-Flash` y `-1017` |
| MiniMax-H3 | Generador multimodal destino | No disponible | No disponible | No disponible | Checkpoint `qwen3vl_32b_minimax_h3_int8_convrot_layer50` |
| Qwen-Image-2.1 | Generador de imagen destino | No disponible | No disponible | No disponible | `Qwen/Qwen-Image-2.1`, `Comfy-Org/Qwen-Image-2.1` |

No se dispone de modelos comparables de la misma categoría (claves de proyección omni-modales para troncos congelados) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo matrices `.safetensors` y `MANIFEST.sha256.json`: no incluye pesos base, pesos destino, código de carga, scripts de ajuste, arneses de evaluación ni salidas brutas de ejecuciones.
- Las cabeceras fijan revisiones concretas (`DeepSeek-V4.1-Flash-1017`, `Qwen/Qwen-Image-2.1`, `Qwen3-TTS-12Hz-1.7B-VoiceDesign`); no se ha verificado compatibilidad con checkpoints o revisiones distintas.
- `qwen3_tts_speech` falla la inyección léxica continua (0/32) y la separación de estilo frente al control intercambiado queda en `p = 0,0501`, lo que limita su uso a modulación de estilo y prosodia.
- `minimax_h3` `concat2` carece de métricas Confirm-160 y FL2VA; `qwen_image_2.1` no tiene evaluación de píxeles renderizados ni humana; `yue2_music` no tiene evaluación de audio renderizado.
- Los controles negativos `research_controls_do_not_use/b0_shuffled_*` no deben cargarse como claves de producción.
- No hay evaluaciones de seguridad, sesgo, toxicidad ni derechos de autor.
- Los metadatos de ajuste son autoinformados y no pueden auditarse de forma independiente a partir de los pesos estáticos.
- Los enlaces externos a GitHub apuntan a la rama `main` mutable y pueden divergir del commit `70ec39a2a445245c7ec82b757c76699b53d8f4b2`.
- El comportamiento con donantes cuantizados, otras GPU o toolkits CUDA distintos de CUDA 13.0 no está probado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/DeepSeek-V4.1-Flash-Omni-Platos-Keys
- Colección Omni by Atlas — Quick Start: https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
- Colección DeepSeek — DeepSeek-V4.1-Flash: https://huggingface.co/collections/Atlas3D/deepseek-deepseek-v41-flash-brain-omni-keys-6b0a3aa3a4b91c8cf5c808ec
- Runtime y cargadores (GitHub): https://github.com/Atlas3DSS/atlas-ingine
- Guía de inicio: https://github.com/Atlas3DSS/atlas-ingine/blob/main/START_HERE.md
- Paper técnico: https://github.com/Atlas3DSS/atlas-ingine/blob/main/modules/zero_gradient_omni_modal_grafting/PAPER.md
- Donante DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Donante fijado DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
