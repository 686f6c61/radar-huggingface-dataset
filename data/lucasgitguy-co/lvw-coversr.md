# Lucasgitguy-co/LvW-CoverSR

## Resumen

LvW-CoverSR es un modelo de superresolucion 4x disenado especificamente para portadas de album y arte grafico plano, publicado por Lucasgitguy-co bajo licencia BSD-3-Clause. Se ha derivado de Real-ESRGAN (concretamente, de la arquitectura SRVGGNetCompact de 64 canales y 14 convoluciones, partiendo de los pesos de realesr-general-x4v3) y se ha reentrenado sobre un corpus filtrado de ilustraciones, tipografias y portadas sinteticas para degradaciones tipicas de imagenes pequenas en linea (bloques JPEG, ruido, desenfoque y texto sobreexajustado).

Su relevancia practica radica en el tamano: 547.440 parametros y 1,1 MB en ONNX fp16, lo que permite ejecutar el modelo en navegador sobre WebGPU. Convierte una portada de 300 px en 1200 px en 83 ms en un MacBook Air M4 con Chromium, aproximadamente el doble de rapido que realesr-general-x4v3 (167 ms) en la misma tarea.

El propio autor documenta que una de sus puertas de calidad no se cumplio: en arte grafico el modelo queda 0,021 LPIPS por detras de realesr-general-x4v3 (0,249 frente a 0,228), cuando el criterio exigia una diferencia maxima de 0,01. Compensa esa diferencia con la mitad de parametros y el doble de velocidad, y con una tasa de error de caracteres ligeramente mejor en texto (5,22 % frente a 6,27 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (Real-ESRGAN), 64 canales x 14 convoluciones |
| Parametros totales | 547.440 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, entrada de hasta 4x resolucion variable) |
| Tipos de cuantizacion | FP32, FP16, INT8 |
| Idiomas soportados | No aplica (imagen-a-imagen); el texto reconocible depende de fuentes tipograficas, no de idioma |
| Licencia | BSD-3-Clause |
| Formato de pesos | Safetensors (2,2 MB), ONNX FP32 (2,2 MB), ONNX FP16 (1,1 MB), ONNX INT8 (0,6 MB). GGUF y MLX no disponibles |
| Entrada / salida | `input` float32 RGB [0, 1], forma [1, 3, H, W] con H y W arbitrarios; `output` [1, 3, 4H, 4W] |
| Pipeline | image-to-image |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo adopta SRVGGNetCompact de Real-ESRGAN con 64 canales y 14 convoluciones, una red completamente convolucional sin mecanismos de atencion ni normalizacion, lo que explica su huella de 547.440 parametros. Se inicializa desde realesr-general-x4v3 y se reentrena para el dominio de arte grafico plano: carteles, ilustraciones, impresiones tipograficas y portadas sinteticas.

Los datos de entrenamiento proceden de Openverse (Wikimedia Commons, Flickr, rawpixel y museos): 888 imagenes CC0 y 1.632 imagenes CC BY 1.0 a 4.0 para entrenamiento, mas 3.000 portadas sinteticas generadas con `synth.py` (MIT). El filtrado aplica dos pruebas sobre los pixeles (proporcion de pixeles casi planos y proporcion de pixeles en los 32 colores dominantes) para excluir fotografias, y las particiones se separan por autor. Se descartaron 163 imagenes de evaluacion y desarrollo por inspeccion manual y 6 imagenes de entrenamiento por similitud dHash. En las portadas sinteticas se retuvieron 39 fuentes y el 10 % del diccionario para las particiones de texto.

La degradacion aplicada a las entradas de 300 px imita el aspecto de portadas pequenas en linea: bloques JPEG, ruido, desenfoque y texto sobreexajustado. No se reporta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Superresolucion 4x de imagenes RGB con resolucion de entrada arbitraria.
- Reconstruccion de bordes y de texto tipografico: la tasa de error de caracteres con Tesseract 5.5.5 sobre portadas sinteticas de texto es del 5,22 % en PyTorch y 5,93 % en ONNX FP16, frente al 6,27 % del modelo base y el 9,24 % del bicubico.
- Mejora de arte grafico plano: 0,249 LPIPS en portadas CC, frente a 0,516 del bicubico.
- Ejecucion en navegador sobre WebGPU via onnxruntime-web, con pesos de 1,1 MB.
- Ejecucion en CPU con la variante INT8 de 0,6 MB.
- Sin soporte de tool calling, agentes, vision multimodal, audio ni razonamiento textual: es un modelo estrictamente de imagen-a-imagen.
- No procesa multiples imagenes por llamada ni por lotes; la forma esperada es [1, 3, H, W].

