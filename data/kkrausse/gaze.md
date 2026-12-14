# kkrausse/gaze

## Resumen

`kkrausse/gaze` es un modelo de estimación de mirada (gaze estimation) para webcam que predice, a partir de un fotograma de cámara convencional, el punto de la pantalla hacia el que mira el usuario tras una calibración de 4 puntos (las esquinas del monitor). Lo desarrolla el usuario independiente kkrausse y se distribuye como un conjunto de grafos ONNX ejecutables en navegador mediante onnxruntime-web, con soporte de WebGPU y de wasm como alternativa. No es un modelo de lenguaje: es un modelo de regresión visual especializado en seguimiento ocular.

El modelo se construye sobre el backbone de imagen Sapiens2 0.4B de Meta, al que se añaden bloques transformer que combinan el fotograma actual con los fotogramas de calibración. El checkpoint publicado es `m91c` (21 de noviembre de 2026), que sustituye al anterior `m69`, basado en una calibración de 9 puntos. La relevancia práctica está en que ofrece seguimiento ocular de bajo coste (una webcam y cuatro clics) sin depender de hardware infrarrojo ni de librerías nativas, con inferencia íntegra en el navegador.

El rendimiento declarado es un error medio de 21,2 mm en pantalla sobre el conjunto de test bloqueado (55 sesiones, 1068 puntos), equivalente a unos 2,3 grados a 50 cm de distancia. Los pesos cuantizados a 8 bits ocupan 363 MB frente a 705 MB en fp16, con un cambio medio en el punto de mirada de solo 0,14 mm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de imagen Sapiens2 0.4B con bloques transformer de atención cruzada entre fotograma y calibración |
| Parametros totales | 0,4B en el backbone (el total del conjunto no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16, fp32 y pesos de 8 bits (MatMulNBits, bloque 128) con cómputo fp16 o fp32 |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Sapiens2 License (Meta), uso comercial permitido con restricciones; el código del repositorio es MIT |
| Formato de pesos | ONNX (`xattn.onnx`, `kv.onnx` y variantes fp32 y q8, algunos con fichero `.data` externo) |

## Arquitectura y entrenamiento

El sistema se divide en dos grafos ONNX. El primero, `kv.onnx`, se ejecuta una sola vez por calibración y extrae las claves y valores de los fotogramas de calibración. El segundo, `xattn.onnx`, se ejecuta por fotograma y combina la imagen actual con esa memoria de calibración mediante atención cruzada, produciendo el punto de mirada en coordenadas de pantalla. El backbone es Sapiens2 0.4B de Meta, un modelo de imagen preentrenado; sobre él se añaden los bloques transformer que realizan la fusión. El fichero `model.json` contiene el diseño de ventana, los bins, la lista de ficheros y las convenciones de entrada; el parámetro `aux_scale_rel` indica que la escala de recorte del fotograma se da en relación con la media de los fotogramas de calibración.

El entrenamiento se realizó con datos propios de sesiones de webcam y evitó explícitamente los conjuntos MPIIFaceGaze, UT Multiview y EVE por sus restricciones no comerciales; existe una variante entrenada con ellos, `kkrausse/gaze-nc`, limitada a uso no comercial. La model card indica que cada columna de resultados corresponde a una única semilla de entrenamiento y que la receta se eligió con el conjunto de test estándar, por lo que las cifras de ese conjunto favorecen a los modelos más recientes; la comparación justa es el conjunto bloqueado. No se detalla el número de tokens ni la composición exacta del dataset, ni si hubo etapas de ajuste fino con preferencias.

## Capacidades

- Estimación del punto de mirada en pantalla a partir de un fotograma de webcam, en milímetros sobre el plano del monitor.
- Calibración con 4 puntos (esquinas de la pantalla); la versión anterior `m69` admitía calibración de 9 puntos.
- Ejecución en navegador con onnxruntime-web, con backend WebGPU o wasm según el soporte del dispositivo.
- Cuantización a 8 bits con degradación mínima (0,14 mm de cambio medio en el punto de mirada).
- Funcionamiento con cámaras variadas: MacBook, teléfono y Sony, a unos 50 cm de distancia.
- No incluye tool calling, razonamiento multi-paso, capacidades multilingües ni procesamiento de audio o texto.

## Casos de uso

- Analítica de atención en pruebas de usabilidad web: el modelo permite registrar hacia qué zona de la página mira el usuario durante una sesión, desplegado en el propio navegador con WebGPU y sin enviar vídeo a un servidor.
- Investigación con participantes remotos: al ejecutarse localmente y requerir solo una webcam y cuatro clics de calibración, reduce la fricción para estudios que antes exigían equipos de eye-tracking dedicados.
- Accesibilidad por control de mirada: con un error de unos 21 mm sobre una pantalla de portátil, puede emplearse en tareas de señalización gruesa (selección de zonas, activación de botones grandes) para usuarios con movilidad reducida.
- Demos interactivas y prototipos: el repositorio incluye una demo de navegador que carga por defecto los pesos de 8 bits (363 MB), lo que facilita probar la integración sin infraestructura de GPU.
- Telemetría de atención en formación o e-learning: estimar si el alumno mantiene la mirada en la pantalla durante una sesión, con el cómputo en el cliente y solo agregados enviados al servidor.
- Validación de interfaces en entornos con hardware heterogéneo: la doble ruta WebGPU/wasm permite cubrir equipos sin soporte de shaders fp16 usando la variante q8 con cómputo fp32 (374 MB).

## Benchmarks y rendimiento

Error medio del punto de mirada en pantalla, en milímetros, tras calibración. Mismos fotogramas y protocolo en todas las columnas; una semilla de entrenamiento por columna.

| Conjunto de evaluación | n | `gaze` m91c, 4 puntos | `gaze` m69, 4 puntos | `gaze` m69, 9 puntos | `gaze-nc` m68, 9 puntos |
|---|---|---|---|---|---|
| Sesiones de webcam, test bloqueado | 55 sesiones, 1068 puntos | 21,2 | 23,6 | 21,1 | 18,0 |
| Sesiones de webcam, test estándar | 19 sesiones, 480 puntos | 18,1 | no disponible | 19,8 | 17,3 |

- m91c con 4 puntos iguala a m69 con 9 puntos en el test bloqueado y mejora en 2,4 mm a m69 con los mismos 4 puntos.
- Los conjuntos públicos (MPIIFaceGaze, UT Multiview, EVE) no se reevaluaron para m91c; las cifras cruzadas de m69 están en la model card de la etiqueta `m69`.
- Sin calibración el error se dispara a 75-110 mm, por lo que la calibración es obligatoria.
- Los ficheros de 8 bits dejan el error del test estándar sin cambios (17,71 frente a 17,71 mm en las 19 sesiones).

## Requisitos de hardware

- VRAM estimada: los pesos de 8 bits con cómputo fp16 ocupan 363 MB (frente a 705 MB en fp16); la variante q8 con cómputo fp32 ocupa 374 MB (frente a 1,4 GB en fp32).
- Al ejecutarse en el navegador, el requisito real es memoria de GPU o de sistema disponible para onnxruntime-web; no se publican cifras de VRAM mínima.
- GPU recomendadas: no disponible. La ruta WebGPU depende de que el navegador y la GPU soporten shaders fp16; en caso contrario se usa wasm con los grafos q8 fp32.
- Compatibilidad con GPU de consumo: no se especifica; la existencia de la ruta wasm sugiere funcionamiento en equipos sin GPU dedicada, a costa de mayor latencia.
- Opciones de despliegue: onnxruntime-web (WebGPU o wasm) en navegador; los grafos ONNX también pueden ejecutarse con otros runtimes ONNX fuera del navegador, aunque no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Calibracion | Error (test bloqueado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kkrausse/gaze` m91c | 0,4B (backbone) | 4 puntos | 21,2 mm | Sapiens2 License | ONNX en Hugging Face |
| `kkrausse/gaze` m69 | 0,4B (backbone) | 4 o 9 puntos | 23,6 mm (4 puntos) / 21,1 mm (9 puntos) | Sapiens2 License | Etiqueta `m69` en Hugging Face |
| `kkrausse/gaze-nc` m68 | 0,4B (backbone) | 9 puntos | 18,0 mm | No comercial | Hugging Face |
| MPIIFaceGaze, UT Multiview, EVE | no disponible | no disponible | no disponible | No comercial | Conjuntos de datos, no modelos comparables |

No se dispone de datos de otros modelos de estimación de mirada con los que comparar parámetros, contexto o rendimiento en la información proporcionada.

## Limitaciones y advertencias

- La calibración es imprescindible: sin ella el error sube a 75-110 mm, lo que invalida el uso práctico.
- La evaluación se hizo con una sola persona, una pantalla de portátil de unos 300 mm de ancho y cámaras concretas a unos 50 cm; la generalización a otros usuarios, tamaños de pantalla y distancias no está cuantificada.
- Cada columna de resultados proviene de una única semilla de entrenamiento, lo que limita la robustez estadística de las comparaciones.
- El test estándar se usó para elegir la receta de entrenamiento, por lo que sus cifras están sesgadas a favor de los modelos más recientes.
- No se han reevaluado los conjuntos públicos para m91c, de modo que no hay datos de transferencia entre dominios para este checkpoint.
- Los pesos derivan de Sapiens2 y quedan sujetos a la Sapiens2 License de Meta, con restricciones sobre controles comerciales, usos prohibidos y legislación de privacidad y datos biométricos; el uso comercial exige revisar esos términos.
- La estimación de mirada es un dato biométrico: su tratamiento en producción requiere base legal, consentimiento e información al usuario conforme al RGPD.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de predicciones erróneas fuera de las condiciones de entrenamiento (iluminación, gafas, oclusiones), no documentadas.
- No se especifican idiomas ni capacidades de texto porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkrausse/gaze
- Variante no comercial: https://huggingface.co/kkrausse/gaze-nc
- Checkpoint anterior m69: https://huggingface.co/kkrausse/gaze/tree/m69
- Código y demo de navegador: https://github.com/kkrausse/gaze
- Sapiens2 (Meta): https://github.com/facebookresearch/sapiens2
- Modelo base: https://huggingface.co/facebook/sapiens2-pretrain-0.4b
