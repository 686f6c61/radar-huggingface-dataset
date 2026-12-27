# Ambarella/TinyCLIP

## Resumen

TinyCLIP es una familia de modelos compactos de vision y lenguaje que comprime la arquitectura CLIP mediante destilacion de conocimiento, segun el articulo de Wu et al. (2023) "TinyCLIP: CLIP Distillation via Affinity Mimicking and Weight Inheritance". El objetivo es obtener representaciones conjuntas de imagen y texto con un coste computacional y de memoria muy reducido respecto al CLIP original, manteniendo un rendimiento solido en clasificacion zero-shot y recuperacion de imagenes.

El autor del repositorio en Hugging Face es Ambarella, que publica la variante TinyCLIP-ViT8M16 adaptada a sus plataformas de hardware edge (Cooper SDK 3.0.0 y Cooper Foundry 3.0). El modelo se distribuye como dos codificadores separados (imagen y texto) con pesos en formato binario precompilado (.bin) para cada SoC: N1-655, X7, CV7, CV72 y CV75.

Su relevancia actual reside en el despliegue de busqueda multimodal y clasificacion zero-shot en dispositivos de vision por computador con recursos limitados. El repositorio ocupa 0,1 GB y emplea resolucion de entrada de 3x224x224.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP compacto con destilacion (vision encoder ViT8M16 y text encoder) |
| Parametros totales | no disponible (la nomenclatura ViT8M16 sugiere aproximadamente 8 millones en el encoder de imagen; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos .bin activados a 16 bits, segun el sufijo act16 de los ficheros) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | .bin por dispositivo (N1-655, X7, CV7, CV72, CV75) para Cooper SDK; implementacion de referencia en PyTorch |

## Arquitectura y entrenamiento

TinyCLIP comprime CLIP mediante dos tecnicas principales descritas en el paper: affinity mimicking, que destila las relaciones de similitud de la matriz de afinidades del profesor CLIP hacia el estudiante compacto, y weight inheritance, que transfiere pesos del modelo profesor al estudiante para acelerar la convergencia. De esta forma se reduce drasticamente el numero de parametros y la carga computacional sin perder calidad en los embeddings.

En este repositorio la variante concreta es TinyCLIP-ViT8M16, con resolucion de entrada 3x224x224, y el checkpoint original procede de los pesos TinyCLIP-ViT-8M-16-Text-3M entrenados sobre YFCC15M, segun la model card. No se detallan en la informacion disponible los datos de entrenamiento exactos, el numero de tokens ni si se aplicaron fases de RLHF o DPO (no aplicable a un modelo de embeddings de vision-lenguaje). El articulo de referencia se publico el 21 de septiembre de 2023 (arXiv 2309.12314) y cuenta con implementacion oficial en el repositorio microsoft/Cream.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio comun, aptos para similitud semantica.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Recuperacion de imagenes a partir de texto y recuperacion de texto a partir de imagenes.
- Busqueda multimodal y filtrado semantico de imagenes.
- Ejecucion optimizada en SoC de Ambarella para inferencia edge.
- No es un modelo generativo: no produce texto ni imagenes, solo representaciones vectoriales.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Clasificacion zero-shot en camaras conectadas: el modelo permite etiquetar escenas con etiquetas textuales sin reentrenamiento, adecuado para instalaciones de videovigilancia en SoC edge N1-655, X7, CV7, CV72 o CV75.
- Recuperacion de imagenes en galerias locales: los embeddings de imagen y texto permiten buscar fotos por descripcion textual dentro de un dispositivo con menos de 1 GB de pesos.
- Busqueda multimodal en aplicaciones de consumo: integracion de la doble torre en asistentes de galeria para encontrar contenido por concepto.
- Inventario visual en industria: comparacion de imagenes de producto o piezas contra catalogos textuales en tiempo real, reduciendo dependencia de la nube.
- Filtrado de contenido en dispositivos: deteccion de escenas con etiquetas textuales definidas dinamicamente, util en sistemas de proteccion de menores en camaras domesticas.
- Prototipado de modelos de recomendacion de imagenes: extraccion de embeddings compactos para indexar y agrupar contenidos por similitud semantica.
- Integracion en pipelines de Cooper Foundry: despliegue de la inferencia con los ficheros .bin act16 compilados para el SoC concreto, evitando conversiones en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, si bien el repo ocupa 0,1 GB y la variante ViT8M16 apunta a un footprint muy reducido (del orden de centenares de MB en funcion de la cuantizacion).
- GPU recomendadas: no se especifican; el repositorio esta orientado a SoC Ambarella N1-655, X7, CV7, CV72 y CV75 (usando Cooper SDK 3.0.0).
- Compatibilidad con GPU consumer: no disponible de forma explicita; al estar la implementacion de referencia en PyTorch, es probable que pueda ejecutarse en GPUs de escritorio con poca VRAM, pero no hay datos en la informacion proporcionada.
- Opciones de despliegue: Cooper SDK 3.0.0 y Cooper Foundry 3.0 (formatos .bin optimizados); la implementacion oficial de TinyCLIP (microsoft/Cream) es PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos numericos del modelo en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyCLIP-ViT8M16 (este repo) | no disponible (aprox. 8 M encoder imagen segun nomenclatura) | no disponible | no disponible | Pesos .bin para SoC Ambarella; referencia PyTorch |
| CLIP (ViT-B/32) | no disponible en esta informacion | no disponible | no disponible | disponible publicamente |
| TinyCLIP-ViT-8M-16 (original) | no disponible | no disponible | no disponible | checkpoint .pt en release de wkcn/TinyCLIP-model-zoo |

## Limitaciones y advertencias

- Licencia no declarada en el repositorio, lo que impide confirmar permisos de uso comercial sin consultar con el autor.
- Modelo de embeddings, no generativo: no puede responder preguntas ni producir texto.
- Destilado a partir de CLIP: hereda sesgos del modelo original, no cuantificados aqui.
- Riesgo de alucinacion en clasificacion zero-shot entendida como falsos positivos en etiquetas no presentes en la imagen; el modelo siempre asigna una etiqueta de entre las candidatas.
- Idiomas soportados no disponibles: la entrada de texto deberia tratarse con cautela para idiomas distintos del ingles.
- Longitud de contexto del encoder de texto no declarada.
- Los pesos .bin estan especializados por SoC; usarlos fuera de las plataformas Cooper puede requerir conversion.
- No hay datos de benchmarks ni evaluaciones independientes en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ambarella/TinyCLIP
- Articulo TinyCLIP: https://arxiv.org/abs/2309.12314
- Implementacion oficial (microsoft/Cream): https://github.com/microsoft/Cream/tree/main/TinyCLIP
- Checkpoint original TinyCLIP-ViT-8M-16-Text-3M: https://github.com/wkcn/TinyCLIP-model-zoo/releases/download/checkpoints/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M.pt
- Pesos .bin por SoC (N1-655, X7, CV7, CV72, CV75): enlazados en el README del repositorio de Hugging Face.
