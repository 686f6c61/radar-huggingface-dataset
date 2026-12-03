# mlx-community/Ming-Image-0.2-Design-Layer-bf16

## Resumen

Ming-Image-0.2-Design-Layer es un modelo de difusion para descomposicion de diseno grafico en capas, desarrollado originalmente por inclusionAI y distribuido aqui en formato MLX (bf16) por la comunidad mlx-community para Apple Silicon. El modelo toma una imagen plana (un cartel, un diseno o una ilustracion de personaje) y la separa en capas RGBA editables con canal alfa recto, ordenadas de la capa mas frontal a la mas trasera, junto con un composite propio generado por el modelo.

La arquitectura combina un MLLM con torre de vision que interpreta el plan textual de descomposicion, un conector que proyecta las condiciones, un VAE para codificar y decodificar imagenes, y un DiT multi-frame (denominado s3-dit en las etiquetas) que genera las capas. La version 0.2 mantiene identicos el MLLM, la torre de vision y el VAE respecto a 0.1, pero reentrena el conector, los query tokens, las cabezas de proyeccion y el DiT. Las novedades de 0.2 son la descomposicion guiada por bounding boxes y la descomposicion para rigging de personajes, ambas solicitadas mediante el texto del plan.

El modelo es relevante para flujos de trabajo de diseno grafico asistido: permite convertir una imagen rasterizada en una pila de capas editables en Photoshop, Figma o GIMP, con control explicito sobre que elemento va en cada capa mediante descripciones en lenguaje natural o cajas normalizadas. Soporta hasta 12 capas y esta disponible en tres precisiones (bf16, 8-bit y 4-bit) para adaptarse a distintos tamanos de memoria unificada en Macs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM con torre de vision + conector + VAE + DiT multi-frame (s3-dit) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8-bit, 4-bit |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se compone de cuatro bloques: un MLLM con torre de vision que procesa la imagen de entrada y el plan textual de descomposicion; un conector que transforma las representaciones del MLLM en condiciones para el generador; un VAE que codifica la imagen y decodifica las capas resultantes; y un DiT multi-frame que genera simultaneamente las distintas capas. En la version 0.2, el MLLM, la torre de vision y el VAE son byte-identicos a los de 0.1, mientras que el conector, los query tokens, las cabezas de proyeccion y el DiT han sido reentrenados. El snapshot MLX almacena `mllm/` y `vae/` en bf16, `mlp/` en f32, y `connector/` y `transformer/` convertidos de f32 a bf16 con la conversion propia de MLX; se verificaron 859 tensores como iguales en CPU y GPU.

El entrenamiento se realizo sobre datos no detallados en la model card. Las innovaciones tecnicas destacables de 0.2 son la descomposicion guiada por bounding boxes (cada objeto se aisla en su propia capa con el fondo rellenado detras) y la descomposicion para rigging de personajes (partes como pelo, ojos, cejas, boca, cabeza, torso, brazos, falda, piernas y fondo se separan una por capa). El plan de descomposicion se expresa en texto plano, con la capa mas frontal primero, y admite hasta 12 capas. La paridad del port Swift/MLX frente a la referencia PyTorch en fp32 sobre CPU reporta diferencias de 3.0e-5 en caracteristicas de vision, hasta 3.8e-5 en condicionamiento, hasta 1.9e-5 en el DiT multi-frame, y una descomposicion de 2 pasos dentro de 1 LSB de las imagenes de referencia.

## Capacidades

- Descomposicion de imagenes planas en capas RGBA editables con canal alfa recto, ordenadas de frontal a trasera.
- Generacion de un composite propio a partir de las capas generadas.
- Descomposicion guiada por bounding boxes: cada objeto descrito con una caja en coordenadas normalizadas 0-999 `xyxy` se aisla en su capa.
- Descomposicion para rigging de personajes: separacion de partes anatomicas y de vestuario en capas independientes.
- Control del numero de capas y de su contenido mediante un plan en texto plano (hasta 12 capas).
- Procesamiento de imagenes de diseno, carteles, rotulacion y ilustraciones de personajes.
- Soporte de resoluciones de 512 y 1024 (buckets mencionados en las pruebas).
- Capacidades multilingues limitadas a ingles y chino en el texto del plan.

## Casos de uso

- Edicion de carteles en produccion: un disenador sube un cartel rasterizado y el modelo lo separa en capas (titular, subtitular, logotipo, fondo) que se pueden recolocar o retocar en Photoshop o GIMP sin redibujar desde cero.
- Preparacion de assets para animacion: la descomposicion de rigging de personajes separa pelo, ojos, boca, brazos y piernas en capas, lo que permite animar cada parte por separado en herramientas 2D.
- Migracion de material de marca a plantillas editables: a partir de una imagen de rotulacion existente, el modelo extrae los elementos en capas que se reutilizan en plantillas de Figma o Illustrator, con control por bounding box para asegurar que cada objeto cae en la capa correcta.
- Localizacion de disenos: al separar el texto del fondo y de los elementos graficos, se facilita la sustitucion de textos para adaptar un cartel a otro idioma manteniendo la composicion.
- Generacion de datasets de capas para entrenamiento: el modelo produce pilas de capas RGBA con composite asociado que sirven como datos sinteticos para entrenar otros modelos de segmentacion o de edicion.
- Flujos de trabajo en Mac sin GPU dedicada: gracias a los tiers 8-bit (28,3 GB, Macs de 48 GB) y 4-bit (20,5 GB, Macs de 36 GB), el modelo se ejecuta en Apple Silicon mediante el paquete Swift ming-image-swift, sin necesidad de infraestructura CUDA.
- Prototipado rapido de descomposicion grafica: la API Swift permite integrar la descomposicion en un pipeline de automatizacion que recibe una imagen y un plan y devuelve las capas como PNG RGBA listos para su posterior procesamiento.

