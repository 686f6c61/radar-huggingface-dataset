# libadi/Alchemy3D

## Resumen

Alchemy3D es un modelo fundacional de edición de activos 3D desarrollado por investigadores de la Universidad de Hong Kong, el Shenzhen Loop Area Institute, el Shanghai Innovation Institute y la Universidad Sun Yat-Sen. Recibe como entrada una malla 3D existente (por ejemplo en formato `.glb`) y una imagen de referencia objetivo, y genera una edición del activo preservando su identidad y estructura. El modelo se publica bajo licencia Apache 2.0.

El modelo cubre cinco tipos de edición: adición, eliminación, reemplazo, apariencia local/global y animación. Se entrena con Alchemy3D-1M, un conjunto de 1,25 millones de activos únicos y 1,38 millones de pares de edición distribuidos en 7 tipos de edición, y se construye sobre los latentes estructurados de TRELLIS.2.

Es relevante porque propone una alternativa abierta frente a los pipelines propietarios de generación y edición 3D: el checkpoint principal se acompaña de variantes Turbo (destilada en pasos), Instruct (edición por lenguaje natural) y Segment (segmentación de partes desde mapas 2D multivista), todos impulsados por difusión y con pesos en Hugging Face y ModelScope. El repositorio pesa 62 GB, lo que sugiere un modelo de gran tamaño con múltiples componentes de difusión, aunque no se detallan recuentos de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion sobre latentes estructurados de TRELLIS.2 (image-to-3D) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica directamente; entrada compuesta por malla fuente + imagen de referencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal imagen/malla; la variante Instruct trabaja con texto en lenguaje natural pero no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 62 GB; la salida se exporta a `.glb`) |

## Arquitectura y entrenamiento

Alchemy3D es un modelo de difusión condicionada por imagen que opera sobre latentes estructurados derivados de TRELLIS.2, lo que permite representar la geometría y la apariencia del activo editado y reconstruir posteriormente una malla con textura. El pipeline oficial (`alchemy3d.pipelines.Pipeline`) ejecuta la edición y devuelve vértices, caras, atributos, coordenadas y layout, que se convierten a GLB mediante `o_voxel.postprocess.to_glb` con parámetros como `decimation_target`, `texture_size` (hasta 4096) y remezclado (`remesh=True`).

El entrenamiento se realizó sobre Alchemy3D-1M, con 1,25 millones de activos únicos y 1,38 millones de pares de edición repartidos en 7 tipos de edición. La model card menciona la edición de adición, eliminación, reemplazo, apariencia local/global y animación. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Se publica una variante Turbo destilada en pasos para inferencia más rápida y una variante Instruct que sustituye la imagen de referencia por instrucciones en lenguaje natural.

## Capacidades

- Edición de mallas 3D existentes a partir de una imagen de referencia objetivo, preservando identidad y estructura.
- Adición de elementos nuevos al activo fuente.
- Eliminación de elementos existentes del activo.
- Reemplazo de partes del activo.
- Edición de apariencia local y global (colores, materiales, texturas).
- Animación del activo editado.
- Variante Instruct: edición instruida mediante texto en lenguaje natural en lugar de imagen de referencia.
- Variante Segment: segmentación de partes 3D a partir de entre 1 y 8 mapas de segmentación 2D multivista.
- Variante Turbo: inferencia acelerada mediante destilación en pasos.
- Exportación del resultado a formato `.glb` con remezcla y decimación configurables.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a este tipo de modelo generativo 3D).

## Casos de uso

