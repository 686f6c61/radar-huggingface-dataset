# AI-KSK/ksk-video-63-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-63-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 63 de la serie AI-KSK, titulado "Wan 2.2 Fun-VACE goes official, and seven Wan 2.1 applications get ported". Se trata de un registro de notas, enlaces y fotogramas estáticos que acompañan a un tutorial en vídeo sobre un flujo de trabajo de generación de vídeo e imagen con ComfyUI y modelos abiertos de terceros (la familia Wan).

El repositorio no redistribuye pesos, grafos ejecutables de ComfyUI ni resultados de benchmarks. Su función es servir de acompañamiento escrito al walkthrough en vídeo (Bilibili, YouTube y DEV.to), documentando qué stack se utilizó, cómo se cableó el pipeline y en qué puntos falló. Por tanto, no es evaluable como modelo en términos de arquitectura, parámetros o rendimiento.

La relevancia de esta ficha radica en aclarar que se trata de material documental bajo licencia Apache-2.0, con idiomas en inglés y chino, y no de un artefacto desplegable. Cualquier lector que busque especificaciones de un modelo encontrará aquí la confirmación explícita de que no las hay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no aloja ningún modelo entrenado. Según la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI que AI-KSK no ha entrenado ni redistribuye, y sobre los que no reclama autoría. Los contenidos redistribuibles se limitan a notas, enlaces y fotogramas estáticos.

No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones arquitectónicas, porque el objeto del repositorio no es un modelo sino la documentación de un tutorial.

## Capacidades

- El repositorio no implementa capacidades de inferencia propias; no hay modelo ejecutable.
- Documenta un flujo de trabajo de generación de vídeo e imagen con ComfyUI sobre la familia Wan (Wan 2.2 Fun-VACE y aplicaciones portadas de Wan 2.1).
- Registra la configuración utilizada, los puntos de fallo y los fotogramas supervivientes del episodio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso, al no ser un modelo.
- No hay modo thinking, visión ni audio como capacidades del repositorio.
- Idiomas de la documentación: inglés y chino.

## Casos de uso

- Seguimiento del tutorial en vídeo: un desarrollador puede leer el README y el `episode.json` como índice para localizar los anclajes del episodio (vídeo, companion en DEV.to, serie) antes de ver el walkthrough.
- Reconstrucción del pipeline en ComfyUI: el lector puede reproducir los nodos mostrados en pantalla, ajustando rutas de modelos y versiones de nodos, usando las notas como guía de referencia.
- Diagnóstico de fallos conocidos: la sección de known issues sirve como atajo para identificar problemas de deriva de versiones o dependencias de hardware antes de invertir tiempo en un rebuild.
- Estudio comparativo de flujos Wan 2.2 Fun-VACE frente a Wan 2.1: el episodio documenta el portado de siete aplicaciones, útil para quien evalúe migrar entre versiones.
- Referencia de provenance y licencias: permite verificar qué parte del material es de AI-KSK (notas y fotogramas, Apache-2.0) y qué parte pertenece a terceros.
- Archivo histórico de la serie: el `episode.json` facilita el enlazado programático con otros episodios y recursos de la serie AI-KSK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de wall-clock y que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload, por lo que una cifra sin esos parámetros sería engañosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay modelo ni grafo ejecutable en el repositorio).
- GPU recomendadas: no disponible; la model card señala que lo mostrado en el walkthrough depende del hardware y de las versiones.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica; el repositorio no se instala ni se ejecuta. Para seguir el tutorial se usa una build de ComfyUI y los nodos personalizados mostrados en el vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no existe una comparativa en términos de parámetros, contexto, rendimiento o licencia frente a alternativas de la misma categoría. Como referencia del ecosistema que documenta, el episodio menciona Wan 2.2 Fun-VACE y aplicaciones de Wan 2.1, pero sin datos comparativos publicados en este repositorio.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que la página no puede ejecutarse ni compararse (diff) con una instalación local.
- Todo lo mostrado en el walkthrough es dependiente de hardware y de versiones; la deriva de versiones es la explicación por defecto ante comportamientos distintos en un rebuild.
- Las direcciones de vídeo, drive y espejos se mantienen dinámicamente y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- No se incrustan nombres de ficheros de pesos porque no se incluye ningún grafo.
- Los modelos y herramientas comentados son lanzamientos de terceros bajo sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- La licencia Apache-2.0 aplica únicamente a los contenidos del repositorio (notas y fotogramas), no a los modelos de terceros discutidos.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay información sobre sesgos, alucinación o limitaciones de contexto porque no hay modelo; esas advertencias no son aplicables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-63-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV19HPJZJEHQ/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=2DXkGk3Nqmc
- Companion escrito en DEV.to: https://dev.to/ai-ksk/wan-22-fun-vace-goes-official-and-seven-wan-21-applications-get-ported-n20
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
