# melmass/hunyuan3d-2mini-mlx

## Resumen

Hunyuan3D-2mini turbo MLX es una conversión al framework MLX (Apple Silicon) del generador de formas de Tencent Hunyuan3D-2mini, en su variante turbo. Concretamente, empaqueta el modelo `hunyuan3d-dit-v2-mini-turbo`, que transforma una imagen recortada de un objeto en una malla 3D (mesh) mediante un pipeline de difusión con arquitectura DiT (Diffusion Transformer). La conversión la firma melmass y está pensada para el port en Swift del proyecto swift-toys, dentro del módulo `MLXVision/Sources/MLXShapes`.

El repositorio separa los pesos en tres safetensors en float16: el transformer DiT (8 bloques de doble flujo y 16 de flujo simple de dimensión 1024, con embedding de guiado), la mitad decodificadora del ShapeVAE (`post_kl`, 16 bloques de self-attention y `geo_decoder`) y el codificador de imagen DINOv2 ViT-g/14 (40 bloques de 1536 con SwiGLU). El conjunto ocupa 4,5 GB y se distribuye bajo la licencia comunitaria de Tencent.

Su relevancia es doble: por un lado, expone en MLX un componente del ecosistema Hunyuan3D-2mini que hasta ahora solo se ejecutaba en PyTorch; por otro, documenta una verificación de paridad numérica frente a la ejecución de referencia en una RTX 3090, lo que permite evaluar la fidelidad de la conversión antes de usarla en producción. No incluye benchmarks de calidad de malla ni datos de idioma, porque es una herramienta de conversión de formato, no un modelo lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para generación de formas 3D, con ShapeVAE decodificador y DINOv2 ViT-g/14 como codificador de imagen |
| Parametros totales | no disponible (el repo pesa 4,5 GB en float16; el desglose por componente no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-malla, no textual) |
| Tipos de cuantizacion | float16 únicamente (los pesos se distribuyen byte a byte en fp16) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | tencent-hunyuan-community (licencia comunitaria de Tencent, enlazada en el repo base) |
| Formato de pesos | safetensors (`transformer.safetensors`, `vae.safetensors`, `dinov2.safetensors`) más `config.json` y `conversion.json` |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión para generación de formas condicionada por imagen. La imagen de entrada, previamente recortada, se codifica con DINOv2 ViT-g/14 (40 bloques de 1536 con activación SwiGLU) para producir el condicionamiento. El generador de formas es un DiT con 8 bloques de doble flujo y 16 de flujo simple de dimensión 1024, que incorpora un embedding de guiado (guidance embedding) para controlar la fuerza del condicionamiento. La salida latente se decodifica con la mitad decodificadora de un ShapeVAE (`post_kl`, 16 bloques de self-attention y `geo_decoder`) que reconstruye la malla en una rejilla de resolución 257³.

El proceso de muestreo, según la model card, corresponde al `demo/coarse_stage.py` de Hi3D v1.0: 30 pasos, resolución de octree 256 y los valores por defecto del pipeline. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; se trata de una conversión de pesos, no de un entrenamiento nuevo. La innovación técnica destacable es la verificación de paridad: la conversión reproduce paso a paso la ejecución de referencia en PyTorch (Hunyuan3D-2 en el commit `f8db630`, torch 2.5.0+cu124, transformers 4.46.3) y mide la desviación en cada etapa sobre un M5 Pro, con resultados que van del 0,0016 % al 8,6 % según la etapa (detalle en la sección de benchmarks).

## Capacidades

