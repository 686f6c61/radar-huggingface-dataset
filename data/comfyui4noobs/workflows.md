# COMFYUI4NOOBS/workflows

## Resumen

COMFYUI4NOOBS/workflows no es un modelo de IA en sentido estricto, sino un repositorio de grafos de trabajo (workflows) en formato JSON para ComfyUI, publicados por el creador de contenido COMFYUI 4 NOOBS. Cada archivo JSON describe una cadena de nodos que orquesta modelos de terceros para tareas concretas de generación de imagen y vídeo, de modo que el usuario no tiene que construir el grafo a mano.

El repositorio contiene dos workflows documentados: uno que construye un RefMod de MiniMax H3 a partir de una imagen de referencia (con soporte para referencias de vídeo y audio) y otro de edición por referencia de imagen con Flux.2 Klein 9B, etiquetado como "KLEIN BETTER SKIN". Ambos dependen de nodos personalizados externos y de pesos concretos que el usuario debe descargar por su cuenta.

Su relevancia es práctica: sirve como plantilla reproducible para pipelines de generación condicionada por referencia en ComfyUI, un ecosistema donde la configuración manual de nodos es propensa a errores. No aporta pesos, arquitectura ni entrenamiento propios; toda la capacidad generativa procede de los modelos subyacentes (MiniMax H3, Flux.2 Klein 9B, Qwen 3 8B como codificador de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows JSON para ComfyUI; no es un modelo) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los workflows referencian pesos mxfp8mixed y fp8mixed de terceros) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no aplica (los artefactos son archivos .json); los pesos referenciados son .safetensors |

## Arquitectura y entrenamiento

No hay arquitectura ni entrenamiento propios: el repositorio es una colección de grafos de nodos de ComfyUI serializados en JSON. El workflow de MiniMax H3 RefMod se configura como una referencia de identidad (`Full Reference`, preset `identity_encode`) y produce un bundle como salida; incluye cuatro entradas de imagen y un cargador de audio, de los cuales solo la imagen 1 y el VAE de vídeo están activos por defecto, mientras que las imágenes 2 a 4 y el cargador de audio permanecen en modo bypass.

El workflow de Flux.2 Klein 9B reference edit combina los pesos `Flux2-Klein-9B-True-v2-mxfp8mixed.safetensors`, el codificador de texto `qwen_3_8b_fp8mixed.safetensors` y `flux2-vae.safetensors`, apoyándose en los paquetes de nodos ComfyUI-KJNodes, devil-nodes, ComfyUI-EulerDiscreteScheduler y ComfyUI-Easy-Use. El workflow de MiniMax requiere ComfyUI-MiniMaxH3Mod (nodo `MiniMaxH3RefModMasterExtract`) y rgthree-comfy, además de `minimax_h3_video_vae_fp16.safetensors` y, opcionalmente, `minimax_h3_audio_vae_fp32.safetensors`.

## Capacidades

- Generación y edición de imagen condicionada por imagen de referencia mediante Flux.2 Klein 9B.
- Construcción de RefMod de identidad para MiniMax H3 a partir de una imagen de referencia, con salida empaquetada como bundle.
- Soporte de referencias múltiples: hasta cuatro imágenes de referencia en el grafo de MiniMax H3, activables individualmente.
- Soporte de referencia de vídeo y de voz mediante el cargador de audio opcional (VAE de audio fp32).
- Orquestación de nodos con utilidades de terceros: bypass de grupos y etiquetas (rgthree-comfy), programadores de muestreo (EulerDiscreteScheduler) y helpers de uso general (Easy-Use).
- No incluye tool calling, razonamiento multi-paso, agentes ni capacidades multilingües propias.

## Casos de uso

