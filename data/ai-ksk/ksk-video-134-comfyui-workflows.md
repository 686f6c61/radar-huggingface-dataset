# AI-KSK/ksk-video-134-comfyui-workflows

## Resumen

AI-KSK/ksk-video-134-comfyui-workflows no es un modelo de inteligencia artificial, sino un repositorio de documentación asociado al episodio 134 de la serie AI-KSK, titulado "Z-Image local repaint with LanPaint: giving the patch its context back". El repositorio recoge las notas escritas, los ajustes utilizados, los puntos de fallo y los fotogramas fijos de una prueba realizada con un stack abierto de vídeo e imagen basado en ComfyUI y nodos personalizados de terceros.

El autor, AI-KSK, no entrena modelos ni redistribuye pesos: el repositorio contiene únicamente documentación y material gráfico redistribuible, con licencia Apache-2.0. No incluye ningún grafo de ComfyUI ejecutable ni archivos de pesos, por lo que no puede considerarse un modelo descargable ni una pipeline lista para producción.

Su relevancia es documental: sirve como registro reproducible de un flujo de trabajo concreto (repintado local con Z-Image y LanPaint) y de sus limitaciones, útil para quienes quieran replicar el montaje siguiendo el vídeo tutorial asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de documentación, no es un modelo |
| Parametros totales | No disponible (no redistribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) en la documentación |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no incluye pesos ni grafo ejecutable) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento asociado a este repositorio. Se trata de un registro escrito de un episodio de la serie AI-KSK en el que se prueba un flujo de trabajo de repintado local de imagen/vídeo usando Z-Image y el nodo o técnica LanPaint dentro de ComfyUI.

El repositorio documenta qué stack se utilizó, cómo se cableó la pipeline y en qué punto dejó de funcionar. No se entrenó ningún modelo, no se aplicó RLHF ni DPO, y no se redistribuyen los modelos de terceros empleados (Z-Image, LanPaint u otros), cuyos pesos y términos pertenecen a sus autores originales. Los activos incluidos son `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina: vídeo, companion en DEV y serie).

## Capacidades

- No es un modelo de IA, por lo que no tiene capacidades de generación, razonamiento, código ni visión propias.
- Documenta un flujo de trabajo de repintado local de imagen/vídeo con Z-Image y LanPaint en ComfyUI.
- Registra los ajustes, los puntos de fallo y los fotogramas fijos del episodio.
- Proporciona anclas legibles por máquina en `episode.json` (vídeo, companion en DEV, serie).
- No incluye grafo de ComfyUI ejecutable ni archivos de pesos.
- No soporta tool calling, agentes ni razonamiento multi-paso (no aplica).

## Casos de uso

- Reproducción de un flujo de repintado local: un desarrollador puede leer las notas del episodio y seguir el vídeo tutorial para reconstruir en su propia instancia de ComfyUI el montaje de Z-Image con LanPaint, ajustando rutas de modelos y versiones de nodos.
- Depuración de pipelines de vídeo/imagen: los "known issues" documentados (dependencia de hardware y versiones, direcciones de vídeo/espejo dinámicas) sirven como atajos para diagnosticar fallos al replicar el montaje.
- Formación y documentación técnica: el repositorio funciona como material de referencia para explicar cómo se estructura un episodio reproducible con stack abierto (notas, ajustes, fotogramas y puntos de fallo).
- Integración en catálogos de recursos: `episode.json` permite indexar el episodio en herramientas que consuman anclas legibles por máquina (vídeo, companion, serie).
- Comparación de enfoques de repintado: las notas permiten contrastar el comportamiento de Z-Image con LanPaint frente a otras técnicas de inpainting local en ComfyUI.
- Base para tutoriales derivados: el registro del brief y de los fallos es material de partida para escribir guías propias o adaptar el flujo a otros modelos de imagen/vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara explícitamente que no publica ninguna medición de wall-clock, ya que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload; un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no incluye modelo ni grafo ejecutable).
- GPU recomendadas: no disponible; el rendimiento del flujo documentado depende de la GPU, la resolución, el número de pasos y los ajustes de offload empleados en el episodio.
- Compatibilidad con GPU de consumo: no disponible; el propio autor advierte que lo mostrado en el vídeo depende del hardware y de las versiones.
- Opciones de despliegue: no aplica al repositorio (solo documentación). Para replicar el flujo se requiere una instalación de ComfyUI con los nodos personalizados mostrados en el vídeo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de IA, por lo que no existe una categoría de modelos comparables en parámetros, contexto o rendimiento. Como referencia documental, podría compararse con otros repositorios de notas de episodios de la serie AI-KSK, pero no se dispone de datos de esos repositorios en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede descargarse ni ejecutarse como tal; solo contiene documentación y fotogramas.
- No incluye grafo de ComfyUI ejecutable, por lo que no puede ejecutarse ni compararse (diff) contra una instalación local.
- Todo lo mostrado en el vídeo tutorial depende del hardware y de las versiones de ComfyUI y de los nodos; la deriva de versiones es la explicación por defecto ante comportamientos distintos al reconstruir.
- Las direcciones de vídeo, drive y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- Los modelos y herramientas discutidos (Z-Image, LanPaint, ComfyUI y nodos) son releases de terceros con sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- La licencia Apache-2.0 cubre únicamente los contenidos del repositorio (notas y fotogramas); el uso comercial de los modelos de terceros referenciados queda sujeto a sus licencias respectivas.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API); se trata de contenido promocional del autor y no de una recomendación técnica.
- Idiomas de la documentación limitados a inglés y chino; no hay versión en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-134-comfyui-workflows
- Vídeo tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1CbmmBREPn/
- Companion escrito en DEV.to: https://dev.to/ai-ksk/z-image-local-repaint-with-lanpaint-giving-the-patch-its-context-back-2eg
- Plataforma de API 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
