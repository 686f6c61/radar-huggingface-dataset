# GrayShine/WeGen2

## Resumen

WeGen2 es un modelo generativo de imagen desarrollado por WeChat Vision (Tencent) en colaboración con la SJTU y el MMLab @ SIAT. Se presenta como un modelo unificado que aborda generación, edición y composición de imágenes directamente en espacio de píxeles nativo (*pixel-space*), sin depender de un autoencoder latente intermedio. El modelo comparte un único contexto multimodal en el que conviven el texto, las imágenes de referencia y las salidas previas del propio modelo, lo que permite encadenar operaciones de generación y edición sobre un mismo estado visual.

La arquitectura combina un diseño de mezcla de expertos (MoE) con un total de 61.455.135.744 parámetros (aproximadamente 61B), de los cuales se activan unos 7B por cada token de generación. Esta relación de activación reduce el coste computacional por paso frente a un modelo denso del mismo tamaño. El repositorio ocupa 185,1 GB y los pesos se distribuyen en formato safetensors.

El modelo es relevante porque propone una alternativa a los pipelines latentes dominantes (tipo difusión con VAE) apostando por la generación en píxeles puros con un backbone tipo transformer y MoE, y porque unifica en un solo modelo tareas que habitualmente requieren herramientas separadas: texto-a-imagen, edición guiada por referencia y composición por capas. Está orientado a los idiomas inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, generación en espacio de píxeles nativo (*pixel-space*) |
| Parámetros totales | 61.455.135.744 (~61B) |
| Parámetros activos | ~7B por token de generación |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 185,1 GB |
| Pipeline | text-to-image |
| Modalidades | texto, imagen (generación, edición, composición) |

## Arquitectura y entrenamiento

WeGen2 emplea una arquitectura de mezcla de expertos (MoE) con 61B parámetros totales y aproximadamente 7B activados por token de generación. La innovación central es que opera en espacio de píxeles nativo: en lugar de generar en un espacio latente comprimido y decodificar posteriormente con un VAE, el modelo produce y manipula píxeles directamente. Texto, imágenes de referencia y salidas anteriores comparten un mismo contexto, de modo que la edición y la composición se tratan como continuación del mismo estado visual en lugar de como tareas separadas.

El entrenamiento combina datos multimodales en inglés y chino. La model card menciona explícitamente la unificación de generación, edición y composición en un único contexto, pero no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican en la información disponible innovaciones como decodificación especulativa o mecanismos de atención lineal. El artículo asociado es arXiv:2612.01618.

## Capacidades

- Generación de imágenes a partir de texto (*text-to-image*) en espacio de píxeles nativo.
- Edición de imágenes guiada por instrucciones y por imágenes de referencia, manteniendo coherencia con el contexto previo.
- Composición visual por capas y elementos, con ejemplos en la model card de farolillos de papel en capas y retratos bordados.
- Contexto multimodal unificado: texto, imágenes de referencia y salidas anteriores conviven en un mismo estado.
- Soporte de texto en inglés y chino, incluida la generación de texto manuscrito y tipografía dentro de la imagen (ejemplo de carta manuscrita china).
- Generación de carteles y material gráfico con texto integrado (pósteres de mercados de flores y eventos para mascotas en los ejemplos).
- Estilos pictóricos y fotográficos variados (pintura al óleo, escenas cinematográficas, ilustración).
- No se documenta soporte de *tool calling*, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Generación de material gráfico para marketing: creación de pósteres y carteles con texto integrado en inglés o chino, aprovechando la capacidad de renderizar tipografía y caligrafía dentro de la imagen sin postprocesado.
- Edición iterativa de assets visuales: un diseñador puede partir de una imagen de referencia y aplicar cambios sucesivos manteniendo el mismo contexto visual, lo que reduce la deriva entre iteraciones frente a pipelines que regeneran desde cero.
- Composición por capas para ilustración editorial: el modelo permite construir escenas con elementos superpuestos (por ejemplo, farolillos en capas) y ajustar cada capa dentro del mismo estado visual.
- Prototipado rápido de conceptos visuales: equipos de producto pueden generar variantes estilísticas (óleo, fotografía cinematográfica, ilustración) para validar direcciones creativas antes de encargar producción final.
- Localización de creatividades para mercados anglosajón y chino: al soportar ambos idiomas, se pueden generar versiones de una misma campaña con texto en cada idioma dentro de la imagen.
- Generación de retratos estilizados y arte textil o bordado simulado para catálogos y muestrarios, usando la referencia de estilo como contexto.
- Creación de ilustraciones para publicaciones y blogs con control de composición mediante referencias, útil cuando se necesita coherencia entre varias imágenes de una misma serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 61B parámetros totales y pesos en safetensors (repositorio de 185,1 GB), la inferencia en precisión completa requiere un entorno multi-GPU de gama alta; el hecho de que solo se activen ~7B por token reduce el coste de cómputo pero no necesariamente la huella de memoria, que depende de cómo se distribuyan los expertos.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño del modelo, se presume necesario un despliegue en GPUs de centro de datos (A100/H100 o superiores) o en clústeres multi-GPU.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; con 61B parámetros totales y sin tipos de cuantización documentados, no puede asumirse que quepa en una RTX 4090 o similar.
- Opciones de despliegue: la model card enlaza una guía de inferencia en el repositorio de GitHub (github.com/WeChatCV/WeGen2/blob/main/docs/inference.md), pero no se detallan frameworks como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría (generación de imagen en espacio de píxeles con MoE). Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WeGen2 | ~61B totales, ~7B activos | no disponible | no disponible | Generación/edición/composición en pixel-space, MoE |
| Alternativas | no disponible | no disponible | no disponible | Sin datos comparables en la información disponible |

## Limitaciones y advertencias

- Licencia no especificada: no puede confirmarse el uso comercial; es imprescindible verificar los términos antes de desplegar en producción.
- Idiomas limitados a inglés y chino; el rendimiento en otras lenguas (incluido el castellano) no está documentado.
- Riesgo de alucinación visual: como modelo generativo, puede producir texto ilegible, anatomías incorrectas o elementos incoherentes, especialmente en composiciones complejas.
- Sesgos: no se documentan evaluaciones de sesgo; los datasets de entrenamiento en inglés y chino pueden introducir sesgos culturales y demográficos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta una evaluación objetiva.
- Requisitos de hardware elevados y no documentados: el tamaño del repositorio (185,1 GB) y la ausencia de tipos de cuantización publicados complican el despliegue en infraestructura modesta.
- Longitud de contexto no disponible: se desconoce cuántas imágenes de referencia o iteraciones previas puede mantener el modelo en un mismo contexto.
- Fecha de creación del repositorio (2026-11-17) y número de descargas bajo (108): ecosistema y documentación aún incipientes.

## Enlaces

- Hugging Face: https://huggingface.co/GrayShine/WeGen2
- Página del proyecto: https://wechatcv.github.io/WeGen2/
- Repositorio de código: https://github.com/WeChatCV/WeGen2
- Guía de inferencia: https://github.com/WeChatCV/WeGen2/blob/main/docs/inference.md
- Artículo (arXiv): https://arxiv.org/abs/2612.01618
- Pesos: https://huggingface.co/GrayShine/WeGen2/tree/main
