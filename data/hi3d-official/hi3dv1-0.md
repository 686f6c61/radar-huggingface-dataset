# hi3d-official/Hi3Dv1.0

## Resumen

Hi3D v1.0 es un modelo de refinamiento de geometría 3D de alta resolución desarrollado por hi3d-official, construido sobre la arquitectura de representación y refinamiento Sparc3D. El modelo toma como entrada una malla gruesa (coarse mesh) junto con una imagen de referencia del mismo objeto y la refina progresivamente hasta alcanzar una resolución efectiva de extracción de malla de 1536³. No se trata de un modelo de lenguaje ni de un transformer autoregresivo de texto, sino de un sistema de generación y refinamiento geométrico basado en latentes dispersos (sparse latents) y un VAE disperso con auto-poda (self-pruning).

El modelo resuelve el problema de la reconstrucción 3D de alta fidelidad a partir de imágenes, un área donde los métodos previos tienden a perder detalle en estructuras locales finas (relieves, molduras arquitectónicas, dientes, ranuras concéntricas) o a producir geometría ruidosa en vistas ocultas. Hi3D v1.0 aborda esto mediante un esquema de refinamiento multi-pase que re-voxeliza la malla extraída en cada etapa para proporcionar soporte disperso a la siguiente pasada, condicionando el flujo disperso con características de imagen.

El lanzamiento es relevante porque ofrece un pipeline completo de inferencia (con código en GitHub) y artefactos de modelo en Hugging Face, aunque el código de entrenamiento y el arnés de evaluación del paper no se incluyen. El informe técnico describe entrenamiento sobre aproximadamente dos millones de activos 3D curados. El modelo está disponible en inglés y chino, con una licencia propia (Hi3D Open License Agreement 1.0) que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Refinamiento 3D basado en Sparc3D: muestreo de latentes dispersos, VAE disperso con auto-poda y extracción de malla; transformadores `transformer_512` y `transformer_1024` por pase |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | hi3d-open-license-agreement-1.0 (license: other) |
| Formato de pesos | safetensors |
| Resolucion de extraccion | 512³ (1 pase), 1024³ (2 pases), 1536³ (3 pases) |
| Rejilla estructural nominal | 64³ / 128³ / 192³ segun pase |
| Tamano del repo | 7.7 GB |
| Hardware medido | NVIDIA H20 de 96 GB, CUDA 12.4, PyTorch 2.5.0+cu124 |
| Requisito de GPU | NVIDIA con compute capability 8.0 o superior; sin ruta de inferencia en CPU |

## Arquitectura y entrenamiento

Hi3D v1.0 se apoya en la representación Sparc3D. El pipeline parte de una malla gruesa y una imagen de referencia; las características de imagen condicionan un flujo disperso sobre coordenadas derivadas de la geometría gruesa. A continuación, un VAE disperso con auto-poda decodifica los latentes y se extrae una malla. La malla resultante se re-voxeliza para proporcionar el soporte disperso de la siguiente pasada, en un esquema iterativo de refinamiento.

El refinamiento se organiza en tres pases con rejillas estructurales nominales de 64³, 128³ y 192³, y rejillas de extracción dispersa de 512³, 1024³ y 1536³ respectivamente. El primer pase usa `transformer_512`; el segundo y el tercero usan `transformer_1024`. Una petición a 512³ ejecuta un solo pase, 1024³ ejecuta dos y 1536³ ejecuta los tres. La model card aclara que estas etiquetas describen rejillas nominales de coordenadas dispersas y extracción, no un tensor latente denso de 1536³ ni un número fijo de triángulos.

El informe técnico del proyecto indica entrenamiento sobre aproximadamente dos millones de activos 3D curados. No se documentan en la información disponible detalles sobre composición del dataset, uso de RLHF/DPO (no aplica a este tipo de modelo) ni innovaciones adicionales como decodificación especulativa. El paquete Python y la API pública conservan los nombres `sparc3d` y `Sparc3DPipeline` por compatibilidad. El código de inferencia está en GitHub; el código de entrenamiento y el arnés de evaluación del paper no se incluyen.

