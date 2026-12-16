# kurzemnieks/aliked-lightglue-onnx

## Resumen

`aliked-lightglue-onnx` es un paquete de dos modelos ONNX de visión por computador orientados a la extracción de puntos clave (keypoints) y al emparejamiento de características locales (feature matching) entre pares de imágenes. Lo publica el usuario kurzemnieks bajo el identificador `kurzemnieks/aliked-lightglue-onnx`, y combina dos componentes de terceros: ALIKED-n16 (red de extracción de keypoints y descriptores, Zhao et al., IEEE TIM 2023) y LightGlue (matcher de características locales, Lindenberger et al., ICCV 2023), ambos exportados a ONNX con formas fijas para su uso en el proyecto ReComp, en concreto en la tarea de Camera Track "Solves: Join" para emparejamiento automático de enlaces.

No se trata de un modelo de lenguaje ni de un modelo fundacional generativo, sino de un artefacto de inferencia empaquetado para visión geométrica. La relevancia práctica está en que ofrece un pipeline completo (detección de keypoints con descriptores L2-normalizados y emparejamiento posterior) con formas de tensor fijas y verificadas numéricamente frente a la implementación de referencia en PyTorch, con licencias permisivas (BSD-3-Clause y Apache 2.0) que permiten uso comercial.

El repositorio ocupa aproximadamente 0,1 GB y contiene dos ficheros ONNX: `aliked_n16.onnx` (4,35 MB) y `lightglue_aliked.onnx` (86,74 MB). No incluye pesos en safetensors, ni tokenizador, ni pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALIKED-n16 (red de extraccion de keypoints y descriptores con transformacion deformable) + LightGlue (matcher de caracteristicas locales basado en atencion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de imagen 640x640) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos ONNX en precision de exportacion, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de vision, no procesa texto) |
| Licencia | BSD-3-Clause (ALIKED) y Apache 2.0 (LightGlue); el repo declara `bsd-3-clause-and-apache-2.0` |
| Formato de pesos | ONNX con formas fijas (`aliked_n16.onnx`, `lightglue_aliked.onnx`) |

## Arquitectura y entrenamiento

ALIKED-n16 es una red neuronal convolucional con mecanismos de transformación deformable diseñada para extraer puntos clave y descriptores locales de forma más ligera que alternativas como SuperPoint o DISK. En esta exportación, la entrada es una imagen `[1, 3, 640, 640]` float32 en sRGB con valores en `[0, 1]`, aplicando letterboxing a 640×640. Produce tres salidas: `keypoints [1, 1024, 2]` con coordenadas normalizadas en `[-1, 1]`, `descriptors [1, 1024, 128]` con vectores L2-normalizados y `scores [1, 1024]` de confianza en `[0, 1]`.

LightGlue es un matcher de características locales basado en atención que, dado un par de conjuntos de keypoints y descriptores, predice correspondencias y puntuaciones de confianza. En esta exportación recibe `kpts0`, `kpts1` (`[1, 1024, 2]`) y `desc0`, `desc1` (`[1, 1024, 128]`), y devuelve `matches0 [1, 1024]` (índice int64 en `0..1023` o `-1` si no hay emparejamiento) y `mscores0 [1, 1024]` (confianza float32 en `[0, 1]`).

No se dispone de información sobre el entrenamiento propio de esta exportación: los modelos subyacentes fueron entrenados por sus autores originales y aquí solo se han exportado a ONNX con formas fijas para ReComp. La verificación publicada en la model card indica que, frente a la implementación de referencia en PyTorch, ALIKED presenta `p99|dk| = 1,19e-07` y `p99|dd| = 2,02e-06` en CPU, y LightGlue alcanza un `match_agree = 100,00 %`. En DirectML sobre una RTX 5090 con ONNX Runtime 1.24, ALIKED tarda 5,2 ms y LightGlue 4,9 ms.

## Capacidades

