# AEmotionStudio/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG-GGUF es la conversion a formato GGUF de Unlimited-SVG, un modelo multimodal de Baidu que redibuja una imagen de entrada como SVG estructurado y editable. El modelo original combina un codificador de imagen con un decodificador de lenguaje de aproximadamente 2.934 millones de parametros, y esta conversion lo adapta para ejecutarse con llama.cpp en Windows, macOS y GPUs con 8 GB de memoria.

La relevancia practica de esta ficha radica en que permite vectorizar imagenes (graficos, diagramas, iconos, logos, ilustraciones, bocetos y fotos) de forma local y sin depender de servicios en la nube. El autor reporta que, sobre 43 imagenes de prueba, la version GGUF en llama.cpp con Vulkan genero 38 SVG completos con una similitud SSIM mediana de 0,970, frente a 34 de 43 y 0,968 con los pesos originales en vLLM, a 338 tokens por segundo en una RTX 4070 de 12 GB.

Es importante senalar que la conversion se hizo sobre la revision `b639846504cd82058351bd2db65da17c4a848b6c` de `baidu/Unlimited-SVG`, y que Baidu ha publicado pesos mas recientes que no estan incluidos en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-a-texto (codificador de imagen + decodificador de lenguaje); detalles internos no disponibles |
| Parametros totales | 2.934.734.080 (aproximadamente 2,93 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada `-c 32768`); el codificador procesa la imagen como una vista de 2048 x 2048 |
| Tipos de cuantizacion | Q8_0 para el decodificador y F16 para el codificador de imagen (`mmproj`); se descarto Q4 de forma deliberada |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (decodificador `Unlimited-SVG-Q8_0.gguf`, 3,13 GB; codificador `mmproj-Unlimited-SVG-F16.gguf`, 0,87 GB) |

## Arquitectura y entrenamiento

El modelo base `baidu/Unlimited-SVG` es un modelo multimodal de tipo image-text-to-text que recibe una imagen y genera codigo SVG como salida textual estructurada. La conversion GGUF separa el modelo en dos ficheros: un decodificador cuantizado a 8 bits (Q8_0) de 3,13 GB y un codificador de imagen en F16 de 0,87 GB. El codificador procesa la imagen como una unica vista de 2048 x 2048, por lo que el preprocesado debe rellenar la imagen a un cuadrado de 2048 x 2048 sobre gris (127, 127, 127) y aplanar la transparencia sobre blanco.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta distribucion es el soporte en llama.cpp mediante el parche `unlimited-svg.patch` (14 kB) y el PR `ggml-org/llama.cpp#33456`, que permite cargar el modelo con `llama-server` y ejecutarlo con aceleracion por GPU (`-ngl 99`), atencion flash (`-fa on`) y cache KV cuantizada a Q8_0 (`-ctk q8_0 -ctv q8_0`). Existen builds ya compiladas con ese cambio en `AEmotionStudio/llama.cpp-unlimited-svg` para Windows, Linux y Apple Silicon.

## Capacidades

- Conversion de imagen a SVG: redibuja imagenes como SVG estructurado y editable.
- Tipos de imagen soportados segun las pruebas del autor: graficos, diagramas, iconos, logos, ilustraciones, bocetos y fotografias.
- Entrada multimodal: imagen y texto (pipeline `image-text-to-text`).
- Generacion determinista: la configuracion recomendada usa `temperature` 0, `top_k` 0, `top_p` 1 y `min_p` 0.
- Interfaz conversacional compatible con endpoints (`/v1/chat/completions`) mediante `--jinja`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Vectorizacion de logos e iconos: el modelo recibe el logo rasterizado como imagen de 2048 x 2048 y devuelve un SVG editable, lo que permite escalar sin perdida y modificar colores o formas en herramientas de diseno.
- Conversion de diagramas y graficos a SVG: util para pipelines de documentacion tecnica que necesitan figuras vectoriales a partir de capturas o exportaciones raster, con la ventaja de que el SVG resultante es estructurado y no un simple trazado.
- Digitalizacion de bocetos e ilustraciones: el modelo puede transformar bocetos escaneados en SVG limpios para su posterior retoque en editores vectoriales.
- Automatizacion de flujos de diseno en local: al ejecutarse con llama.cpp en GPUs de 8 GB, permite integrar la vectorizacion en scripts o servidores sin enviar imagenes a servicios externos, lo que resulta adecuado cuando hay requisitos de privacidad.
- Procesamiento por lotes de activos graficos: con 338 tokens por segundo en una RTX 4070 y una ventana de 32.768 tokens, es viable procesar colecciones de imagenes en un servidor con `llama-server` y `-np 1`.
- Prototipado de herramientas de edicion vectorial: la salida SVG estructurada y la naturaleza determinista de la configuracion recomendada facilitan pruebas reproducibles en entornos de desarrollo.
- Generacion de figuras para publicaciones tecnicas: a partir de fotos o capturas de pantalla, el modelo puede producir representaciones vectoriales que se integran en documentos sin perdida de calidad al escalar.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 43 imagenes de prueba (graficos, diagramas, iconos, logos, ilustraciones, bocetos y fotos), un intento greedy por imagen, en una RTX 4070 de 12 GB. La similitud es SSIM entre el SVG renderizado y la imagen original.

