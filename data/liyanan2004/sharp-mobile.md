# LiYanan2004/sharp-mobile

## Resumen

sharp-mobile es una version comprimida de Apple SHARP, un modelo de reconstruccion de escenas 3D mediante Gaussian splatting a partir de una unica imagen. Lo desarrolla LiYanan2004 como derivado del trabajo original de Apple y esta publicado en Hugging Face bajo la licencia Apple Machine Learning Research Model License. Su proposito es trasladar la reconstruccion 3D de alta calidad a dispositivos moviles, reduciendo el tiempo de inferencia de unos 10 segundos en el SHARP original a aproximadamente 3 segundos en un iPhone 17 y a unos 1,8 segundos en dispositivos con doble ANE como el iPhone 18 Pro Max.

El modelo no es un modelo de lenguaje: es un sistema de vision por computador especializado en reconstruccion 3D explicita, que predice primitivas gaussianas 3D (medias, valores singulares, cuaterniones, colores y opacidades) a partir de una imagen RGB de 1536x1536 pixeles. La compresion se logra mediante encoders globales y locales mas pequenos, capas MLP de bajo rango y compresion de pesos con tablas LUT de 8 bits en el encoder local, manteniendo el resto en FP16.

La relevancia actual radica en que demuestra que es posible ejecutar reconstruccion 3D neuronal en hardware de consumo Apple (Core ML, Neural Engine) con latencias interactivas, algo reservado hasta ahora a GPUs de escritorio. El repositorio ocupa 1,5 GB e incluye tanto un checkpoint PyTorch portable (1,13 GB en FP32) como un paquete Core ML comprimido (375,95 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con encoder global y encoder local, proyeccion, decoder y ensamblado gaussiano (derivada de SHARP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32 (checkpoint PyTorch), FP16 + LUT de 8 bits (Core ML) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo procesa imagenes, no texto) |
| Licencia | Apple Machine Learning Research Model License (uso no comercial, solo investigacion cientifica y desarrollo academico) |
| Formato de pesos | PyTorch portable checkpoint (.pt) y Core ML (.mlpackage) |

## Arquitectura y entrenamiento

sharp-mobile hereda la arquitectura de SHARP para reconstruccion 3D gaussiana, pero sustituye los encoders por versiones mas ligeras. El encoder global consta de 12 capas con anchura 384 y 6 cabezas de atencion, con una FFN de anchura 1024 y un adaptador de caracteristicas de 384 a 1024. El encoder local tiene 24 capas con atencion completa, MLP de rango mixto y atencion local en disposicion por lotes de cuatro cabezas. Se conservan sin cambios los componentes de proyeccion, decoder y ensamblado gaussiano del modelo original.

Para reducir el tamano del paquete Core ML se aplica compresion LUT de 8 bits a 138 matrices de pesos del encoder local, manteniendo el resto en FP16. La entrada es un tensor FP32 de forma [1, 3, 1536, 1536] con valores RGB en [0, 1] y un factor de disparidad dependiente de la camara de forma [1]; la salida son mean_vectors, singular_values, quaternions, colors y opacities. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Reconstruccion 3D de escenas a partir de una unica imagen RGB de 1536x1536.
- Prediccion de primitivas gaussianas 3D completas: posiciones (mean_vectors), escalas (singular_values), rotaciones (quaternions), colores y opacidades.
- Inferencia en dispositivo mediante Core ML y Neural Engine en hardware Apple.
- Ejecucion acelerada en dispositivos con doble ANE (hasta 1,8 segundos de latencia).
- Checkpoint PyTorch portable para experimentacion fuera de Core ML.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidades multilingues no aplicables (procesa imagenes, no lenguaje).

## Casos de uso

- Captura 3D en apps moviles de fotografia: el usuario toma una foto y la app reconstruye una escena gaussiana en unos 3 segundos en un iPhone 17, habilitando flujos de captura instantanea sin servidor.
- Realidad aumentada en dispositivo: las primitivas gaussianas generadas pueden renderizarse como capas 3D sobre la camara en tiempo real, aprovechando la latencia sub-2 segundos en dispositivos con doble ANE.
- Prototipado de investigacion en reconstruccion 3D: el checkpoint PyTorch portable permite reproducir y extender experimentos academicos sin depender del pipeline completo de SHARP.
- Escaneo de objetos para comercio electronico: a partir de una sola imagen de producto se genera una representacion 3D gaussiana que puede visualizarse en fichas de producto, con coste computacional bajo en movil.
- Digitalizacion de patrimonio en trabajo de campo: investigadores pueden capturar reconstrucciones 3D in situ con un telefono, sin necesidad de GPU de escritorio.
- Educacion y demostraciones de Gaussian splatting: sirve como ejemplo didactico de compresion de modelos (LUT de 8 bits, MLP de bajo rango) y despliegue Core ML en un caso real.
- Previsualizacion 3D en apps de interiorismo: reconstruccion rapida de una habitacion desde una foto para superponer muebles virtuales.

## Benchmarks y rendimiento

| Metrica | SHARP original | sharp-mobile (iPhone 17) | sharp-mobile (iPhone 18 Pro Max) |
|---|---|---|---|
| Tiempo de inferencia | ~10 s | ~3 s | ~1,8 s |
| Tamano del paquete Core ML | no disponible | 375,95 MB | 375,95 MB |
| Precision de pesos | no disponible | LUT 8 bits + FP16 | LUT 8 bits + FP16 |

No se han publicado resultados de benchmarks de calidad de reconstruccion (PSNR, SSIM, LPIPS) en la informacion disponible. Los unicos datos de rendimiento son los tiempos de inferencia citados en la model card.

## Requisitos de hardware

- Inferencia en dispositivo Apple con Neural Engine: iPhone 17 (~3 s) e iPhone 18 Pro Max con doble ANE (~1,8 s).
- El paquete Core ML ocupa 375,95 MB, por lo que cabe en el almacenamiento de cualquier dispositivo moderno; la memoria en ejecucion no se detalla.
- El checkpoint PyTorch FP32 ocupa 1,13 GB y requiere el cargador de grafo portable del codigo de entrenamiento original; no se especifica VRAM minima.
- Despliegue recomendado: Core ML (Xcode o herramientas de compilacion Core ML) para movil; PyTorch para investigacion en escritorio.
- No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: unicamente los tiempos por inferencia citados; no se publica throughput agregado ni consumo energetico.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sharp-mobile | Reconstruccion 3D gaussiana (Core ML/PyTorch) | no disponible | no aplica | Apple ML Research Model License (no comercial) | Hugging Face |
| Apple SHARP | Reconstruccion 3D gaussiana | no disponible | no aplica | Apple ML Research Model License | GitHub apple/ml-sharp |
| Alternativas de reconstruccion 3D monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de reconstruccion 3D monocular en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: la Apple Machine Learning Research Model License limita el uso a investigacion cientifica y desarrollo academico; excluye desarrollo de productos y uso comercial.
- La redistribucion exige mantener la licencia, la atribucion y la divulgacion de las modificaciones respecto a SHARP.
- El modelo solo procesa imagenes de entrada de 1536x1536 con valores RGB en [0, 1]; no admite otras resoluciones segun la model card.
- Requiere un factor de disparidad dependiente de la camara, lo que vincula la inferencia a la calibracion del dispositivo.
- No hay informacion publica sobre sesgos, tasa de alucinacion geometrica ni robustez ante escenas complejas.
- El checkpoint PyTorch necesita un cargador de grafo portable especifico del codigo de entrenamiento, no incluido en el repositorio; el estado de reanudacion del optimizador se mantiene por separado.
- El modelo esta etiquetado solo para ingles, aunque al operar sobre imagenes esta etiqueta tiene relevancia limitada.
- Con 18 descargas y 0 likes, la validacion comunitaria es practicamente nula; conviene tratar los resultados como preliminares.
- El repo ocupa 1,5 GB y el paquete Core ML debe mantenerse completo con sus archivos de pesos externos para funcionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiYanan2004/sharp-mobile
- Repositorio original de Apple SHARP: https://github.com/apple/ml-sharp
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/LiYanan2004/sharp-mobile/blob/main/LICENSE
