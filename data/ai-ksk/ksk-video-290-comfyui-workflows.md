# AI-KSK/ksk-video-290-comfyui-workflows

## Resumen

El repositorio `AI-KSK/ksk-video-290-comfyui-workflows` no contiene un modelo de IA entrenado, sino la documentación escrita del episodio 290 de la serie AI-KSK, titulado "Seedance 2.5 on RunningHub: 30-Second Narrative, Multi-Modal Reference and Precise Video Editing". El autor, AI-KSK, publica en este espacio las notas, enlaces y fotogramas fijos del episodio, sin redistribuir pesos ni grafos ejecutables de ComfyUI.

El material documenta una prueba de extremo a extremo de un flujo de generación de vídeo con IA basado en modelos abiertos de terceros y nodos personalizados de ComfyUI, incluyendo los ajustes empleados y los puntos de fallo encontrados. Es relevante como registro reproducible de un flujo de trabajo de vídeo con IA, aunque no es utilizable directamente como modelo ni como pipeline ejecutable.

La licencia del contenido del repositorio (notas y fotogramas) es Apache-2.0, mientras que los modelos y herramientas discutidos pertenecen a terceros bajo sus propios términos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (contenido del repositorio); modelos de terceros bajo sus propios términos |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni pesos. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI; AI-KSK no los entrenó, no redistribuye sus pesos y no reclama autoría sobre ellos.

El contenido publicado se limita a documentación (`README.md`), anclas legibles por máquina (`episode.json`) y un fotograma de portada (`covers/cover.webp`). No se incluye ningún grafo de ComfyUI ni archivos de checkpoint; el flujo ejecutable se muestra únicamente en el vídeo tutorial.

## Capacidades

- Registro documental de un flujo de generación de vídeo con IA (Seedance 2.5 sobre RunningHub) con narrativa de 30 segundos, referencia multimodal y edición precisa de vídeo.
- Documentación de la pila utilizada, el cableado del pipeline y los puntos de fallo observados.
- Publicación de notas, enlaces y fotogramas fijos redistribuibles.
- No incluye capacidades de inferencia propias: no hay modelo, pesos ni grafo ejecutable en el repositorio.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no aplica (no es un modelo).

## Casos de uso

- Reproducción de un flujo de vídeo con IA: un desarrollador puede seguir el tutorial en vídeo y reconstruir en su propia instancia de ComfyUI el pipeline mostrado, ajustando rutas de modelos y versiones de nodos.
- Estudio de puntos de fallo en pipelines de vídeo: las notas documentan dónde se rompió el flujo, lo que sirve como referencia para anticipar problemas similares en montajes propios.
- Comparación de versiones de modelos y nodos: el registro permite entender cómo la deriva de versiones (version drift) afecta a la reproducibilidad de un flujo de ComfyUI.
- Referencia para edición precisa de vídeo con IA: el episodio cubre edición de vídeo con referencia multimodal, útil para quienes diseñan prompts y flujos de postproducción.
- Material de formación: el repositorio complementa el vídeo de Bilibili y el artículo de DEV.to para lectores en inglés y chino.
- Punto de partida para auditoría de licencias: separa claramente el contenido propio (Apache-2.0) de los modelos de terceros, útil para equipos que evalúan redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de ejecución porque el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo ni grafo en el repositorio).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; el flujo se reconstruye en una instancia propia de ComfyUI con los nodos personalizados mostrados en el tutorial.
- Latencia y throughput estimados: no disponible; la model card señala que dependen de GPU, resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino documentación de un episodio; no hay alternativas comparables en la misma categoría dentro de la información proporcionada.

## Limitaciones y advertencias

- No se distribuye ningún grafo, por lo que la página no se puede ejecutar ni comparar con un montaje local.
- Todo lo mostrado en el tutorial depende del hardware y de las versiones de nodos y modelos.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse.
- Los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- El contenido está en inglés y chino; no hay versión en castellano.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con posible comisión para el autor; debe considerarse como contenido promocional.
- No hay garantía de reproducibilidad completa del resultado mostrado en el vídeo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-290-comfyui-workflows
- Tutorial en vídeo (Bilibili, chino): https://www.bilibili.com/video/BV1m7uV66EjE/
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/seedance-25-on-runninghub-30-second-narrative-multi-modal-reference-and-precise-video-editing-3if
- Recursos citados en el post original: https://rhtv.runninghub.cn/projects?inviteCode=rh-v1111 · https://www.runninghub.cn/vip-rights/2?inviteCode=rh-v1111 · https://bytedance.larkoffice.com/docx/OsiUdR1OxoDqvnxsK8LczYx7nPd
- Plataforma de API enlazada como afiliado: https://88api.ai/sign-up?aff=usx3
