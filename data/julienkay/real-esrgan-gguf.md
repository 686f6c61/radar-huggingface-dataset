# julienkay/Real-ESRGAN-gguf

## Resumen

Real-ESRGAN-gguf es una conversión no oficial a formato GGUF de tres modelos de superresolución de imagen pertenecientes a la familia Real-ESRGAN, desarrollada originalmente por Xintao Wang, Liangbin Xie, Chao Dong y Ying Shan. La conversión la mantiene julienkay y está pensada específicamente para Crisp, una herramienta que ejecuta los modelos sobre Unity Inference Engine para escalar texturas dentro del editor de Unity. No se trata de un modelo de lenguaje, sino de una red neuronal convolucional de imagen a imagen (image-to-image) que multiplica por cuatro la resolución de una imagen de entrada.

El repositorio agrupa tres variantes: Real-ESRGAN General x4v3 (cuantización Q8_0, 1,3 MiB), Real-ESRGAN x4plus (Q4_K, 10,1 MiB) y Real-ESRGAN x4plus anime 6B (Q5_K, 3,4 MiB). Los ficheros contienen únicamente pesos: la topología de red se construye en código dentro de Crisp. El recuento de parámetros reportado en safetensors es de 1.213.296, coherente con el tamaño reducido de los ficheros cuantizados.

Su relevancia es acotada pero práctica: permite incorporar superresolución de texturas en pipelines de Unity sin depender de frameworks de Python, con pesos cuantizados de pocos megabytes y licencia BSD-3-Clause que facilita el uso comercial. No es un modelo de propósito general ni compite en la categoría de modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (x4plus, anime 6B) y SRVGGNet (General x4v3); redes convolucionales de superresolución |
| Parametros totales | 1.213.296 (según safetensors); varía por variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | Q8_0, Q4_K, Q5_K; pesos F16 en primeras y últimas convoluciones, biases y PReLU |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | GGUF (también disponible versión ONNX con pesos float16 en julienkay/Real-ESRGAN-onnx) |

## Arquitectura y entrenamiento

Los modelos originales Real-ESRGAN emplean dos arquitecturas convolucionales: RRDBNet (Residual in Residual Dense Block Network) para x4plus y anime 6B, y SRVGGNet (Super-Resolution Very Generic Generative Network) para General x4v3, una variante más ligera y de propósito general. Cada red recibe una imagen RGB en rango [0, 1] con forma [1, 3, H, W] y devuelve una salida [1, 3, 4H, 4W], es decir, un factor de escala de 4x. La conversión a GGUF conserva los nombres de tensor de PyTorch (params_ema) y almacena la forma original en la metadata crisp.shape.<name>; las convoluciones se reorganizan como matrices de shape[0] filas y se cuantizan con los cuantizadores de referencia de ggml.

El entrenamiento de los modelos originales (no documentado en detalle en esta conversión) corresponde al trabajo publicado por el equipo de Real-ESRGAN, orientado a superresolución de imágenes reales con degradaciones sintéticas complejas. La conversión no añade entrenamiento ni ajuste fino: es una transformación de formato y cuantización. El campo general.architecture se etiqueta como srvggnet o rrdbnet según la variante, con los hiperparámetros bajo ese prefijo.

## Capacidades

- Superresolución de imagen con factor de escala 4x sobre entradas RGB normalizadas en [0, 1].
- Restauración de texturas y reducción de artefactos en imágenes degradadas (variante General x4v3).
- Escalado especializado de ilustración y anime (variante x4plus anime 6B, con red de 6 bloques).
- Escalado fotográfico general de mayor calidad (variante x4plus).
- Integración nativa con Unity Editor mediante Crisp y Unity Inference Engine.
- Ejecución sin dependencias de Python en tiempo de inferencia (los grafos se construyen en C#).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto o audio.

## Casos de uso

- Escalado de texturas en proyectos Unity: el modelo x4plus o General x4v3 se carga desde Crisp y se aplica a texturas de baja resolución para aumentar su tamaño 4x dentro del editor, evitando el uso de herramientas externas.
- Restauración de assets gráficos heredados: la variante General x4v3, entrenada para degradaciones reales, permite recuperar texturas antiguas o comprimidas antes de reutilizarlas en un proyecto nuevo.
- Preparación de material para anime y videojuegos 2D: la variante anime 6B está optimizada para ilustración, por lo que resulta adecuada para escalar sprites, fondos y arte conceptual con líneas limpias.
- Prototipado rápido en pipelines de Unity: al pesar entre 1,3 y 10,1 MiB, los modelos se pueden versionar en el repositorio del proyecto y cargar en tiempo de edición sin infraestructura adicional.
- Generación de mipmaps de alta calidad: la salida 4x puede alimentar la cadena de mipmaps de Unity para reducir aliasing en superficies vistas de cerca.
- Uso en herramientas de autoría internas: al ser BSD-3-Clause, se puede integrar en utilidades comerciales de estudio sin obligaciones de apertura de código, siempre conservando el aviso de copyright.
- Comparación de variantes en un mismo pipeline: el formato GGUF común permite intercambiar Q4_K, Q5_K y Q8_0 para equilibrar tamaño y calidad según el asset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos (1,3 a 10,1 MiB) el consumo dominante será el de las activaciones, proporcional a la resolución de la textura de entrada.
- GPU recomendadas: no disponible; al ejecutarse sobre Unity Inference Engine, la compatibilidad depende de los backends soportados por dicha versión del motor (CPU y GPU según configuración del proyecto).
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el reducido tamaño de los pesos; la limitación real será la memoria para activaciones en texturas de gran tamaño.
- Opciones de despliegue: Unity Inference Engine a través de Crisp; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a esta arquitectura).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN-gguf (esta ficha) | 1.213.296 (safetensors) | 4x | GGUF | BSD-3-Clause | Hugging Face |
| Real-ESRGAN-onnx (julienkay) | no disponible | 4x | ONNX (float16) | BSD-3-Clause | Hugging Face |
| Real-ESRGAN original (xinntao) | no disponible | 4x | PyTorch (.pth) | BSD-3-Clause | GitHub releases |

Las tres opciones corresponden a los mismos pesos base; la diferencia está en el formato y el entorno de ejecución. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor no es el equipo original de Real-ESRGAN y no hay garantía de equivalencia numérica exacta con los checkpoints originales.
- Los ficheros contienen solo pesos; requieren que el consumidor reconstruya la topología de red (Crisp lo hace en C#). No son utilizables directamente en llama.cpp ni en herramientas genéricas de GGUF.
- La cuantización Q4_K y Q5_K introduce pérdida de precisión respecto a los pesos originales; para máxima fidelidad conviene la variante Q8_0 o la versión ONNX float16.
- Factor de escala fijo de 4x; no se documentan modos de escala arbitraria.
- No procesa texto, audio ni vídeo; no dispone de capacidades de razonamiento ni de agentes.
- Riesgo de artefactos y alucinación visual (texturas inventadas) en imágenes muy degradadas o con contenido fuera de la distribución de entrenamiento.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de no aval; conviene verificar los términos del proyecto original Real-ESRGAN.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria documentada.
- Idiomas soportados no aplicables; la metadata de idioma no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/julienkay/Real-ESRGAN-gguf
- Versión ONNX: https://huggingface.co/julienkay/Real-ESRGAN-onnx
- Repositorio Crisp (herramienta consumidora): https://github.com/julienkay/tools.doji.crisp
- Script de exportación: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/export_gguf.py
- Cuantizadores K: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/kquants.py
- Real-ESRGAN original (código y releases): https://github.com/xinntao/Real-ESRGAN
- Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@2.6/manual/index.html
