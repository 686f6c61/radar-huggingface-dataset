# fastforks/sapiens2-normal

## Resumen

Sapiens2 normals es un modelo de estimacion de normales de superficie para personas, desarrollado por Meta (2026) y empaquetado para su uso en el ecosistema `fastforks` por el autor `fastforks`. Se trata de un ViT (Vision Transformer) con RoPE, grouped-query attention y SwiGLU, preentrenado sobre 1.000 millones de imagenes humanas y ajustado con una cabeza de upsampling PixelShuffle sobre personas renderizadas. El modelo toma una imagen RGB y devuelve un mapa de normales de superficie en el encuadre de camara.

La relevancia practica del modelo reside en su especializacion: no es un estimador de profundidad generico, sino un modelo entrenado especificamente sobre cuerpos humanos para producir normales de superficie coherentes con la anatomia, lo que resulta util en pipelines de reconstruccion 3D, avatares, vision por computador y analisis de postura. Se distribuye en dos variantes de distinto tamano (0.4b y 1b parametros) y admite resoluciones de entrada y salida flexibles.

Este repositorio de `fastforks` no contiene pesos: es una model card que descarga los pesos originales de Meta y los verifica mediante SHA-256. El modelo base es `facebook/sapiens2-normal-0.4b`, con una variante de 1b disponible en el mismo ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) con RoPE, grouped-query attention y SwiGLU, cabeza de upsampling PixelShuffle |
| Parametros totales | 0.4b (variante `sapiens2-normal-0.4b`) y 1b (variante `sapiens2-normal-1b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; admite entradas H x W >= 1, redimensionadas o con padding interno) |
| Tipos de cuantizacion | no disponible; los benchmarks se reportan en fp16 y fp32 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | other: Sapiens2 License (custom de Meta); uso comercial permitido con restricciones |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con mejoras arquitectonicas propias de los transformers modernos: positional encoding rotacional (RoPE), grouped-query attention y activaciones SwiGLU. La cabeza de salida emplea upsampling mediante PixelShuffle para producir mapas de normales a la resolucion de la imagen de entrada (con relacion de aspecto mantenida y padding interno). La entrada se procesa a 1024 x 768 y la salida se genera al tamano de la imagen.

El preentrenamiento se realizo sobre Humans-1B, un dataset interno de Meta con 1.000 millones de imagenes de personas que no ha sido publicado. El ajuste fino para la tarea de normales se llevo a cabo sobre personas renderizadas, empleando MetaSim y escaneos de RenderPeople (tambien no publicados). No se documenta en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion, ni el numero exacto de tokens o imagenes empleadas en el ajuste fino. La salida son normales de superficie en formato `[B, H, W, 3]` como vectores unitarios en el encuadre de camara (x derecha, y abajo, z hacia delante).

## Capacidades

- Estimacion de normales de superficie de personas a partir de una imagen RGB.
- Salida de normales como vectores unitarios en el encuadre de camara, con resolucion igual a la de la imagen de entrada.
- Soporte de entradas de cualquier resolucion H x W >= 1, con redimensionado o padding interno que preserva la relacion de aspecto.
- Dos backends de ejecucion: `portable` (PyTorch) y `kernels` (kernel optimizados de `fastforks`).
- Aceleracion opcional mediante `torch.compile` y TensorRT.
- No es un modelo de generacion de texto, razonamiento, codigo ni tool calling; no dispone de modo de pensamiento ni de capacidades multimodales mas alla de la imagen de entrada.

## Casos de uso

- Reconstruccion 3D de cuerpos humanos: las normales de superficie son la entrada natural de pipelines de fotogrametria o generacion de mallas; el modelo proporciona normales coherentes con la anatomia de personas sin necesidad de escaneos dedicados.
- Creacion de avatares digitales: a partir de una unica imagen de una persona, se obtiene el mapa de normales necesario para inferir deformaciones de superficie y vestuario en entornos de realidad virtual o produccion de contenido.
- Analisis de postura y movimiento: las normales permiten estimar la orientacion local de la piel y las superficies, util en seguimiento de movimiento, rehabilitacion y deporte.
- Vision por computador en produccion: el backend `kernels` reduce a una fraccion el tiempo de inferencia (78 ms en 0.4b a 2048x1536) y el consumo de memoria (1,3 GiB), lo que lo hace viable en servidores con GPU modestas para procesamiento por lotes.
- Mejora de renderizado y efectos visuales: las normales generadas se pueden usar como mapas de opacidad y relieve en composicion de imagenes sobre personas, evitando iluminacion plana en postproduccion.
- Datos sinteticos de entrenamiento: el modelo permite anotar automaticamente datasets de imagenes de personas con normales de superficie, acelerando el entrenamiento de otros modelos de vision.
- Aplicaciones de moda y comercio: estimacion de la forma superficial del cuerpo a partir de imagenes de catalogo para probadores virtuales y analisis de ajuste de prendas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es de vision y no de lenguaje. La informacion proporcionada incluye mediciones de velocidad y memoria en la RTX 5060 Ti de 16 GB:

| Modelo | Entrada | Tiempo portable (ms) | Tiempo kernels (ms) | Memoria pico portable (MiB asignada / reservada) | Memoria pico kernels (MiB asignada / reservada) |
|---|---|---|---|---|---|
| `sapiens2-normal-0.4b` | 2048x1536 | 153 | 78,0 | 1518 / 1700 | 1297 / 1520 |
| `sapiens2-normal-1b` | 2048x1536 | 371 | 191 | 3590 / 3784 | 3370 / 3586 |
| `sapiens2-normal-0.4b` | 1024x768 | 152 | 77,2 | 1491 / 1620 | 1270 / 1460 |
| `sapiens2-normal-1b` | 1024x768 | 370 | 189 | 3563 / 3704 | no disponible |

Aceleracion de `kernels` frente a `portable`: 2,0x en 0.4b y 1,9x en 1b. `torch.compile` reduce a 127 ms (0.4b) y 318 ms (1b) en 1024x768. TensorRT en fp16 ofrece 280 ms (0.4b) y 394 ms (1b), con un coste de preparacion de 65,7 s y 120 s respectivamente.

## Requisitos de hardware

- `sapiens2-normal-0.4b`: pico de 1,5 GiB asignados (1,9 GiB reservados) a 2048x1536 y fp16; cabe en cualquier GPU consumer con 4 GB o mas.
- `sapiens2-normal-1b`: pico de 3,5 GiB asignados (4,0 GiB reservados) a 2048x1536 y fp16; cabe en GPU consumer de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 5060 Ti).
- GPU recomendadas: RTX 5060 Ti 16 GB (mediciones oficiales); se espera funcionamiento correcto en A100, H100 y RTX 4090 sin problemas de memoria.
- Despliegue: PyTorch con backend `portable`, backend `kernels` de `fastforks`, `torch.compile` y TensorRT. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo autorregresivo.
- Latencia y throughput: 78 ms (0.4b) y 191 ms (1b) por imagen a 2048x1536 con `kernels`; primera llamada de 0,16-0,26 s. La carga del modelo tarda entre 0,43 y 2,28 s segun backend y variante.
- Memoria de inicio: hasta 3000x4000 la variante 0.4b alcanza 1,5 GiB asignados y 1,9 GiB reservados; la 1b, 3,5 GiB asignados y 4,0 GiB reservados.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Resolucion de entrada | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|---|
| `fastforks/sapiens2-normal` (este) | 0.4b / 1b | Normales de superficie de personas | H x W >= 1 (probado hasta 3000x4000) | Sapiens2 License (custom Meta) | Permitido con restricciones | Pesos en `facebook/sapiens2-normal-0.4b` y `-1b` |
| `depth-anything` / `da3mono-large` | no disponible | Profundidad monoculo | no disponible | no disponible | no disponible | Referenciado como `depth` en la card de fastforks |
| `depth-pro` | no disponible | Profundidad monoculo con estimacion de camara | no disponible | no disponible | no disponible | Referenciado como `depth` en la card de fastforks |
| `MoGe` | no disponible | Profundidad y geometria monoculo | no disponible | no disponible | no disponible | Referenciado como `depth` en la card de fastforks |

La comparativa con modelos de profundidad no es directa: Sapiens2 normals produce normales de superficie especializadas en personas, mientras que los modelos de la tabla producen mapas de profundidad generica. No se dispone de otros modelos de normales de superficie de personas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Sapiens2 (custom de Meta): el uso comercial esta permitido pero sujeto a restricciones explicitas (prohibicion de vigilancia, identificacion biometrica, deepfakes, inferencia de atributos sensibles y uso militar). La redistribucion debe incluir la licencia.
- La card de `fastforks` califica el uso comercial de los pesos como "unclear (treat as no)", en contradiccion parcial con la nota de licencia; conviene revisar la licencia original antes de cualquier uso comercial.
- Los datos de entrenamiento (Humans-1B, MetaSim, RenderPeople) no son publicos, lo que impide auditar la composicion del dataset y sus posibles sesgos.
- El modelo esta especializado en personas: su rendimiento fuera de ese dominio (paisajes, objetos, animales) no esta documentado y previsiblemente sera inferior al de modelos de profundidad genericos.
- No se documentan sesgos demograficos, pero el preentrenamiento sobre 1.000 millones de imagenes humanas internas puede heredar sesgos de representacion no cuantificados.
- El modelo genera normales, no profundidad metric: no proporciona escala absoluta en metros y no debe usarse como sustituto de un sensor de profundidad calibrado.
- La variante experimental (`tier: experimental`) sugiere que la API y los pesos pueden cambiar sin garantia de estabilidad.
- El repositorio de `fastforks` no aloja los pesos: la disponibilidad depende de los enlaces a los repositorios originales de Meta y de que los SHA-256 sigan coincidiendo.
- No se documenta el comportamiento con imagenes que contengan varias personas, oclusiones severas o condiciones de iluminacion extremas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/fastforks/sapiens2-normal
- Pesos originales 0.4b: https://huggingface.co/facebook/sapiens2-normal-0.4b
- Pesos originales 1b: https://huggingface.co/facebook/sapiens2-normal-1b
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original de Sapiens2: https://github.com/facebookresearch/sapiens2
- Licencia de Sapiens2: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Model card original (0.4b): https://huggingface.co/facebook/sapiens2-normal-0.4b/blob/52886591372f049acd4d59ae6d0a792ae1a61ac5/README.md