- **Prototipado de assets para videojuegos**: a partir de una malla base y una imagen de concepto, generar variantes de un activo (adición de accesorios, reemplazo de partes) sin remodelar desde cero, exportando directamente a `.glb` listo para importar en el motor.
- **Personalización de catálogo en comercio electrónico**: editar sillones, zapatillas o productos de mobiliario cambiando apariencia global o local (colores, materiales) y manteniendo la geometría, para generar variantes de SKU desde un único asset.
- **Edición de activos para AR/realidad aumentada**: eliminar elementos no deseados y ajustar la apariencia de mallas exportadas a GLB con decimación configurable, adecuadas para cargas ligeras en móvil.
- **Flujos de trabajo de diseño 3D asistido**: los artistas introducen una malla y una imagen de referencia para explorar variantes con la variante Instruct, reduciendo el número de iteraciones manuales en Blender/Maya antes de la exportación final.
- **Animación rápida de props**: la capacidad de animación del modelo permite obtener versiones animadas de un activo sin un rigging manual completo, útil para prototipos y escenas de fondo.
- **Segmentación de partes para pipelines de edición selectiva**: la variante Alchemy3D-Segment permite obtener partes 3D a partir de mapas de segmentación 2D multivista, habilitando ediciones quirúrgicas por pieza.
- **Generación de conjuntos de datos sintéticos**: dado un activo semilla, producir pares editados automáticamente para aumentar datasets de entrenamiento en visión 3D, aprovechando la escala de Alchemy3D-1M.
- **Investigación en edición 3D**: uso de GEdit3D-Bench y del código de evaluación de edit3dstudio para comparar métodos de edición de activos 3D bajo una configuración reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB como mínimo práctico según la model card.
- GPU recomendadas: NVIDIA con al menos 24 GB de VRAM (por ejemplo RTX 3090, RTX 4090, A5000, A6000, A100, H100). No se detallan configuraciones específicas más allá del mínimo.
- GPU de consumo: el modelo cabe en GPUs de consumo de gama alta con 24 GB (RTX 3090, RTX 4090), según el requisito declarado por el autor; no se garantiza en GPUs con menos VRAM.
- Opciones de despliegue: el paquete oficial `alchemy3d` (pipelines `Pipeline.from_pretrained("libadi/Alchemy3D")`) con `pipe.cuda()` y dependencias `o_voxel`. No se indican soportes para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo generativo 3D de difusión).
- Repositorio de pesos: 62 GB, lo que implica espacio en disco considerable más allá de la VRAM.
- Latencia y throughput: no disponibles. La variante Turbo está destilada en pasos para reducir el número de pasos de muestreo, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Alchemy3D (principal) | Edicion de activos 3D | no disponible | malla fuente + imagen | Apache 2.0 | Hugging Face, ModelScope | 62 GB de repo |
| Alchemy3D-Turbo | Edicion de activos 3D | no disponible | malla fuente + imagen | Apache 2.0 | Hugging Face, ModelScope | Variante destilada en pasos |
| Alchemy3D-Instruct | Edicion de activos 3D | no disponible | malla fuente + texto | Apache 2.0 | Hugging Face, ModelScope | Edicion por lenguaje natural |
| Alchemy3D-Segment | Segmentacion 3D | no disponible | 1-8 mapas 2D multivista | Apache 2.0 | Hugging Face, ModelScope | Segmentacion de partes |

No se dispone de datos comparativos de rendimiento frente a otros modelos de edicion 3D en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, tasas de alucinacion estructural ni estudios de robustez geométrica.
- El modelo requiere una malla fuente y una imagen de referencia; no se especifican límites de tamaño de malla, número de polígonos ni resolución de imagen de entrada.
- La calidad del resultado depende de la alineación entre la malla fuente y la imagen objetivo; no se documentan mecanismos de control para desalineaciones.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución; no se indican restricciones adicionales.
- Requisito práctico de ~24 GB de VRAM; el despliegue en entornos con menor memoria no está soportado oficialmente.
- El repositorio de pesos ocupa 62 GB, lo que puede dificultar la descarga y el almacenamiento en entornos de investigación con recursos limitados.
- No hay cuantizaciones publicadas (GGUF, int8, int4), por lo que no se conocen opciones para reducir el consumo de memoria.
- No se documentan idiomas soportados para la variante Instruct.
- Los datos de benchmarks y de comparación con alternativas no están disponibles en la informacion proporcionada, por lo que no es posible validar afirmaciones comparativas de rendimiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/libadi/Alchemy3D
- Project page: https://libd1.github.io/Alchemy3D-Project/
- Paper (arXiv): https://arxiv.org/abs/2609.34271
- Paper (PDF): https://arxiv.org/pdf/2609.34271
- Codigo en GitHub: https://github.com/libd1/Alchemy3D
- Evaluacion (edit3dstudio): https://github.com/libd1/edit3dstudio
- Dataset Alchemy3D-1M: https://huggingface.co/datasets/libadi/Alchemy3D-1M
- Benchmark GEdit3D-Bench: https://huggingface.co/datasets/libadi/GEdit3D-Bench
- ModelScope del modelo: https://modelscope.cn/models/libd55/Alchemy3D
- Variante Turbo en Hugging Face: https://huggingface.co/libadi/Alchemy3D-Turbo
- Variante Instruct en Hugging Face: https://huggingface.co/libadi/Alchemy3D-Instruct
- Variante Segment en Hugging Face: https://huggingface.co/libadi/Alchemy3D-Segment
- ModelScope de Turbo: https://modelscope.cn/models/libd55/Alchemy3D-Turbo
- ModelScope de Instruct: https://modelscope.cn/models/libd55/Alchemy3D-Instruct
- ModelScope de Segment: https://modelscope.cn/models/libd55/Alchemy3D-Segment
- TRELLIS.2 (base de los latentes estructurados): https://github.com/microsoft/TRELLIS.2
