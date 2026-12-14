# AI-KSK/ksk-video-45-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-45-comfyui-workflows` no es un modelo de IA, sino el repositorio documental del episodio 45 de la serie AI-KSK, titulado "Wan 2.2 MoE sampler: accelerate low noise, keep dynamics, and use native control". El autor, AI-KSK, publica aquí las notas escritas y los fotogramas supervivientes de una prueba realizada con modelos de vídeo e imagen de terceros sobre ComfyUI, sin distribuir pesos ni grafos ejecutables. El repositorio sirve como registro reproducible de qué stack se usó, cómo se cableó el pipeline y en qué puntos falló.

El interés del recurso es metodológico: documenta un flujo real con el sampler MoE de Wan 2.2, incluyendo los ajustes aplicados y los fallos encontrados, en lugar de presentar una demo idealizada. No contiene checkpoints, no incluye archivos de pesos y no declara entradas ni salidas ejecutables. Cualquier reconstrucción debe hacerse en una instancia propia de ComfyUI con los nodos y modelos mostrados en el vídeo, asumiendo deriva de versiones.

Por tanto, esta ficha describe un artefacto de documentación, no un modelo entrenado. Los campos técnicos propios de un modelo (arquitectura, parámetros, contexto, cuantizaciones) se marcan como no disponibles porque el repositorio no los define ni los redistribuye.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no define arquitectura; documenta el uso de modelos de terceros, entre ellos Wan 2.2, sobre ComfyUI) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (se menciona un sampler MoE de Wan 2.2, pero el repositorio no publica recuento de parámetros) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación y del material del episodio) |
| Licencia | Apache-2.0 (solo para el contenido del repositorio: notas y fotogramas; los modelos de terceros se rigen por sus propias licencias) |
| Formato de pesos | no disponible (no se distribuyen pesos; el repositorio contiene `README.md` y `episode.json`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica ningún modelo. Su contenido son notas de episodio y fotogramas estáticos, junto con un archivo `episode.json` que actúa como anclaje legible por máquina (vídeo, companion en DEV.to y referencia de serie). No hay información sobre arquitectura de red, composición del dataset, número de tokens de entrenamiento ni procesos de alineación como RLHF o DPO.

El material técnico gira en torno al sampler MoE de Wan 2.2 dentro de ComfyUI: el episodio aborda la aceleración en la fase de bajo ruido, la preservación de dinámica y el uso de control nativo. Sin embargo, el repositorio no incluye el grafo, no embebe nombres de archivo de pesos y no redistribuye checkpoints; remite al walkthrough en vídeo para el montaje nodo a nodo. Cualquier detalle de implementación debe extraerse de ese vídeo y del companion escrito, no de este repositorio.

## Capacidades

- Registro documental de un flujo de generación de vídeo e imagen sobre ComfyUI con el sampler MoE de Wan 2.2.
- Documentación de ajustes del sampler en la fase de bajo ruido para acelerar la generación manteniendo dinámica.
- Descripción del uso de control nativo dentro del pipeline, según lo recorrido en el episodio.
- Publicación de puntos de fallo y ajustes que no funcionaron, en lugar de una demo limpia.
- Anclajes legibles por máquina en `episode.json` para enlazar vídeo, companion y serie.
- No incluye tool calling, function calling, razonamiento multi-paso, agentes ni modo thinking: no es un modelo de lenguaje.
- Capacidades multilingües limitadas a la documentación en inglés y chino.
- No se distribuyen grafos ejecutables ni pesos, por lo que no hay capacidades invocables directamente desde el repositorio.

## Casos de uso

- Reconstrucción guiada de un pipeline de vídeo con Wan 2.2: un desarrollador sigue el walkthrough y este repositorio como índice para rehacer el grafo en su propia instancia de ComfyUI, ajustando rutas de modelos y versiones de nodos.
- Depuración de problemas del sampler MoE en bajo ruido: las notas de fallos sirven como lista de comprobación cuando una reconstrucción se comporta de forma distinta a la del vídeo.
- Referencia para evaluar el uso de control nativo en generación de vídeo: el episodio documenta cómo se integró el control y en qué punto dejó de funcionar, útil para comparar enfoques.
- Material de formación interna: equipos que adoptan ComfyUI pueden usar el episodio y sus notas como caso práctico con errores reales documentados.
- Trazabilidad de versiones: al no embeber nombres de pesos, el repositorio obliga a fijar versiones de checkpoints y node packs, lo que sirve de ejemplo de gestión de deriva en pipelines de vídeo.
- Punto de partida para escribir documentación propia: el formato de notas de episodio con `episode.json` y fotogramas puede replicarse para otros flujos de la serie.
- Enlace entre vídeo y texto: el companion en DEV.to y el vídeo en Bilibili permiten seguir el mismo contenido en dos formatos, útil para equipos con preferencias distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio declara explícitamente que no publica benchmark de tiempo de reloj, y que el runtime depende de GPU, resolución, número de pasos y ajustes de offload, por lo que un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no publica requisitos ni pesos, y el consumo depende de los checkpoints y nodos mostrados en el walkthrough.
- GPU recomendadas: no disponible. El autor indica que todo lo mostrado es dependiente de hardware y versión, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los custom nodes mostrados en el vídeo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; el repositorio evita publicar cifras sin parámetros de contexto.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, sino documentación de episodio, por lo que no existe una categoría de modelos comparables en parámetros, contexto o rendimiento. Como referencia de formato, podría compararse con otros repositorios de notas de episodios de la misma serie AI-KSK, pero no se dispone de datos de esos otros episodios en la información proporcionada.

## Limitaciones y advertencias

- No se distribuye ningún grafo ejecutable: la página no puede ejecutarse ni compararse con una configuración local.
- No se redistribuyen pesos ni checkpoints; los modelos y herramientas discutidos son releases de terceros bajo sus propios términos.
- Todo lo mostrado en el walkthrough depende de hardware y versión; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, disco y espejo se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo las notas y fotogramas del repositorio, no los modelos de terceros.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; debe tratarse como contenido promocional, no como recomendación técnica.
- No hay información sobre sesgos, alucinación o limitaciones de contexto porque no es un modelo generativo propio.
- Sin descargas ni likes registrados en el momento de la consulta, lo que limita la validación comunitaria del material.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-45-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1WHBRZ5EYN/
- Companion escrito en DEV.to: https://dev.to/ai-ksk/wan-22-moe-sampler-accelerate-low-noise-keep-dynamics-and-use-native-control-4ie5
- Plataforma de API 88API (enlace de afiliado declarado por el autor): https://88api.ai/sign-up?aff=usx3
