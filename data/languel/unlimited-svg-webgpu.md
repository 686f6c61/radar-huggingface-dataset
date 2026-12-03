# languel/Unlimited-SVG-WebGPU

## Resumen

Unlimited-SVG-WebGPU es una conversión a ONNX del modelo baidu/Unlimited-SVG, un sistema de vectorización de imágenes que redibuja una imagen de entrada como SVG estructurado y editable. Lo desarrolla el equipo multimodal de Baidu ERNIE y esta conversión concreta la publica el usuario languel con el objetivo de ejecutar el modelo íntegramente en el navegador mediante WebGPU y onnxruntime-web, sin enviar datos a ningún servidor.

El modelo combina un encoder de imagen (SAM-B + CLIP-L con un proyector) que produce 1057 embeddings de 1280 dimensiones a partir de una imagen de 2048 × 2048, y un decoder basado en un modelo de lenguaje DeepSeek-V2 con arquitectura MoE que genera el texto SVG token a token. La conversión incluye cuantización mixta: expertos enrutados en 4 bits, atención y capas densas en 8 bits, y router y activaciones en fp32.

Es relevante porque demuestra que un pipeline multimodal de este tamano (unos 2,6 GB de pesos) puede ejecutarse en cliente con latencia utilizable (unos 3 segundos de prefill y 65-70 tokens por segundo en un Apple M5 Max), lo que habilita casos de uso de privacidad, edición vectorial interactiva y herramientas web sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SAM-B + CLIP-L con proyector; decoder transformer MoE (DeepSeek-V2) con KV cache |
| Parametros totales | no disponible (pesos del repo: ~2,6 GB) |
| Parametros activos | no disponible (top-6 de 64 expertos enrutados por token) |
| Longitud de contexto | 1057 embeddings de imagen + prompt de texto; generacion hasta 12288 tokens en el ejemplo de uso |
| Tipos de cuantizacion | Expertos enrutados 4 bits; atencion, expertos compartidos, MLP densa y lm_head 8 bits; router y activaciones fp32; embeddings int8 por fila; encoder fp16 en almacenamiento y fp32 en computo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_fp16.onnx, decoder.onnx) con ficheros .data, embed_int8.bin, vocab.json y config.json |

## Arquitectura y entrenamiento

La arquitectura se divide en dos grafos ONNX. El encoder recibe `pixel_values` en f32 con forma [1, 3, 2048, 2048] y devuelve `image_embeds` en f32 con forma [1057, 1280]. El preprocesado aplana el canal alfa sobre blanco, rellena a 2048 × 2048 manteniendo la relacion de aspecto con gris 127 y normaliza con `x / 127.5 - 1`. El decoder es un modelo de lenguaje MoE tipo DeepSeek-V2 que recibe `inputs_embeds` de forma [1, S, 1280] y mantiene `past_key_values` de 12 capas con 10 cabezas de 128 dimensiones. El prompt es `[BOS]` seguido de los 1057 embeddings de imagen y la cadena " SVG:", y la generacion termina en el id 1.

En cuanto a la innovacion tecnica de la conversión, el encoder almacena pesos en fp16 pero computa en fp32 porque el calculo en fp16 sobre WebGPU degrada los embeddings (coseno 0,86 frente a PyTorch), mientras que fp16 en almacenamiento con fp32 en computo alcanza coseno 0,999999 a la misma velocidad. Las capas de atención global del encoder SAM se calculan en trozos de filas de imagen para no materializar el sesgo de posición relativa de 16384 tokens. En el decoder, los 64 expertos enrutados se ejecutan de forma densa ponderados por el router con ceros fuera del top-6 de cada token, lo que equivale al despacho disperso. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO.

## Capacidades

