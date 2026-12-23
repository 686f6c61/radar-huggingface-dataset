# AMAImediacom/ACE-Music-V1-Flash-MLX-fp16

## Resumen

ACE Music V1 Flash es un modelo de generación de música y canciones a partir de texto desarrollado por ACE Music, empaquetado en formato MLX FP16 por AMAImedia (Ilia Bolotnikov) para su uso en macOS sobre Apple Silicon. Se presenta como la edición del modelo ACE Music v1 optimizada para inferencia local, y según la model card ocupa el primer puesto en la clasificación de vocales de Artificial Analysis. Está construido sobre Qwen/Qwen3.5-2B-Base y utiliza una arquitectura de transformer con bucle (looped transformer) con cuatro componentes diferenciados: lm, drafter, dit y decoder.

El modelo resuelve la generación de audio musical completo (text-to-music y song-generation) a partir de instrucciones en lenguaje natural, con soporte para 30 idiomas. Su relevancia actual radica en que ofrece una alternativa de pesos abiertos ejecutable localmente en hardware de consumo Apple, sin necesidad de cuantización, manteniendo precisión FP16 en todos los tensores. El repositorio ocupa 13,3 GB y se distribuye bajo la licencia ACE Music v1 Flash Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer derivada de Qwen3.5-2B-Base; componentes lm, drafter, dit y decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No cuantizado: todos los tensores en FP16 (F16); sin almacenamiento 4-bit ni BF16 |
| Idiomas soportados | 30: en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ACE Music v1 Flash Community License (etiquetada como "other") |
| Formato de pesos | safetensors (5 shards: decoder, dit, drafter, lm/loop y lm), MLX |

## Arquitectura y entrenamiento

El modelo se basa en un transformer con bucle (looped transformer) derivado de Qwen3.5-2B-Base, con un diseño de cuatro componentes: un módulo lm con una capa de bucle (lm/loop), un drafter, un bloque dit y un decoder. El repositorio distribuye los pesos en cinco shards safetensors separados correspondientes a estos componentes, con 1466 tensores en total, todos en precisión F16. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacada es el propio enfoque de bucle ("Loop Is All You Need for SOTA Music Generation"), orientado a combinar velocidad de inferencia con calidad de canción y adherencia al prompt. La conversión a MLX FP16 está pensada para Apple Silicon: como M1 Max no tiene soporte nativo de BF16 en MLX, el uso de FP16 maximiza la velocidad de prefill manteniendo precisión completa. El modelo se ejecuta con el repositorio de código ACE Music V1 Flash y no requiere GGUF ni una segunda copia de los pesos.

## Capacidades

- Generación de música y canciones a partir de texto (text-to-music, song-generation, text-to-audio).
- Generación de voces y canciones con letra, según la orientación del modelo a la categoría de vocales.
- Adherencia al prompt en la generación musical, citada como uno de sus puntos fuertes.
- Soporte multilingüe en 30 idiomas, incluyendo español, inglés, chino, japonés, coreano, alemán, francés, portugués, ruso, italiano, hindi y árabe, entre otros.
- Inferencia local en macOS sobre Apple Silicon mediante MLX y Metal.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Producción musical local en estaciones de trabajo Apple Silicon: el modelo se carga directamente con el runtime MLX de ACE Music y genera pistas a partir de descripciones textuales sin depender de la nube, aprovechando que los pesos están en FP16 y optimizados para Metal.
- Doblaje y localización multilingüe: con soporte para 30 idiomas y su integración declarada en la plataforma NOESIS de automatización de doblaje multilingüe, el modelo puede emplearse para generar contenido musical o vocal adaptado a distintos mercados lingüísticos.
- Generación de bandas sonoras para vídeo y publicidad: a partir de prompts descriptivos se pueden crear piezas musicales ajustadas a duración y estilo, con la ventaja de ejecutarse en local para flujos de trabajo con requisitos de privacidad.
- Prototipado rápido de ideas musicales: compositores y productores pueden iterar sobre descripciones textuales para obtener borradores de canciones completas antes de pasar a la producción final.
- Creación de contenido para creadores y plataformas sociales: generación de jingles, sintonías y canciones cortas a partir de texto, con adherencia al prompt como criterio relevante para ajustar el resultado al brief.
- Investigación en generación de audio: el modelo sirve como referencia open-weight para experimentos de text-to-music, evaluación con benchmarks como WildSongBench y comparación de arquitecturas de bucle frente a transformadores convencionales.