## Benchmarks y rendimiento

La model card reporta PSNR de recomposicion (capas recompuestas frente a la imagen de entrada) sobre seis descomposiciones de rotulacion real, comparando 0.1 con los tiers de 0.2:

| Trabajo (resolucion) | 0.1 | 0.2 bf16 | 0.2 8-bit | 0.2 4-bit |
|---|---|---|---|---|
| Customer spotlight, 512 | 28,1 dB | 29,3 | 29,3 | 29,4 |
| Keynote, 512 | 30,0 | 30,8 | 30,8 | 30,8 |
| Keynote, 1024 | 33,7 | 34,3 | 34,3 | 34,3 |
| Public sector, 512 | 29,8 | 30,9 | 30,8 | 30,9 |
| RBC photo, 512 (5 capas) | 24,4 | 25,8 | 26,7 | 26,4 |
| SNS, 512 | 31,3 | 32,2 | 32,0 | 32,0 |

Ademas, en las tres muestras de 0.2 ejecutadas a 8-bit y bucket 512: el caso de bounding boxes (5 objetos + fondo) aisla cada objeto en su capa con el fondo rellenado detras (0.1 ponia dos objetos en una capa y dejaba tres vacias); el caso de rigging de personajes (11 partes) coloca cada parte en su capa en el orden del plan (0.1 repetia la figura completa en cada capa); y el caso de poster (6 capas) alcanza 25,1 dB de recomposicion frente a 24,2 de 0.1.

## Requisitos de hardware

- VRAM/memoria unificada: medido sobre 0.1 (formas de tensor identicas), residente tras carga 13,2 GB; pico de 50,1-50,4 GB durante la etapa de condicionamiento, cuando se carga el MLLM de 34 GB, se condiciona y se libera. MLXEngine declara 13,5 GB residentes mas 44,7 GB de activacion, lo que requiere un Mac de 96 GB para el tier bf16.
- Tier 8-bit: 28,3 GB, recomendado para Macs de 48 GB.
- Tier 4-bit: 20,5 GB, recomendado para Macs de 36 GB.
- GPU: el modelo esta empaquetado para Apple Silicon (MLX); no se proporcionan requisitos para GPU NVIDIA en esta informacion.
- Despliegue: paquete Swift ming-image-swift (0.5.0 o posterior usa por defecto esta release) sobre MLXEngine y MLXToolKit. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer (este) | no disponible | no disponible | MIT | MLX (Apple Silicon), tiers bf16/8-bit/4-bit | Descomposicion de diseno en capas RGBA, bounding boxes y rigging |
| Ming-Image-0.1-Design-Layer | identicos en MLLM, VAE y formas de tensor | no disponible | MIT | MLX | Version previa; peor PSNR de recomposicion en todos los trabajos y fallos de planificacion de capas |
| Ming-Image-0.2-Design (text-to-image) | no disponible | no disponible | MIT | MLX | Variante de generacion texto-a-imagen del mismo ecosistema, no de descomposicion |

No se dispone de datos de otros modelos de descomposicion en capas en la informacion proporcionada para una comparacion mas amplia.

## Limitaciones y advertencias

- El modelo solo entiende planes en ingles o chino; el resto de idiomas no estan soportados.
- En uno de los seis trabajos de prueba (RBC photo, 5 capas) el modelo no sigue su plan en bf16 y 8-bit: el titular cae en la capa del logotipo y el texto pequeno de pie de foto toma la capa del titular; solo el tier 4-bit y 0.1 respetan el plan.
- La descomposicion esta limitada a un maximo de 12 capas.
- El pico de memoria durante el condicionamiento (50,1-50,4 GB) obliga a un Mac de 96 GB para el tier bf16; en equipos de 48 GB o 36 GB hay que usar los tiers 8-bit o 4-bit respectivamente.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no hay pesos para CUDA, vLLM ni llama.cpp en esta informacion.
- No se detallan sesgos conocidos ni tasas de alucinacion en la model card; al ser un modelo de difusion condicionado por texto, la fidelidad de las capas depende de la precision del plan y de la imagen de entrada.
- La licencia MIT permite uso comercial, pero se incluye la licencia upstream y conviene revisar los terminos del modelo base inclusionAI/Ming-Image-0.2-Design-Layer.
- El snapshot se convirtio de la revision upstream `8cee63bf`; las actualizaciones del modelo base no se reflejan automaticamente en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-bf16
- Modelo base upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Licencia upstream: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer/blob/main/LICENSE
- Tier 8-bit: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-8bit
- Tier 4-bit: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-Layer-4bit
- Variante texto-a-imagen: https://huggingface.co/mlx-community/Ming-Image-0.2-Design-bf16
- Coleccion Ming-Image (MLX): https://huggingface.co/collections/mlx-community/ming-image-mlx-6ab8008988cbe1b217f90c61
- Port Swift/MLX: https://github.com/xocialize/ming-image-swift
