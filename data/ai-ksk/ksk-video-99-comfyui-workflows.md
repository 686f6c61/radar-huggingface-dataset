# AI-KSK/ksk-video-99-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA entrenado, sino la documentación escrita del episodio 99 de la serie AI-KSK, titulado "LongCat-Video: 13.6B parameters doing text, image and continuation in one model". El autor, AI-KSK, publica las notas, enlaces y fotogramas supervivientes de un flujo de trabajo de generación de vídeo e imagen mediante ComfyUI, sin redistribuir pesos ni grafos ejecutables.

El material sirve como registro reproducible de un walkthrough: documenta qué stack se usó, cómo se cableó el pipeline y en qué puntos falló. No es un modelo desplegable ni una librería, y no incluye checkpoints, nodos personalizados ni grafos de ComfyUI en el propio repositorio.

Su relevancia es documental: para desarrolladores que reconstruyen pipelines de vídeo con modelos abiertos de terceros (en este caso, el modelo LongCat-Video de 13.6B parámetros mencionado en el título), las notas del episodio actúan como referencia de configuración y de errores conocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; el título menciona LongCat-Video, de terceros) |
| Parametros totales | no disponible en este repositorio (el título menciona 13.6B para LongCat-Video) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (solo para el contenido del repositorio: notas y fotogramas) |
| Formato de pesos | no aplica (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene ningún modelo entrenado. El autor declara explícitamente que trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, que no los entrena, no redistribuye sus pesos y no reclama autoría sobre ellos.

El contenido del repositorio se limita a documentación (`README.md`) y anclas legibles por máquina (`episode.json`) con referencias al vídeo, al artículo complementario en DEV.to y a la serie. El modelo mencionado en el título, LongCat-Video, es una release de terceros cuyos detalles de arquitectura y entrenamiento no se documentan en esta página.

## Capacidades

- Registro documental de un episodio de la serie AI-KSK sobre generación de vídeo e imagen con ComfyUI.
- Descripción del stack utilizado, del cableado del pipeline y de los puntos de fallo observados.
- Publicación de fotogramas estáticos supervivientes y enlaces al walkthrough en vídeo.
- Anclas legibles por máquina en `episode.json` (vídeo, artículo complementario y serie).
- No incluye grafo ejecutable, checkpoints, nodos personalizados ni scripts de instalación.
- No ofrece inferencia, generación de texto, código, visión ni tool calling por sí mismo.

## Casos de uso

- Reconstrucción de un pipeline de vídeo en ComfyUI: un desarrollador que quiera reproducir el flujo del episodio 99 puede usar las notas como guía de configuración y comparar con su propia instalación, ajustando rutas de modelos y versiones de nodos.
- Diagnóstico de fallos en stacks de vídeo abiertos: las "known issues" documentadas (dependencia de hardware y versión, enlaces dinámicos) sirven como lista de comprobación previa antes de invertir tiempo en un montaje.
- Referencia para evaluar LongCat-Video: el repositorio apunta a un modelo de terceros de 13.6B parámetros que combina texto, imagen y continuación en un solo modelo; las notas del episodio orientan sobre qué esperar en la práctica.
- Documentación de decisiones técnicas: equipos que mantienen un registro interno de experimentos con modelos abiertos pueden adoptar el formato (`README.md` + `episode.json`) como plantilla.
- Formación y divulgación: el material enlaza a walkthroughs en Bilibili (chino) y YouTube, útil para quienes aprenden ComfyUI con ejemplos reales y no depurados.
- Punto de partida para comparativas de modelos de vídeo: el título y las notas permiten identificar el modelo probado y localizar sus releases originales para evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El propio autor indica que no publica benchmarks de wall-clock porque el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y que un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene modelo ni grafo ejecutable).
- GPU recomendadas: no disponible; el autor señala que los resultados del walkthrough dependen del hardware empleado.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no aplica al repositorio; el walkthrough utiliza ComfyUI y nodos personalizados de terceros.
- Latencia y throughput estimados: no disponibles; el autor descarta publicar cifras sin parámetros de ejecución.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, por lo que no procede compararlo con alternativas de la misma categoría. El modelo de terceros mencionado en el título (LongCat-Video, 13.6B parámetros) no se describe con suficiente detalle en la información proporcionada como para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El repositorio no es ejecutable: no incluye grafo de ComfyUI, checkpoints ni nodos, por lo que no puede ejecutarse ni compararse por diff con una instalación local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de software; el autor recomienda tratar la deriva de versiones como explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, drive y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse.
- La licencia Apache-2.0 cubre únicamente las notas y los fotogramas del repositorio; los modelos y herramientas discutidos son releases de terceros bajo sus propios términos.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque no hay modelo propio; los idiomas declarados (en, zh) corresponden al contenido documental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-99-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV11JYSB9EUQ/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=IQEqhmVRXbQ
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/longcat-video-136b-parameters-doing-text-image-and-continuation-in-one-model-1e46
- Plataforma de API mencionada (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
