# AI-KSK/ksk-video-34-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, publicado por AI-KSK, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 34 de la serie AI-KSK, titulado "ComfyUI-NAG: dedicated negative guidance across Chroma, Wan, Flux and Kontext". Se trata de un registro de notas, enlaces y fotogramas fijos que documenta una prueba práctica realizada con modelos de terceros (Chroma, Wan, Flux y Kontext) y nodos personalizados de ComfyUI, sin redistribuir pesos ni grafos ejecutables.

El contenido del repositorio se limita a un `README.md` y un fichero `episode.json` con anclas legibles por máquina (vídeo, artículo complementario en DEV.to y serie). El autor indica explícitamente que no ha entrenado los modelos discutidos, no redistribuye sus pesos y no reclama autoría sobre ellos; el valor del repositorio es el registro del flujo de trabajo, los ajustes empleados y los puntos de fallo encontrados durante la prueba.

Es relevante ahora porque documenta el uso de guiado negativo dedicado (NAG, *negative guidance*) en un stack abierto de vídeo e imagen con ComfyUI, un patrón que está ganando tracción en la comunidad de generación de vídeo. Sin embargo, al no incluir un grafo ejecutable ni pesos, su utilidad práctica se limita a servir de acompañamiento escrito al vídeo tutorial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene un modelo; documenta el uso de modelos de terceros: Chroma, Wan, Flux y Kontext) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 (solo para el contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene ningún modelo entrenado ni pesos. Según la model card, AI-KSK no entrenó los modelos discutidos (Chroma, Wan, Flux y Kontext), no redistribuye sus pesos y no reclama autoría sobre ellos. El repositorio es únicamente un registro documental del episodio 34 de la serie.

El contenido técnico del episodio se centra en el uso de ComfyUI-NAG, un mecanismo de guiado negativo dedicado aplicado a lo largo de varios modelos de generación de imagen y vídeo (Chroma, Wan, Flux y Kontext) dentro de ComfyUI. No se proporcionan detalles sobre datos de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones arquitectónicas, porque el repositorio no describe el entrenamiento de ningún modelo propio.

## Capacidades

- El repositorio no implementa capacidades de inferencia propias; no es un modelo ejecutable.
- Documenta el uso de guiado negativo dedicado (NAG) en ComfyUI sobre los modelos Chroma, Wan, Flux y Kontext.
- Registra el brief original de la prueba, el stack empleado y los puntos donde el flujo falló.
- Publica notas, enlaces y fotogramas fijos que pueden redistribuirse.
- No incluye grafo de ComfyUI ejecutable ni pesos de modelos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales propias, al no ser un modelo.

## Casos de uso

- Seguimiento del tutorial en vídeo: un desarrollador puede leer el `README.md` como acompañamiento escrito mientras reproduce el walkthrough en Bilibili o YouTube, usando las notas para identificar qué nodo corresponde a cada paso sin tener que adivinar.
- Reconstrucción manual del flujo en ComfyUI: el lector puede reconstruir por su cuenta las partes que necesite en su propia instancia de ComfyUI, ajustando rutas de modelos y versiones de nodos, ya que el repositorio no incluye el grafo.
- Diagnóstico de fallos conocidos: los "known issues" documentados sirven como atajos para anticipar problemas de deriva de versiones, dependencias de hardware y direcciones de vídeo o espejos que cambian dinámicamente.
- Referencia para experimentos con guiado negativo: investigadores interesados en NAG pueden consultar qué stack se probó (Chroma, Wan, Flux, Kontext) y qué ajustes se emplearon, como punto de partida para sus propias pruebas.
- Documentación de serie: el fichero `episode.json` permite a herramientas automatizadas indexar los anclas del episodio (vídeo, artículo en DEV.to, serie) para construir catálogos o índices de la serie AI-KSK.
- Consulta de procedencia y licencias: el repositorio deja claro qué contenido es de AI-KSK (notas y fotogramas, Apache 2.0) y qué es de terceros, útil para equipos que necesitan verificar términos de uso antes de reutilizar material.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj y que el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no incluye modelo ni grafo ejecutable).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; el repositorio no es desplegable. Para seguir el tutorial se requiere una instalación de ComfyUI con los nodos personalizados mostrados en el walkthrough.
- Latencia y throughput: no disponibles; la model card señala que cualquier cifra sin parámetros de GPU, resolución, pasos y offload carecería de sentido.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino documentación de un episodio, por lo que no existen alternativas comparables en la misma categoría (repositorios de notas de episodios de una serie sobre ComfyUI).

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que la página no se puede ejecutar ni comparar mediante diff con una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones concretas de ComfyUI y de los nodos personalizados; la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- Los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios términos; este repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- La licencia Apache 2.0 se aplica únicamente al contenido del repositorio (notas y fotogramas), no a los modelos de terceros mencionados.
- El contenido está disponible solo en inglés y chino.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay datos de sesgos, alucinación ni rendimiento porque no hay modelo; cualquier evaluación de esos aspectos debe hacerse sobre los modelos de terceros (Chroma, Wan, Flux, Kontext) en sus propios repositorios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-34-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1JNB9Z6E6E/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=BM5wXwu1VV4
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/comfyui-nag-dedicated-negative-guidance-across-chroma-wan-flux-and-kontext-3741
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
