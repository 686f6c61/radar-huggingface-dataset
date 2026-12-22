# eng7mi/arabic-sign-language-translator

## Resumen

El modelo `eng7mi/arabic-sign-language-translator` es un clasificador de deletreo dactilológico (fingerspelling) del alfabeto árabe de signos (ArSL) que convierte los puntos de referencia de la mano detectados por MediaPipe en letras árabes. Lo desarrolla Abdulaziz Mohammed Alqudimi (usuario `eng7mi`), y su objetivo es habilitar traducción en tiempo real sobre hardware de clase CPU, sin necesidad de GPU.

Técnicamente es un MLP residual de aproximadamente 2,45 millones de parámetros por miembro, entrenado sobre vectores de 128 dimensiones derivados de 21 puntos de referencia 3D por mano (invariantes a traslación y escala, normalizados a una mano derecha canónica). El paquete publicado combina un ensamble de tres MLP entrenados con semillas distintas (promediado de softmax) más aumento de datos en tiempo de test, junto con un grafo ONNX de un solo modelo para inferencia rápida y portable.

Su relevancia radica en que aborda accesibilidad para la comunidad sorda arabófona con un modelo ligero, con una precisión reportada del 98,12 % sobre un banco de pruebas combinado de 25.794 imágenes procedentes de cuatro fuentes, y del 99,41 % en la fuente más grande y limpia (ASLAD-190K).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual (clasificador sobre vectores de landmarks de mano) |
| Parametros totales | 2.452.000 por miembro del ensamble (3 miembros); el modelo individual de la ablación inicial tenía 636.000 |
| Parametros activos | No es MoE (no aplica) |
| Longitud de contexto | No disponible (modelo por fotograma, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (se publica un grafo ONNX para inferencia portable) |
| Idiomas soportados | ar, en |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX |
| Entrada | 128 dimensiones (landmarks normalizados de 21 puntos 3D) |
| Salida | 32 clases (letras del alfabeto árabe, incluidas lámina-alef y ta marbuta) |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un clasificador ligero de tipo MLP residual que opera sobre características geométricas extraídas por MediaPipe HandLandmarker: 21 puntos de referencia 3D por mano, con un preprocesado robusto (relleno por replicación y filtrado bilateral) para rescatar recortes ajustados de mano e imágenes ruidosas de baja resolución (96-99 % de detección según la model card). Los landmarks se hacen invariantes a traslación y escala, se reflejan a un marco canónico de mano derecha y se ensamblan en un vector fijo de 128 dimensiones.

El entrenamiento se realizó sobre un conjunto unificado de 257.879 imágenes de landmarks procedente de cuatro fuentes: ArASL (54.049 imágenes, CC BY 4.0), ArSL21L (14.202, CC BY 4.0), AASL (7.857, CC BY-SA 4.0) y ASLAD-190K (190.000, CC BY-SA 4.0). El modelo final es un ensamble de tres MLP entrenados de forma independiente con promediado de softmax y aumento de datos en tiempo de test, con suavizado temporal por voto mayoritario para estabilizar la salida en pantalla. La mejor época fue la 264. Las ablaciones muestran que añadir XGBoost por voto blando o enriquecimiento geométrico (ángulos de hueso, curvaturas) no aportó ganancia en test.

## Capacidades

- Clasificación de 32 signos del alfabeto árabe (fingerspelling), incluidas letras compuestas como lam-alef y variantes como ta marbuta y alef maqsura.
- Traducción en tiempo real de fotogramas de webcam o vídeo a letras árabes.
- Inferencia en CPU mediante el grafo ONNX incluido, sin dependencia de PyTorch.
- Modo de máxima precisión mediante ensamble de tres MLP con promediado de softmax.
- Suavizado temporal por voto mayoritario para mantener estable el texto en pantalla.
- Preprocesado robusto de detección de mano (relleno por replicación y filtrado bilateral) para recortes ajustados y baja resolución.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni audio: es un clasificador de fotograma único sobre landmarks.

## Casos de uso

- Traducción en tiempo real en aula: el modelo procesa fotogramas de webcam y muestra letras árabes en pantalla con suavizado temporal, lo que permite a docentes y estudiantes sordos seguir el deletreo dactilológico en directo sobre un portátil sin GPU.
- Herramienta de accesibilidad en navegador o escritorio: al exportarse a ONNX y ejecutarse en CPU, puede integrarse en aplicaciones de videollamada o kioscos para subtitular deletreo manual sin infraestructura de servidor.
- Aplicaciones educativas de aprendizaje de lengua de signos: el clasificador sirve como evaluador automático que compara la seña realizada por el alumno con la letra objetivo y da retroalimentación inmediata.
- Sistemas de atención al público: en ventanillas o puntos de información, el modelo puede transcribir deletreo de nombres propios o palabras cortas a texto árabe para personal que no conoce ArSL.
- Investigación en reconocimiento de lengua de signos: el conjunto de datos de landmarks publicado (257.879 filas) y la arquitectura sirven como línea base reproducible para experimentar con modelos secuenciales orientados a palabras.
- Integración en pipelines de visión por computador: al consumir landmarks de MediaPipe, el modelo se acopla con detectores de mano existentes y se despliega en dispositivos de borde (Raspberry Pi, mini-PC) con latencia baja.
- Prototipado de subtitulado de vídeo archivado: procesando vídeos fuera de línea, el modelo puede generar transcripciones preliminares de deletreo para revisión humana.

## Benchmarks y rendimiento

Evaluación sobre una partición de test estratificada y nunca vista del conjunto unificado de landmarks (257.879 imágenes, semilla 42):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9813 |
| Precision macro | 0,9815 |
| Recall macro | 0,9813 |
| F1 macro | 0,9814 |

Precisión por fuente (ensamble + TTA):

| Fuente evaluada | Filas de test | Accuracy |
|---|---:|---:|
| ASLAD-190K (fuente más grande) | 18.258 | 99,41 % |
| ArSL21L | 1.365 | 96,19 % |
| AASL | 775 | 96,00 % |
| ArASL (64x64 en escala de grises) | 5.396 | 94,53 % |
| Banco combinado (cifra principal) | 25.794 | 98,12 % |

Ablaciones (precisión de validación):

| Configuracion | Val accuracy |
|---|---|
| MLP único (ejecución 1, 636K parámetros) | 98,12 % |
| MLP único (ejecución 2, 2,45M parámetros, aumento más fuerte) | 98,33 % |
| + voto blando con XGBoost | 98,36 % (sin ganancia en test) |
| + enriquecimiento geométrico (ángulos de hueso, curvaturas) | 98,14 % (sin ganancia) |
| Ensamble de 3 semillas | 98,44 % |
| Ensamble de 3 semillas + TTA (final) | 98,46 % (test 98,12 %) |

La model card indica que el techo de precisión está dominado por la fuente ArASL (54.000 imágenes de 64x64 en escala de grises), cuyos landmarks extraídos son intrínsecamente ruidosos. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el modelo ronda los 2,45 millones de parámetros por miembro (decenas de MB en punto flotante de 32 bits), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU de clase portátil. Cualquier GPU (RTX 3050 o superior, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: sí, en todas, incluida la gama integrada.
- Opciones de despliegue: ONNX Runtime (ruta rápida de un solo modelo), PyTorch (ensamble de tres semillas), y el paquete `arsl` del repositorio de GitHub con el comando `uv run arsl demo --source 0 --onnx`.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; la model card afirma inferencia en tiempo real sobre hardware de clase CPU.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. El modelo pertenece a una categoría muy específica (clasificación de fingerspelling del alfabeto árabe sobre landmarks) para la que la model card no cita alternativas ni referencias de comparación.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eng7mi/arabic-sign-language-translator | 2,45M por miembro (ensamble de 3) | No aplica | 98,12 % en banco combinado; 99,41 % en ASLAD-190K | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cubre únicamente los 32 signos del alfabeto árabe (fingerspelling); no reconoce palabras ni frases completas. La model card señala que el nivel de palabra (por ejemplo, KArSL) sería el siguiente paso natural.
- La entrada son solo landmarks de mano: los signos que difieren únicamente por la ubicación de la mano no se distinguen (la model card se corta en este punto, por lo que el alcance exacto de esta limitación no está completo).
- La precisión se degrada de forma notable en fuentes de baja resolución en escala de grises (ArASL: 94,53 % frente a 99,41 % en ASLAD-190K), por lo que la calidad de la detección de mano condiciona el resultado.
- Riesgo de alucinación: al ser un clasificador cerrado de 32 clases, siempre asigna una letra aunque la seña no corresponda a ninguna; el suavizado temporal por voto mayoritario reduce el parpadeo pero no elimina los falsos positivos.
- Sesgos conocidos: no se documentan en la información disponible; el rendimiento depende de la distribución de las cuatro fuentes de entrenamiento y puede degradarse con iluminación, fondo, tono de piel o ángulos de cámara distintos.
- Licencia MIT: permite uso comercial sin restricciones significativas, aunque los conjuntos de datos de origen tienen licencias propias (CC BY 4.0 y CC BY-SA 4.0) que conviene revisar si se redistribuyen los datos derivados.
- El repositorio tiene 0 descargas y 0 likes y el tamaño reportado es de 0,0 GB, lo que sugiere que los pesos pueden no estar publicados o que el repositorio está incompleto; conviene verificar la disponibilidad real de los artefactos antes de integrarlo en producción.
- La documentación de uso hace referencia a módulos (`arsl.inference.predictor`, `arsl.modeling.ensemble`) del repositorio de GitHub, no a un paquete instalable desde Hugging Face; el despliegue depende de clonar dicho repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eng7mi/arabic-sign-language-translator
- Conjunto de datos de landmarks: https://huggingface.co/datasets/eng7mi/arabic-sign-language-landmarks-dataset
- Repositorio GitHub del proyecto: https://github.com/Alqudimi/arabic-sign-language-translator
- Perfil GitHub del autor: https://github.com/Alqudimi
- Artículo AASL (arXiv 2301.11932): https://arxiv.org/abs/2301.11932
- Dataset ArASL (ArSL2018): https://data.mendeley.com/datasets/y7pckrw6z2/1
- Dataset ArSL21L: https://huggingface.co/datasets/arbml/ArSL21L
- Dataset ASLAD-190K: https://data.mendeley.com/datasets/2fgpn5dwgc/2
