# brainer-00/paddy-vision-dbla

## Resumen

Paddy Vision (DBLA-MobileNetV2) es un clasificador de imagenes de hojas de arroz en cuatro clases —brown_spot, healthy, leaf_blast y tungro— desarrollado por el usuario brainer-00. Se trata de un prototipo de investigacion de caracter educativo que aplica aprendizaje por transferencia sobre MobileNetV2 preentrenado en ImageNet, incorporando bloques SE (Squeeze-and-Excitation) poco profundos y profundos con ratio 8, seguidos de GAP, fusion, capas densas de 512 y 256 neuronas y dropout.

El modelo parte de una arquitectura derivada de Taşcı (2026, IEEE Access) y se ha ajustado de forma independiente sobre un subconjunto de cuatro clases del dataset Paddy Doctor (Project-AgML/paddy_disease_classification). Con 3,47 millones de parametros y una imagen de entrada de 224x224 píxeles, su relevancia radica en demostrar un flujo reproducible y ligero de diagnostico fitosanitario en cultivos de arroz, con metricas de test publicadas y un peso de inferencia de apenas 14,5 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV2 + bloques SE (shallow/deep, ratio 8) + GAP + fusion + dense 512/256 + dropout |
| Parametros totales | 3.473.928 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (no se declara licencia para los pesos) |
| Formato de pesos | grafo Keras/TensorFlow (keras, TensorFlow); tamano del archivo de inferencia 14.516.611 bytes |
| Tarea (pipeline) | image-classification |
| Clases de salida | brown_spot, healthy, leaf_blast, tungro |
| Entrada | imagen RGB 224x224, normalizada con x/127.5 - 1, float32 |
| Salida | vector de probabilidades softmax |

## Arquitectura y entrenamiento

El modelo es una red convolucional basada en MobileNetV2 preentrenada en ImageNet, a la que se anaden dos bloques Squeeze-and-Excitation (uno superficial y otro profundo) con ratio de reduccion 8. Tras la extraccion de caracteristicas, se aplica Global Average Pooling, una operacion de fusion y un cabezal clasificador con capas densas de 512 y 256 unidades y dropout. La entrada esperada es una imagen RGB corregida de EXIF, redimensionada bilinealmente a 224x224 y normalizada al rango [-1, 1] con la formula x/127.5 - 1; el grafo recibe directamente float32 normalizado y devuelve un vector softmax.

El ajuste se realizo de forma independiente sobre un subconjunto de cuatro clases del dataset Paddy Doctor, usando la particion agrupada compartida de 3.856 imagenes de entrenamiento, 826 de validacion y 826 de test, tras eliminar 45 duplicados exactos y poner en cuarentena dos imagenes ambiguas. Se empleo una unica semilla (42) y no se realizo ajuste sobre el conjunto de test. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al tratarse de un modelo de clasificacion de imagenes. La arquitectura se deriva de Taşcı (2026, IEEE Access) con implementacion de referencia publica.

## Capacidades

- Clasificacion de imagenes en cuatro clases fijas: brown_spot, healthy, leaf_blast y tungro.
- Diagnostico visual de enfermedades del arroz sobre fotografias de hoja.
- Salida como vector de probabilidad softmax utilizable para umbralizar decision o marcar revision humana.
- Inferencia ligera en CPU: mediana de 17,866 ms y percentil 95 de 22,929 ms por pasada en el host Colab empleado.
- Compatible con atribucion Grad-CAM cuando se usa la API acompannante (atribucion de clase, no segmentacion de enfermedad).
- No soporta tool calling, agentes, generacion de texto, codigo ni capacidades multilingues.

## Casos de uso

- Diagnostico asistido en campo: un agricultor fotografia una hoja de arroz y el modelo devuelve la probabilidad de las cuatro clases, permitiendo orientar una consulta agronomica gracias a la ligereza del grafo (14,5 MB).
- Aplicaciones moviles de cliente ligero: al ser un modelo MobileNetV2 de ~3,47 M de parametros, cabe en dispositivos moviles o edge y puede ejecutarse sin GPU ninguno.
- Triaje en laboratorio educativo: para practicas de fitopatologia, con el endpoint de la API del proyecto que gestiona subida y preprocesado de imagen.
- Filtrado previo en inspeccion masiva: servir como primera pasada sobre lotes de fotos para separar imagenes sanas de sospechosas de enfermedad antes de revision experta.
- Integracion en pipelines agricolas de monitorizacion: desplegado junto al Predictor compartido del proyecto para procesar lotes de imagenes con una latencia mediana en CPU de ~18 ms por imagen.
- Base de investigacion reproducible: los hashes de manifiesto y modelo publicados permiten reproducir experimentos y servir de referencia en estudios de clasificacion de enfermedades del arroz con transfer learning.
- Autoevaluacion en entornos sin conexion: la ausencia de dependencias de servidores externos y el pequeno tamano facilitan la inferencia local en portatiles.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo (no los claims originales del paper), sobre 826 imagenes de test, semilla 42, sin ajuste sobre test:

