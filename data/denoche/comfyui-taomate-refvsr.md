# Denoche/ComfyUI-TaoMate-RefVSR

## Resumen

TaoMate-RefVSR para ComfyUI es una adaptación comunitaria del adaptador LoRA TaoMate-RefVSR (release 1550-raw) de TaoLiveAIGC, empaquetada por el usuario Denoche para su uso dentro de ComfyUI sobre el modelo base MiniMax-H3 en su variante Ref2VA (referencia a vídeo y audio). Su función es la restauración y el reescalado de vídeo (video super-resolution): amplía la resolución de un vídeo codificado en el espacio latente y, en dos pasos de muestreo, recupera detalle fino apoyándose en el propio vídeo fuente y, opcionalmente, en imágenes de referencia o en un primer fotograma en alta definición.

El paquete consta de dos ficheros en FP32 que deben usarse conjuntamente: un LoRA (`TaoMate-RefVSR-1550-raw-ComfyUI.safetensors`) que adapta el modelo Ref2VA para la restauración, y un upsampler latente (`TaoMate-RefVSR-upsampler.safetensors`) que amplía el vídeo codificado a la resolución objetivo antes de los dos pasos de refinado. El repositorio ocupa 3,9 GB e incluye 416 matrices aprendidas en FP32.

Su relevancia es acotada pero práctica: permite flujos de upscaling de vídeo con muy pocos pasos de muestreo (dos) dentro de ComfyUI, con soporte de audio preservado y de referencias visuales, aunque con restricciones de licencia severas (uso solo académico y de demostración, con exclusión territorial de la UE, Reino Unido, Corea del Sur y Estados Unidos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (416 matrices aprendidas en FP32) sobre el modelo base MiniMax-H3 Ref2VA (arquitectura del base: no disponible) |
| Parámetros totales | No disponible (el repo pesa 3,9 GB; no se indica el recuento de parámetros) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los ficheros publicados están en FP32 |
| Idiomas soportados | No disponible |
| Licencia | `minimax-h3-community` (etiquetada como `other`); el release upstream de TaoMate-RefVSR prohíbe el uso comercial |
| Formato de pesos | safetensors (LoRA y upsampler latente, ambos FP32) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino un adaptador LoRA más un módulo de upscaling latente que se aplican sobre MiniMax-H3 Ref2VA. El LoRA utiliza nombres de tensor de ComfyUI y valores alpha explícitos, y conserva las 416 matrices aprendidas en FP32 del release 1550-raw original. El upsampler es el fichero original renombrado e incluye una capa residual espacial extra que el loader `TaoMate · Load H3 Latent Upscale Model` gestiona de forma específica antes de conectarse al nodo nativo de upscaling latente de MiniMax H3.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre si hubo etapas de RLHF o DPO. El flujo de inferencia descrito en la model card realiza el reescalado en dos pasos de muestreo: primero se codifica el vídeo, se amplía en el espacio latente con el upsampler y después se refina con el LoRA apoyándose en el vídeo fuente y, opcionalmente, en imágenes de referencia o en un primer fotograma en alta definición. El ejemplo incluido duplica ancho y alto a 24 fps y preserva el audio original.

## Capacidades

- Restauración y super-resolución de vídeo (video-to-video) en dos pasos de muestreo.
- Upscaling latente a resolución objetivo configurable (por ejemplo, de 854 × 480 a 2560 × 1440 con `scale` = 3 en un clip 16:9).
- Restauración guiada por el vídeo fuente solo, por imágenes de referencia adicionales o por un primer fotograma en alta definición.
- Preservación del audio del vídeo de entrada.
- Integración nativa con ComfyUI mediante nodos: `Load LoRA (Model Only)` con `strength_model` = 1.0, `TaoMate · Load H3 Latent Upscale Model` y el nodo nativo de upscaling latente de MiniMax H3.
- Flujo de trabajo de ejemplo listo para arrastrar al lienzo (workflow 2× automático).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni multilingüismo más allá de lo implícito en el modelo base.

## Casos de uso

- Restauración de material de archivo en baja resolución: el LoRA recupera detalle fino en dos pasos de muestreo usando el vídeo fuente como guía, lo que permite tratar clips históricos o grabaciones de baja calidad sin un pipeline de varios modelos.
- Upscaling 2× de clips para publicación: el workflow de ejemplo duplica ancho y alto a 24 fps preservando el audio, adecuado para preparar material de 854 × 480 a resolución de exhibición.
- Reconstrucción guiada por referencias: cuando se dispone de fotos de referencia del sujeto o de la escena, el adaptador las usa para orientar la restauración y reducir artefactos en zonas con poco detalle en el original.
- Mejora de vídeo generado por IA: al operar sobre el espacio latente de MiniMax-H3, encaja en cadenas de generación vídeo→vídeo donde el clip de partida ya proviene de un modelo generativo y necesita más resolución.
- Refinado con primer fotograma HD: si se cuenta con una versión en alta definición del primer fotograma, el flujo la incorpora como ancla para estabilizar la restauración del resto del clip.
- Investigación académica en super-resolución de vídeo: el paquete está pensado para investigación y demostración, y su naturaleza de LoRA ligero (3,9 GB) facilita reproducir experimentos dentro de ComfyUI.
- Prototipado rápido de pipelines de restauración: la instalación se reduce a un plugin de ComfyUI, dos ficheros y un workflow de ejemplo, lo que permite validar ideas de upscaling sin entrenar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA y el upsampler suman 3,9 GB en FP32, pero el consumo real depende del modelo base MiniMax-H3 Ref2VA, sus VAEs de vídeo y audio y el codificador de texto, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el peso del adaptador por sí solo no permite determinarlo.
- Opciones de despliegue: ComfyUI con el plugin `ComfyUI-TaoMate-RefVSR` y los nodos nativos de MiniMax H3; también requiere el modelo MiniMax H3 Ref2VA, el codificador de texto y los VAEs de vídeo y audio del repositorio `Comfy-Org/MiniMax-H3`.
- Latencia y throughput estimados: no disponible; la model card solo indica que el refinado se hace en dos pasos de muestreo y que el ejemplo duplica resolución a 24 fps.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de super-resolución de vídeo sobre modelos generativos) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: `minimax-h3-community` con términos de acceso limitados a investigación académica y demostración; el release upstream de TaoMate-RefVSR prohíbe explícitamente el uso comercial.
- Exclusión territorial: la licencia excluye la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos; no se permite descargar, usar ni redistribuir los ficheros fuera del territorio permitido.
- Dependencia obligatoria de dos ficheros: el LoRA y el upsampler deben usarse juntos y conservar sus nombres de archivo; el LoRA debe ir en `ComfyUI/models/loras/minimax h3/` y el upsampler en `ComfyUI/models/latent_upscale_models/`.
- Dependencias externas no incluidas: hace falta el modelo MiniMax H3 Ref2VA, el codificador de texto y los VAEs de vídeo y audio de `Comfy-Org/MiniMax-H3`, además del plugin de ComfyUI.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-15; no hay evidencia de validación por parte de la comunidad.
- Idiomas soportados no disponibles, por lo que no se puede garantizar el comportamiento con contenido en castellano.
- No se dispone de información sobre sesgos, tasa de alucinación visual, límites de duración de vídeo ni requisitos de VRAM, lo que impide evaluar su idoneidad para producción.
- El adaptador está pensado para el flujo concreto de ComfyUI descrito; su uso fuera de ese entorno no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Denoche/ComfyUI-TaoMate-RefVSR
- Plugin de ComfyUI en GitHub: https://github.com/1Kynx/ComfyUI-TaoMate-RefVSR
- Workflow de ejemplo 2×: https://github.com/1Kynx/ComfyUI-TaoMate-RefVSR/blob/main/example_workflows/TaoMate-H3-2x-Auto.json
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Componentes de MiniMax-H3 para ComfyUI (modelo Ref2VA, text encoder, VAEs): https://huggingface.co/Comfy-Org/MiniMax-H3/tree/main
- Release upstream TaoMate-RefVSR: https://huggingface.co/TaoLiveAIGC/TaoMate-RefVSR
- Fichero LoRA: https://huggingface.co/Denoche/ComfyUI-TaoMate-RefVSR/resolve/main/TaoMate-RefVSR-1550-raw-ComfyUI.safetensors
- Fichero upsampler latente: https://huggingface.co/Denoche/ComfyUI-TaoMate-RefVSR/resolve/main/TaoMate-RefVSR-upsampler.safetensors