- Conversion de imagen a SVG estructurado y editable, con jerarquia de elementos y atributos.
- Procesamiento de imagenes de entrada a resolucion 2048 × 2048 con relacion de aspecto preservada.
- Generacion autoregresiva de SVG con hasta 12288 tokens en el ejemplo de uso.
- Control de creatividad mediante temperatura: 0-0,3 recomendado para logos, diagramas, CAD y graficos; 0,5-0,8 para fotografias.
- Ejecucion integra en navegador con WebGPU, sin llamadas a servidor.
- Streaming de texto SVG token a token mediante un runtime basado en worker.
- Capacidad de razonamiento visual implícita heredada del modelo base DeepSeek-V2 MoE.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Vectorizacion de logos en herramientas web: el modelo convierte un PNG o JPG de un logotipo en SVG editable directamente en el navegador, con temperatura baja para preservar la geometria y sin subir el archivo a un servidor.
- Conversion de diagramas tecnicos y CAD: a partir de capturas de planos o esquemas, genera SVG con estructura de elementos que puede importarse en editores vectoriales; la temperatura 0-0,3 reduce variaciones en coordenadas.
- Digitalizacion de graficos y charts: convierte imagenes de graficas en SVG con ejes y series reconstruidos, util para publicaciones y presentaciones donde se necesita escalabilidad.
- Herramienta de diseno colaborativa en el navegador: al ejecutarse en cliente con unos 2,6 GB cacheados en Cache API, permite iterar sobre la vectorizacion sin coste de servidor ni latencia de red.
- Procesamiento de documentos con privacidad: al no enviar la imagen a ningun servidor, encaja en flujos donde el contenido es sensible y debe permanecer en el dispositivo del usuario.
- Vectorizacion de fotografias para ilustracion: con temperaturas de 0,5-0,8 el modelo produce interpretaciones SVG de fotografias, util para generar arte vectorial estilizado a partir de imagenes.
- Extension de navegador o PWA offline: los pesos se descargan una vez y quedan en cache, permitiendo vectorizar imagenes sin conexion en equipos con GPU compatible con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia en Apple M5 Max con Chrome 156 y WebGPU: codificacion de imagen y prefill del prompt en aproximadamente 3 segundos, y decodificacion a 65-70 tokens por segundo. La calidad de la cuantizacion 4 bits se evalua cualitativamente: el SVG de la imagen de ejemplo mantiene la misma estructura que el modelo original en PyTorch y MLX, con desplazamientos de coordenadas de unas pocas unidades y ocasionalmente un bloque `<defs>` distinto.

## Requisitos de hardware

- Memoria GPU: aproximadamente 4 GB libres de VRAM para ejecutar el modelo completo.
- Navegador: Chrome o Edge 113 o superior, o Safari 26 o superior, con soporte de WebGPU, servido por https o localhost.
- Almacenamiento: unos 2,6 GB de pesos descargados una vez y conservados en la Cache API del navegador.
- GPU de referencia medida: Apple M5 Max, con 65-70 tokens por segundo en decodificacion.
- No se documentan requisitos para GPU de escritorio (A100, H100, RTX 4090) ni opciones de despliegue en servidor como vLLM, llama.cpp, Ollama o TGI; el runtime previsto es onnxruntime-web sobre WebGPU.
- El repositorio incluye un `manifest.json` con todos los ficheros que el runtime descarga y sus tamanos, lo que permite planificar la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| languel/Unlimited-SVG-WebGPU | no disponible (~2,6 GB de pesos) | 1057 embeddings de imagen + generacion hasta 12288 tokens | Navegador con WebGPU | MIT | Hugging Face |
| baidu/Unlimited-SVG | no disponible | no disponible | Servidor (PyTorch/MLX) | MIT | Hugging Face |
| Otros modelos de image-to-SVG | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas de vectorizacion queda limitada porque la informacion disponible solo cubre el modelo base de Baidu y esta conversion. La diferencia principal frente al original es el formato (ONNX frente a pesos PyTorch/MLX), la precision mixta y la capacidad de ejecucion en cliente.

## Limitaciones y advertencias

- La cuantizacion 4 bits de los expertos introduce desviaciones en detalles pequenos: coordenadas desplazadas unas pocas unidades y ocasionalmente bloques `<defs>` distintos respecto al modelo original.
- El modelo solo funciona con WebGPU; navegadores sin soporte o equipos sin GPU compatible no pueden ejecutarlo.
- Requiere aproximadamente 4 GB de VRAM libre, lo que excluye muchos portatiles y equipos de gama baja.
- La descarga inicial de unos 2,6 GB condiciona la primera experiencia de uso.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluacion de alucinacion del modelo base.
- El pipeline declarado es image-text-to-text, pero la salida practica es SVG; no se documenta uso conversacional general.
- La licencia MIT se hereda del modelo base de Baidu; conviene verificar el fichero LICENSE del repositorio antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/languel/Unlimited-SVG-WebGPU
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Pagina del proyecto: https://unlimited-svg.github.io/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