| Metrica | Valor |
|---|---:|
| Accuracy | 90,5569% |
| Macro F1 | 89,4755% |
| Macro precision | 89,9679% |
| Macro recall | 89,1642% |
| Imagenes de test | 826 |
| Parametros | 3.473.928 |
| Bytes del archivo de inferencia | 14.516.611 |
| Mediana de forward pass en CPU | 17,866 ms |
| P95 de forward pass en CPU | 22,929 ms |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de ~3,47 M de parametros (unos 13,9 MB en float32), la inferencia requiere muy poca memoria; se puede ejecutar en CPU.
- GPU recomendadas: cualquier GPU con soporte TensorFlow/Keras; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, y tambien en CPU; el autor reporta medianas de 17,866 ms en CPU.
- Opciones de despliegue: TensorFlow/Keras (formato nativo), y la API y el Predictor compartido del proyecto del autor. No se documentan exportaciones a ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: mediana 17,866 ms y P95 22,929 ms en forward pass sobre CPU (host Colab). No se publica throughput ni latencia de API end-to-end.

## Comparativa con modelos similares

No se publican datos de modelos comparables en la informacion disponible. Como referencia de arquitectura, el propio modelo se deriva de DBLA-MobileNetV2 de Taşcı (2026) con codigo publico, pero no se ofrecen metricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paddy Vision (DBLA-MobileNetV2) | 3.473.928 | no aplica (imagen 224x224) | Accuracy 90,5569%, macro F1 89,4755% | no disponible | Hugging Face (brainer-00/paddy-vision-dbla) |
| DBLA-MobileNetV2 (Taşcı, 2026) | no disponible | no disponible | no disponible en esta ficha | no disponible | GitHub (mtasci42/DBLA-MobileNetV2) |
| MobileNetV2 ImageNet | no disponible en esta ficha | no aplica | no disponible | no disponible en esta ficha | TensorFlow/Keras |

## Limitaciones y advertencias

- Prototipo de investigacion educativa: no es un sistema apto para uso clinico o de produccion sin validacion adicional.
- Solo puede devolver las cuatro clases listadas, incluso ante imagenes no relacionadas, lo que puede producir falsos positivos confundibles con diagnosticos validos.
- La confianza del softmax no equivale a certeza certificada de enfermedad.
- No existe validacion independiente en campo ni en sitios distintos; posibles duplicados misma-planta no detectados, ruido de etiquetas y cambios de dominio.
- El Grad-CAM, cuando se usa con la API acompannante, es atribucion de clase, no segmentacion de enfermedad.
- El repositorio no incluye imagenes originales del dataset.
- La licencia no esta declarada: el espejo del dataset no define licencia y hay que verificar los terminos de la competicion original antes de cualquier uso publico de los pesos.
- No se han documentado sesgos concretos, pero al entrenarse sobre un unico dataset y semilla, la generalizacion a otras condiciones de iluminacion, camaras o variedades de arroz no esta garantizada.
- Solo se ha ejecutado con una semilla (42) y sin ajuste sobre test, por lo que la variabilidad entre particiones no esta cuantificada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/brainer-00/paddy-vision-dbla
- Codigo y metodologia del proyecto: https://github.com/Brainer-00/paddy-vision
- Implementacion de referencia DBLA-MobileNetV2: https://github.com/mtasci42/DBLA-MobileNetV2
- Paper de arquitectura (Taşcı, 2026, IEEE Access): https://doi.org/10.1109/ACCESS.2026.3662799
- Dataset mirror con pin de revision: https://huggingface.co/datasets/Project-AgML/paddy_disease_classification/tree/e7cd4e729b637a24d3b66fbf3cf2ead4761d5c33
- Paper Paddy Doctor (Petchiammal et al.): https://doi.org/10.1145/3570991.3570994
- Registro del dataset: https://doi.org/10.21227/hz4v-af08