- Extracción de hasta 1024 puntos clave por imagen con coordenadas normalizadas y puntuaciones de confianza.
- Generación de descriptores locales de 128 dimensiones, L2-normalizados, aptos para matching por similitud coseno o producto escalar.
- Emparejamiento de características entre dos imágenes mediante LightGlue, con índice de correspondencia y confianza por punto.
- Pipeline completo de matching de pares de imágenes con formas de tensor fijas, lo que simplifica el despliegue en motores ONNX Runtime.
- Ejecución en CPU y en aceleradores compatibles con ONNX Runtime (DirectML verificado en la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión geométrica.
- No dispone de modo "thinking", ni de entrada de audio, ni de generación de texto.

## Casos de uso

- Reconstrucción 3D y fotogrametría: emparejar pares de imágenes para estimar la geometría epipolar y alimentar pipelines de Structure-from-Motion; el pipeline ALIKED+LightGlue es adecuado porque produce keypoints con descriptores normalizados y correspondencias con confianza, que son la entrada estándar de esos sistemas.
- SLAM visual y odometría: usar los dos modelos ONNX para extraer y emparejar características entre fotogramas consecutivos con latencias de milisegundos (5,2 ms + 4,9 ms en DirectML sobre RTX 5090), lo que encaja en bucles de tiempo real.
- Emparejamiento automático de enlaces en el proyecto ReComp (Camera Track "Solves: Join"): el caso de uso declarado por el autor, donde los modelos se emplean para decidir correspondencias entre vistas de una misma escena.
- Registro de imágenes médicas o de satélite: alinear pares de imágenes de la misma zona capturadas en momentos o modalidades distintas mediante correspondencias locales robustas.
- Detección de duplicados y near-duplicate en catálogos de imágenes: comparar pares de imágenes mediante el número y la calidad de las correspondencias devueltas por LightGlue para decidir si representan la misma escena.
- Panorámicas y stitching: estimar homografías entre imágenes solapadas a partir de las correspondencias producidas, con la ventaja de que el pipeline es completamente ONNX y portable a distintos backends.
- Indexación y búsqueda visual: usar los descriptores de 128 dimensiones como representación local para recuperación de imágenes o verificación de coincidencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas de verificación numérica frente a PyTorch y tiempos de inferencia en DirectML sobre RTX 5090 con ONNX Runtime 1.24:

| Metrica | Valor |
|---|---|
| ALIKED, CPU vs PyTorch, `p99|dk|` | 1,19e-07 |
| ALIKED, CPU vs PyTorch, `p99|dd|` | 2,02e-06 |
| LightGlue, CPU vs PyTorch, `match_agree` | 100,00 % |
| ALIKED, DirectML RTX 5090, latencia | 5,2 ms |
| LightGlue, DirectML RTX 5090, latencia | 4,9 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros (4,35 MB y 86,74 MB) el modelo cabe holgadamente en cualquier GPU consumer, con un pico de memoria dominado por las activaciones de la imagen 640×640 y los tensores de keypoints y descriptores.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA, DirectML, TensorRT). La model card verifica DirectML en una RTX 5090.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB de VRAM libres; también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, TensorRT), y en general cualquier runtime compatible con ONNX. No se distribuyen pesos GGUF ni se menciona integración con vLLM, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 5,2 ms para ALIKED y 4,9 ms para LightGlue en DirectML sobre RTX 5090 con ONNX Runtime 1.24; no se publican cifras de throughput ni latencias en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ALIKED-n16 + LightGlue (ONNX) | Keypoints + matcher | no disponible | Imagen fija 640x640, hasta 1024 keypoints | Verificado frente a PyTorch; 5,2 ms + 4,9 ms en DirectML RTX 5090 | BSD-3-Clause + Apache 2.0 | Hugging Face (este repo) |
| SuperPoint + SuperGlue | Keypoints + matcher | no disponible | Imagen (resolucion variable) | No disponible en esta informacion | Licencia no comercial en algunos pesos (no verificado aqui) | Repositorios de terceros |
| DISK + LightGlue | Keypoints + matcher | no disponible | Imagen (resolucion variable) | No disponible en esta informacion | Apache 2.0 / BSD (segun componente) | Repositorios de terceros |

La comparativa se ofrece solo a nivel cualitativo: no se dispone de cifras de benchmarks de estos modelos en la informacion proporcionada, por lo que no se incluyen numeros comparativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no tiene capacidades de razonamiento, generacion ni tool calling.
- Las formas de tensor son fijas (imagen 640×640, exactamente 1024 keypoints): no admite resoluciones arbitrarias sin reexportar el modelo.
- El letterboxing a 640×640 puede degradar la precision en imagenes con relaciones de aspecto extremas o detalles muy finos.
- No se publican datos de sesgo, robustez frente a cambios de iluminacion, oclusiones o dominios especificos; el rendimiento fuera de los casos verificados por el autor no esta documentado.
- Riesgo de falsos emparejamientos en escenas repetitivas o con texturas pobres; LightGlue devuelve confianza por punto, pero no se documenta un umbral recomendado.
- Restricciones de licencia: ALIKED es BSD-3-Clause y LightGlue Apache 2.0, ambas permiten uso comercial; el repo declara la combinacion `bsd-3-clause-and-apache-2.0` y conviene conservar los avisos de copyright de ambos componentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (16 de diciembre de 2026): es un artefacto reciente y poco validado por la comunidad.
- No se declara pipeline en Hugging Face ni idiomas, lo que refleja que no es un modelo de texto; no debe esperarse integracion con las herramientas habituales de LLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurzemnieks/aliked-lightglue-onnx
- ALIKED (codigo y paper, Zhao et al., IEEE TIM 2023): https://github.com/Shiaoming/ALIKED
- LightGlue (codigo y paper, Lindenberger et al., ICCV 2023): https://github.com/cvg/LightGlue
