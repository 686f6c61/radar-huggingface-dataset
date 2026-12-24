# 1038lab/GNM

## Resumen

`1038lab/GNM` es un paquete unificado que reempaqueta los modelos paramétricos 3D de Google GNM v4 (Generative Anthropometric Model) y los predictores de landmarks y mallas LiteRT (`.tflite`) para su uso directo en ComfyUI a través del nodo personalizado `ComfyUI-GNM`. El repositorio agrupa en una única descarga (3,6 GB) todos los pesos necesarios para reconstruir cabeza y cuerpo 3D de forma paramétrica, además de los estimadores de puntos clave y de identidad/expresión que alimentan el pipeline.

No es un modelo de lenguaje: se trata de una familia de modelos geométricos y de visión 3D. Incluye dos modelos paramétricos en formato NumPy (`gnm_head_v4.npz` y `gnm_body_v4.npz`) y tres predictores LiteRT (`glr_head_small`, `glr_head_large` y `gmr_head`). Su relevancia actual radica en que permite disponer de todo el stack GNM v4 desde un solo repositorio con estructura de directorios alineada con `ComfyUI/models/gnm/`, sin depender de descargas dispersas de los repositorios oficiales de Google.

Los pesos se redistribuyen sin modificar, bit a bit, desde los repositorios oficiales `google/gnm-v4`, `google/glr-v4` y `google/gmr-v4`, todos ellos bajo licencia Apache 2.0. El autor del empaquetado es 1038lab; los modelos originales son de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos parametricos 3D (GNM, Generative Anthropometric Model) y predictores LiteRT/TFLite (ViT-L en las variantes large y gmr) |
| Parametros totales | No disponible (tamanos de artefacto: 51,3 MB para `gnm_head_v4.npz`, 75,1 MB para `gnm_body_v4.npz`, 31,8 MB para `glr_head_small`, 1,48 GB para `glr_head_large`, 1,74 GB para `gmr_head`) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los predictores se distribuyen en LiteRT (`.tflite`) y los modelos parametricos en `.npz` |
| Idiomas soportados | No disponible (modelo 3D sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.npz` (NumPy) para los modelos parametricos y `.tflite` (LiteRT) con `metadata.json` para los predictores |

## Arquitectura y entrenamiento

El paquete se compone de dos bloques funcionales. Por un lado, los modelos paramétricos GNM v4 en formato `.npz`: `gnm_head_v4.npz` representa una cabeza 3D con 383 dimensiones de expresión y 253 de identidad, mientras que `gnm_body_v4.npz` define un modelo unificado de cuerpo y cara con aproximadamente 37 000 vértices. Por otro, los predictores LiteRT que convierten entradas de imagen o vídeo en landmarks y coeficientes de identidad/expresión: `glr_head_small` es un rastreador rápido de 729 puntos clave, `glr_head_large` es una variante ViT-L de alta precisión, y `gmr_head` es un ViT-L de inicialización (warm start) para identidad y expresión.

Los datos de entrenamiento originales (número de tokens, composición de datasets, uso de RLHF/DPO, etc.) no están disponibles en la información proporcionada. Tampoco se documenta en este repositorio ninguna innovación técnica de entrenamiento. El empaquetado se limita a preservar los pesos de forma lossless desde los repositorios oficiales de Google y a organizarlos para la integración con ComfyUI. Las etiquetas del repositorio indican capacidades de 3D-face, 3D-head, 3D-body, mesh y motion-capture.

## Capacidades

- Reconstrucción paramétrica de cabeza 3D a partir de coeficientes de identidad (253) y expresión (383).
- Reconstrucción de cuerpo completo unificado con cara, con mallas de aproximadamente 37 000 vértices.
- Detección y seguimiento de 729 puntos clave faciales mediante `glr_head_small`.
- Estimación de landmarks faciales de alta precisión mediante `glr_head_large` (ViT-L).
- Estimación de identidad y expresión facial mediante `gmr_head` (ViT-L) para inicialización de modelos paramétricos.
- Integración nativa con ComfyUI mediante el nodo `ComfyUI-GNM`, con auto-descarga en el primer uso.
- Capacidades de motion-capture y malla 3D según las etiquetas del repositorio.
- No ofrece generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades multilingües.

## Casos de uso

- Reconstrucción de cabeza 3D en pipelines de ComfyUI: usar `gnm_head_v4.npz` junto con `glr_head_small` o `glr_head_large` para estimar los coeficientes de identidad y expresión y generar una malla de cabeza a partir de una fotografía o fotograma de vídeo.
- Avatares 3D personalizados: combinar la estimación de identidad de `gmr_head` con `gnm_head_v4.npz` para generar un avatar facial ajustado al usuario que se pueda reutilizar en escenas o vídeo.
- Animación facial por seguimiento: emplear `glr_head_small` por su rapidez para rastrear 729 puntos clave en vídeo y transferir esos coeficientes al modelo paramétrico para animar expresiones en tiempo real.
- Modelado de cuerpo completo: usar `gnm_body_v4.npz` cuando se necesite una malla unificada de cuerpo y cara con la que vestir, riggear o renderizar personajes.
- Prototipado de investigación en visión 3D: los formatos `.tflite` permiten ejecutar los predictores en entornos LiteRT, útil para validar pipelines de landmark detection fuera de ComfyUI antes de integrarlos en la aplicación final.
- Reconstrucción de alta fidelidad offline: elegir `glr_head_large` y `gmr_head` cuando la precisión prima sobre la latencia, por ejemplo en generación de contenido de archivo o modelado de personajes por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 3,6 GB. Los modelos paramétricos (`gnm_head_v4.npz` y `gnm_body_v4.npz`) ocupan 51,3 MB y 75,1 MB respectivamente; los predictores LiteRT concentran el grueso del tamaño (31,8 MB `glr_head_small`, 1,48 GB `glr_head_large`, 1,74 GB `gmr_head`).
- VRAM estimada: no disponible de forma explícita. Los modelos `.npz` son ligeros y el coste dominante proviene de la inferencia de los ViT-L en `glr_head_large` y `gmr_head`; con LiteRT/TFLite se puede ejecutar en GPU o CPU.
- GPUs recomendadas y compatibilidad con GPU de consumo: no disponible en la información proporcionada; el formato LiteRT está pensado para despliegue ligero, pero no se documentan cifras concretas.
- Opciones de despliegue: LiteRT/TFLite para los predictores, NumPy para los modelos paramétricos y ComfyUI (nodo `ComfyUI-GNM`) como entorno de uso principal. vLLM, llama.cpp, Ollama o TGI no aplican.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de artefacto | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1038lab/GNM` (repo empaquetado) | Repack de GNM v4 + GLR v4 + GMR v4 para ComfyUI | 3,6 GB totales | No aplica | Apache 2.0 | Hugging Face (este repo) |
| `google/gnm-v4` | Modelo original de Google | No disponible | No aplica | Apache 2.0 | Hugging Face |
| `google/glr-v4` | Predictor original de landmarks | No disponible | No aplica | No disponible | Hugging Face |
| `google/gmr-v4` | Predictor original de identidad/expresión | No disponible | No aplica | No disponible | Hugging Face |

Los modelos comparables más directos son los propios repositorios upstream de Google, que contienen los mismos pesos sin reorganizar para ComfyUI. No se dispone de datos de rendimiento ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un paquete de modelos 3D y visión; no es un modelo de lenguaje y no puede usarse para generación de texto, código ni razonamiento.
- No se han publicado benchmarks en la información disponible, por lo que no se puede evaluar la precisión objetiva frente a alternativas.
- Tampoco se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma; al no procesar lenguaje, las limitaciones serían geométricas o de dominio de entrada (calidad de imagen, iluminación, oclusiones), pero no se detallan.
- Los pesos se redistribuyen sin modificar; cualquier caveat de uso debe consultarse en los repositorios originales de Google.
- No hay datos sobre restricciones adicionales para uso comercial más allá de la Apache 2.0; se recomienda revisar el fichero LICENSE y los términos de los repositorios upstream.
- El tamaño del repositorio (3,6 GB) puede ser relevante para entornos con poco espacio en disco; `glr_head_large` y `gmr_head` dominan esa cifra.
- Depende de ComfyUI y del nodo personalizado `ComfyUI-GNM` para el flujo de trabajo principal.

## Enlaces

- Hugging Face: https://huggingface.co/1038lab/GNM
- Nodo personalizado ComfyUI: https://github.com/1038lab/ComfyUI-GNM
- Comfy Registry: https://registry.comfy.org/nodes/ComfyUI-GNM
- Código upstream GNM: https://github.com/google/GNM
- Modelo upstream GNM v4: https://huggingface.co/google/gnm-v4
- Predictor upstream GLR v4: https://huggingface.co/google/glr-v4
- Predictor upstream GMR v4: https://huggingface.co/google/gmr-v4