## Casos de uso

- Servicio de portadas en una aplicacion web: el modelo se carga como ONNX FP16 en el cliente con onnxruntime-web y WebGPU, permitiendo sustituir miniaturas de 300 px por 1200 px sin coste de servidor y con una latencia de 83 ms en hardware comparable a un M4.
- Catalogo musical o de podcasts en produccion: se puede insertar en el pipeline de subida para generar la version de alta resolucion de la portada a partir de la imagen original del usuario, con una unica pasada por imagen y sin dependencia de servicios externos.
- Edicion grafica en navegador: para herramientas tipo editor de carteles o plantillas de diseno, la variante FP16 mantiene el presupuesto de 100 ms por operacion, lo que permite previsualizar el resultado antes de confirmar el renderizado final.
- Digitalizacion de material tipografico impreso de baja resolucion: la bajada de tasa de error de caracteres (de 9,24 % bicubico a 5,22 %) permite mejorar OCR posterior en carteles, etiquetas y portadas antes de pasarlos a Tesseract u otros motores.
- Procesado por lotes en CPU en entornos sin GPU: la variante INT8 de 0,6 MB es adecuada para reescalar colecciones de miniaturas en un servidor modesto; su coste es una degradacion LPIPS pequena (0,255) y una tasa de error de caracteres de 6,84 %, aun mejor que el modelo base FP32.
- Restauracion de archivo para ilustraciones planas: el filtrado de entrenamiento excluye fotografias, por lo que es un buen candidato para escanear grabados, serigrafias y disenos planos, donde el modelo realza lineas y texto sin introducir textura fotografica artificial.
- Aplicaciones sin backend en navegador (PWA, extension de navegador o demo de portafolio): al pesar 1,1 MB y no necesitar GPU dedicada, se puede distribuir en CDN y ejecutarse localmente en el dispositivo del usuario.
- Integracion en un flujo de generacion de datos sinteticos para entrenamiento: la combinacion de modelo pequeño y salida predecible permite generar pares de baja y alta resolucion de forma masiva.

## Benchmarks y rendimiento

LPIPS en su variante AlexNet (menor es mejor). La tasa de error de caracteres (CER) corresponde a Tesseract 5.5.5 sobre las lineas de texto que reconoce exactamente en el original de 1200 px (186 de 253). Las entradas son de 300 px generadas con una degradacion fija por archivo.

| Modelo | Parametros | LPIPS portadas CC | LPIPS portadas de texto | CER texto | Lineas exactas | WebGPU 300 -> 1200 |
|---|---|---|---|---|---|---|
| Bicubico | - | 0,516 | 0,480 | 9,24 % | - | - |
| realesr-general-x4v3 | 1.213.296 | 0,228 | 0,184 | 6,27 % | 79,6 % | 167 ms |
| LvW-CoverSR (PyTorch) | 547.440 | 0,249 | 0,200 | 5,22 % | 83,9 % | - |
| LvW-CoverSR FP16 ONNX | - | 0,249 | 0,200 | 5,93 % | 82,8 % | 83 ms |
| LvW-CoverSR INT8 ONNX | - | 0,255 | 0,245 | 6,84 % | 81,2 % | 498 ms |

Cumplimiento de las puertas de calidad declaradas por el autor:

| Puerta | Requisito | LvW-CoverSR | Resultado |
|---|---|---|---|
| LPIPS en 100 portadas CC frente a bicubico | al menos 0,10 mejor que 0,516 | 0,249 | pasa |
| LPIPS en 100 portadas CC frente a realesr-general-x4v3 | como maximo 0,228 + 0,01 | 0,249 | falla |
| CER OCR en 100 portadas sinteticas de texto | por debajo de 9,24 % (bicubico) y 6,27 % (base) | 5,22 % (ONNX FP16 5,93 %) | pasa |
| 300 -> 1200 px, Chromium WebGPU, M4 | menos de 100 ms | 83 ms (FP16) | pasa |

