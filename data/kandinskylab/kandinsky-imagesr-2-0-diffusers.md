# kandinskylab/Kandinsky-ImageSR-2.0-Diffusers

## Resumen

Kandinsky ImageSR 2.0 (Diffusers) es un modelo de superresolucion de imagenes y mejora de detalle desarrollado por KandinskyLab, distribuido en formato nativo de la libreria Diffusers. A partir de una imagen de entrada en sRGB, un unico transformer la mejora a su resolucion original (x1) o la reescala x2 o x4 en un solo paso de flujo, sin necesidad de un pipeline de difusion iterativo clasico.

El modelo cuenta con aproximadamente 3.959 millones de parametros (4B) y se distribuye como un unico transformer junto con un VAE empaquetado procedente de la release Apache-2.0 de `black-forest-labs/FLUX.1-schnell`. Su rasgo diferencial es el control de "creatividad" en ocho niveles (0-8, con 4 por defecto), que permite intercambiar fidelidad por detalle sintetizado segun el caso de uso, algo util cuando se quiere preservar texto fino frente a cuando se busca reconstruir texturas.

Es relevante porque ofrece una alternativa de codigo abierto (licencia MIT) para tareas de restauracion y reescalado de imagenes con un coste de inferencia de un solo paso, y porque el ecosistema incluye variantes cuantizadas (GGUF Q8_0), una version Flash de 2B y soporte para ComfyUI y un runtime nativo acelerado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flujo (un unico transformer) con VAE empaquetado de FLUX.1-schnell |
| Parametros totales | 3.958.950.976 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | BF16 (principal), GGUF Q8_0; la familia Flash incluye ademas INT8 ConvRot y W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (el VAE empaquetado es Apache-2.0, de FLUX.1-schnell) |
| Formato de pesos | safetensors (formato Diffusers nativo); GGUF Q8_0 en repo separado |
| Tamano del repositorio | 8,1 GB |
| Pipeline | image-to-image / image-super-resolution |
| Factores de escala | x1, x2, x4 en un solo paso de flujo |

## Arquitectura y entrenamiento

El modelo emplea un transformer de flujo que opera en un unico paso para realizar la superresolucion, en lugar de un proceso de difusion con muchas iteraciones. La entrada se interpreta como sRGB y se procesa a traves del transformer, que genera la imagen mejorada o reescalada segun el factor solicitado (x1, x2 o x4). El VAE incluido en el bundle proviene de la release `black-forest-labs/FLUX.1-schnell` bajo licencia Apache-2.0.

El control de creatividad se expone mediante el parametro `t`, con rangos especificos por escala: x1 usa 0.005-0.118 (0.05 por defecto en nivel 4), x2 usa 0.07-0.30 (0.15 por defecto) y x4 usa 0.17-0.38 (0.244 por defecto). Niveles mas bajos priorizan la fidelidad al original (util para texto fino y detalles que se quieren conservar) y niveles mas altos sintetizan mas detalle. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Superresolucion de imagenes con factores x1, x2 y x4 en un unico paso de flujo.
- Mejora de detalle a resolucion original (x1) sin reescalado.
- Control de creatividad en ocho niveles (0-8) mediante el parametro `t`, con valores por defecto por escala.
- Preservacion de texto fino y detalles seleccionando niveles bajos de creatividad.
- Procesamiento de entradas en espacio de color sRGB.
- Integracion nativa con la libreria Diffusers mediante `ModularPipeline`.
- Soporte de cuantizacion GGUF Q8_0 para reducir requisitos de memoria.
- Compatibilidad con ComfyUI y con un runtime nativo acelerado del proyecto.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, al ser un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo puede aplicar un factor x2 o x4 en un solo paso para recuperar detalle, ajustando el nivel de creatividad para no inventar rasgos irreales en rostros.
- Mejora de capturas de pantalla y documentos escaneados: con factor x1 y nivel de creatividad bajo (por ejemplo, `t` cercano a 0.05) se preserva el texto fino sin reescalar, util para OCR posterior.
- Preparacion de imagenes para impresion: el factor x4 permite aumentar resolucion de material grafico con un coste de inferencia reducido al ser un unico paso de flujo.
- Mejora de miniaturas y assets en pipelines de comercio electronico: integrable en un flujo por lotes que recibe imagenes de producto y devuelve versiones de mayor resolucion listas para catalogo.
- Integracion en ComfyUI para flujos creativos: artistas y disenadores pueden encadenar el modelo con otros nodos de generacion para reescalar resultados intermedios sin salir del entorno visual.
- Postprocesado de salidas de modelos generativos: aplicar x2 a imagenes generadas por otros modelos para aumentar resolucion antes de publicacion, con control de creatividad para mantener coherencia con el original.
- Despliegue en entornos con VRAM limitada: mediante la variante GGUF Q8_0 o la version Flash de 2B se puede ejecutar en GPUs de consumo para tareas de mejora de imagen en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~4B parametros en BF16, el peso del transformer ronda los 8 GB, por lo que se requiere al menos una GPU con 12-16 GB de VRAM para cargar el modelo completo junto con el VAE y los tensores intermedios; la cifra exacta no esta publicada.
- GPU recomendadas: no disponible. Por tamano, GPUs de datacenter como A100 o H100 son adecuadas; en consumo, una RTX 4090 (24 GB) deberia poder cargar la version BF16, mientras que GPUs de 8-12 GB requeririan la variante GGUF Q8_0 o la version Flash de 2B.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 con BF16 y en GPUs de menor VRAM usando GGUF Q8_0 o la version Flash; no hay datos oficiales confirmados en la informacion disponible.
- Opciones de despliegue: Diffusers (`ModularPipeline`), runtime nativo del proyecto (`kandinsky-image-sr`), ComfyUI, y carga de GGUF mediante `KandinskyImageSRTransformer3DModel.from_single_file` con `pipe.update_components`.
- Latencia y throughput estimados: no disponible. La model card menciona una comparativa de velocidad entre Flash 2B y el modelo original 4B, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables que permitan una comparativa cuantitativa fiable. Como referencia estructural, el propio proyecto ofrece la variante Kandinsky ImageSR 2.0 Flash (2B parametros) con cuantizaciones adicionales INT8 ConvRot y W4A8 ConvRot, pensada para inferencia mas rapida. No se indica "no disponible" para el resto de alternativas externas al no haber datos en la fuente.

## Limitaciones y advertencias

- Riesgo de alucinacion visual: los niveles altos de creatividad sintetizan detalle que puede no corresponder al contenido original; para texto fino y detalles criticos se recomienda usar niveles bajos.
- Entradas en sRGB: las imagenes en otros espacios de color deben convertirse previamente; no se documenta manejo de perfiles ICC.
- Sin datos de sesgo: no se ha publicado informacion sobre sesgos del modelo en la documentacion disponible.
- Licencia: el codigo y el modelo son MIT, pero el VAE empaquetado es Apache-2.0 procedente de FLUX.1-schnell, por lo que hay que respetar ambas licencias en uso comercial.
- Contexto de uso: es un modelo de imagen, no de texto; no soporta generacion de texto, codigo ni tool calling.
- Requisitos de memoria no documentados oficialmente: las estimaciones de VRAM deben validarse en el entorno de despliegue concreto.
- La comparativa de velocidad entre Flash 2B y el modelo 4B se menciona pero no se cuantifica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Diffusers
- Modelo base (formato original): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Version Flash 2B (BF16): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Version Flash GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF
- Version Flash INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- Version Flash W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Web de KandinskyLab: https://kandinskylab.ai/
- Integracion ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
