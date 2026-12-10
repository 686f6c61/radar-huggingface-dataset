# julienkay/Real-ESRGAN-onnx

## Resumen

Real-ESRGAN-onnx es una exportación no oficial a formato ONNX de tres modelos de superresolución de imagen pertenecientes a la familia Real-ESRGAN, desarrollada originalmente por Xintao Wang, Liangbin Xie, Chao Dong y Ying Shan. Esta conversión concreta la mantiene julienkay y está pensada específicamente para el Unity Inference Engine (paquete `com.unity.ai.inference`), de modo que la herramienta Crisp del mismo autor pueda aplicar superresolución a texturas dentro del editor de Unity.

El repositorio incluye tres variantes: Real-ESRGAN General x4v3 (2,3 MiB), Real-ESRGAN x4plus (32,2 MiB) y Real-ESRGAN x4plus anime 6B (8,6 MiB). Cada modelo recibe un tensor de entrada `[1, 3, H, W]` en RGB con valores en el rango [0, 1] y devuelve `[1, 3, 4H, 4W]`, es decir, aplica un factor de escalado fijo de ×4 con altura y anchura dinámicas. Los pesos se almacenan en float16, aunque el grafo ejecuta los cálculos en float32.

Su relevancia es práctica más que investigadora: no se trata de un modelo nuevo, sino de un artefacto de despliegue que permite ejecutar superresolución de imágenes en entornos Unity sin depender de PyTorch. Para desarrolladores de videojuegos o herramientas de edición gráfica resulta un recurso directo, siempre que se acepte que es una conversión no oficial y que la licencia aplicable es la BSD-3-Clause del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (x4plus y x4plus anime 6B) y SRVGGNetCompact (General x4v3); redes de superresolución (no transformer) |
| Parametros totales | no disponible (el repositorio solo publica el tamano de los ficheros: 2,3 MiB, 32,2 MiB y 8,6 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | pesos en float16 con Cast a float32; computo en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (opset 17), pesos internos float16 |

## Arquitectura y entrenamiento

Los tres modelos exportados son redes de superresolución de imagen. Real-ESRGAN x4plus y x4plus anime 6B emplean RRDBNet, una red generativa basada en bloques residuales densos con pixel shuffle para el escalado; la variante anime 6B reduce el número de bloques para aligerar el modelo. Real-ESRGAN General x4v3 usa SRVGGNetCompact, una arquitectura convolucional compacta y más ligera. En esta exportación concreta, el pixel shuffle de SRVGGNetCompact se implementa como un reshape más una transposición en lugar de un nodo `DepthToSpace`, con resultados numéricamente equivalentes.

El entrenamiento original de Real-ESRGAN no se detalla en la información disponible de este repositorio; se sabe que los checkpoints proceden de las releases oficiales del proyecto Real-ESRGAN (`realesr-general-x4v3.pth`, `RealESRGAN_x4plus.pth`, `RealESRGAN_x4plus_anime_6B.pth`) y que la exportación carga los pesos `params_ema` con `strict=True`. No se documenta en esta ficha el número de tokens ni la composición del dataset, por no estar disponibles. La innovación técnica de esta conversión es el pipeline de exportación reproducible (`export_realesrgan.py` y `onnx_weights_fp16.py`), que genera un grafo ONNX con altura y anchura dinámicas y pesos float16 seguidos de un Cast a float32.

## Capacidades

- Superresolución de imagen con factor de escalado fijo ×4.
- Entrada RGB normalizada en [0, 1] con resolución de altura y anchura dinámica.
- Tres variantes especializadas: general (x4v3), fotografía general (x4plus) y anime (x4plus anime 6B).
- Ejecución dentro de Unity mediante Unity Inference Engine.
- Integración con la herramienta Crisp para escalado de texturas en el editor.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto.
- No dispone de capacidades multilingües, de visión semántica ni de audio.

## Casos de uso

- Escalado de texturas en el editor de Unity: el paquete Crisp carga los modelos ONNX y aplica `UpscaleAsync` sobre `Texture2D`, lo que permite aumentar la resolución de materiales sin salir del entorno de desarrollo.
- Mejora de assets de baja resolución en pipelines de arte: la variante x4plus puede procesar fotografías y texturas genéricas para recuperar detalle antes de empaquetar el juego.
- Reescalado de sprites y arte de estilo anime: la variante x4plus anime 6B, con solo 8,6 MiB, está pensada para ilustraciones y personajes con líneas limpias.
- Preprocesado de imágenes para modelos de visión: aumentar la resolución de entradas de baja calidad antes de pasarlas a un detector o segmentador puede mejorar la precisión en pipelines mixtos.
- Restauración rápida en herramientas de escritorio: al ser ONNX con pesos ligeros, puede integrarse en aplicaciones que no quieran depender de PyTorch ni de CUDA.
- Prototipado en dispositivos con recursos limitados: la variante General x4v3 de 2,3 MiB es adecuada para pruebas de concepto donde el tamaño del binario importa.
- Automatización por lotes de reescalado: el grafo admite dimensiones dinámicas, lo que facilita procesar imágenes de distintos tamaños en un mismo lote de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos son pequeños (2,3 a 32,2 MiB en disco) y el consumo dependerá de la resolución de entrada y del backend de ejecución.
- GPU recomendadas: no disponible; al ejecutarse mediante Unity Inference Engine, el requisito depende de la plataforma objetivo (escritorio, móvil o consola) y del backend que seleccione el motor.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño de los pesos, aunque no se documentan requisitos mínimos concretos.
- Opciones de despliegue: Unity Inference Engine es el destino principal; al ser ONNX opset 17, también podría ejecutarse con ONNX Runtime u otros runners compatibles, si bien no se documenta soporte oficial para ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Factor de escalado | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN-onnx (este repo) | no disponible | ×4 | ONNX (float16) | BSD-3-Clause | Hugging Face |
| Real-ESRGAN original (xinntao) | no disponible en esta ficha | ×4 | PyTorch (.pth) | BSD-3-Clause | GitHub releases |
| Otros exportadores ONNX de Real-ESRGAN | no disponible | ×4 | ONNX | BSD-3-Clause (heredada) | no disponible |

No se dispone de datos de benchmarks ni de parámetros comparables para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Exportación no oficial: el autor original de Real-ESRGAN no mantiene este repositorio; los cambios de formato o de opset pueden romper la compatibilidad con futuras versiones de Unity Inference Engine.
- Factor de escalado fijo ×4: no se puede solicitar ×2 ni ×8 sin reexportar o redimensionar después.
- Los pesos se almacenan en float16 aunque el grafo calcula en float32; esto reduce el tamaño del fichero pero no necesariamente el uso de memoria en tiempo de ejecución.
- Riesgo de artefactos y alucinación visual: como todo modelo generativo de superresolución, puede inventar detalle inexistente en texturas y rostros, lo que es problemático en contextos forenses o médicos.
- Sin información sobre sesgos: no se documentan sesgos demográficos ni de contenido en la model card.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; conviene conservar el aviso de copyright original.
- No apto para tareas de texto, razonamiento ni agentes; su ámbito es exclusivamente la imagen.
- No se documentan requisitos mínimos de hardware ni latencias, por lo que la planificación de producción requiere medición propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/julienkay/Real-ESRGAN-onnx
- Proyecto original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Releases con los checkpoints originales: https://github.com/xinntao/Real-ESRGAN/releases
- Herramienta Crisp: https://github.com/julienkay/tools.doji.crisp
- Script de exportación: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/export_realesrgan.py
- Script de conversión a float16: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/onnx_weights_fp16.py
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@2.6/manual/index.html