- Generación de mallas 3D a partir de una imagen recortada de un objeto (image-to-3D).
- Pipeline de difusión con 30 pasos y resolución de octree 256, orientado a la etapa gruesa (coarse) que luego refina Hi3D.
- Codificación de imagen con DINOv2 ViT-g/14 para condicionamiento visual.
- Decodificación de latentes a malla mediante ShapeVAE con rejilla de 257³.
- Ejecución en Apple Silicon a través de MLX, con port en Swift (`MLXVision/Sources/MLXShapes`, `Hunyuan3D`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo thinking, visión general, audio ni otras capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- Prototipado rápido de assets 3D en Mac: un artista recorta una foto de un objeto y obtiene una malla gruesa en su equipo Apple Silicon sin depender de una GPU NVIDIA, gracias a la ejecución nativa en MLX.
- Integración en pipelines de Hi3D: al ser el modelo coarse que ejecuta `demo/coarse_stage.py` de Hi3D v1.0, sirve como primera etapa de un flujo de refinado de mallas con 30 pasos y resolución de octree 256.
- Herramientas de escaneo y reconstrucción en apps Swift: el port en `MLXVision/Sources/MLXShapes` permite incrustar la generación de malla en aplicaciones macOS/iOS escritas en Swift.
- Generación de mallas para videojuegos y realidad aumentada en fase de bloqueo: la malla coarse es adecuada para blockout y pruebas de escala antes de un modelado detallado.
- Investigación en conversión de modelos: el repo documenta `convert.py`, `config.json` y `conversion.json` con sha256 por fichero, lo que facilita auditar y reproducir la conversión de PyTorch a MLX.
- Validación de paridad numérica: los scripts `dump.py` y los `.npz` de `parity/` permiten comparar la salida del port con la referencia en PyTorch para detectar regresiones en cada etapa del pipeline.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad de malla (como Chamfer distance o F-score), pero sí mediciones de paridad numérica frente a la ejecución de referencia en PyTorch sobre una RTX 3090, realizadas en un Apple M5 Pro. Las desviaciones se expresan en porcentaje relativo al valor mayor de la referencia:

| Etapa | Caso dragon | Caso dino |
|---|---|---|
| Imagen preparada | exacta | 16 de 3,1 M valores un nivel por debajo |
| DINOv2 | 2,2 % | 8,6 % (media 1,6e-3) |
| Una llamada de flujo | 0,11 % | 0,12 % |
| Schedule y pasos de Euler | exactos | exactos |
| Tokens del VAE | 0,9 % | 0,07 % |
| Rejilla 257³ desde latentes | 2,2 % / 1,4 % (302 / 222 de 17 M puntos cambian de signo) | ídem |
| Malla final | 0,0016 celdas de rejilla de media | ídem |

Además, una ejecución completa con el ruido propio del port queda tan lejos de la semilla 0 de la referencia (unas 2 celdas de media) como las propias semillas alternativas de la referencia entre sí. No se han publicado resultados de benchmarks de calidad geométrica en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo completo ocupa 4,5 GB en float16, por lo que se necesita al menos ese orden de memoria unificada o VRAM para cargar los tres safetensors.
- GPU recomendadas: el modelo está pensado para Apple Silicon vía MLX; las mediciones de paridad se hicieron en un M5 Pro. Para la referencia en PyTorch se usó una RTX 3090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (los 4,5 GB de pesos más el estado de ejecución); en NVIDIA, una RTX 3090 es suficiente para la ejecución de referencia.
- Opciones de despliegue: MLX (librería declarada) y el port en Swift de swift-toys (`MLXVision/Sources/MLXShapes`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión 3D.
- Latencia y throughput: no se publican cifras absolutas; la model card solo indica que la referencia en PyTorch es bit-idéntica entre ejecuciones y que las comprobaciones de paridad se midieron en un M5 Pro.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melmass/hunyuan3d-2mini-mlx (este) | DiT image-to-3D en MLX | no disponible (4,5 GB fp16) | octree 256, rejilla 257³ | tencent-hunyuan-community | Hugging Face, MLX/Swift |
| tencent/Hunyuan3D-2mini | DiT image-to-3D en PyTorch | no disponible | octree 256, rejilla 257³ | tencent-hunyuan-community | Hugging Face |
| Hi3D v1.0 (coarse_stage) | Pipeline de refinado que usa este modelo coarse | no disponible | 30 pasos, octree 256 | no disponible | Repo de Hi3D |
| TripoSG | Generación image-to-3D | no disponible | no disponible | no disponible | Hugging Face (usado en paridad) |

La comparación cuantitativa de calidad entre estos modelos no está disponible en la información proporcionada; la única comparación documentada es la de paridad numérica del port MLX frente a la ejecución en PyTorch del modelo base.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda las limitaciones del `hunyuan3d-dit-v2-mini-turbo` original.
- Solo genera la etapa coarse (malla gruesa); para mallas refinadas hay que encadenarlo con Hi3D u otro refinador.
- Requiere una imagen de entrada recortada; el recorte previo (por ejemplo, con RMBG) es responsabilidad del usuario.
- Los pesos están solo en float16; no se ofrecen variantes cuantizadas a 8 o 4 bits.
- La licencia tencent-hunyuan-community impone condiciones adicionales para uso comercial; hay que revisar el texto enlazado antes de desplegar en producción.
- No hay datos publicados sobre sesgos, tasas de alucinación geométrica ni cobertura por idioma; al no procesar texto, los sesgos lingüísticos no aplican, pero sí posibles sesgos en el dataset visual de entrenamiento original.
- La paridad con PyTorch no es exacta en todas las etapas (hasta un 8,6 % de desviación en DINOv2 en el caso dino), lo que puede afectar a resultados sensibles a pequeñas variaciones numéricas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/melmass/hunyuan3d-2mini-mlx
- Modelo base: https://huggingface.co/tencent/Hunyuan3D-2mini
- Licencia del modelo base: https://huggingface.co/tencent/Hunyuan3D-2mini/blob/main/LICENSE
- VAE del pipeline: https://huggingface.co/tencent/Hunyuan3D-2mini (variante `hunyuan3d-vae-v2-mini` referenciada en la model card)
- Proyecto swift-toys (port en Swift, módulo `MLXVision/Sources/MLXShapes`): no disponible como enlace directo en la información proporcionada
- Hi3D v1.0 (`demo/coarse_stage.py`): no disponible como enlace directo en la información proporcionada
- TripoSG (usado en las pruebas de paridad): no disponible como enlace directo en la información proporcionada
