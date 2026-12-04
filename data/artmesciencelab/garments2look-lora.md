# ArtmeScienceLab/Garments2Look-LoRA

## Resumen

Garments2Look-LoRA es un adaptador LoRA para modelos de difusion orientado a virtual try-on y edicion de imagen en el dominio de la moda. Lo desarrolla ArtmeScienceLab y se publica como un modulo de bajo rango que se aplica sobre modelos base de la familia Qwen-Image (Qwen-Image-2.1 y Qwen-Image-Edit-2509), con referencia adicional a flux-3-image-klein-base. El adaptador transforma una imagen de prenda (garment) en una representacion de "look" completo sobre una persona, resolviendo el problema de composicion realista de ropa en cuerpos y poses arbitrarias sin reentrenar el modelo base.

El modelo se distribuye en formato diffusers (pesos LoRA) con un tamano de repositorio de 1,6 GB, lo que sugiere un adaptador de rango moderado o un conjunto de modulos por capas. Esta etiquetado como pipeline image-to-image y soporta tareas de inpainting y edicion de imagen. Su relevancia actual radica en que el virtual try-on comercial exige fidelidad de textura, coherencia de iluminacion y preservacion de la identidad del sujeto, y los LoRA especializados permiten obtener ese comportamiento sobre backbones generativos ya desplegados, sin coste de fine-tuning completo.

El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, y la licencia es de tipo mixto con seccion propia. El modelo declara soporte unicamente en ingles y cuenta con 326 descargas y 6 likes en el momento de la ficha, lo que lo situa como un recurso de nicho en fase temprana de adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion Qwen-Image; pipeline image-to-image |
| Parametros totales | no disponible (adaptador LoRA; el backbone subyacente no se especifica en parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto textual de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | mixta, con seccion de licencia propia (license: other / mixed-see-license-section) |
| Formato de pesos | diffusers (pesos LoRA); tamano de repo 1,6 GB |

## Arquitectura y entrenamiento

Garments2Look-LoRA es un adaptador de bajo rango (LoRA) que se inyecta en las capas de atencion y proyeccion de un modelo de difusion base de la familia Qwen-Image. El pipeline declarado es image-to-image, con soporte de inpainting y edicion, lo que encaja con el flujo tipico de virtual try-on: se enmascara la region del cuerpo o de la prenda y se condiciona la generacion con la imagen de la prenda de referencia. El backbone principal referenciado es Qwen-Image-2.1, con Qwen-Image-Edit-2509 como variante de edicion y flux-3-image-klein-base como base alternativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencias humanas. Tampoco se detalla si el adaptador emplea decodificacion especulativa, atencion lineal u otras innovaciones de inferencia. La informacion disponible se limita a metadatos de Hugging Face y a la referencia arXiv asociada (arxiv:2603.14153), sin que se hayan podido verificar los detalles de entrenamiento en la informacion proporcionada.

## Capacidades

- Generacion y edicion de imagen condicionada por una prenda de referencia (virtual try-on).
- Inpainting sobre regiones enmascaradas para sustituir o componer ropa.
- Edicion image-to-image sobre imagenes existentes.
- Composicion de "looks" completos a partir de una prenda y un sujeto.
- Preservacion de la identidad del sujeto y de la pose (segun el flujo de inpainting del pipeline).
- Soporte de idioma: unicamente ingles en las instrucciones o metadatos declarados.
- No se documenta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No se documenta vision, audio ni modo thinking; es un modelo puramente generativo de imagen.

## Casos de uso

- Probador virtual en e-commerce: el adaptador compone la prenda del catalogo sobre el cuerpo del cliente usando inpainting sobre la region del torso y las piernas, lo que reduce devoluciones al mostrar el ajuste real de la talla.
- Generacion de catalogos de moda: a partir de una foto de prenda se generan looks completos sobre modelos sinteticos con iluminacion coherente, acelerando la produccion de material grafico.
- Previsualizacion de outfits en apps de estilismo: el usuario sube una prenda y el modelo la integra en su propia imagen para evaluar combinaciones antes de comprar.
- Edicion de fotografia de producto: sustitucion de la prenda en una sesion fotografica existente sin repetir el shooting, manteniendo la pose y el encuadre originales.
- Prototipado de diseno: los disenadores aplican una prenda nueva sobre un maniqui o modelo base para validar caida y color antes de fabricar la muestra.
- Marketing personalizado: generacion de variantes de un mismo look sobre distintos sujetos para campanas segmentadas, partiendo de una unica prenda de referencia.
- Investigacion en generacion condicionada: banco de pruebas para estudiar la fidelidad de texturas y la coherencia de iluminacion en adaptadores LoRA sobre backbones Qwen-Image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un LoRA sobre Qwen-Image, el requisito dominante es el del backbone base, no el del adaptador (1,6 GB de pesos).
- GPU recomendadas: no disponibles en la informacion proporcionada; dependeran del backbone Qwen-Image-2.1 o Qwen-Image-Edit-2509 sobre el que se aplique.
- Ajuste en GPU de consumo: no confirmado; el adaptador en si es ligero, pero la inferencia del modelo base de difusion condiciona el requisito de VRAM.
- Opciones de despliegue: diffusers (libreria declarada), con posibilidad de integrarse en pipelines de image-to-image e inpainting.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Garments2Look-LoRA | LoRA de virtual try-on | Qwen-Image-2.1 / Qwen-Image-Edit-2509 | Imagen de prenda + imagen de sujeto | Mixta (gated) | Hugging Face, acceso restringido |
| LoRA genericos de virtual try-on sobre SDXL | LoRA | Stable Diffusion XL | Imagen + mascara | Variable (a menudo abierta) | Amplia en Hugging Face y Civitai |
| Adaptadores de edicion sobre Flux | LoRA / fine-tune | Flux | Imagen + instruccion | Variable | Hugging Face, algunos gated |

No se dispone de datos de rendimiento comparativo verificables en la informacion proporcionada; la comparativa se limita a tipo de adaptador, backbone y condiciones de licencia y acceso.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar la automatizacion en pipelines de CI/CD.
- Licencia mixta con seccion propia: es imprescindible revisar los terminos antes de cualquier uso comercial; no se garantiza permiso de uso comercial por defecto.
- Idioma declarado unicamente en ingles; las instrucciones o prompts en castellano pueden degradar la calidad.
- Riesgo de alucinacion visual: el modelo puede generar texturas de tela, pliegues o logotipos inexistentes en la prenda de referencia.
- Fidelidad de identidad no garantizada: en inpainting sobre cuerpos reales puede alterar rasgos del sujeto si la mascara no es precisa.
- Dependencia del backbone: el rendimiento final depende de Qwen-Image-2.1 o Qwen-Image-Edit-2509, cuyos requisitos de VRAM y licencia se suman a los del adaptador.
- Sin datos publicos de benchmarks ni de composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos demograficos en la generacion de cuerpos y tallas.
- Posibles sesgos en la representacion de cuerpos, tonos de piel y tipos de prenda, no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ArtmeScienceLab/Garments2Look-LoRA
- Referencia arXiv: arxiv:2603.14153 (segun metadatos del repositorio)
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Modelo base alternativo flux-3-image-klein-base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Libreria diffusers: https://github.com/huggingface/diffusers
