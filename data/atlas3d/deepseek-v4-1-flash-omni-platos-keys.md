# Atlas3D/DeepSeek-V4.1-Flash-Omni-Platos-Keys

## Resumen

DeepSeek-V4.1-Flash-Omni-Platos-Keys es un repositorio publicado por Atlas3D que no contiene un modelo entrenado al uso, sino un conjunto de ocho ficheros `.safetensors` con matrices de proyección estáticas (en torno a 1,0 GB en total) que actúan como adaptadores de transferencia entre un modelo donante denominado DeepSeek-V4.1-Flash y varios modelos destino de distintas modalidades: MiniMax-H3, Qwen-Image-2.1, YuE2 y Qwen3-TTS. El autor lo etiqueta como `zero-gradient` y `platos-key`, lo que sugiere un ajuste en forma cerrada (FP64) sin descenso de gradiente sobre pares de activaciones.

El interés del repositorio es metodológico más que de producto: propone un esquema de transferencia de representaciones entre modelos de texto, imagen, audio y música manteniendo los pesos del modelo destino congelados. La model card es inusualmente explícita sobre sus propias limitaciones e incluye una tabla de afirmaciones falsables con condiciones binarias de refutación, algo poco habitual en publicaciones de pesos.

Conviene subrayar que el repositorio no incluye código de carga, scripts de ajuste, harness de evaluación ni conjuntos de prompts, por lo que ninguno de los resultados declarados en la model card puede reproducirse únicamente con el contenido del repositorio. No es un modelo listo para inferencia directa: es un artefacto de pesos auxiliares que requiere el stack externo `Atlas3DSS/atlas-ingine` y los checkpoints donante y destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo transformer completo; son matrices de proyección estáticas que mapean representaciones del donante DeepSeek-V4.1-Flash a espacios de modelos destino (texto, imagen, audio, música) |
| Parametros totales | No disponible (el repo ocupa 1.007.296.380 bytes, ~1,0 GB, en 8 ficheros `.safetensors`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los tensores se serializan mayoritariamente en `F16`, con algunos tensores aislados en `F32` (`abc_start_emb`, `b_yue2`, `eod_emb` en `yue2_music`; `inst_prefix_emb`, `inst_suffix_emb` en `qwen3_tts_speech`) |
| Idiomas soportados | No disponibles |
| Licencia | MIT (cubre únicamente las matrices de proyección del repositorio, no los modelos upstream) |
| Formato de pesos | `.safetensors` + `MANIFEST.sha256.json` |
| Pipeline | No disponible |
| Descargas / likes | 0 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-11-27 / 2026-12-10 |
| Commit de referencia | `70ec39a2a445245c7ec82b757c76699b53d8f4b2` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo generativo, sino ocho ficheros de proyección que el autor describe como ajustados en forma cerrada en FP64 (`fit_prompts = 640`, `fit_calls = 0`, `confirm_reserve_touched = 0`), es decir, sin llamadas de gradiente y sin tocar el conjunto de reserva de confirmación. Los destinos declarados son MiniMax-H3 (con dos variantes, `medium_concat2` y las claves evaluadas sobre `qwen3vl_32b_minimax_h3_int8_convrot_layer50`), Qwen-Image-2.1, YuE2-3B para música y Qwen3-TTS-12Hz-1.7B-VoiceDesign para voz.

La model card documenta discrepancias entre los repositorios citados y los identificadores realmente fijados en las cabeceras de los `.safetensors`: el commit donante `1bae0e1088993b9b82de08f59de5be5a34e42170` devuelve HTTP 404 en `deepseek-ai/DeepSeek-V4.1-Flash` y HTTP 200 en `deepseek-ai/DeepSeek-V4.1-Flash-1017`; las claves de imagen fijan `Qwen/Qwen-Image-2.1` (`d26bb61231c349cf6b7896fa83353113880e1ba3`) y `Comfy-Org/Qwen-Image-2.1` (`aacf31a6d48e707f352ecba714cee0680da3479b`) en lugar de `Qwen/Qwen-Image`; y las de voz fijan la variante `VoiceDesign` en lugar de `CustomVoice`. La compatibilidad con los repositorios con los nombres publicados en el texto no está establecida ni probada.

La evaluación declarada se realizó sobre una única pila de hardware y software (`PRO 6000 cu130`, 800 imágenes), por lo que el comportamiento en otras GPU, versiones de CUDA, donantes cuantizados o prompts fuera de distribución no está caracterizado.

## Capacidades

- Proyección de representaciones desde un donante de texto (DeepSeek-V4.1-Flash) hacia espacios latentes de modelos destino de imagen, audio, música y voz.
- Transferencia hacia MiniMax-H3 mediante claves evaluadas sobre una capa concreta (`layer50`) de un donante cuantizado en INT8 con rotación de convolución.
- Condicionamiento de imagen con Qwen-Image-2.1, con métricas declaradas únicamente a nivel de embedding de tramos de palabra.
- Condicionamiento musical con YuE2-3B, con métricas de embedding y una comprobación de cabecera ABC limitada a los primeros 16 tokens.
- Condicionamiento de voz con Qwen3-TTS-12Hz-1.7B-VoiceDesign, con control de estilo declarado en 22/32 casos.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, porque el artefacto no es un modelo de chat.
- El repositorio incluye un manifiesto `MANIFEST.sha256.json` con digestos LFS y tamaños exactos para verificación de integridad (8/8 entradas comprobadas contra la API del Hub).

## Casos de uso

- Investigación en transferencia de representaciones entre modelos: usar las matrices como punto de partida para estudiar si un espacio latente de un LLM puede condicionar generadores de otras modalidades sin reentrenar el destino, aprovechando que el ajuste es en forma cerrada y reproducible en principio.
- Auditoría de integridad de artefactos: emplear `MANIFEST.sha256.json` para verificar en pipelines de CI que los pesos descargados coinciden en tamaño y SHA-256 con el commit `70ec39a2a445245c7ec82b757c76699b53d8f4b2`, detectando repositorios que cambian pesos sin actualizar el manifiesto.
- Estudio de límites de inyección léxica en TTS: el fallo declarado de `0/32` en inyección léxica continua sobre `qwen3_tts_speech` sirve como caso negativo documentado para diseñar experimentos que midan cuándo una proyección lineal deja de transportar información discreta.
- Reproducción de experimentos de la publicación asociada: cargando los checkpoints fijados y el stack `Atlas3DSS/atlas-ingine`, un grupo de investigación puede intentar replicar las métricas declaradas (`concat4` 92,48 % y `single_tap` 89,53 % en Confirm-160 para MiniMax-H3; FL2VA 0,8252/0,7980/0,9441; `val_32` cos = 0,9299 en YuE2; cos = 0,8943 y R2 = 0,6122 en Qwen-Image-2.1) y comprobar si superan los controles B0.
- Docencia sobre evaluación rigurosa: la tabla de afirmaciones falsables con condiciones binarias de refutación es un material útil para enseñar a distinguir afirmaciones verificables de afirmaciones no auditables en publicaciones de pesos.
- Base para adaptadores multimodales propios: si el esquema de proyección funciona, un equipo podría replicar el método con otros pares donante/destino, siempre que respete las licencias upstream (por ejemplo, `m-a-p/YuE2-3B` es CC-BY-NC-4.0 y no permite uso comercial).

## Benchmarks y rendimiento

La model card declara métricas externas, pero el propio autor indica que no están reproducidas dentro del repositorio y las marca como `untested`. Se recogen tal cual, sin validación independiente:

| Metrica | Valor declarado | Ambito | Estado declarado |
|---|---|---|---|
| Confirm-160 `concat4` | 92,48 % | MiniMax-H3 | No reproducido en el repo |
| Confirm-160 `single_tap` | 89,53 % | MiniMax-H3 | No reproducido en el repo |
| FL2VA | 0,8252 / 0,7980 / 0,9441 | MiniMax-H3 | No reproducido en el repo |
| `val_32` coseno | 0,9299 | YuE2 (`yue2_music`) | No reproducido en el repo |
| Control de estilo | 22/32 | Qwen3-TTS | No reproducido en el repo |
| Inyeccion lexica continua | 0/32 | Qwen3-TTS | Falsificado (fallo explicito) |
| Word-span coseno | 0,8943 | Qwen-Image-2.1 | No reproducido en el repo |
| R2 | 0,6122 | Qwen-Image-2.1 | No reproducido en el repo |
| Significacion estilo vs control | p = 0,0501 | Qwen3-TTS | En el limite de significacion |
| Empate cabecera ABC (16 tokens) | `M:4/4` | YuE2 | Falsificado (empate) |

No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de LLM, porque el repositorio no contiene un LLM evaluable de forma autónoma.

## Requisitos de hardware

- VRAM para el repositorio en sí: unos 1,0 GB en disco para los ocho `.safetensors`; la carga en memoria depende de si se mantienen en `F16` (aproximadamente 2 GB de VRAM) o se convierten a `F32` para los tensores aislados que ya están en `F32`.
- VRAM real de inferencia: dominada por los modelos donante y destino, no por estas matrices. El donante declarado es DeepSeek-V4.1-Flash (tamaño no disponible en la información) y los destinos incluyen un donante de 32B cuantizado en INT8 (`qwen3vl_32b_minimax_h3_int8_convrot_layer50`), YuE2-3B y Qwen3-TTS-1.7B.
- GPU recomendadas: la única pila declarada es `PRO 6000 cu130` con 800 imágenes de evaluación; no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay evidencia de que el flujo completo quepa en una GPU de consumo, dado que el destino MiniMax-H3 se evaluó sobre un modelo de 32B en INT8; los destinos YuE2-3B y Qwen3-TTS-1.7B sí son candidatos razonables a caber en GPU de consumo, pero no está probado en este repositorio.
- Despliegue: no se declara soporte de vLLM, llama.cpp, Ollama ni TGI. El único stack mencionado es `Atlas3DSS/atlas-ingine`, con enlaces a `START_HERE.md` y `PAPER.md` en ramas `main` mutables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos directamente comparables, porque el artefacto es un conjunto de matrices de proyección y no un modelo generativo. Como referencia de los destinos y donantes implicados:

| Elemento | Tipo | Parametros | Contexto | Licencia | Estado en el repo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash (donante) | LLM | No disponible | No disponible | No disponible | Referenciado, commit 404 en el repo con ese nombre |
| DeepSeek-V4.1-Flash-1017 | LLM | No disponible | No disponible | No disponible | Commit fijado que sí resuelve (HTTP 200) |
| MiniMax-H3 (destino) | Modelo multimodal | Donante 32B INT8 (`layer50`) | No disponible | No disponible | Claves en `minimax_h3/` |
| Qwen-Image-2.1 (destino) | Generacion de imagen | No disponible | No disponible | Licencia upstream personalizada | Claves en `qwen_image_2.1/` |
| YuE2-3B (destino) | Generacion musical | 3B | No disponible | CC-BY-NC-4.0 | Claves en `yue2_music/` |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (destino) | Texto a voz | 1,7B | No disponible | Apache-2.0 | Claves en `qwen3_tts_speech/` |

## Limitaciones y advertencias

- El repositorio no contiene código de carga, scripts de ajuste, harness de evaluación, conjuntos de prompts ni salidas crudas: ninguna métrica de la model card es reproducible solo con estos pesos (`certifies_zero_unknowns: false`).
- Discrepancias de identificadores: el commit donante devuelve 404 en `deepseek-ai/DeepSeek-V4.1-Flash` y 200 en `deepseek-ai/DeepSeek-V4.1-Flash-1017`; las claves de imagen fijan `Qwen-Image-2.1` y no `Qwen-Image`; las de voz fijan `VoiceDesign` y no `CustomVoice`. La compatibilidad con los nombres publicados no está probada.
- La afirmación de que todos los tensores son `F16` está falsificada por el propio autor: `yue2_music` almacena `abc_start_emb`, `b_yue2` y `eod_emb` en `F32`, y `qwen3_tts_speech` almacena `inst_prefix_emb` e `inst_suffix_emb` en `F32`.
- Fallos declarados: inyección léxica continua en Qwen3-TTS con 0/32 aciertos; empate `M:4/4` en la cabecera ABC de 16 tokens para YuE2; significación estilo frente a control en p = 0,0501, justo en el umbral.
- No hay evaluación de seguridad, sesgo, toxicidad ni copyright, y no se garantiza generación segura aguas abajo.
- La licencia MIT cubre solo las matrices de proyección; los modelos upstream tienen licencias distintas y algunas restringen el uso comercial (`m-a-p/YuE2-3B` es CC-BY-NC-4.0).
- Los enlaces externos a GitHub (`Atlas3DSS/atlas-ingine`, `START_HERE.md`, `PAPER.md`) apuntan a ramas `main` mutables y pueden divergir del commit `70ec39a2a445245c7ec82b757c76699b53d8f4b2`.
- La procedencia del ajuste (`fit_prompts = 640`, `fit_calls = 0`, FP64 en forma cerrada) es autoinformada y no auditable a partir de los pesos serializados.
- La evaluación se hizo en una sola pila (`PRO 6000 cu130`, 800 imágenes); no hay datos de generalización a otras GPU, versiones de CUDA, donantes cuantizados o prompts fuera de distribución.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de interpretar métricas de embedding como métricas de calidad perceptual; la model card advierte que Qwen-Image-2.1 solo reporta métricas de embedding de tramos de palabra, sin evaluación de píxeles renderizados ni humana, y que YuE2 no tiene evaluación de audio renderizado.
- El repositorio tiene 0 descargas y 1 like, sin pipeline declarado ni idiomas declarados: no hay señal de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/DeepSeek-V4.1-Flash-Omni-Platos-Keys
- Stack de carga y evaluación citado: https://github.com/Atlas3DSS/atlas-ingine
- Documentación de inicio citada: `START_HERE.md` en `Atlas3DSS/atlas-ingine`
- Publicación citada: `PAPER.md` en `Atlas3DSS/atlas-ingine`
- Donante DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Destino de imagen: https://huggingface.co/Qwen/Qwen-Image-2.1 y https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Destino de música: https://huggingface.co/m-a-p/YuE2-3B
- Destino de voz: Qwen3-TTS-12Hz-1.7B-VoiceDesign (repositorio Qwen3-TTS, licencia Apache-2.0)
