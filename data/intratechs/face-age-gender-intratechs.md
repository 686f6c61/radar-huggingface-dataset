# intratechs/face-age-gender-intratechs

## Resumen

`face-age-gender-intratechs` es un modelo ONNX de vision por computador desarrollado por Intratechs que estima, en una sola pasada, el grupo de edad (9 clases, de 0-2 a 70+) y el genero (Male, Female) a partir de una cara recortada. Resuelve una tarea acotada —clasificacion de atributos faciales mediante dos cabezas de clasificacion: ninos/edad/genero, todo en un unico grafo de inferencia— con un coste computacional minimo: 2,5 millones de parametros y 2,8 MB en cuantizacion int8 (10,0 MB en fp32).

La relevancia practica del modelo esta en su perfil de despliegue: exportado a ONNX (opset 17, IR version 8, operadores estandar), ejecutable con ONNX Runtime en CPU sin GPU y sin acceso a red, pensado para edicion de fotografia y video en dispositivos moviles y entornos edge. Fue entrenado desde cero unicamente con el dataset FairFace (CC BY 4.0), sin pesos preentrenados, y se distribuye con licencia MIT, lo que permite uso comercial.

El compromiso es claro: el genero se predice con un 95,66 % de exactitud para personas de 20 anos o mas, mientras que la edad se resuelve como grupo (56,93 % de acierto exacto y 95,19 % dentro de un grupo adyacente), no como edad numerica. Es un modelo de atributos auxiliar para pipelines de vision, no un sistema de identificacion biomedica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo MobileNetV4 (etiqueta del autor: `mobilenetv4`), con dos cabezas de clasificacion (edad y genero) |
| Parametros totales | 2,5 millones (2,5M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de imagen 224x224 RGB) |
| Tipos de cuantizacion | int8 (2,8 MB) y fp32 (10,0 MB) |
| Idiomas soportados | Ingles (`en`); la salida son etiquetas de clase, no texto generativo |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, IR version 8); archivos `face-age-gender-int8.onnx` y `face-age-gender-fp32.onnx` |

Detalles adicionales de la interfaz: entrada `image` de tipo float32 con forma `[N, 3, 224, 224]` en RGB normalizado a 0-1 (la normalizacion media/desviacion ya esta dentro del modelo); salidas `age` de forma `[N, 9]` (logits para `0-2`, `3-9`, `10-19`, `20-29`, `30-39`, `40-49`, `50-59`, `60-69`, `70+`) y `gender` de forma `[N, 2]` (logits para `Male`, `Female`).

## Arquitectura y entrenamiento

El modelo es una red convolucional de la familia MobileNetV4 con dos cabezas de clasificacion sobre la representacion compartida, exportada a un unico grafo ONNX. El autor declara que el entrenamiento fue desde cero (sin pesos preentrenados) y exclusivamente sobre el dataset FairFace (HuggingFaceM4/FairFace, CC BY 4.0), lo que acota tanto la distribucion de datos como la composicion demografica de la supervision. Las etiquetas de edad se tratan como 9 clases discretas y las de genero como dos clases.

Hay tres decisiones tecnicas destacables. Primera, la cuantizacion a int8 con un impacto medido en exactitud y un precio muy bajo en tamano (2,8 MB frente a 10,0 MB en fp32). Segunda, la calibracion de probabilidades via temperatura: los logits deben dividirse por 1,1487 (edad) y 0,8467 (genero) para el archivo int8, o por 1,1096 y 0,8011 para fp32, antes de aplicar softmax. Tercera, el umbral de deteccion de menores: la suma de las probabilidades de los grupos 0-2 y 3-9 supera 0,14 en int8 (0,09 en fp32) se interpreta como nino; el autor advierte explicitamente que ese score tiende a valores altos porque los grupos de edad raros fueron sobreponderados durante el entrenamiento, y que no debe usarse un umbral de 0,5 sino el umbral calibrado o los valores de `duong-cong-tre.csv`. No se indica en la informacion disponible el numero de tokens, epochs, composicion demografica exacta del dataset ni uso de RLHF o DPO (no aplicable a un modelo de clasificacion).

## Capacidades