## Benchmarks y rendimiento

La model card afirma que ACE Music v1 ocupa el primer puesto en la clasificación de vocales de Artificial Analysis y que la edición Flash obtiene las puntuaciones más altas en calidad de canción y adherencia al prompt entre los modelos de pesos abiertos comparados en WildSongBench (WSB) y ASB. Sin embargo, no se proporcionan cifras numéricas concretas de benchmarks en la información disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Artificial Analysis (vocals) | Primer puesto (según el autor) | Sin cifra numérica disponible |
| WildSongBench (WSB) | Mejor puntuación entre modelos open-weight comparados (según el autor) | Sin cifra numérica disponible |
| ASB | Mejor puntuación entre modelos open-weight comparados (según el autor) | Sin cifra numérica disponible |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 12,391 GiB (13.304.433.631 bytes) en FP16; en Apple Silicon la memoria unificada debe poder alojar los cinco shards safetensors, por lo que se recomienda al menos 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M1 y posteriores mediante MLX/Metal; la model card menciona explícitamente M1 Max como objetivo de la conversión.
- Compatibilidad con GPU de consumo: diseñado para chips Apple M-series; no se documenta soporte para GPU NVIDIA o AMD en esta conversión MLX.
- Opciones de despliegue: runtime MLX de ACE Music V1 Flash (repositorio de código en GitHub); no se requiere GGUF ni una segunda copia del modelo.
- Latencia y throughput estimados: no disponibles. La model card indica que FP16 proporciona el prefill más rápido en M1 Max al no existir soporte nativo de BF16 en MLX, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash (MLX FP16) | no disponible (base Qwen3.5-2B) | no disponible | Primer puesto en AA vocals y mejor open-weight en WSB/ASB según el autor | ACE Music v1 Flash Community License | Hugging Face (AMAImediacom), ModelScope |
| ACE Music V1 Flash (original) | no disponible | no disponible | Igual que la conversión MLX | ACE Music v1 Flash Community License | Hugging Face (ACE-Music), ModelScope |
| Qwen3.5-2B-Base | 2B | no disponible | Modelo base de texto, no especializado en música | no disponible | Hugging Face (Qwen) |

No se dispone de datos de otros modelos de generación musical comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia es "other" (ACE Music v1 Flash Community License): es necesario revisar el archivo LICENSE incluido para conocer las restricciones de uso comercial antes de desplegar en producción.
- La conversión MLX FP16 está orientada exclusivamente a macOS sobre Apple Silicon; no es directamente utilizable en otros entornos sin reconversión.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de idioma más allá de la lista de 30 idiomas soportados.
- No se especifican la longitud de contexto ni las longitudes máximas de audio generado, lo que limita la planificación de casos de uso con piezas extensas.
- El modelo es una conversión de terceros (AMAImedia) del modelo original de ACE Music; los autores originales retienen todos los derechos sobre los pesos y la arquitectura.
- No se proporcionan cifras numéricas de benchmarks, por lo que las afirmaciones de rendimiento proceden únicamente de la model card del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face (conversión MLX FP16): https://huggingface.co/AMAImediacom/ACE-Music-V1-Flash-MLX-fp16
- Repositorio original en Hugging Face: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Código en GitHub: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Demo en Hugging Face Space: https://huggingface.co/spaces/ACE-Music/ACE-Music-V1-Flash
- Sitio web: https://acemusic.ai
- Página del proyecto: https://acemusic.ai/acemusic-v1-flash/
- ModelScope: https://modelscope.cn/models/acemusic/ACE-Music-V1-Flash
- Discord: https://discord.gg/PeWDxrkdj7
- Leaderboard de vocales de Artificial Analysis: https://artificialanalysis.ai/music/leaderboard/vocals
- Dataset WildSongBench: https://huggingface.co/datasets/m-a-p/WildSongBench
- Organización AMAImedia: https://www.amaimedia.com