## Capacidades

- Refinamiento de geometría 3D de alta resolución a partir de una malla gruesa y una imagen de referencia del mismo objeto.
- Generación de malla con extracción a resoluciones efectivas de 512³, 1024³ y 1536³ mediante uno, dos o tres pases.
- Reconstrucción de detalle geométrico local fino: relieves por capas, molduras arquitectónicas, bordes curvos, escamas, dientes y ranuras concéntricas.
- Completado plausible de vistas ocultas (no reconstrucción exacta de superficies no observadas).
- Condicionamiento por características de imagen sobre flujo disperso.
- VAE disperso con auto-poda para decodificación eficiente de latentes.
- Soporte de idiomas en y zh en la documentación y etiquetas del modelo.
- No es un modelo de texto: no soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No se documentan capacidades de texturizado: los ejemplos de la model card muestran geometría sombreada y normales de superficie coloreadas, y aclaran que el color no representa texturas generadas.

## Casos de uso

- Reconstrucción de patrimonio y arquitectura: a partir de una foto de referencia y una malla gruesa escaneada, el modelo refina molduras, relieves y bordes curvos hasta 1536³, adecuado para documentación de detalle arquitectónico donde la fidelidad local es crítica.
- Diseño de producto y prototipado: refinar mallas base de vehículos, bolsos o muebles con una imagen de referencia para obtener geometría con detalle de superficies y bordes, útil en iteraciones de diseño conceptual.
- Personajes y figuras para animación o videojuegos: refinar bustos humanoides, robots mecánicos o personajes estilizados, completando vistas ocultas de forma plausible para generar mallas cerradas listas para retopología posterior.
- Escaneo 3D de bajo coste: elevar la calidad de mallas obtenidas con sensores económicos o fotogrametría aproximada, usando una imagen de referencia para recuperar detalle perdido en la captura original.
- Restauración digital de objetos: reconstruir detalle geométrico de piezas dañadas o incompletas a partir de una malla gruesa y una referencia visual, con la cautela de que las zonas ocultas son completados plausibles, no reconstrucciones exactas.
- Investigación en generación 3D: servir como base de comparación y punto de partida para experimentos de refinamiento geométrico, dado que el pipeline de inferencia es público y los artefactos están en Hugging Face, aunque el código de entrenamiento no se distribuye.
- Previsualización de assets en pipelines de contenido: generar mallas de alta resolución para revisión visual antes de un modelado manual definitivo, aprovechando el esquema multi-pase para ajustar el coste computacional (un pase a 512³ frente a tres pases a 1536³).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones visuales cualitativas (detalle geométrico local y comparaciones multi-vista frente a otros métodos) pero no tablas con métricas numéricas como Chamfer distance, F-score u otras. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada: no establecida para tarjetas menores. El stack medido usa una NVIDIA H20 de 96 GB; la model card indica que el pico de memoria y la viabilidad en tarjetas más pequeñas no se han determinado, y que la escalera de 1536³ solo se ha validado en esa GPU.
- GPU recomendadas: NVIDIA con compute capability 8.0 o superior (arquitecturas Ampere o posteriores). El ejemplo validado es H20 de 96 GB.
- Cabe en GPU de consumo: no confirmado. No hay datos de memoria pico para RTX 4090 u otras tarjetas de consumo; no se debe asumir que quepa.
- Sin ruta de inferencia en CPU: el modelo requiere GPU NVIDIA.
- Software: Linux, Python 3.10, CUDA toolkit en el rango 12.0–12.5, PyTorch 2.5.0+cu124, torchvision 0.20.0+cu124, flash-attn 2.7.4.post1 (instalado aparte tras PyTorch, con aislamiento de build desactivado), spconv-cu120 2.3.6 y restricciones de `docker/constraints.txt`.
- Instalación desde fuente: no hay release en PyPI ni wheel precompilada del proyecto; se instala con `pip install -c docker/constraints.txt -e ".[inference]"`.
- Kernels de malla Triton: se compilan en el primer uso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución de extracción | Contexto / condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hi3D v1.0 | Refinamiento 3D sobre Sparc3D | Hasta 1536³ (3 pases) | Imagen de referencia + malla gruesa | Hi3D Open License Agreement 1.0 | Pesos en HF, código de inferencia en GitHub |
| Sparc3D | Representación y refinamiento base | No disponible en la información | Imagen de referencia | No disponible en la información | Demo en HF Spaces |
| Alternativas de image-to-3D (p. ej. modelos de reconstrucción monocular) | Generación 3D desde imagen | No disponible en la información | Imagen única | Varía | Varía |

