# AI-KSK/ksk-video-99-comfyui-workflows

## Resumen

Este repositorio de Hugging Face no contiene un modelo de IA, sino la documentación escrita del episodio 99 de la serie AI-KSK, dedicado a LongCat-Video, un modelo de generación de vídeo de 13.600 millones de parámetros que unifica las modalidades de texto, imagen y continuación de vídeo. El autor, AI-KSK, publica aquí las notas del episodio, los enlaces al walkthrough en vídeo (Bilibili y YouTube) y los fotogramas fijos que sobrevivieron al proceso, sin redistribuir pesos ni grafos ejecutables de ComfyUI.

El interés del repositorio es, por tanto, documental: registra qué stack de terceros se utilizó (modelos abiertos y nodos personalizados de ComfyUI), cómo se cableó el pipeline y en qué puntos falló, en lugar de presentar una demo limpia. No aporta arquitectura propia, datos de entrenamiento ni resultados de benchmarks medidos.

La licencia del contenido del repositorio (notas y fotogramas) es Apache-2.0, y los idiomas de la documentación son inglés y chino. Los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe la arquitectura; el modelo de terceros LongCat-Video se cita con 13.6B parámetros) |
| Parametros totales | no disponible como modelo propio; el LongCat-Video referenciado tiene 13.6B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentación del repositorio) |
| Licencia | apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (el repositorio no distribuye pesos) |

## Arquitectura y entrenamiento

El repositorio no describe ni entrena ningún modelo. Según la model card, AI-KSK trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI, no redistribuye sus pesos y no reclama autoría sobre ellos. Lo que añade el repositorio es el registro del episodio: el stack empleado, el cableado del pipeline y los puntos donde dejó de funcionar.

No se proporcionan datos sobre la arquitectura interna de LongCat-Video (transformer, difusión, etc.), el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas propias del repositorio. El único dato técnico explícito es que el modelo referenciado, LongCat-Video, tiene 13.600 millones de parámetros y cubre texto, imagen y continuación en un mismo modelo.

## Capacidades

- El repositorio documenta un episodio sobre generación de vídeo con LongCat-Video, que según el título cubre texto, imagen y continuación en un único modelo.
- Registro del brief ejecutado, el stack nombrado en el título y los puntos de fallo del pipeline.
- Publicación de notas, enlaces y fotogramas fijos; no se incluye ningún grafo ejecutable de ComfyUI.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento, porque el repositorio no es un modelo.
- Documentación disponible en inglés y chino.

## Casos de uso

- Reproducción de un pipeline de vídeo con ComfyUI: un desarrollador puede seguir el walkthrough en vídeo y reconstruir en su propia instancia de ComfyUI las partes que necesite, ajustando rutas de modelos y versiones de nodos, usando las notas del repositorio como guía de lectura.
- Diagnóstico de fallos en stacks de vídeo: las "known issues" documentadas sirven como atajos para identificar por qué un rebuild se comporta de forma distinta, con la deriva de versiones como explicación por defecto.
- Estudio comparativo de herramientas de vídeo open source: el episodio registra qué stack se usó y cómo se cableó, lo que permite comparar configuraciones entre episodios de la serie.
- Referencia para creadores de contenido técnico: el formato de "episode notes" con brief, stack, puntos de fallo y fotogramas es un modelo reutilizable para documentar pruebas de modelos de terceros sin redistribuir pesos.
- Localización de recursos externos: los enlaces a Bilibili, YouTube y DEV.to permiten seguir el tutorial completo en vídeo o en texto según preferencia de idioma.
- Evaluación de la idoneidad de LongCat-Video para un caso concreto: antes de descargar pesos, el lector puede ver en el walkthrough qué entradas se suministraron y qué salidas produjo la ejecución, aunque el repositorio no incrusta el vídeo de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj con este repositorio, porque el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; la model card no especifica modelos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con nodos personalizados, según el walkthrough; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles; la model card señala que dependen de GPU, resolución, pasos y offload, y que no se publica ninguna medición.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y la información proporcionada no incluye comparativas con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene un grafo ejecutable, por lo que no puede ejecutarse ni compararse por diff con una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de software; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- AI-KSK no entrenó los modelos de terceros, no redistribuye sus pesos y no reclama autoría sobre ellos; los términos de uso de los modelos y herramientas discutidos son los de sus respectivos autores.
- La licencia Apache-2.0 cubre únicamente las notas y fotogramas del repositorio, no los modelos de terceros.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; conviene tenerlo en cuenta al evaluar su contenido.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma del modelo referenciado, porque el repositorio no los analiza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-99-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV11jysB9EUq/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=IQEqhmVRXbQ
- Acompañamiento escrito en DEV.to: https://dev.to/ai-ksk/longcat-video-136b-parameters-doing-text-image-and-continuation-in-one-model-1e46
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