- Clasificacion de genero binaria (Male/Female) a partir de una cara recortada, con 95,66 % de exactitud reportada para personas de 20 anos o mas sobre FairFace validation (int8).
- Estimacion de grupo de edad en 9 clases: `0-2`, `3-9`, `10-19`, `20-29`, `30-39`, `40-49`, `50-59`, `60-69`, `70+`.
- Prediccion de ambas tareas simultaneamente en una sola pasada de inferencia (dos salidas del mismo grafo ONNX).
- Probabilidades calibradas mediante division por temperatura, con umbrales precalculados para la deteccion de menores y para marcar el genero como seguro (`max(p) >= 0,85` y no menor).
- Inferencia en CPU con ONNX Runtime (probado con la version 1.20.1), sin dependencia de GPU ni de red.
- Ejecucion por lotes (`[N, 3, 224, 224]`) y soporte en el repositorio de ejemplos en Python y Rust.
- No incluye deteccion de caras: el input debe ser ya una cara recortada y alineada. El repositorio aporta `examples/crop_face.py` para el recorte (rotar hasta nivelar los ojos, ampliar la caja de la cara un 25 % por lado y redimensionar a 224x224).
- No soporta tool calling, agentes, generacion de texto, vision general ni audio: es un clasificador de imagen acotado a atributos faciales.

## Casos de uso

- Etiquetado automatico en un editor de fotos y video: el modelo es la pieza de atributos faciales del editor ViCap para el que fue creado; el pipeline detecta la cara, recorta con el 25 % de margen, ejecuta el modelo y obtiene grupo de edad y genero para filtros, agregaciones o busqueda en la fototeca.
- Moderacion y cumplimiento de politicas de contenido en fotografia de usuario: usando el score de menor calibrado (suma de `0-2` y `3-9` frente al umbral 0,14) se puede marcar imagenes que requieran verificacion parental o tratamiento especial, con la advertencia de que el score tiene sesgo al alza.
- Estadistica agregada de audiencia en eventos o retos de fotografias: clasificacion por lotes en CPU de retratos subidos, sin salida de red, permite producir histogramas de rango de edad y reparto de genero sin identificar a individuos y a coste de inferencia practicamente nulo (milisegundos por cara).
- Personalizacion de interfaz y filtros en apps moviles: al ocupar 2,8 MB en int8 y ejecutarse en una sola hebra de CPU, el modelo se puede embarcar en la app y aplicar ajustes visuales predeterminados segun el grupo de edad detectado, sin latencia de servidor.
- Pipeline de preetiquetado para un dataset propio de rostros: el modelo sirve como etiquetador inicial por lotes para agrupar imagenes por rango de edad y genero y reducir el trabajo manual de anotacion en un flujo de entrenamiento o validacion.
- Cribado de calidad de un sistema de reconocimiento facial: como preetapa barata, permite descartar imagenes de menores o con genero ambiguo (marcado como "uncertain" cuando `max(p_gender) < 0,85` o hay indicio de menor) antes de invocar modelos mas caros o de mayor sensibilidad.
- Analitica de accesibilidad de contenidos: medir la representacion de distintos grupos de edad y genero en el material grafico de una organizacion, ejecutando el modelo offline sobre un repositorio de imagenes ya recortadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (dataset FairFace, split validation, archivo int8, exactitud). No estan verificados por terceros (`verified: false`).

| Metrica | Valor (int8) | Conjunto |
|---|---|---|
| Exactitud de genero, personas de 20+ anos | 95,66 % | FairFace validation |
| Exactitud de grupo de edad, 9 clases | 56,93 % | FairFace validation |
| Exactitud de edad dentro de un grupo adyacente | 95,19 % | FairFace validation |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Como dato de rendimiento de inferencia (no de exactitud), el autor declara 2,9 ms por cara en una sola hebra de CPU en un Apple M5 Pro con ONNX Runtime; en telefonos moviles no se han publicado mediciones.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU. El eje de memoria es el tamano del archivo: 2,8 MB (int8) o 10,0 MB (fp32), mas los buffers de activaciones para lotes de 224x224 RGB.
- GPU recomendadas: no se especifican; el autor usa `CPUExecutionProvider` en ONNX Runtime. Cualquier GPU compatible con ONNX Runtime o CUDA puede acelerar los ejecutables, pero no hay datos publicados.
- Cabe en cualquier GPU consumer porque ni siquiera necesita GPU: el objetivo declarado es movil y edge.
- Opciones de despliegue: ONNX Runtime (CPU y otros providers), integracion en apps moviles mediante ONNX Runtime Mobile o el runtime nativo de cada plataforma; el repositorio incluye ejemplos en Python y Rust, y `examples/crop_face.py` para el preprocesado. No se documenta soporte de llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,9 ms por cara en una hebra de CPU Apple M5 Pro. El throughput agregado para lotes, el consumo de memoria por lote y las cifras en moviles son datos no disponibles.
- Requisito de version: probado con ONNX Runtime 1.20.1; ONNX opset 17 e IR version 8.