Fidelidad de las exportaciones respecto a PyTorch: FP32 ONNX 120 dB PSNR, FP16 ONNX 82 dB PSNR, INT8 ONNX 40 dB PSNR.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo contiene 547.440 parametros (unos 2,2 MB en FP32 y 1,1 MB en FP16). La memoria dominante es la de las activaciones, proporcional a H x W x 64 canales. Para una entrada de 300 x 300 px la huella es minima; para entradas grandes conviene trocear la imagen.
- GPU recomendadas: no se requiere GPU dedicada. El autor ha medido 83 ms con WebGPU en un Apple M4 (MacBook Air). No se han publicado mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, cualquier GPU con soporte WebGPU o con onnxruntime (CPU o GPU). La variante INT8 esta pensada para CPU.
- Opciones de despliegue: onnxruntime (CPU o GPU, FP32 o INT8), onnxruntime-web con WebGPU (FP16), PyTorch con `arch.py` y safetensors. No hay soporte GGUF, llama.cpp ni MLX.
- Latencia y throughput: 83 ms para 300 -> 1200 px con FP16 ONNX en WebGPU (Chromium, M4); 167 ms para realesr-general-x4v3 en el mismo entorno; 498 ms para INT8 ONNX en WebGPU, donde onnxruntime-web probablemente ejecuta los operadores de cuantizacion y descuantizacion en CPU. No se ha publicado throughput agregado (imagenes por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | LPIPS portadas CC | CER texto | WebGPU 300 -> 1200 | Licencia |
|---|---|---|---|---|---|---|
| LvW-CoverSR | 547.440 | Superresolucion 4x para arte grafico plano, en navegador | 0,249 | 5,22 % (5,93 % FP16) | 83 ms | BSD-3-Clause |
| realesr-general-x4v3 | 1.213.296 | Superresolucion 4x generalista de Real-ESRGAN | 0,228 | 6,27 % | 167 ms | No disponible en la informacion proporcionada |
| Bicubico | - | Interpolacion clasica | 0,516 | 9,24 % | - | - |

No se dispone de datos comparativos con otros modelos de superresolucion de arte grafico o de ejecucion en navegador (por ejemplo, SwinIR o variantes de Real-ESRGAN orientadas a navegador), porque no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Una de las puertas de calidad declaradas por el autor no se cumple: el modelo queda 0,021 LPIPS por detras de realesr-general-x4v3 en arte grafico, cuando se aceptaba una diferencia maxima de 0,01. Es ligeramente mas blando en texturas finas.
- El entrenamiento no incluye fotografias (se filtraron explicitamente); el rendimiento en escenas fotograficas no esta evaluado y probablemente sea inferior al de un modelo generalista.
- La variante INT8 en WebGPU tarda 498 ms, casi seis veces mas que la FP16, probablemente porque onnxruntime-web no ejecuta los operadores de cuantizacion en GPU. Debe usarse en CPU.
- La evaluacion se ha hecho sobre 100 portadas CC y 100 portadas sinteticas de texto, con conjuntos de desarrollo y evaluacion de 15 y 48 imagenes CC0, 17 y 52 CC BY y 60 y 100 sinteticas. Es un conjunto pequeno, por lo que las cifras tienen un margen de incertidumbre amplio.
- Las portadas sinteticas usan 172 fuentes de macOS; la generalizacion a tipografias no vistas (las 39 fuentes retenidas) puede degradar la calidad del texto.
- No soporta GGUF, llama.cpp ni MLX, por lo que no puede integrarse en ecosistemas de inferencia local basados en esos formatos.
- No procesa en lotes: la forma esperada es [1, 3, H, W].
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso, pero el autor no incluye imagenes de entrenamiento en el repositorio; solo manifiestos con autor, licencia y pagina de origen. Verificar el cumplimiento de las condiciones CC BY 1.0 a 4.0 de las fuentes externas si se redistribuye el modelo o se publica la derivacion.
- El repositorio tiene 8 descargas y 0 likes en el momento de la consulta y el modelo es muy reciente (creado el 17 de diciembre de 2026), por lo que no existe una comunidad de usuarios consolidada ni validacion independiente de los resultados.
- No se han publicado sesgos conocidos ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-CoverSR
- Repositorio de codigo: https://github.com/Gitguy268/lvw-coversr
- Archivo ONNX FP16 para navegador: https://huggingface.co/Lucasgitguy-co/LvW-CoverSR/resolve/main/lvw-coversr-x4-fp16.onnx
- onnxruntime-web (CDN citado en la model card): https://cdn.jsdelivr.net/npm/onnxruntime-web@1.31.1/dist/ort.webgpu.min.mjs
- Licencia BSD-3-Clause: https://opensource.org/licenses/BSD-3-Clause
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