- Replicación de un pipeline de identidad para vídeo generativo: cargar el workflow de MiniMax H3, sustituir la imagen 1 por el retrato de referencia y generar el bundle RefMod que después se consume en la generación de vídeo con MiniMax H3.
- Edición de retratos con preservación de piel: usar el workflow de Flux.2 Klein 9B con una imagen de referencia y una instrucción de edición para retocar tono y textura de piel manteniendo la identidad del sujeto.
- Prototipado rápido en ComfyUI: partir de un grafo ya cableado en lugar de construir la cadena de nodos desde cero, reduciendo el tiempo de puesta a punto de un entorno nuevo.
- Docencia y formación: los JSON sirven como material didáctico acompañado de tutoriales en vídeo, útiles para explicar cómo se estructura un RefMod y cómo se conectan VAE, codificador de texto y muestreador.
- Referencia multi-imagen: activar las imágenes 2 a 4 del grafo de MiniMax H3 para experimentar con varias vistas de un mismo sujeto y comparar la fidelidad del RefMod resultante.
- Referencia audiovisual: habilitar el cargador de audio junto con el VAE de audio fp32 para incorporar una voz de referencia en el flujo de generación.
- Base para automatización por lotes: al ser JSON versionables, los grafos pueden parametrizarse y lanzarse desde scripts que invoquen ComfyUI de forma desatendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende enteramente de los modelos subyacentes (Flux.2 Klein 9B, MiniMax H3 y el codificador Qwen 3 8B), no del repositorio de workflows.
- Los pesos referenciados en formato mxfp8mixed y fp8mixed sugieren despliegues con precisión reducida para contener el consumo de memoria, aunque no se especifican cifras.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; el tamaño de 9B del modelo de imagen y el codificador de 8B apuntan a necesidades propias de GPU de gama alta, sin datos confirmados.
- Opciones de despliegue: ComfyUI con soporte de MiniMax H3, más los nodos ComfyUI-MiniMaxH3Mod, rgthree-comfy, ComfyUI-KJNodes, devil-nodes, ComfyUI-EulerDiscreteScheduler y ComfyUI-Easy-Use.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | COMFYUI4NOOBS/workflows | Workflows oficiales de ComfyUI | Repositorios de nodos personalizados |
|---|---|---|---|
| Naturaleza | Grafos JSON de ejemplo | Grafos JSON de ejemplo | Código de nodos |
| Modelos incluidos | Ninguno | Ninguno | Ninguno |
| Dependencias externas | Sí, varias | Mínimas | Variables |
| Documentación | Tutoriales en vídeo | Documentación oficial | README del proyecto |
| Licencia | other | Según el repositorio | Según el proyecto |
| Descargas registradas | 0 | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo: no genera nada por sí mismo; sin los pesos y nodos externos los JSON son inoperativos.
- La licencia "other" no concreta condiciones de uso comercial; debe revisarse antes de emplearlo en producción.
- Los workflows dependen de pesos con nombres y versiones exactos (`Flux2-Klein-9B-True-v2-mxfp8mixed.safetensors`, `qwen_3_8b_fp8mixed.safetensors`, `minimax_h3_video_vae_fp16.safetensors`); un cambio de versión puede romper el grafo.
- Dependencia de repositorios de terceros (ComfyUI-MiniMaxH3Mod, rgthree-comfy, KJNodes, devil-nodes, EulerDiscreteScheduler, Easy-Use) que pueden quedar sin mantenimiento.
- El repositorio registra 0 descargas y 2 likes en el momento de la consulta, por lo que no hay validación comunitaria amplia del funcionamiento de los grafos.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas propias, al no existir modelo subyacente en el repositorio.
- Las fechas de creación y actualización indicadas (2026) deben tomarse como metadatos del repositorio y no como garantía de soporte continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/COMFYUI4NOOBS/workflows
- Workflow MiniMax H3 RefMod: https://huggingface.co/COMFYUI4NOOBS/workflows/blob/main/CREATE-REFMOD-WF.json
- Workflow Flux.2 Klein 9B reference edit: https://huggingface.co/COMFYUI4NOOBS/workflows/blob/main/flux2-klein-9b-reference-edit.json
- Tutorial en vídeo del RefMod: https://www.youtube.com/shorts/iL-8mupLCd0
- Comunidad del autor: https://www.skool.com/ai-creators-8862/about
- Nodo ComfyUI-MiniMaxH3Mod: https://github.com/Luisacaotica/ComfyUI-MiniMaxH3Mod
- rgthree-comfy: https://github.com/rgthree/rgthree-comfy
- ComfyUI-KJNodes: https://github.com/kijai/ComfyUI-KJNodes
- devil-nodes: https://github.com/ComfyUIdev/devil-nodes
- ComfyUI-EulerDiscreteScheduler: https://github.com/erosDiffusion/ComfyUI-EulerDiscreteScheduler
- ComfyUI-Easy-Use: https://github.com/yolain/ComfyUI-Easy-Use
