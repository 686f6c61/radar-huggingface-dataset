# immanuelpeter/Hy4-Vision

## Resumen

Hy4-Vision es un extractor de características visuales derivado de Tencent Hy4, un modelo multimodal desarrollado por Tencent. Este repositorio, publicado por el usuario immanuelpeter, no contiene el modelo completo, sino únicamente la torre de visión (vision tower) y el proyector (projector) extraídos del modelo original, empaquetados como un módulo autónomo para transformers. El problema que resuelve es el de aislar y reutilizar el codificador visual de Hy4 sin necesidad de cargar el modelo multimodal completo, lo que facilita su integración en pipelines de visión por computador o en arquitecturas propias.

El modelo tiene 1.235.126.784 parámetros (unos 1,23 mil millones) y un tamaño de repositorio de 2,5 GB en formato safetensors. La torre consta de 40 bloques con dimensión oculta de 1536, MLP de 6144, 16 cabezas de atención, parches de 16x16 y posiciones absolutas aprendidas de 128x128. El proyector utiliza RMSNorm seguido de dos convoluciones 2D que reducen la resolución espacial y elevan la dimensión a 6144.

Es relevante ahora porque permite a desarrolladores e investigadores reutilizar un componente visual de un modelo de frontera bajo la licencia Tencent Hy, con verificación de paridad tensor a tensor frente al modelo padre, y con código de modelado autónomo que no requiere descargar los pesos completos de Hy4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (torre de 40 bloques) con proyector convolucional |
| Parametros totales | 1.235.126.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (es un modelo de visión; a 512 px produce 1024 tokens de torre, 256 tokens fusionados y 256 tokens proyectados) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas propias) |
| Licencia | Tencent Hy License, Version 1.0 (código MIT) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es una torre de visión tipo transformer con 40 bloques, dimensión oculta de 1536, MLP de 6144 y 16 cabezas de atención. Usa activación GELU, parches de 16x16 y posiciones absolutas aprendidas de 128x128. A una resolución de 512 px genera 1024 tokens de torre de dimensión 1536, que tras un proceso de fusión (merge) se convierten en 256 tokens de dimensión 6144. El proyector aplica RMSNorm, una `Conv2d(1536, 6144, 2, stride 2)` con GELU y una `Conv2d(6144, 6144, 1)`, produciendo 256 tokens proyectados de dimensión 6144.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo fases de RLHF o DPO, ya que este repositorio solo empaqueta los pesos ya entrenados por Tencent. La innovación técnica destacable es la verificación de paridad: el autor comprueba los 649 tensores (643 de la torre y 6 del proyector) contra el modelo padre fijado mediante `torch.equal`, y compara las salidas forward con la referencia `hy_v4_vl` de Transformers. El script de exportación lee por rangos los tensores `vit.*` del padre y escribe los tensores BF16 originales.

## Capacidades

- Extracción de características visuales a partir de imágenes, devolviendo tokens de torre (1536-d), tokens fusionados (6144-d) y tokens proyectados (6144-d).
- Codificación de imágenes a resolución configurable; a 512 px produce 1024 tokens de torre.
- Integración con `AutoModel.from_pretrained(..., trust_remote_code=True)` mediante el archivo `modeling_hy4.py`.
- Uso como componente visual en arquitecturas multimodales propias que necesiten un codificador de imagen compatible con el espacio latente de Hy4.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso por sí mismo.
- No tiene capacidades multilingües ni de audio.

## Casos de uso

- Extracción de embeddings visuales para sistemas de búsqueda y recuperación de imágenes: el modelo produce 256 tokens proyectados de 6144-d que pueden indexarse en bases vectoriales para búsqueda semántica.
- Componente visual en pipelines multimodales propios: al aislar la torre y el proyector de Hy4, un equipo puede conectar un decodificador de lenguaje propio al espacio latente de 6144-d sin cargar el modelo completo.
- Clasificación y etiquetado de imágenes por transferencia: los tokens fusionados de 6144-d sirven como entrada a cabezas de clasificación ligeras entrenadas sobre características congeladas.
- Preprocesado en sistemas de visión para robótica o conducción: la codificación de imágenes a 512 px en 1024 tokens permite alimentar módulos de percepción con representaciones compactas.
- Investigación en alineación de espacios latentes: la paridad verificada con el modelo padre permite estudiar cómo se comporta la torre visual de Hy4 de forma aislada frente a la referencia completa.
- Prototipado rápido de aplicaciones de visión sin infraestructura para el modelo multimodal completo: al pesar 2,5 GB en BF16, puede cargarse en una sola GPU consumer para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB solo para pesos, más memoria para activaciones; en la práctica se recomienda al menos 6-8 GB de VRAM para imágenes a 512 px.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100. Cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que es un extractor de características y no un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Vision (este) | 1.235 M | 512 px, 1024 tokens de torre | Extraccion de caracteristicas visuales | Tencent Hy License 1.0 | Hugging Face |
| CLIP ViT-L/14 | ~428 M (vision) | 224 px | Extraccion de caracteristicas imagen-texto | MIT | Hugging Face, ampliamente disponible |
| SigLIP ViT-SO400M | ~878 M | 384 px | Extraccion de caracteristicas imagen-texto | Apache 2.0 | Hugging Face |
| DINOv2 ViT-L/14 | ~300 M | 518 px | Extraccion de caracteristicas visuales auto-supervisadas | Apache 2.0 | Hugging Face |

La comparación es aproximada: Hy4-Vision es una torre visual sin cabecera de texto, por lo que no compite directamente con CLIP o SigLIP en tareas imagen-texto, sino como codificador visual puro. Su ventaja es la compatibilidad con el espacio latente de Hy4; su desventaja es la licencia restrictiva y la falta de benchmarks publicados.

## Limitaciones y advertencias

- Licencia Tencent Hy License 1.0: la sección 10 añade términos específicos para grandes empresas de Model-as-a-Service, lo que puede restringir el uso comercial a escala. Revisar el archivo LICENSE antes de producción.
- El código es MIT, pero los pesos están sujetos a la licencia Tencent Hy; la atribución se detalla en NOTICE.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes.
- No se han publicado benchmarks de rendimiento; no hay evidencia pública de calidad frente a alternativas como CLIP o DINOv2.
- Riesgo de sesgos heredados del entrenamiento original de Hy4, no documentados en este repositorio.
- Solo se ha verificado la paridad numérica con el modelo padre; no se documentan evaluaciones downstream.
- El repositorio tiene muy pocas descargas (100) y cero likes, por lo que la validación comunitaria es mínima.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar `modeling_hy4.py` antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/immanuelpeter/Hy4-Vision
- Modelo base Tencent Hy4: https://huggingface.co/tencent/Hy4
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/hy4.py
- Script de exportación: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/hy4.py
- Referencia `hy_v4_vl` en Transformers: https://github.com/huggingface/transformers/commit/1031277cef60200fda98628e9adc8fb15f0e1549
