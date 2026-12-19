# AEmotionStudio/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG-GGUF es la conversion a formato GGUF del modelo Unlimited-SVG de Baidu, una variante multimodal de tipo image-text-to-text disenada para redibujar una imagen de entrada como codigo SVG estructurado y editable. El modelo original (aproximadamente 2.935 millones de parametros) se ha convertido para su uso con llama.cpp, lo que permite ejecutarlo en Windows, macOS y GPUs con 8 GB de memoria, ampliando enormemente su accesibilidad frente a un despliegue con vLLM.

La relevancia practica de esta ficha radica en que el modelo resuelve una tarea concreta y dificil: la vectorizacion automatica de imagenes (graficos, diagramas, iconos, logotipos, ilustraciones, bocetos y fotos) a SVG limpio. El repositorio incluye el decodificador cuantizado en Q8_0 (3,13 GB) y el codificador de imagen en BF16 (0,87 GB), junto con un parche de 14 kB necesario para compilar llama.cpp con soporte para este modelo.

El autor de la conversion es AEmotionStudio, sobre los pesos publicados por Baidu bajo licencia MIT. La model card advierte de que los pesos convertidos corresponden a la revision `b639846504cd82058351bd2db65da17c4a848b6c` y que Baidu ha publicado versiones mas recientes que no estan incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multimodal image-text-to-text (codificador de imagen + decodificador tipo transformer) |
| Parametros totales | 2.934.734.080 (aproximadamente 2,93 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en la model card: `-c 32768`) |
| Tipos de cuantizacion | Q8_0 (decodificador) y BF16 (codificador de imagen); no se publica version 4-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria `gguf`, orientada a llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `baidu/Unlimited-SVG`, un modelo multimodal image-text-to-text que recibe una imagen y genera como salida un documento SVG en texto. La arquitectura combina un codificador de imagen (exportado como `mmproj-Unlimited-SVG-BF16.gguf`, 0,87 GB) y un decodificador de lenguaje (exportado como `Unlimited-SVG-Q8_0.gguf`, 3,13 GB). En esta conversion, la imagen se procesa como una vista unica de 2048 x 2048 pixeles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla innovaciones tecnicas internas del modelo base (atencion lineal, decodificacion especulativa, etc.); la innovacion relevante de esta ficha es la propia conversion a GGUF y el parche de llama.cpp que permite cargar la arquitectura multimodal.

La ejecucion requiere una build de llama.cpp con el PR `ggml-org/llama.cpp#33456`, que habilita la lectura de la imagen como vista 2048 x 2048. El repositorio proporciona builds precompiladas para Windows, Linux y Apple Silicon en `AEmotionStudio/llama.cpp-unlimited-svg`. El procedimiento de inferencia implica rellenar la imagen a un cuadrado de 2048 x 2048 sobre gris (127, 127, 127), aplanar la transparencia sobre blanco y enviar al endpoint `/v1/chat/completions` el prompt de texto ` SVG:` (con espacio inicial) con `temperature` 0, `top_k` 0, `top_p` 1 y `min_p` 0.

## Capacidades

