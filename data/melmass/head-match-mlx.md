# melmass/head-match-mlx

## Resumen

Head Match es un paquete de pesos en formato MLX que implementa un pipeline de reconstruccion de cabeza humana en 3D a partir de una o varias fotografias. Lo desarrolla el autor independiente melmass y se apoya en dos modelos de Google: GLR v4 small, una red de deteccion de 729 puntos faciales (landmarks), y GNM v4.0, un modelo generativo de malla de cabeza humana con 17 821 vertices, 253 componentes de identidad y 383 de expresion. El pipeline coloca los 729 puntos sobre un recorte facial de 448 x 448 pixeles y despues ajusta la malla GNM mediante un solver de Gauss-Newton hasta alinear sus 729 vertices correspondientes con esos puntos.

La relevancia practica es que todo el proceso se ejecuta en local sobre hardware Apple mediante MLX, sin dependencias de servicios en la nube, y con un peso total de unos 103 MB repartidos en dos ficheros safetensors. El modelo no genera texto ni codigo: es un componente de vision 3D especializado en avatares, captura facial y comparacion de identidad. Su publicacion es muy reciente y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: red convolucional MobileNetV2 + bloques transformer con cross-attention (GLR v4 small) y modelo morfable 3DMM con skinning (GNM v4.0) |
| Parametros totales | No disponible (los ficheros suman 103,2 MB en float32 y float16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 (landmarks) y float16 (bases de identidad y expresion) |
| Idiomas soportados | No aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: `landmarks.safetensors` y `head.safetensors`) |

## Arquitectura y entrenamiento

El fichero `landmarks.safetensors` contiene 269 tensores extraidos del modelo TFLite `glr_head_small` de `google/glr-v4` (commit `e7139c9`). La red parte de un stem MobileNetV2 que reduce la imagen a 28 x 28 x 256, seguido de dos bloques transformer sobre 10 x 10 tokens, dos tokens agrupados y cuatro capas de cross-attention con 729 consultas cada una que refinan iterativamente la posicion de cada punto. La salida son 729 landmarks en pixeles del recorte de 448 x 448 junto con una varianza por punto. El fichero incluye tambien la matriz de remuestreo 28 a 10, las consultas ya proyectadas, los offsets de salida y la media y desviacion estandar de entrada.

El fichero `head.safetensors` contiene GNM v4.0 de `google/gnm-v4` (commit `e79c193`): plantilla de 17 821 vertices en metros, bases de identidad (253 componentes) y de expresion (383 componentes) en float16, cuatro articulaciones (cuello, cabeza, ojo izquierdo y ojo derecho) con sus padres y pesos de skinning, 35 324 triangulos con coordenadas UV y regiones texturizadas (piel, ojos, dientes, lengua), una mascara facial de vertices para comparar cabezas y los indices que mapean los 729 landmarks de GLR a vertices de GNM. El ajuste de identidad es compartido entre todas las fotos de una persona, mientras que expresion, pose y distancia focal se resuelven por foto. La conversion a float16 introduce un error medio de 0,0013 mm y maximo de 0,013 mm frente a float32. No se documenta el proceso de entrenamiento original de GLR ni de GNM, solo la conversion de pesos.

## Capacidades

- Deteccion de 729 landmarks faciales sobre recortes de 448 x 448 pixeles, con varianza por punto.
- Reconstruccion de malla de cabeza 3D completa (17 821 vertices, 35 324 triangulos) con identidad, expresion, pose y distancia focal.
- Ajuste multi-foto: la identidad se estima de forma conjunta a partir de 1, 3 o 5 imagenes de la misma persona.
- Modelado de expresion facial mediante 383 componentes y de identidad mediante 253 componentes.
- Skinning con cuatro articulaciones y regiones texturizadas diferenciadas (piel, ojos, dientes, lengua).
- Comparacion de dos cabezas mediante la mascara facial de vertices (`hockey_mask`).
- Ejecucion local en dispositivos Apple mediante MLX, integrable en Swift a traves de MLXHeads (`HeadMatch`) y en el nodo Head Match de Nodal.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Creacion de avatares 3D personalizados: a partir de una o varias fotos del usuario se obtiene una malla de cabeza con identidad consistente, adecuada para integrarla en entornos de realidad aumentada o videojuegos.
- Captura facial para animacion: el ajuste por foto de expresion y pose permite trasladar gestos del usuario a un personaje 3D sin servicios en la nube.
- Verificacion de identidad geometrica: la comparacion de cabezas mediante la mascara facial de vertices sirve para medir similitud entre reconstrucciones de distintas fotos o personas.
- Pruebas de forma de cabeza en aplicaciones de salud o ergonomia: el modelo permite estimar dimensiones craneales aproximadas a partir de fotos, siempre con validacion profesional adicional.
- Filtros y efectos en tiempo real en macOS e iOS: al ejecutarse con MLX en el dispositivo, evita el envio de imagenes biometricas a servidores externos.
- Investigacion en vision 3D: los ficheros de paridad (`parity/`) con cabezas sinteticas de forma conocida permiten validar el ajuste de identidad con 1, 3 y 5 vistas sin usar fotos reales.
- Prototipado de pipelines de reconstruccion facial: el codigo de conversion y los indices de correspondencia entre GLR y GNM facilitan reutilizar los pesos en otros frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la conversion: el paso a float16 desplaza una cabeza ajustada 0,0013 mm de media y 0,013 mm como maximo frente a float32, medido sobre 30 ajustes de una sola foto del prototipo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ocupan 103,2 MB, por lo que la inferencia cabe holgadamente en memoria unificada de cualquier Mac moderno.
- GPU recomendadas: hardware Apple con soporte MLX (chips de la serie M). No se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no hay datos para GPUs de escritorio convencionales.
- Opciones de despliegue: MLX (libreria declarada), MLXHeads en swift-toys y el nodo Head Match de Nodal. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melmass/head-match-mlx | No disponible (103,2 MB en pesos) | No aplica | Sin benchmarks publicados | Apache 2.0 | Hugging Face, MLX |
| google/glr-v4 | No disponible | No aplica | No disponible | No disponible en la informacion | Modelo base citado |
| google/gnm-v4 | No disponible | No aplica | No disponible | No disponible en la informacion | Modelo base citado |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (por ejemplo, otros modelos 3DMM o detectores de landmarks); la informacion proporcionada solo identifica los dos modelos base de Google de los que derivan los pesos.

## Limitaciones y advertencias

- Modelo especializado en vision 3D: no genera texto, codigo ni responde a instrucciones; no debe evaluarse como un LLM.
- Dependencia de MLX: la libreria declarada es MLX, orientada a hardware Apple; no se documenta compatibilidad con otros entornos de ejecucion.
- Sin benchmarks publicados: no hay datos de precision de landmarks ni de error de reconstruccion frente a otros metodos, solo las metricas de conversion a float16.
- El ajuste de identidad requiere varias fotos para ser fiable; la model card menciona pruebas con 1, 3 y 5 vistas, pero no se reportan tasas de error por numero de imagenes.
- Datos biometricos: el uso con fotos reales implica tratamiento de datos personales sensibles; conviene revisar las obligaciones del RGPD antes de desplegarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se hereda de los modelos base de Google, cuyas condiciones propias no se detallan en la informacion disponible.
- La model card advierte de que la carpeta `parity/` no contiene fotos de personas, solo cabezas sinteticas y ruido; no hay ejemplos con datos reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/melmass/head-match-mlx
- Modelo base GLR v4: https://huggingface.co/google/glr-v4
- Modelo base GNM v4: https://huggingface.co/google/gnm-v4
