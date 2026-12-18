# AI-KSK/offseries-qwen-jiangnan-short

## Resumen

AI-KSK/offseries-qwen-jiangnan-short no es un modelo de lenguaje entrenado, sino un repositorio de registro publicado por AI-KSK que documenta un cortometraje de animación generada con IA de 144 segundos de duración, titulado "千问大小姐驾到！本小姐带你游江南". El repositorio contiene únicamente material documental y visual: la model card escrita, la portada oficial de Bilibili y seis fotogramas clave (keyframes) en PNG de 1672x941 píxeles, uno por cada beat narrativo del corto. El vídeo original se publicó en Bilibili el 16 de diciembre de 2026 a las 03:54 y se distribuye en resolución 7680x4320.

El repositorio se marca como "offseries" (sin número de episodio) dentro de la serie de producción AI-KSK, que documenta de forma abierta pruebas de pipelines de imagen y vídeo con modelos abiertos. No incluye archivo de proyecto, grafo de nodos, prompt, bundle ni imagen de despliegue: la propia model card indica explícitamente que "no hay nada ejecutable que descargar". El tamaño del repositorio es de 0.0 GB, lo que confirma que solo aloja documentación y stills.

Su relevancia es, por tanto, documental y de referencia visual: sirve como storyboard de seis beats para el corto y como registro reproducible de una producción de animación con IA en estilo de drama de época chino, con la mascota comunitaria "Qianwen Daxiaojie" (千问大小姐) como personaje central. No debe confundirse con un checkpoint de Qwen ni con un modelo descargable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo; es un repositorio documental de un corto de animación) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (contenidos del repositorio: model card, portada y seis keyframes) |
| Formato de pesos | No aplica; el repositorio contiene README.md, episode.json, covers/cover.webp y stills/*.png |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el repositorio no distribuye pesos, checkpoint, grafo de ComfyUI ni pipeline ejecutable. La model card declara explícitamente que el stack de producción no se indica en la subida y que la descripción de Bilibili está vacía, por lo que no se reproduce ningún nombre de modelo. No hay datos de entrenamiento, dataset, tokens, RLHF, DPO ni innovación técnica asociada al modelo.

Lo que sí documenta el repositorio es la estructura narrativa del corto en seis beats, cada uno con su keyframe correspondiente en `stills/`: 江南山村化为星空绸卷, 星夜书阁中的助学时刻, 星流汇入知识锦囊, 归园，终于品茶, 茶未入口，又要汇报 y 放下茶盏，展扇迎新稿. El vídeo final tiene 144 segundos a 7680x4320 y 24 fps, en estilo de drama de época chino (tags de Bilibili: AI动画, 千问, 国风动画, AIGC).

## Capacidades

- No es un modelo ejecutable: no genera texto, código, matemáticas ni visión por sí mismo.
- Documenta un corto de animación generada con IA de 144 segundos en resolución 7680x4320.
- Proporciona seis keyframes en PNG de 1672x941 como referencia de storyboard, uno por beat narrativo.
- Incluye `episode.json` con anclas legibles por máquina (vídeo, flag de offseries).
- Incluye la portada oficial de Bilibili en `covers/cover.webp` (1280x720).
- Soporte multilingüe limitado a la documentación en inglés y chino.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni ninguna capacidad de inferencia.

## Casos de uso

- Referencia de storyboard para animación: los seis keyframes de `stills/` permiten reconstruir la secuencia narrativa del corto (de la aldea de Jiangnan al momento del té y la apertura del abanico) y usarse como guía visual para producciones derivadas.
- Documentación de producción abierta: el repositorio sirve como registro reproducible de una pieza "offseries" dentro de la serie AI-KSK, útil para investigadores que estudian pipelines de animación con IA en abierto y quieren ver qué se publica y qué no.
- Estudio de estilo visual de época: los keyframes en 1672x941 y la portada en 1280x720 permiten analizar la estética de drama de época china (国风动画) aplicada a un personaje mascota comunitario.
- Catalogación y archivado: `episode.json` y la model card permiten indexar la pieza en catálogos de producciones con IA, con anclas de vídeo y marca de offseries.
- Análisis de la brecha de reproducibilidad: el repositorio es un caso de estudio de una subida que declara explícitamente no incluir proyecto, prompt ni grafo, útil para discutir estándares de reproducibilidad en AIGC.
- Referencia para creadores de contenido: el enlace al original en Bilibili y la portada sirven para citar la pieza en artículos, blogs o presentaciones sobre animación generada con IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark con esta subida. El único resultado publicado es el propio vídeo: 144 segundos a 7680x4320, publicado el 2026-12-16 a las 03:54 y verificado mediante la API de Bilibili con código 0 en el momento de la comprobación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos ni pipeline ejecutable.
- GPU recomendadas: no disponible; no hay inferencia que ejecutar.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no disponible; no hay bundle, imagen de despliegue ni workflow adjunto a la subida.
- Latencia y throughput estimados: no disponible.
- Para visualizar el contenido basta un navegador para el vídeo en Bilibili y un visor de imágenes para los seis keyframes PNG y la portada WebP.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje ni un checkpoint de Qwen, por lo que no existe una comparativa de parámetros, contexto o rendimiento frente a alternativas de la misma categoría. La única comparación pertinente es documental: frente a otras subidas de la serie AI-KSK, esta se marca como "offseries" (sin número de episodio) y no forma parte de la matriz de 337 episodios.

## Limitaciones y advertencias

- No es un modelo: no se puede descargar ni ejecutar; el repositorio solo contiene documentación y stills.
- La descripción de la subida en Bilibili está vacía y no hay subtítulos ni archivo de proyecto, por lo que no se declara el stack de producción.
- No tiene número de episodio: es una pieza offseries, fuera de la matriz numerada de la serie.
- Las direcciones de la página se mantienen de forma dinámica; un enlace muerto se marca como ausente en lugar de sustituirse por otro episodio.
- La licencia Apache-2.0 cubre los contenidos del repositorio (página, portada y seis keyframes), pero las marcas Qwen y el personaje "Qianwen Daxiaojie" pertenecen a sus respectivos propietarios y no se relicencian aquí.
- Riesgo de alucinación y sesgos: no aplica al no haber inferencia; cualquier análisis de sesgo debe hacerse sobre el contenido visual del corto, no sobre un modelo.
- El enlace de YouTube está marcado como ausente (sin ID verificado en el momento de la comprobación del 2026-12-17).
- La model card incluye un enlace de afiliado a la plataforma 88API con divulgación de comisión; debe tratarse como contenido promocional, no como parte técnica del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/offseries-qwen-jiangnan-short
- Vídeo original en Bilibili (chino): https://www.bilibili.com/video/BV1MWUgz7EiZ/
- YouTube: no disponible (sin ID verificado en el momento de la comprobación)
- Índice de la serie AI-KSK: AIKSK.cc (mencionado en la model card)
- Enlace de afiliado a 88API incluido en la model card: https://88api.ai/sign-up?aff=usx3 (con divulgación de comisión por parte del autor)
