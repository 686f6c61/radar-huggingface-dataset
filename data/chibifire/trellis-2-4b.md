# chibifire/TRELLIS.2-4B

## Resumen

TRELLIS.2-4B es un modelo de generación 3D a partir de una sola imagen (image-to-3D) que produce mallas texturizadas con materiales PBR (physically based rendering). Lo desarrolla Microsoft Research y este repositorio concreto es un espejo (mirror) publicado por el usuario chibifire bajo licencia MIT, con el mismo contenido que el modelo original alojado en microsoft/TRELLIS.2-4B. El modelo resuelve el problema de reconstruir activos 3D con topología arbitraria y materiales realistas a partir de una única fotografía o render, evitando los pipelines tradicionales de multi-vista y reconstrucción.

Técnicamente es un transformer de flow matching combinado con un VAE 3D de vóxeles dispersos. Utiliza la representación O-Voxel, que permite generar geometría con topología no restringida (no limitada a una esfera o a un grid uniforme) y asignar materiales PBR de forma conjunta. El repositorio contiene los checkpoints del modelo de estructura dispersa, los modelos de flujo imagen-a-forma y forma-a-textura, además de los codificadores y decodificadores de forma y textura.

Es relevante porque el pipeline image-to-3D con materiales PBR listos para motores de render es todavía un cuello de botella en producción de contenido 3D, y TRELLIS.2 propone una arquitectura nativa de latentes estructurados que simplifica ese flujo. El tamaño del repositorio (16,2 GB) y la etiqueta "4B" indican un modelo de escala media que requiere GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching con VAE 3D de vóxeles dispersos y representación O-Voxel |
| Parametros totales | 4B (según el nombre del modelo; desglose por componente no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiqueta de idioma del repositorio) |
| Licencia | MIT |
| Formato de pesos | No disponible en la información proporcionada (repo de 16,2 GB con checkpoints y configs) |

## Arquitectura y entrenamiento

TRELLIS.2-4B se basa en un transformer de flow matching que opera sobre latentes 3D estructurados. El pipeline se descompone en varias etapas: un modelo de flujo de estructura dispersa que predice la ocupación del espacio, un modelo de flujo imagen-a-forma que genera la geometría, y un modelo de flujo forma-a-textura que produce los materiales PBR. La representación O-Voxel permite manejar topología arbitraria sin las restricciones de las representaciones basadas en mallas canónicas o campos de distancia firmados.

El repositorio incluye los codificadores y decodificadores de forma y textura, es decir, el VAE 3D completo. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos generativos 3D). La innovación destacable es la combinación de latentes estructurados nativos y compactos con materiales PBR en una sola pasada, según el título del paper asociado.

## Capacidades

- Generación de mallas 3D texturizadas con materiales PBR a partir de una única imagen de entrada.
- Generación de geometría con topología arbitraria gracias a la representación O-Voxel.
- Texturización de una malla de entrada (pipeline shape-to-texture).
- Predicción de estructura dispersa (ocupación del espacio 3D) como etapa intermedia.
- Exportación a GLB para su uso en motores de render y herramientas de creación 3D.
- Capacidades multilingües: no aplica como modelo de lenguaje; el repositorio está etiquetado en inglés.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes: no disponible.
- Modo thinking, visión o audio: no disponible; la entrada es una imagen y la salida es un activo 3D.

## Casos de uso

- Prototipado rápido de assets 3D para videojuegos: a partir de un concepto 2D o una foto de referencia, el modelo genera una malla texturizada con materiales PBR que puede importarse como GLB en Unity o Unreal para iterar sobre el diseño.
- Comercio electrónico y visualización de producto: convertir una fotografía de producto en un modelo 3D navegable para configuradores web, aprovechando la generación de materiales PBR para una apariencia realista bajo iluminación dinámica.
- Creación de contenido para realidad aumentada: generar modelos 3D ligeros a partir de imágenes de catálogo para experiencias AR en móvil, con exportación GLB compatible con visores WebXR.
- Reconstrucción de patrimonio o escaneo simplificado: usar una sola fotografía de un objeto para obtener una aproximación 3D texturizada, útil como base para retopología manual posterior.
- Texturización de mallas existentes: dado un modelo 3D sin materiales, emplear el pipeline shape-to-texture para generar mapas PBR coherentes con una imagen de referencia.
- Generación de datasets sintéticos 3D: producir assets variados con topología arbitraria para entrenar otros modelos de visión 3D o para aumentar datasets de detección y segmentación en 3D.
- Previsualización en pipelines de impresión 3D: generar una malla aproximada desde una foto para evaluar volumetría antes de un modelado definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un repo de 16,2 GB y un modelo de 4B parámetros, se requiere una GPU con al menos 16-24 GB de VRAM para cargar los checkpoints en precisión completa, y más si se ejecutan simultáneamente los modelos de estructura, forma y textura.
- GPU recomendadas: A100 (40/80 GB) o H100 para el pipeline completo sin compromisos; RTX 4090 (24 GB) como opción consumer de gama alta.
- Cabe en GPU consumer: probablemente en RTX 4090 y GPUs con 24 GB o más; en GPUs de 8-12 GB no es viable sin cuantización, y no se documentan opciones de cuantización.
- Opciones de despliegue: la librería trellis2 con el pipeline Trellis2ImageTo3DPipeline y llamada a .cuda(); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo image-to-3D).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2-4B | 4B | Imagen | Malla con PBR | MIT | Hugging Face (microsoft y mirror chibifire) |
| Alternativas de image-to-3D | No disponible | Imagen | Malla | No disponible | No disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables de la misma categoría (por ejemplo, variantes de TRELLIS 1, TripoSR, InstantMesh u otros), por lo que no se incluyen cifras de comparación que no puedan contrastarse.

## Limitaciones y advertencias

- Es un espejo no oficial: el repositorio pertenece al usuario chibifire, no a Microsoft; para producción conviene referenciar el repositorio upstream microsoft/TRELLIS.2-4B.
- Solo se documenta soporte de inglés en las etiquetas del repositorio; no hay información sobre el comportamiento con prompts o referencias en otros idiomas.
- Riesgo de geometría inconsistente o materiales incorrectos en imágenes de entrada ambiguas, oclusiones o iluminación extrema; no se documentan métricas de fidelidad.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre la diversidad de categorías de objetos cubiertas.
- La licencia MIT permite uso comercial, pero se recomienda verificar los términos del modelo upstream y de los datasets subyacentes, que no se detallan.
- Requiere la librería trellis2 y un entorno CUDA; no se documentan alternativas de ejecución en CPU.
- El tamaño del repositorio (16,2 GB) implica requisitos de almacenamiento y tiempos de descarga considerables.
- No se documentan procesos de alineación con preferencias humanas (RLHF/DPO) ni garantías de calidad en topologías complejas.

## Enlaces

- Repositorio del espejo: https://huggingface.co/chibifire/TRELLIS.2-4B
- Modelo upstream: https://huggingface.co/microsoft/TRELLIS.2-4B
- Paper: https://arxiv.org/abs/2512.14692
- Código upstream: https://github.com/microsoft/TRELLIS.2
- Página del proyecto: https://microsoft.github.io/TRELLIS.2
- Licencia MIT: https://opensource.org/license/mit
