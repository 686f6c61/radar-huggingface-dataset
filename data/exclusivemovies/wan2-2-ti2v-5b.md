# ExclusiveMovies/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo generativo de vídeo de la familia Wan2.2 desarrollado por Wan-AI y publicado en Hugging Face bajo el espacio ExclusiveMovies/Wan2.2-TI2V-5B. Se trata de un modelo de difusión de 5.000 millones de parámetros que soporta generación de vídeo a partir de texto (text-to-video) y a partir de imagen (image-to-video) en una única arquitectura híbrida TI2V.

Su relevancia radica en que combina una resolución de 720P a 24 fps con la capacidad de ejecutarse en una única GPU de consumo como la RTX 4090. Esto es posible gracias al VAE propietario de Wan2.2, que aplica una tasa de compresión de 16×16×4 y reduce drásticamente los requisitos de memoria frente a los modelos tradicionales de difusión de vídeo.

La ficha se basa en la información pública de la model card y en los metadatos del repositorio; no se dispone de datos detallados de benchmarks ni de resultados comparativos medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video con VAE de alta compresion (16x16x4) |
| Parametros totales | 5B |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de difusión de vídeo con un VAE propietario de Wan2.2 que alcanza una tasa de compresión de 16×16×4, lo que permite reducir el espacio latente y mantener la calidad a 720P y 24 fps. Es una arquitectura híbrida TI2V: un mismo modelo atiende tanto la generación texto-vídeo como imagen-vídeo, a diferencia de otras variantes de la familia Wan2.2 (T2V-A14B e I2V-A14B) que son MoE y se especializan en una sola modalidad.

En cuanto al entrenamiento, la model card indica que Wan2.2 se entrenó con un 65,6 % más de imágenes y un 83,2 % más de vídeos que Wan2.1, con un conjunto de datos curado que incluye etiquetas detalladas de iluminación, composición, contraste y tono de color para control estético. No se proporcionan datos sobre el número exacto de tokens, la etapa de RLHF/DPO ni el proceso de alineación. La model card menciona integraciones con Diffusers, ComfyUI y código de inferencia multi-GPU.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 720P y 24 fps.
- Generación de vídeo a partir de una imagen (image-to-video) en el mismo modelo.
- Control de estética cinematográfica (iluminación, composición, contraste, paleta) mediante datos etiquetados.
- Generación de movimientos complejos y generalización semántica mejorada respecto a Wan2.1.
- Soporte multilingüe limitado a inglés y chino.
- Integración con Diffusers y ComfyUI.
- No se indica soporte de tool calling, agentes ni modo de razonamiento.
- No se documentan capacidades de audio, visión de entrada ni salida de texto.

## Casos de uso

- Producción rápida de clips publicitarios: el modelo genera piezas de 720P a 24 fps en una sola GPU de consumo, lo que permite iterar sobre variantes creativas sin depender de infraestructura de centros de datos.
- Generación de vídeo a partir de imagen para e-commerce: con la entrada de una foto de producto, se generan animaciones breves para fichas de producto o anuncios, aprovechando la modalidad image-to-video del mismo modelo.
- Creación de storyboards y previsualizaciones: los estudios pueden generar borradores de escenas con control estético (luz, color, composición) antes del rodaje o de la producción 3D.
- Prototipado en investigación académica: el modelo se distribuye con licencia Apache 2.0 y 5B parámetros, lo que facilita experimentos reproducibles en entornos universitarios con una RTX 4090.
- Generación de material para redes sociales: el formato 720P@24fps encaja con la resolución y frecuencia habituales de plataformas de vídeo corto, y el acento en movimiento complejo permite animar escenas con acciones.
- Integración en pipelines con Diffusers y ComfyUI: los desarrolladores pueden insertar el modelo en flujos de post-procesado o de composición para generar transiciones, fondos animados o material de archivo.
- Edición y animación de ilustraciones: dado un frame dibujado, el modo image-to-video permite animar ilustraciones estáticas para proyectos editoriales o educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 34,2 GB, lo que da una referencia del espacio de almacenamiento necesario para los pesos en safetensors.
- La model card afirma que el modelo puede ejecutarse en una única GPU de consumo como la RTX 4090; no se detalla la VRAM exacta.
- No se especifican requisitos de VRAM para cuantizaciones ni para ejecución en otras GPU (A100, H100, etc.).
- La inferencia multi-GPU está soportada en el código oficial de la familia Wan2.2.
- Opciones de despliegue conocidas a partir de la model card: código de inferencia oficial, Diffusers y ComfyUI.
- No se han publicado cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion video | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | no disponible | 720P a 24 fps | apache-2.0 | Hugging Face / ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | no disponible | 480P y 720P | apache-2.0 | Hugging Face / ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | no disponible | 480P y 720P | apache-2.0 | Hugging Face / ModelScope |

Dentro de la propia familia Wan2.2, la TI2V-5B es la variante híbrida de menor tamaño, mientras que la A14B son modelos MoE especializados en una sola modalidad y con mayor capacidad total. No se dispone de datos suficientes para comparar con modelos abiertos de otras familias.

## Limitaciones y advertencias

- Idiomas soportados documentados únicamente en inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación visual inherente a los modelos generativos de vídeo; la model card no detalla mecanismos de mitigación.
- La model card no documenta sesgos conocidos del entrenamiento.
- No se informa sobre número de tokens de entrenamiento, proceso de RLHF/DPO ni composición del dataset, lo que limita la auditabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el propietario debe verificar el cumplimiento de la licencia de los pesos del VAE de Wan2.2, que es un componente propietario del modelo.
- No hay datos publicados de benchmarks, latencia o throughput, por lo que no se puede estimar el rendimiento de forma independiente.
- La resolución máxima documentada es 720P a 24 fps; no se garantiza soporte para otras resoluciones o frecuencias.
- El repositorio tiene 39 descargas y 0 likes; es una réplica comunitaria del modelo original de Wan-AI, por lo que conviene verificar la integridad de los pesos frente al repositorio oficial.

## Enlaces

- [Hugging Face: ExclusiveMovies/Wan2.2-TI2V-5B](https://huggingface.co/ExclusiveMovies/Wan2.2-TI2V-5B)
- [GitHub oficial de Wan2.2](https://github.com/Wan-Video/Wan2.2)
- [Hugging Face de Wan-AI](https://huggingface.co/Wan-AI/)
- [ModelScope de Wan-AI](https://modelscope.cn/organization/Wan-AI)
- [Technical Report (arXiv:2503.20314)](https://arxiv.org/abs/2503.20314)
- [Blog de Wan](https://wan.video/welcome)
- [Web de Wan](https://wan.video)
- [Discord de Wan](https://discord.gg/AKNgpMK4Yj)
- [Wan2.2-TI2V-5B en Hugging Face (repositorio oficial)](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- [Wan2.2-TI2V-5B en ModelScope](https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B)
