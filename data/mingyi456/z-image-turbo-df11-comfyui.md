# mingyi456/Z-Image-Turbo-DF11-ComfyUI

## Resumen

Z-Image-Turbo-DF11-ComfyUI es un archivo único de pesos cuantizados en formato DFloat11 (DF11) del modelo de difusión texto-a-imagen Tongyi-MAI/Z-Image-Turbo, preparado por el usuario mingyi456 para su uso directo en ComfyUI. No se trata de un modelo entrenado desde cero, sino de una conversión de cuantización sin pérdida del checkpoint original en BF16, empaquetada como `diffusion-single-file` para simplificar la carga en flujos de trabajo de ComfyUI.

El modelo resuelve el problema de ocupación de memoria y de gestión de múltiples ficheros de un checkpoint de difusión: al comprimir los tensores con DFloat11 se reduce el tamaño en disco y en VRAM manteniendo, según el autor, imágenes de salida idénticas a las del modelo base. El repositorio ocupa 16,8 GB, admite indicaciones en inglés y chino, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite ejecutar Z-Image-Turbo en GPUs con menos VRAM de la que exige el checkpoint BF16 original, con un nodo personalizado de ComfyUI y un flujo de trabajo listo para usar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (arquitectura del modelo base Tongyi-MAI/Z-Image-Turbo; detalles concretos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica ventana de contexto de LLM) |
| Tipos de cuantización | DFloat11 (DF11), compresión sin pérdida sobre BF16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors comprimido en un único fichero (`diffusion-single-file`) para ComfyUI |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento propio: es una cuantización del modelo base Tongyi-MAI/Z-Image-Turbo, que a su vez es un modelo de difusión texto-a-imagen. La model card no detalla la arquitectura interna del modelo base (tipo de backbone, número de bloques, mecanismo de atención), por lo que esos datos figuran como no disponibles.

La innovación técnica del repositorio es la compresión DFloat11 aplicada a los tensores del modelo base. El autor publica el `pattern_dict` utilizado, que cubre los módulos `noise_refiner`, `context_refiner` y `layers`, incluyendo las proyecciones `attention.qkv`, `attention.out`, `feed_forward.w1`, `feed_forward.w2`, `feed_forward.w3` y `adaLN_modulation.0`. La compresión se aplica a los pesos de esos módulos y se empaqueta todo en un único `.safetensors`. El autor indica que una actualización reciente eliminó el tensor `norm_final.weight` del fichero comprimido, sin efecto apreciable en las imágenes generadas.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el pipeline de ComfyUI.
- Indicaciones en inglés y chino.
- Carga en un único fichero de pesos, sin necesidad de gestionar un repositorio completo de difusión.
- Integración con ComfyUI mediante el nodo personalizado `Load Diffusion Model` de la extensión DFloat11.
- Compresión sin pérdida: el autor afirma que las imágenes de salida son idénticas a las del modelo base en BF16.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni modo de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Generación de ilustraciones e imágenes conceptuales en local: el modelo se carga en ComfyUI y se usa con el flujo de trabajo JSON incluido, sin requerir un pipeline de difusión completo en `diffusers`.
- Prototipado rápido de prompts en inglés y chino: al estar comprimido en un solo fichero, el tiempo de carga y el consumo de VRAM se reducen frente al checkpoint BF16, lo que acelera las iteraciones de ajuste de prompts.
- Despliegue en estaciones de trabajo con VRAM limitada: la compresión DF11 permite ejecutar Z-Image-Turbo en GPUs donde el checkpoint original no cabe, manteniendo la misma calidad de salida.
- Integración en flujos de trabajo de ComfyUI existentes: basta sustituir el nodo `Load Diffusion Model` por el nodo DF11 para reutilizar grafos ya construidos.
- Generación de recursos visuales para proyectos bilingües (inglés/chino), como banners, fondos o material de marketing con indicaciones en ambos idiomas.
- Experimentación con cuantización de modelos de difusión: el `pattern_dict` publicado sirve como referencia para comprimir otros modelos con la misma estructura de bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 16,8 GB en disco y la compresión DF11 reduce el consumo respecto al checkpoint BF16, pero no se indica la cifra exacta de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; la reducción de memoria por DF11 sugiere que puede caber en GPUs de consumo de gama alta, pero el dato no está publicado.
- Opciones de despliegue: ComfyUI con el nodo personalizado `ComfyUI-DFloat11-Extended` (fork del autor); para `diffusers` se remite al repositorio hermano `mingyi456/Z-Image-Turbo-DF11`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-DF11-ComfyUI | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (ComfyUI, single-file) |
| Tongyi-MAI/Z-Image-Turbo (base, BF16) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| mingyi456/Z-Image-Turbo-DF11 | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (diffusers) |

Los tres comparten el mismo modelo base y licencia; la diferencia principal es el formato de empaquetado y el ecosistema de carga (ComfyUI frente a `diffusers`). No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Al ser una cuantización del modelo base, hereda sus sesgos y limitaciones; la model card no documenta sesgos específicos.
- Riesgo de alucinación visual (artefactos, detalles incoherentes en la imagen generada) no cuantificado en la información disponible.
- Solo se declaran indicaciones en inglés y chino; no hay soporte documentado para otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Tongyi-MAI/Z-Image-Turbo antes de producción.
- Requiere instalar un nodo personalizado de ComfyUI (`ComfyUI-DFloat11-Extended`); no funciona con el nodo estándar sin esa extensión.
- La versión antigua del fichero comprimido incluía el tensor `norm_final.weight`, que provoca un aviso de "unused tensor" en ComfyUI; es inofensivo, pero puede confundir en la depuración.
- El repositorio está mantenido por un usuario individual, no por el equipo de Tongyi-MAI; la actualización y el soporte dependen de ese mantenedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mingyi456/Z-Image-Turbo-DF11-ComfyUI
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Versión para diffusers: https://huggingface.co/mingyi456/Z-Image-Turbo-DF11
- Organización DFloat11: https://huggingface.co/DFloat11
- Repositorio DFloat11: https://github.com/LeanModels/DFloat11
- Nodo personalizado de ComfyUI: https://github.com/mingyi456/ComfyUI-DFloat11-Extended
