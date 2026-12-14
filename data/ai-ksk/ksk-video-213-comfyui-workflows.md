# AI-KSK/ksk-video-213-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-213-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita de un episodio de la serie AI-KSK (episodio 213), titulado "Wan 2.2 Remix 3.0 and SmoothMix 3.0 in ComfyUI: uncensored merges, and a negative prompt that survives CFG 1". El contenido se limita a notas del episodio, enlaces y fotogramas estáticos; no se redistribuyen pesos ni grafos ejecutables de ComfyUI.

El propósito del repositorio es servir de acompañamiento escrito a un tutorial en vídeo sobre el uso de modelos de terceros (Wan 2.2 Remix 3.0 y SmoothMix 3.0) dentro de ComfyUI, documentando la configuración empleada, los puntos de fallo y los resultados observados. El autor declara explícitamente que no ha entrenado los modelos, no redistribuye sus pesos y no reclama autoría sobre ellos.

Por tanto, esta ficha describe un artefacto documental y no un modelo con parámetros, arquitectura o benchmarks propios. Todos los campos técnicos relativos a un modelo de IA se marcan como "no disponible" al no existir tales datos en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh (según los metadatos del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni información sobre arquitectura, datos de entrenamiento o técnicas de optimización. Según la model card, el contenido se compone de `README.md` y `episode.json`, que actúan como registro del episodio y anclas legibles por máquina (vídeo, compañero en DEV, serie).

El material hace referencia a modelos de terceros (Wan 2.2 Remix 3.0 y SmoothMix 3.0) y a nodos personalizados de ComfyUI, pero no se incluye información técnica sobre ellos en la documentación proporcionada.

## Capacidades

- El repositorio no implementa capacidades de inferencia propias; es documentación de un tutorial.
- No hay soporte de generación de texto, razonamiento, código, matemáticas ni visión por parte del repositorio.
- No hay soporte de tool calling ni function calling.
- No hay soporte de agentes ni razonamiento multi-paso.
- Idiomas de la documentación: inglés y chino (según metadatos).
- No se describe ningún modo especial (thinking, visión, audio) en la información disponible.

## Casos de uso

- Seguimiento de un tutorial en vídeo: el repositorio sirve como acompañamiento escrito para reconstruir en una instancia local de ComfyUI el flujo mostrado en el episodio 213, ajustando rutas de modelos y versiones de nodos.
- Documentación de puntos de fallo: los "known issues" recogidos permiten anticipar problemas de deriva de versiones al reproducir el flujo.
- Referencia de configuración de modelos de terceros: útil para quien quiera conocer qué checkpoints y node packs se emplearon en el episodio, aunque no se distribuyan.
- Punto de entrada a recursos externos: el enlace al artículo de DEV.to permite acceder a la explicación ampliada del flujo.
- Archivo histórico de la serie AI-KSK: el `episode.json` facilita el enlace entre episodios y recursos asociados.
- Base para comparar configuraciones: al documentar ajustes concretos (como el comportamiento de un prompt negativo con CFG 1), puede servir de referencia para experimentos propios en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj, ya que el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene un modelo ejecutable).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica al repositorio; el flujo descrito se ejecuta en ComfyUI con nodos personalizados, según el tutorial.
- Latencia y throughput estimados: no disponible; la model card señala que cualquier cifra sin especificar GPU, resolución, pasos y offload carecería de sentido.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no existe una categoría comparable de modelos con la que establecer una comparativa técnica. Como artefactos documentales similares podrían citarse otros repositorios de notas de episodios de la misma serie, pero no se proporcionan datos de ellos en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene un grafo ejecutable ni pesos; no puede ejecutarse ni compararse directamente con una instalación local.
- Todo lo mostrado en el tutorial depende del hardware y de las versiones de ComfyUI y de los nodos personalizados; la deriva de versiones es la explicación por defecto ante comportamientos distintos al reconstruir.
- Las direcciones de vídeo, unidades y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- Los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- La licencia Apache-2.0 del repositorio cubre únicamente las notas y los fotogramas estáticos, no los modelos de terceros referenciados.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; debe tenerse en cuenta al evaluar su neutralidad.
- No se proporcionan datos sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma de los modelos referenciados, al no ser objeto del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-213-comfyui-workflows
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/wan-22-remix-30-and-smoothmix-30-in-comfyui-uncensored-merges-and-a-negative-prompt-that-2fhd
- Plataforma de API enlazada como afiliado: https://88api.ai/sign-up?aff=usx3
