# JanTamis/rove-siglip2-vision-coreml

## Resumen

`JanTamis/rove-siglip2-vision-coreml` es una conversion a Core ML del codificador de imagen de `google/siglip2-base-patch16-256`, el modelo base de SigLIP 2 publicado por Google. El autor, JanTamis, extrae unicamente la torre de vision y la recompila como un ML Program en fp16 (`.mlmodelc`) con el layout y la atencion reescritos para ejecutarse sobre la Apple Neural Engine. El resultado se integra en Rove, un gestor de archivos que busca fotos por contenido.

El modelo resuelve un problema concreto de despliegue local: obtener embeddings de imagen semanticos en macOS/iOS sin depender de la nube ni de frameworks de inferencia genericos. Al limitar el artefacto al encoder visual y adaptarlo al hardware de Apple, el repositorio ocupa solo 0,2 GB y expone una interfaz minima (un tensor `pixel_values` float32 de 1 x 3 x 256 x 256) que devuelve la representacion vectorial de la imagen.

Es relevante para desarrolladores que necesiten busqueda visual o recuperacion de imagenes por texto en aplicaciones nativas de Apple, porque reutiliza el backbone SigLIP 2 base (patch 16, resolucion 256) bajo licencia Apache 2.0 y sin exigir GPU dedicada de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT base (SigLIP 2, patch size 16, 256 x 256), solo codificador de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 256 x 256, patch 16) |
| Tipos de cuantizacion | fp16 (Core ML ML Program compilado, `.mlmodelc`); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision; el texto lo aporta el codificador de texto, no incluido) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlmodelc` (compilado, ML Program fp16) |

## Arquitectura y entrenamiento

El artefacto es el codificador de imagen de `google/siglip2-base-patch16-256`, un Vision Transformer de tipo SigLIP 2 con parches de 16 x 16 y entrada fija de 256 x 256 pixeles. SigLIP 2 hereda de SigLIP la perdida basada en sigmoide sobre pares imagen-texto, en lugar del softmax CLIP clasico, y en esta version base trabaja con un backbone ViT-B. El repositorio no documenta el numero exacto de parametros ni los detalles de preentrenamiento.

La intervencion de JanTamis es exclusivamente de conversion e ingenieria de despliegue: se descarta la torre de texto, se fija la arquitectura en fp16, se reescriben el layout de tensores y la atencion para que el grafo sea compatible con la Apple Neural Engine y se emite un ML Program compilado. No se indica fine-tuning adicional sobre el modelo de Google, aunque la metadata lo marca como `finetune` del base. No hay informacion sobre RLHF, DPO ni composicion del dataset original.

## Capacidades

- Extraccion de features de imagen: recibe `pixel_values` float32 de forma 1 x 3 x 256 x 256 y produce un vector de embedding por imagen.
- Busqueda de fotos por contenido: al combinarse con un codificador de texto compatible, permite recuperacion imagen-texto en espacio compartido.
- Recuperacion de imagenes similares: similitud coseno entre embeddings para agrupar o deduplicar imagenes.
- Ejecucion local en dispositivos Apple: optimizado para Apple Neural Engine, sin conexion a red.
- Inferencia en fp16 dentro de Core ML, con menor huella de memoria que el modelo original en punto flotante.
- No incluye codificador de texto, generacion, tool calling, agentes, razonamiento multietapa ni capacidades de audio.

## Casos de uso

- Busqueda de fotos por descripcion en una app macOS/iOS: Rove extrae el embedding de cada imagen con este encoder y lo compara con el embedding del texto de consulta generado por un encoder compatible; la ventana de contexto fija de 256 x 256 mantiene el coste de inferencia acotado.
- Deduplicacion y agrupacion de bibliotecas fotograficas: calcular embeddings de miles de imagenes y aplicar clustering o umbral de similitud coseno para detectar copias y variantes.
- Etiquetado automatico de archivos locales: combinar los embeddings con un indice vectorial para anadir etiquetas semanticas sin enviar imagenes a un servidor.
- Recuperacion aumentada en aplicaciones de gestion documental: indexar fotos de recibos, productos o capturas y recuperarlas por consulta textual dentro de un flujo de trabajo tipo `Retrieve-and-Rerank`.
- Filtrado previo en pipelines de vision: usar el embedding como reductor de candidatos antes de pasar las imagenes a un modelo generativo o a un detector mas pesado.
- Prototipos de apps de accesibilidad: lectura de la escena almacenada en un catalogo y busqueda por lenguaje natural en un dispositivo sin GPU de NVIDIA.
- Re-ranking de resultados de busqueda visual en un backend mixto: usarlo en el lote de consultas de endpoints macOS y delegar el codificador de texto a otro servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: el repo pesa 0,2 GB, por lo que el footprint en memoria del artefacto compilado es muy bajo; en fp16 el encoder de imagen cabe con holgura en memoria unificada de cualquier Apple Silicon (M1 o posterior).
- GPU recomendadas: Apple Neural Engine en chips M1/M2/M3/M4 (y variantes Pro/Max/Ultra); tambien puede correr en CPU o GPU de Core ML como fallback.
- GPU consumer: no es un modelo orientado a GPU de NVIDIA; en hardware CUDA habria que usar `google/siglip2-base-patch16-256` en su formato original (PyTorch/safetensors).
- Opciones de despliegue: Core ML en macOS/iOS (Xcode, Vision/Core ML framework), con `mlmodelc` compilado; para otras plataformas, el modelo base original via Hugging Face Transformers, vLLM o TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| JanTamis/rove-siglip2-vision-coreml | Encoder de imagen SigLIP 2 base, `.mlmodelc` fp16 | 256 x 256, patch 16 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | no disponible |
| google/siglip2-base-patch16-256 | Modelo completo (imagen + texto), SigLIP 2 base | 256 x 256, patch 16 | Apache 2.0 | Hugging Face | resultados en el paper de SigLIP 2 (no disponibles en esta ficha) |
| google/siglip-base-patch16-224 | Modelo completo SigLIP base previo | 224 x 224, patch 16 | Apache 2.0 | Hugging Face | no disponible aqui |
| google/clip-vit-base-patch16 | Modelo CLIP base de OpenAI | 224 x 224, patch 16 | MIT | Hugging Face | no disponible aqui |

La diferencia principal frente a los otros modelos es el formato: solo el de JanTamis esta empaquetado para Core ML y ANE, mientras que los demas requieren PyTorch o convertidores adicionales. La trade-off es que no incluye la torre de texto, por lo que para busqueda multimodal completa hace falta emparejarlo con un codificador textual compatible de la misma familia.

## Limitaciones y advertencias

- Solo incluye el codificador de imagen: no genera embeddings de texto ni permite busqueda imagen-texto sin un modelo complementario.
- No hay datos de sesgos; al heredar el backbone de SigLIP 2, arrastra los sesgos del dataset web de preentrenamiento de Google, sin mediciones publicadas en este repo.
- Riesgo de alucinacion no aplica a nivel de embedding, pero la recuperacion dependera de la calidad del encoder de texto con el que se empareje y del indice vectorial.
- Resolucion fija de 256 x 256: imagenes con detalles finos o texto pequeno pueden perder informacion tras el redimensionado.
- No se documentan idiomas ni soporte multilingue encima del vector de imagen.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso; no se anaden restricciones adicionales en la model card.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni pruebas publicas de estabilidad, por lo que conviene verificar la salida del `.mlmodelc` frente al modelo original antes de llevarlo a produccion.
- No se documentan requisitos minimos de version de Core ML ni de macOS/iOS, ni tampoco si la salida esta normalizada.

## Enlaces

- Hugging Face: https://huggingface.co/JanTamis/rove-siglip2-vision-coreml
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