| Configuracion | SVG completos | Similitud mediana (SSIM) | Tokens por segundo |
|---|---|---|---|
| Pesos originales, vLLM | 34 de 43 | 0,968 | 273 |
| Estos ficheros, llama.cpp con Vulkan | 38 de 43 | 0,970 | 338 |

El autor indica que, con tan pocas imagenes, la diferencia en SVG completos esta dentro del margen de azar. La ejecucion descrita uso 6,6 GB de memoria grafica libre y la primera imagen tardo aproximadamente un minuto mientras el driver preparaba sus shaders.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,6 GB de memoria grafica libre con la configuracion recomendada (decodificador Q8_0 de 3,13 GB + codificador F16 de 0,87 GB + cache KV Q8_0 con contexto de 32.768).
- GPU recomendadas: RTX 4070 de 12 GB es la GPU de referencia en las mediciones del autor; el modelo esta pensado para ejecutarse en tarjetas con 8 GB de memoria.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas con 8 GB de memoria; tambien en Apple Silicon y en Windows via Vulkan.
- Opciones de despliegue: `llama-server` de llama.cpp con el PR `ggml-org/llama.cpp#33456` (o los builds de `AEmotionStudio/llama.cpp-unlimited-svg`); los pesos originales pueden ejecutarse con vLLM.
- Latencia y throughput: 338 tokens por segundo en una RTX 4070 con Vulkan; la primera imagen puede tardar alrededor de un minuto por la compilacion de shaders del driver.
- Cuantizacion Q4 descartada: el autor indica que un decodificador de 4 bits generaba SVG rotos en tres de los cuatro diagramas generados.

## Comparativa con modelos similares

No se dispone de una comparativa con modelos equivalentes de imagen-a-SVG en la informacion proporcionada. Los unicos datos comparativos disponibles son los del propio modelo original (`baidu/Unlimited-SVG` en vLLM) frente a esta conversion GGUF en llama.cpp, recogidos en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-GGUF (esta ficha) | 2,93 mil millones | 32.768 tokens | 38/43 SVG completos, SSIM 0,970, 338 tok/s | MIT | GGUF para llama.cpp |
| baidu/Unlimited-SVG (original) | 2,93 mil millones (metadatos) | No disponible | 34/43 SVG completos, SSIM 0,968, 273 tok/s | MIT | Pesos originales, vLLM |

## Limitaciones y advertencias

- La conversion se hizo sobre la revision `b639846504cd82058351bd2db65da17c4a848b6c`; Baidu ha publicado pesos mas recientes que no estan incluidos en este repositorio.
- llama.cpp estandar no puede cargar estos ficheros todavia: requieren el PR `ggml-org/llama.cpp#33456` o los builds ya parcheados.
- El preprocesado es estricto: la imagen debe rellenarse a un cuadrado de 2048 x 2048 sobre gris (127, 127, 127) y aplanar la transparencia sobre blanco; el prompt debe ser ` SVG:` con el espacio inicial.
- La cuantizacion Q4 no es fiable: el autor la descarto porque producia SVG rotos en tres de cuatro diagramas generados.
- Los resultados de los benchmarks se basan en solo 43 imagenes, por lo que las diferencias observadas pueden no ser estadisticamente significativas.
- La primera inferencia puede tardar alrededor de un minuto por la preparacion de shaders del driver.
- No hay informacion sobre sesgos, riesgo de alucinacion en la reconstruccion de contenido ni idiomas soportados.
- La licencia MIT permite uso comercial, siempre que se conserve el aviso de copyright y la licencia; conviene verificar los terminos del modelo base `baidu/Unlimited-SVG`.
- No se dispone de datos sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su soporte en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEmotionStudio/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR necesario para cargar el modelo: https://github.com/ggml-org/llama.cpp/pull/33456
- Builds de llama.cpp con el parche: https://github.com/AEmotionStudio/llama.cpp-unlimited-svg
- Fichero de licencia: LICENSE (en el repositorio de Hugging Face)