No se dispone de datos numéricos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se indica como no disponible.

## Limitaciones y advertencias

- Las vistas ocultas se completan de forma plausible, no como reconstrucción exacta de superficies no observadas; no debe usarse para metrología de zonas no visibles.
- Los ejemplos de la model card muestran geometría sombreada y normales de superficie coloreadas; el color no representa texturas generadas, por lo que no se debe esperar texturizado.
- Las etiquetas 512³/1024³/1536³ describen rejillas nominales de coordenadas dispersas y extracción, no un tensor latente denso ni un número fijo de triángulos; interpretar la resolución en esos términos induce a error.
- Solo se ha validado la escalera completa de 1536³ en una NVIDIA H20 de 96 GB; el pico de memoria y la viabilidad en tarjetas menores no están establecidos.
- No hay ruta de inferencia en CPU y se requiere compute capability 8.0 o superior.
- El código de entrenamiento y el arnés de evaluación del paper no se incluyen; solo se distribuyen los artefactos del modelo y el código de inferencia.
- La licencia es propia (Hi3D Open License Agreement 1.0, etiquetada como "other"); es imprescindible revisar sus términos antes de cualquier uso comercial, ya que no es una licencia permisiva estándar.
- Sesgos conocidos: no documentados en la información disponible; al entrenar sobre activos 3D curados, la distribución de objetos y estilos puede estar sesgada hacia las categorías presentes en el dataset.
- Riesgo de alucinación geométrica: el completado de partes no observadas puede generar estructuras inexistentes en el objeto real.
- Idiomas documentados: en y zh; no se garantiza soporte de otros idiomas en documentación o interfaces.
- El proyecto se instala desde fuente y depende de versiones muy concretas de CUDA, PyTorch, flash-attn y spconv; desviarse del stack medido puede romper la compilación de kernels.

## Enlaces

- Hugging Face: https://huggingface.co/hi3d-official/Hi3Dv1.0
- Repositorio GitHub: https://github.com/hi3d-official/Hi3Dv1.0
- Demo en vivo (Sparc3D): https://huggingface.co/spaces/ilcve21/Sparc3D
- Sitio web internacional: http://hi3d.ai/
- Sitio web China: https://www.hi3d.cn/
- Informe técnico (PDF): https://github.com/hi3d-official/Hi3Dv1.0/blob/main/docs/Hi3D_v1.0_Technical_Report.pdf
- Descarga directa del PDF: https://github.com/hi3d-official/Hi3Dv1.0/raw/refs/heads/main/docs/Hi3D_v1.0_Technical_Report.pdf
- Detalles del pipeline: https://github.com/hi3d-official/Hi3Dv1.0/blob/main/docs/pipeline.md
- Licencia: https://huggingface.co/hi3d-official/Hi3Dv1.0/blob/main/LICENSE
- README en chino: https://huggingface.co/hi3d-official/Hi3Dv1.0/blob/main/README.zh-CN.md
- arXiv: 2505.14521