## Comparativa con modelos similares

La model card referencia un documento `COMPARISON.md` con una comparacion detallada frente a otros modelos, pero su contenido no forma parte de la informacion disponible. Por tanto, no se puede ofrecer una comparativa numerica con alternativas concretas.

| Criterio | `face-age-gender-intratechs` | Alternativas de la misma categoria |
|---|---|---|
| Parametros | 2,5 millones | No disponible |
| Contexto / entrada | Imagen 224x224 RGB, entrada fija | No disponible |
| Tarea | Genero + 9 grupos de edad en una pasada | No disponible |
| Rendimiento | 95,66 % genero (20+), 56,93 % grupo exacto, 95,19 % adyacente (FairFace validation, int8) | No disponible |
| Licencia | MIT (uso comercial permitido) | No disponible |
| Disponibilidad | ONNX int8 (2,8 MB) y fp32 (10,0 MB) en Hugging Face, 0 descargas y 0 likes en el momento de la consulta | No disponible |

## Limitaciones y advertencias

- El modelo no detecta caras: si se le pasa una imagen sin recortar, el resultado no es valido. El pipeline debe incluir un detector y el recorte con margen del 25 % y nivelado de ojos descrito por el autor.
- La edad no es un numero: se devuelve una clase. Un acierto exacto del 56,93 % es bajo para umbrales estrictos; si la aplicacion necesita precision fina de edad, este modelo no es suficiente.
- El score de menor esta sesgado al alza por la sobreponderacion de los grupos de edad raros durante el entrenamiento. Usar un umbral de 0,5 produce falsos positivos; hay que usar el umbral calibrado (0,14 en int8, 0,09 en fp32) o derivar uno propio del archivo `duong-cong-tre.csv`.
- Las probabilidades sin calibrar (softmax directo sobre los logits) no son fiables; hay que dividir por la temperatura correspondiente al archivo (int8: 1,1487 y 0,8467; fp32: 1,1096 y 0,8011).
- Sesgos derivados del entrenamiento: entrenado solo con FairFace, con una unica fuente de datos y sin pesos preentrenados; el rendimiento en demografias, condiciones de iluminacion, angulos y tipos de cara infrarepresentados en FairFace no esta documentado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el riesgo de asignar genero o incluso de marcar "child" con confianza en caras ambiguas, parcialmente ocluidas o de personas adultos con rasgos juveniles. El autor recomienda etiquetar como "uncertain" cuando la probabilidad maxima de genero es inferior a 0,85.
- La clasificacion binaria de genero y la inferencia de atributos de personas plantean consideraciones legales y eticas (RGPD y normativa sobre datos biometricos en la UE); la licencia MIT cubre el uso del codigo y los pesos, no la adecuacion regulatoria de la aplicacion.
- Solo hay mediciones en una plataforma (CPU de Apple M5 Pro); no hay datos de rendimiento en Android, iOS ni en aceleradores.
- El repositorio se publico el 2027-01-01, con 0 descargas y 0 likes, y el codigo de entrenamiento tiene comentarios en vietnamita; la documentacion y soporte dependen de un unico autor.
- El campo `language` es `en` y las etiquetas de salida estan en ingles; no hay localizacion de etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intratechs/face-age-gender-intratechs
- Archivo int8: https://huggingface.co/intratechs/face-age-gender-intratechs/blob/main/face-age-gender-int8.onnx
- Archivo fp32: https://huggingface.co/intratechs/face-age-gender-intratechs/blob/main/face-age-gender-fp32.onnx
- Ejemplos (Python, Rust y recorte de cara): https://huggingface.co/intratechs/face-age-gender-intratechs/tree/main/examples
- Comparativa del autor: https://huggingface.co/intratechs/face-age-gender-intratechs/blob/main/COMPARISON.md
- Codigo de entrenamiento, exportacion y evaluacion: https://huggingface.co/intratechs/face-age-gender-intratechs/tree/main/huan-luyen
- Licencia y creditos: https://huggingface.co/intratechs/face-age-gender-intratechs/blob/main/LICENSE
- Lector en vietnamita: https://huggingface.co/intratechs/face-age-gender-intratechs/blob/main/README.vi.md
- Sitio del autor: https://intratechs.net
- Dataset FairFace: https://huggingface.co/datasets/HuggingFaceM4/FairFace