- Generacion de SVG estructurado y editable a partir de una imagen de entrada (image-to-svg).
- Procesamiento multimodal image-text-to-text: acepta una imagen y un prompt de texto.
- Redibujado de graficos, diagramas, iconos, logotipos, ilustraciones, bocetos y fotografias como codigo SVG.
- Salida en texto estructurado apta para renderizado y edicion posterior.
- Inferencia determinista recomendada (greedy, temperature 0) para generar SVG completos.
- Soporte de conversacion a traves del endpoint compatible con OpenAI (`/v1/chat/completions`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingues: no disponible.

## Casos de uso

- Vectorizacion automatica de logotipos e iconos: el modelo recibe una imagen rasterizada y devuelve un SVG editable, util para disenadores que necesitan convertir activos graficos sin redibujar manualmente.
- Conversion de diagramas tecnicos a SVG: a partir de capturas de diagramas de flujo o esquemas, el modelo genera codigo SVG que puede incorporarse a documentacion tecnica o wikis.
- Digitalizacion de graficos y charts: permite obtener versiones vectoriales de graficos de barras, lineas o sectores capturados como imagen, facilitando su reutilizacion en presentaciones e informes.
- Generacion de ilustraciones vectoriales para web: a partir de bocetos o fotos de referencia se obtienen SVG que se integran en sitios y aplicaciones con escalabilidad sin perdida.
- Procesamiento local en equipos de escritorio: gracias a la conversion GGUF y al requisito de aproximadamente 6,6 GB de memoria grafica libre, puede ejecutarse en GPUs consumer (por ejemplo, RTX 4070 de 12 GB) en Windows, macOS o Linux sin depender de la nube.
- Pipeline de conversion por lotes: mediante `llama-server` y el endpoint compatible con OpenAI, se puede automatizar la conversion de un catalogo de imagenes a SVG dentro de un flujo de CI/CD o de un servicio interno.
- Prototipado de activos graficos para diseno: permite explorar variantes vectoriales rapidas de una imagen antes de refinar el resultado en una herramienta de diseno.

## Benchmarks y rendimiento

La model card incluye mediciones sobre 43 imagenes de prueba (graficos, diagramas, iconos, logotipos, ilustraciones, bocetos y fotos), con un intento greedy por imagen, en una RTX 4070 de 12 GB. La similitud se mide con SSIM entre el SVG renderizado y la imagen original.

| Configuracion | SVGs completos | Similitud mediana (SSIM) | Tokens por segundo |
|---|---|---|---|
| Pesos originales, vLLM | 34 de 43 | 0,968 | 273 |
| Estos archivos GGUF, llama.cpp con Vulkan | 37 de 43 | 0,970 | 334 |

La model card senala que, con tan pocas imagenes, la diferencia en SVGs completos esta dentro del margen de azar. El comando de referencia se ejecuto con 6,6 GB de memoria grafica libre. La primera imagen tardo aproximadamente un minuto mientras el driver preparaba sus shaders.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,6 GB de memoria grafica libre con la configuracion de referencia (decodificador Q8_0 de 3,13 GB + codificador BF16 de 0,87 GB, contexto de 32.768 tokens, KV cache en q8_0).
- GPU recomendadas: RTX 4070 de 12 GB (medicion de referencia); en general, GPUs con 8 GB o mas de memoria.
- Cabe en GPU consumer: si, segun la model card puede ejecutarse en tarjetas con 8 GB de memoria.
- Opciones de despliegue: llama.cpp con el PR `ggml-org/llama.cpp#33456` (builds precompiladas en `AEmotionStudio/llama.cpp-unlimited-svg` para Windows, Linux y Apple Silicon); backend Vulkan en la medicion de referencia; vLLM con los pesos originales de Baidu.
- Latencia y throughput estimados: 334 tokens por segundo en RTX 4070 con Vulkan (frente a 273 tokens por segundo con vLLM y pesos originales); aproximadamente un minuto para la primera imagen por la preparacion de shaders del driver.
- Comando de referencia: `llama-server -m Unlimited-SVG-Q8_0.gguf --mmproj mmproj-Unlimited-SVG-BF16.gguf -c 32768 -np 1 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 --jinja --no-ui`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion documentada es frente a los pesos originales de `baidu/Unlimited-SVG` ejecutados con vLLM (ver seccion de benchmarks).

| Modelo | Parametros | Contexto | Rendimiento (SSIM mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-GGUF (llama.cpp, Vulkan) | 2,93 mil millones | 32.768 tokens | 0,970 | MIT | GGUF en Hugging Face |
| baidu/Unlimited-SVG (vLLM) | 2,93 mil millones | no disponible | 0,968 | MIT | pesos originales en Hugging Face |
| Otros modelos de image-to-svg | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que los pesos convertidos corresponden a la revision `b639846504cd82058351bd2db65da17c4a848b6c`; Baidu ha publicado pesos mas recientes que no estan incluidos en esta conversion.
- Standard llama.cpp no puede cargar estos archivos todavia: es necesario aplicar el PR `ggml-org/llama.cpp#33456` o usar las builds precompiladas del autor.
- La cuantizacion 4-bit se ha omitido deliberadamente: segun la model card, genero SVG rotos en tres de los cuatro diagramas probados. No debe asumirse que una version 4-bit sea viable.
- La inferencia requiere un preprocesado especifico de la imagen (relleno a 2048 x 2048 sobre gris 127, 127, 127 y transparencia aplanada sobre blanco) y un prompt exacto (` SVG:` con espacio inicial); desviarse de esto puede degradar la calidad.
- El muestreo debe ser greedy (`temperature` 0, `top_k` 0, `top_p` 1, `min_p` 0); no se documenta comportamiento con muestreo estocastico.
- La evaluacion se realizo sobre solo 43 imagenes, por lo que las cifras de rendimiento tienen un margen de incertidumbre amplio.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion, idiomas soportados ni limitaciones de contexto especificas.
- La licencia MIT permite uso comercial, pero debe conservarse el aviso de copyright y la atribucion correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (18 de diciembre de 2026), por lo que se trata de una conversion muy reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEmotionStudio/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp necesario: https://github.com/ggml-org/llama.cpp/pull/33456
- Builds precompiladas de llama.cpp con soporte para el modelo: https://github.com/AEmotionStudio/llama.cpp-unlimited-svg
