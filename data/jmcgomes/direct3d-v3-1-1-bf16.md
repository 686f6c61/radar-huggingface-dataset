# jmcgomes/Direct3D-V3-1.1-bf16

## Resumen

Direct3D-V3-1.1-bf16 es una conversión no oficial a bfloat16 de la etapa 1024 del modelo Direct3D-V3-1.1, publicado originalmente por wushuang98. Se trata de un modelo de generación de malla 3D a partir de una imagen (pipeline `image-to-3d`), es decir, reconstruye geometría tridimensional desde una única fotografía. La conversión la firma el usuario jmcgomes y reproduce bit a bit el resultado de castear los pesos originales en float32 a bfloat16, el dtype de inferencia del checkpoint original, reduciendo el tamaño del repositorio de 6,1 GB a 3,0 GB.

El modelo hereda la arquitectura y el entrenamiento del proyecto Direct3D-V3 (DreamTechAI), aunque esta ficha solo puede documentar lo que aparece en la información disponible: no hay datos públicos en la model card sobre número de parámetros, longitud de contexto, dataset de entrenamiento ni benchmarks. Es relevante para desarrolladores que necesiten desplegar reconstrucción 3D desde imagen en entornos con VRAM limitada, ya que la versión bf16 mantiene la fidelidad numérica del original con la mitad de huella de memoria. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline image-to-3d; codificador de imagen DINOv3 ViT-H/16-plus según `model_index.json`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (conversión desde float32); no se documentan otras |
| Idiomas soportados | no disponible (modelo de imagen a 3D, sin componente textual documentado) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,0 GB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original en la documentación proporcionada. La model card indica que se trata de un pipeline de imagen a 3D con etapas diferenciadas (512, 1024 y 1536), de las cuales esta conversión incluye únicamente la etapa 1024. El `model_index.json` del repositorio apunta el codificador de imagen a una copia en bfloat16 de `facebook/dinov3-vith16plus-pretrain-lvd1689m`, un ViT-H/16-plus preentrenado por Meta, lo que sugiere que la extracción de características visuales se apoya en DINOv3.

La conversión a bfloat16 es numéricamente equivalente a aplicar el cast sobre los pesos float32 originales, por lo que no introduce degradación respecto al checkpoint de referencia. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO, dado que el modelo no es de lenguaje.

## Capacidades

- Reconstrucción 3D a partir de una imagen: genera una representación de malla 3D desde una entrada visual (pipeline `image-to-3d`).
- Etapa 1024 del pipeline Direct3D-V3: produce la malla en la resolución correspondiente a esa etapa; las etapas 512 y 1536 no están incluidas en este repositorio.
- Codificación de imagen mediante DINOv3 ViT-H/16-plus en bfloat16.
- Inferencia en bfloat16 nativo, con la misma precisión efectiva que el checkpoint float32 original.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Reconstrucción de objetos para comercio electrónico: a partir de una fotografía de producto se genera una malla 3D utilizable en visores web o configuradores, aprovechando que la etapa 1024 ofrece un equilibrio entre detalle geométrico y coste de inferencia.
- Prototipado en diseño industrial: convertir bocetos o renders 2D en mallas preliminares para iterar sobre formas antes de pasar a CAD, con la ventaja de que el modelo bf16 cabe en GPUs de gama alta de consumo.
- Activos para videojuegos y realidad aumentada: generar props 3D a partir de referencias fotográficas para pipelines de contenido, usando la licencia MIT para integrar el modelo en herramientas internas.
- Digitalización de patrimonio o inventario físico: capturar objetos con una sola imagen y obtener geometría aproximada cuando no es viable un escaneo completo.
- Investigación en visión 3D: usar la etapa 1024 como componente de un pipeline mayor (por ejemplo, combinándola con las etapas 512 y 1536 del modelo original) para estudiar reconstrucción monocular.
- Despliegue en entornos con VRAM limitada: la reducción de 6,1 GB a 3,0 GB permite cargar el modelo en GPUs donde la versión float32 no cabría, manteniendo resultados idénticos bit a bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB solo para los pesos en bfloat16, más el codificador DINOv3 ViT-H/16-plus y las activaciones intermedias; el total real no está documentado.
- GPU recomendadas: no disponible en la documentación; por tamaño de pesos, cabe en GPUs consumer con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 8 GB o más de VRAM, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: no se documentan; al usar safetensors y un `model_index.json` con estructura de pipeline, es compatible con frameworks de difusión/3D que lean ese formato (por ejemplo, diffusers), pero no se especifica en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jmcgomes/Direct3D-V3-1.1-bf16 | no disponible | no disponible | no disponible | MIT | Hugging Face (0 descargas, 0 likes) |
| wushuang98/Direct3D-V3-1.1 (original) | no disponible | no disponible | no disponible | MIT | Hugging Face (float32, 6,1 GB, incluye etapas 512/1024/1536) |
| Otras alternativas de image-to-3d | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el checkpoint original: misma arquitectura y mismos resultados numéricos, pero la versión bf16 ocupa la mitad (3,0 GB frente a 6,1 GB) y solo incluye la etapa 1024.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada por el autor original (wushuang98) ni por DreamTechAI; su validez depende de la corrección del proceso de casteo.
- Solo incluye la etapa 1024: las etapas 512 y 1536 no están en el repositorio, por lo que no se puede ejecutar el pipeline completo con este checkpoint.
- Dependencia de un codificador privado: `model_index.json` apunta a una copia en bfloat16 de `facebook/dinov3-vith16plus-pretrain-lvd1689m` marcada como privada; si no se tiene acceso, hay que sustituirla por el modelo original, lo que puede romper la reproducibilidad bit a bit.
- Sin datos de entrenamiento ni benchmarks: no hay información pública sobre sesgos, calidad geométrica ni comparativas cuantitativas.
- Licencia MIT: permite uso comercial, pero conviene revisar también las condiciones del modelo base y del codificador DINOv3, que pueden tener términos propios.
- Riesgo de alucinación geométrica: como todo modelo generativo de imagen a 3D, puede producir geometría plausible pero incorrecta en zonas ocluidas de la imagen de entrada.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jmcgomes/Direct3D-V3-1.1-bf16
- Modelo base: https://huggingface.co/wushuang98/Direct3D-V3-1.1
- Repositorio del proyecto original: https://github.com/DreamTechAI/Direct3D-V3
- Codificador de imagen referenciado: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
