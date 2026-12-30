# 123pyLeo/WeVisOne-VL-2B-vln

## Resumen

WeVisOne-VL-2B-vln es un modelo de vision-lenguaje de 2.441.744.384 parametros (aprox. 2,4 B) derivado de tencent/WeVisOne-VL-2B, ajustado por el usuario 123pyLeo para tareas de point-grounding y comprension de expresiones referenciales orientadas a robotica. El modelo recibe una imagen RGB junto con una consulta en ingles o una instruccion de navegacion en chino y devuelve un punto [x, y] normalizado en una escala de 0 a 1000, lo que permite senalar un objeto visible en la escena.

La version 2.0 anade un modulo de refinamiento de puntos de 2,05 MB (archivo `point_v2.safetensors`) sobre el checkpoint 1.0, reutilizando la codificacion de imagen original. La inferencia de cajas (box) y mascaras (mask) mantiene las rutas de la version 1.0. El modelo se distribuye bajo licencia Apache 2.0, con formato safetensors y arquitectura Qwen3-VL, y esta pensado para su uso dentro de pipelines de agentes roboticos que necesitan traducir instrucciones en lenguaje natural en coordenadas utiles para navegacion o manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer vision-lenguaje) |
| Parametros totales | 2.441.744.384 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos principales en BF16; bloques del decoder ajustados en FP32; el modulo `point_v2.safetensors` requiere FP32 para la ruta 2.0 |
| Idiomas soportados | Ingles y chino (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de tencent/WeVisOne-VL-2B y la version 1.0 ajusto los bloques 13-16 del decoder de lenguaje durante una epoca sobre 21.000 expresiones referenciales con supervision de caja, region y punto. El encoder de imagen y el decoder de mascaras conservan los pesos originales. Los bloques modificados se almacenan en FP32 y el resto de tensores principales en BF16, por lo que se recomienda FP32 para preservar los pesos ajustados.

La version 2.0 mantiene el backbone congelado y anade el archivo `point_v2.safetensors` con tres componentes: un extractor de spans (que conserva la descripcion del objeto, atributos y calificadores espaciales), un decoder visual que combina la atencion de 20 capas de lenguaje, caracteristicas de imagen pre-merge y distribuciones de coordenadas para generar un heatmap, y un verificador que puntua la prediccion original y hasta tres picos del heatmap. El enrutamiento automatico (v2.0.1) selecciona la ruta 2.0 para consultas en chino sobre imagenes de 960 × 540 RGB en FP32, y la ruta 1.0 para el resto (incluidos box y mask). La ruta 2.0 intercepta temporalmente operaciones de atencion en la implementacion de Qwen3-VL, por lo que exige el backend de Transformers.

## Capacidades

- Point-grounding: devuelve un punto [x, y] en escala 0-1000 a partir de una imagen y una consulta en ingles o una instruccion de navegacion en chino.
- Referring-expression comprehension: interpreta expresiones referenciales con atributos y calificadores espaciales.
- Inferencia de cajas (box) y segmentacion con mascaras (mask) mediante la ruta original 1.0.
- Deteccion automatica del idioma para elegir la ruta de inferencia (v2.0.1).
- Modo conversacional segun el pipeline declarado (image-text-to-text).
- Soporte de consultas de navegacion en chino orientadas a robotica.
- Razonamiento multi-paso: no disponible explicitamente.
- Tool calling / function calling: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Navegacion robotica guiada por instrucciones en chino: el modelo traduce ordenes como "请走到门口的蓝色椅子旁边" a un punto [x, y] sobre una imagen de 960 × 540, util para planificar trayectorias hacia un destino visible.
- Grounding de objetos en tiempo real: integrar el modelo en el bucle de percepcion de un robot para localizar un objeto descrito por atributos y condiciones espaciales (por ejemplo, "the person on the left").
- Asistentes de manipulacion: usar el punto devuelto como objetivo para un brazo robotico que deba aproximarse a un objeto senalado.
- Segmentacion asistida: aprovechar la ruta de mascaras 1.0 para generar regiones de interes en escenas donde el punto no es suficiente y se necesita una mascara binaria del objeto.
- Sistemas de inspeccion visual industrial: encadenar la consulta de una expresion referencial con el pipeline de cajas/mascaras para verificar la presencia y ubicacion de componentes concretos.
- Investigacion en vision-lenguaje: reutilizar el modelo como checkpoint base para experimentos de reference expression comprehension o para evaluar el modulo de refinamiento de puntos sobre datasets propios.
- Interfaces de bajo codigo: desplegar el ejemplo `infer.py` en un entorno CUDA con PyTorch y lanzar consultas por linea de comandos para prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: al menos 10 GB para los 2,4 B parametros, mas el coste del encoder de imagen y del modulo `point_v2`; no hay cifras oficiales.
- En BF16 la memoria de pesos se reduce aproximadamente a la mitad, pero la ruta 2.0 exige FP32 y los bloques ajustados se almacenan en FP32.
- GPU recomendadas: no disponibles; cualquier GPU CUDA con suficiente VRAM para FP32 (por ejemplo, A100, H100, RTX 4090) deberia poder ejecutar el modelo, aunque la VRAM concreta no esta especificada.
- Opciones de despliegue: el autor proporciona un runtime propio (`wevisone_vl`) con `infer.py` y la libreria de Transformers; vLLM, llama.cpp, Ollama o TGI no aparecen documentados en la informacion disponible.
- Latencia y throughput: no disponibles.
- Restricciones de ejecucion: la ruta 2.0 intercepta operaciones de atencion de Qwen3-VL y exige un unico flujo de inferencia por proceso; requiere Transformers 5.9.0 y PyTorch 2.6.0 con torchvision compatible.

## Comparativa con modelos similares

No hay datos comparativos en la informacion disponible. Como referencia, el modelo base tencent/WeVisOne-VL-2B comparte arquitectura y licencia Apache 2.0, pero este checkpoint anade el ajuste supervisado de bloques 13-16 y el modulo de refinamiento de puntos 2.0; no se dispone de cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos; el ajuste se realizo sobre 21.000 expresiones referenciales de los que no se detalla composicion.
- Riesgo de alucinacion: el modelo puede devolver una coordenada para un objeto ausente en la escena; la propia model card advierte que una prediccion de punto no establece navegacion exitosa.
- Supuesto de un unico objetivo visible: tanto la ruta 1.0 como la 2.0 asumen un solo objetivo visible.
- Limitaciones de idioma y formato: la ruta 2.0 solo aplica a consultas en chino sobre imagenes 960 × 540 RGB en FP32; otros tamanos o precisiones caen a la ruta 1.0.
- Restricciones de runtime: la ruta 2.0 solo funciona con el backend de Transformers y requiere un flujo de inferencia por proceso; no es compatible con motores de inferencia que reescriban la implementacion de Qwen3-VL sin soporte especifico.
- Licencia: Apache 2.0 permite uso comercial, pero el autor remite a LICENSE y LICENSE-runtime del repositorio para terminos de terceros del runtime incluido; conviene revisarlos antes de produccion.
- Referencia al entorno de ejecucion del autor: PyTorch 2.6.0, Transformers 5.9.0 y FP32; el uso de otras versiones no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/123pyLeo/WeVisOne-VL-2B-vln
- Repositorio base de Tencent WeVisOne-VL: https://github.com/Tencent/WeVisOne-VL
- Modelo base en Hugging Face: https://huggingface.co/tencent/WeVisOne-VL-2B
- Checkpoint 1.0: https://huggingface.co/123pyLeo/WeVisOne-VL-2B-vln/tree/v1.0
