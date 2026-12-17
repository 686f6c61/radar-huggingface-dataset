# jaygensi/dreamshaper-xl-vae-encoder-npu

## Resumen

`jaygensi/dreamshaper-xl-vae-encoder-npu` es un paquete de binarios de contexto QNN (w8a16) que contiene la mitad **encoder** del VAE de DreamShaper XL v2 Turbo (un `AutoencoderKL` de SDXL), convertida para ejecutarse en la NPU Hexagon de chips Snapdragon recientes. Lo publica el usuario jaygensi para que la aplicacion Android LATAS pueda iniciar una generacion image-to-image desde una foto en sus modelos NPU XL de 768 px y 1024 px, cargando el binario en la NPU solo durante esa operacion.

No es un modelo generativo completo ni un checkpoint de difusion: es un artefacto de despliegue especifico de hardware. Cada grafo tiene un tamano de imagen fijo y cada binario solo carga en la generacion de NPU para la que fue compilado, por lo que el repositorio contiene diez ficheros (cinco chips x dos resoluciones), de entre 55,6 MB y 82,1 MB cada uno, con un total de 0,7 GB en el repo.

Su relevancia es de nicho pero concreta: demuestra el flujo de cuantizacion y compilacion con QAIRT 2.51 hacia HTP para Hexagon v73, v75, v79 y v81, e incluye hashes SHA-256 por fichero. El autor advierte explicitamente de que ninguno de los binarios se ha ejecutado todavia en un telefono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE encoder de SDXL (`AutoencoderKL` de DreamShaper XL v2 Turbo), exportado a ONNX fp32 con wrapper NHWC y compilado a QNN HTP context binary |
| Parametros totales | no disponible (el repo pesa 0,7 GB en total; cada binario entre 55,6 MB y 82,1 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 768 x 768 o 1024 x 1024 |
| Tipos de cuantizacion | w8a16: pesos de 8 bits por fila, activaciones de 16 bits, calibracion min-max; E/S en punto fijo uint16 (escala 1/65535) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | openrail++ |
| Formato de pesos | QNN context binary (`.bin`) para HTP; no se distribuyen safetensors ni GGUF |

Tabla de ficheros del repositorio:

| Fichero | Tamano de imagen | Chip | Hexagon | QNN soc id | Bytes |
|---|---|---|---|---|---|
| `vae-encoder-768-sm8550.bin` | 768 x 768 | Snapdragon 8 Gen 2 (SM8550) | v73 | 43 | 55.611.392 |
| `vae-encoder-768-sm8650.bin` | 768 x 768 | Snapdragon 8 Gen 3 (SM8650) | v75 | 57 | 55.611.392 |
| `vae-encoder-768-sm8750.bin` | 768 x 768 | Snapdragon 8 Elite (SM8750) | v79 | 69 | 57.204.736 |
| `vae-encoder-768-sm8850.bin` | 768 x 768 | Snapdragon 8 Elite Gen 5 (SM8850) | v81 | 87 | 56.725.504 |
| `vae-encoder-768-sm8845.bin` | 768 x 768 | Snapdragon 8 Gen 5 (SM8845), experimental | v81 | 97 | 57.212.928 |
| `vae-encoder-1024-sm8550.bin` | 1024 x 1024 | Snapdragon 8 Gen 2 (SM8550) | v73 | 43 | 78.340.096 |
| `vae-encoder-1024-sm8650.bin` | 1024 x 1024 | Snapdragon 8 Gen 3 (SM8650) | v75 | 57 | 76.943.360 |
| `vae-encoder-1024-sm8750.bin` | 1024 x 1024 | Snapdragon 8 Elite (SM8750) | v79 | 69 | 78.557.184 |
| `vae-encoder-1024-sm8850.bin` | 1024 x 1024 | Snapdragon 8 Elite Gen 5 (SM8850) | v81 | 87 | 80.125.952 |
| `vae-encoder-1024-sm8845.bin` | 1024 x 1024 | Snapdragon 8 Gen 5 (SM8845), experimental | v81 | 97 | 82.104.320 |

Interfaz del grafo:

| Elemento | Shape | Tipo |
|---|---|---|
| Entrada `image` | `[1, S, S, 3]` NHWC RGB en [0, 1], mapeada internamente a [-1, 1]; S = 768 o 1024 | uint16 en punto fijo (escala 1/65535) |
| Salida `latent` | `[1, S/8, S/8, 4]` NHWC, media de la distribucion latente ya multiplicada por 0,13025 | uint16 en punto fijo |

## Arquitectura y entrenamiento

El artefacto no entrena nada: parte de los pesos del encoder VAE de DreamShaper XL v2 Turbo, un `AutoencoderKL` estandar de SDXL con latentes de 4 canales y factor de compresion espacial 8. El proceso de conversion consta de tres pasos documentados por el autor: exportacion de los pesos de diffusers a ONNX en fp32 con un wrapper NHWC que normaliza la imagen a [-1, 1] y escala la media latente por 0,13025 (el factor que espera el UNet); cuantizacion con las herramientas QAIRT 2.51 de Qualcomm con pesos de 8 bits por fila, activaciones de 16 bits y calibracion min-max; y compilacion a binarios de contexto HTP para Hexagon v73, v75, v79 y v81.

La calibracion de los ocho ficheros originales uso 37 imagenes a 768 px y 13 a 1024 px, generadas por los builds NPU XL, recortadas al centro y escaladas; son ilustraciones del propio modelo, no fotografias. Los dos ficheros SM8845 anadidos el 2026-12-02 son una cuantizacion separada, no derivada del mismo modelo cuantizado, con 36 muestras a 768 px y 14 a 1024 px (18 y 7 imagenes, cada una tambien espejada) procedentes de builds CyberRealistic XL y de Hyper-SD / SDXL-Lightning en PC, de estilo mayoritariamente fotografico. El encoder devuelve la media determinista de la distribucion latente, no una muestra. El decoder correspondiente no esta en este repo: forma parte de cada zip NPU XL como `vae.bin`.

## Capacidades

- Codificacion de imagen a latente SDXL: convierte una imagen RGB cuadrada de 768 x 768 o 1024 x 1024 en un latente de 4 canales a 1/8 de resolucion, escalado por 0,13025.
- Punto de partida para image-to-image: el latente resultante alimenta el UNet de SDXL en el flujo de la app LATAS.
- Ejecucion en NPU Hexagon via QNN HTP, con un grafo por chip y tamano de imagen.
- Salida determinista (media latente), sin muestreo estocastico.
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un componente de vision.
- No incluye decoder, UNet, text encoder ni scheduler.

## Casos de uso

- Image-to-image en movil con aceleracion NPU: la app LATAS descarga el binario correspondiente a su chip y resolucion la primera vez que se envia una foto con un modelo NPU XL y lo carga en la NPU solo para esa imagen, reduciendo el coste de codificar la foto en CPU.
- Integracion en pipelines de generacion SDXL on-device: cualquier app Android que ejecute SDXL sobre QNN puede usar este encoder para obtener el latente inicial de una foto antes de la fase de denoising.
- Prototipado de flujos de conversion Qualcomm: los binarios y sus hashes sirven como referencia reproducible de un pipeline QAIRT 2.51 (ONNX fp32 con wrapper NHWC, w8a16 por fila, calibracion min-max, compilacion HTP para v73/v75/v79/v81).
- Verificacion de compatibilidad por SoC: la tabla de soc ids (43, 57, 69, 87, 97) permite comprobar que binario acepta el DSP de un dispositivo concreto antes de distribuirlo.
- Evaluacion de cuantizacion en simulador: el resultado publicado (similitud coseno 0,9991 en dos imagenes de validacion a 768 px) sirve como linea base para comparar recetas de cuantizacion alternativas del VAE de SDXL.
- Uso experimental en Snapdragon 8 Gen 5: los ficheros SM8845 permiten probar la ruta soc id 97, separada de la del 8 Elite Gen 5 (soc id 87), cuyo DSP rechaza el binario de 87 segun el issue 7516 de google-ai-edge/LiteRT.

## Benchmarks y rendimiento

Calidad medida por el autor en el simulador HTP x86 de Qualcomm (no en telefono), con el binario de 768 px para Hexagon v73 frente al encoder fp32, sobre 2 imagenes reservadas no incluidas en la calibracion:

| Metrica | Imagen 1 | Imagen 2 |
|---|---|---|
| Similitud coseno | 0,9991 | 0,9991 |
| Error relativo | 4,0 % | 4,2 % |
| Error absoluto maximo | 1,0 | 1,3 |

Para los ficheros SM8845 a 768 px, en el mismo simulador y con 2 imagenes reservadas:

| Metrica | Imagen 1 | Imagen 2 |
|---|---|---|
| Similitud coseno | 0,9982 | 0,9993 |
| Error relativo | 5,95 % | 3,78 % |
| Error absoluto maximo | 1,49 | 1,43 |

No hay resultados para los binarios de 1024 px (no se ejecutaron en el simulador, aproximadamente una hora por imagen) ni para los binarios v75, v79 y v81 (compilados desde los mismos modelos cuantizados pero no ejecutados). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un encoder VAE.

## Requisitos de hardware

- VRAM: no disponible; el modelo esta pensado para memoria de NPU, no para GPU. Cada binario ocupa entre 55,6 MB y 82,1 MB en disco y se carga en la NPU solo durante la codificacion.
- GPU recomendadas: no aplica. El artefacto solo se ejecuta en NPU Hexagon de Snapdragon 8 Gen 2 (SM8550), 8 Gen 3 (SM8650), 8 Elite (SM8750), 8 Elite Gen 5 (SM8850) y, de forma experimental, 8 Gen 5 (SM8845).
- Compatibilidad con GPU de consumo: no aplica; no se distribuyen pesos en safetensors ni GGUF para ejecucion en CUDA o CPU.
- Opciones de despliegue: QNN / QAIRT en Android sobre el HTP de Hexagon; el autor menciona la app LATAS como consumidor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor solo indica que la ejecucion en el simulador x86 tarda aproximadamente una hora por imagen a 1024 px, dato que no es representativo del rendimiento en dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jaygensi/dreamshaper-xl-vae-encoder-npu` | Encoder VAE SDXL en QNN HTP (w8a16) | no disponible (binarios de 55,6 a 82,1 MB) | Imagen fija de 768 x 768 o 1024 x 1024 | openrail++ | Hugging Face, 10 binarios por chip y resolucion |
| Encoder VAE de `Lykon/dreamshaper-xl-v2-turbo` | Encoder VAE SDXL en fp32 (diffusers) | no disponible | Imagen configurable, latentes de 4 canales a 1/8 | openrail++ | Hugging Face |
| Encoder VAE de SD 1.x | Encoder VAE SD 1.x | no disponible | Imagen configurable | CreativeML OpenRAIL-M | Hugging Face |

La comparativa relevante es con el encoder original de DreamShaper XL v2 Turbo: mismo modelo base y misma licencia, pero en fp32 y sin compilacion por chip; el artefacto de jaygensi anade cuantizacion w8a16 y compilacion HTP a cambio de fijar resolucion y generacion de NPU. El encoder de SD 1.x no es intercambiable, segun el autor, porque SDXL usa otro VAE, otra escala latente y latentes de mayor tamano. No hay datos publicados de modelos comparables de encoder VAE compilados para NPU en la informacion disponible.

## Limitaciones y advertencias

- Ninguno de los diez binarios se ha ejecutado en un telefono; la unica medicion es en simulador x86 y solo para el binario de 768 px de Hexagon v73.
- Los binarios de 1024 px no se probaron en el simulador y los de v75, v79 y v81 no se ejecutaron en ningun entorno.
- Los ficheros SM8845 son experimentales, compilados para soc id 97 y no probados en dispositivo; el DSP del Snapdragon 8 Gen 5 rechaza el binario de soc id 87 (issue 7516 de google-ai-edge/LiteRT).
- Un context binary solo carga en la generacion de NPU para la que se compilo y cada grafo tiene un tamano de imagen fijo: no hay fallback ni reutilizacion entre chips o resoluciones.
- El error relativo del encoder cuantizado (4,0-4,2 % a 768 px, frente a aproximadamente 1 % del encoder de SD 1.x) es mayor que el del VAE original; el autor lo considero aceptable frente al ruido que anade image-to-image, pero lo juzgo solo con dos imagenes, sin inspeccion visual de las imagenes generadas.
- La calibracion de los ocho ficheros originales uso ilustraciones del propio modelo, no fotografias; los SM8845 usaron imagenes mayoritariamente fotograficas. El sesgo de dominio de la calibracion puede afectar a la precision en entradas fuera de ese estilo.
- Licencia openrail++: impone avisos de modificacion (el autor documenta los cambios) y restricciones de uso comercial y de contenido; conviene revisar sus terminos antes de distribuir el binario en una app.
- El repositorio no incluye decoder, UNet, text encoder ni scheduler: es un componente parcial y no puede generar imagenes por si solo.
- No hay garantia de soporte en otros SoC Snapdragon ni en versiones de Hexagon distintas de v73, v75, v79 y v81.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jaygensi/dreamshaper-xl-vae-encoder-npu
- Modelo base: https://huggingface.co/Lykon/dreamshaper-xl-v2-turbo
- Issue de LiteRT citado por el autor (google-ai-edge/LiteRT, issue 7516): https://github.com/google-ai-edge/LiteRT/issues/7516
- Aplicacion LATAS: no disponible (sin enlace en la informacion proporcionada)
- Paper, blog o demo adicionales: no disponible
