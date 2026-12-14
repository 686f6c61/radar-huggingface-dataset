# AI-KSK/ksk-video-38-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-38-comfyui-workflows`, no contiene un modelo de inteligencia artificial entrenado, sino la documentación escrita del episodio 38 de la serie AI-KSK, titulado "Wan 2.2 as an image model: T2I, I2I and four-tile upscaling". El autor, AI-KSK, publica aquí las notas, los enlaces y los fotogramas resultantes de un flujo de trabajo realizado con ComfyUI sobre modelos abiertos de terceros (en concreto, Wan 2.2), sin redistribuir pesos ni grafos ejecutables.

El propósito del repositorio es servir de acompañamiento escrito al vídeo tutorial: registra el brief original, el stack utilizado, los puntos de fallo y los ajustes empleados, en lugar de presentar una demo limpia. Es relevante para desarrolladores e investigadores que quieran reproducir o entender un pipeline de generación de imagen (texto a imagen, imagen a imagen y escalado en cuatro mosaicos) usando Wan 2.2 dentro de ComfyUI, así como para quienes documentan experimentos con modelos open source.

El repositorio tiene licencia Apache-2.0 para sus contenidos (notas y fotogramas), pero los modelos y herramientas discutidos pertenecen a terceros y se rigen por sus propias condiciones. No se declara ningún modelo propio, arquitectura, tamaño ni ventana de contexto, ya que no hay pesos ni grafo ejecutable incluido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de documentación, no de un modelo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 (para los contenidos del repositorio; los modelos de terceros tienen sus propias licencias) |
| Formato de pesos | No disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado ni pesos. Se trata de un registro documental de un episodio de la serie AI-KSK en el que se utiliza Wan 2.2 como modelo de imagen dentro de ComfyUI, junto con nodos personalizados de terceros. El autor declara explícitamente que no ha entrenado esos modelos, no redistribuye sus pesos y no reclama autoría sobre ellos.

La información técnica disponible se limita a la descripción del flujo de trabajo: generación texto a imagen (T2I), imagen a imagen (I2I) y escalado en cuatro mosaicos (four-tile upscaling). No se detallan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO, porque el repositorio no entrena ningún modelo.

## Capacidades

- Documentación de un flujo de trabajo de generación de imagen con Wan 2.2 en ComfyUI.
- Registro del brief original, el stack empleado y los puntos de fallo del experimento.
- Publicación de notas, enlaces y fotogramas resultantes (sin grafo ejecutable).
- Referencia a un tutorial en vídeo (Bilibili, en chino) y a un artículo complementario en DEV.to (en inglés).
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling propias, al no tratarse de un modelo.

## Casos de uso

- Reproducción de un pipeline de texto a imagen con Wan 2.2 en ComfyUI: el repositorio sirve como guía escrita para reconstruir el flujo paso a paso siguiendo el vídeo tutorial.
- Aprendizaje de escalado de imagen en cuatro mosaicos: las notas documentan cómo se configuró el upscaling y qué ajustes se aplicaron.
- Depuración de fallos en flujos ComfyUI: los "known issues" registrados actúan como atajos para identificar problemas comunes de versiones y hardware.
- Documentación de experimentos con modelos open source: útil como plantilla para registrar brief, stack y resultados de forma reproducible.
- Referencia para investigadores que comparan enfoques de T2I e I2I con Wan 2.2 frente a otras alternativas.
- Formación y divulgación técnica: el material enlazado (vídeo y artículo) sirve para explicar el uso de ComfyUI y modelos de imagen abiertos.
- Integración en estudios de caso sobre drift de versiones: el repositorio advierte de que los resultados dependen de hardware y versiones de nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio indica explícitamente que no publica mediciones de wall-clock y que el rendimiento depende de la GPU, la resolución, el número de pasos y la configuración de offload.

## Requisitos de hardware

- VRAM estimada: no disponible (depende del modelo Wan 2.2 y de la configuración de ComfyUI, no documentada en el repositorio).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor advierte de que los resultados dependen del hardware.
- Opciones de despliegue: ComfyUI con nodos personalizados de terceros (según el tutorial en vídeo); no se distribuye grafo ejecutable.
- Latencia y throughput: no disponibles; el repositorio señala que dependen de GPU, resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo propio, por lo que no hay parámetros, contexto ni rendimiento que comparar con alternativas. Los modelos de terceros mencionados (Wan 2.2) se rigen por sus propias condiciones y no se redistribuyen aquí.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que el repositorio no es ejecutable ni comparable con un entorno local.
- Todo lo mostrado en el tutorial depende del hardware y de las versiones de modelos y nodos; el drift de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, disco y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse.
- La licencia Apache-2.0 cubre solo los contenidos del repositorio (notas y fotogramas); los modelos y herramientas de terceros tienen sus propias licencias, que deben revisarse antes de uso comercial.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API); el autor declara que puede recibir comisión por registros.
- No hay pesos, arquitectura ni datos de entrenamiento que permitan evaluar sesgos o riesgo de alucinación del modelo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-38-comfyui-workflows
- Tutorial en vídeo (Bilibili, chino): https://www.bilibili.com/video/BV1XS81ZREHD/
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/wan-22-as-an-image-model-t2i-i2i-and-four-tile-upscaling-3f39
- Plataforma de API enlazada (afiliado): https://88api.ai/sign-up?aff=usx3
