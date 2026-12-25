# eng7mi/arabic-sign-language-translator

## Resumen

Arabic Sign Language Translator es un clasificador de lengua de signos árabe (ArSL) en modalidad de deletreo (fingerspelling) que convierte fotogramas de vídeo o webcam en letras del alfabeto árabe. Lo desarrolla Abdulaziz Mohammed Alqudimi (usuario eng7mi en Hugging Face) y se publica bajo licencia MIT en un repositorio de 0,3 GB con pesos en PyTorch y un grafo ONNX para inferencia portable.

El sistema no es un modelo de lenguaje: es un pipeline de visión compuesto por MediaPipe HandLandmarker (21 puntos clave 3D por mano), una etapa de normalización que produce un vector de 128 dimensiones invariante a traslación y escala, y un perceptrón multicapa residual de 636.192 parámetros que clasifica entre 32 signos del alfabeto árabe. La versión publicada combina un ensamble de dos MLP independientes con media de softmax y aumento de datos determinista en tiempo de test (TTA), más un suavizado temporal por voto mayoritario para estabilizar el texto en pantalla.

Su relevancia actual radica en que ofrece traducción en tiempo real sobre hardware de clase CPU, con métricas declaradas de 99,38 % de exactitud en un banco de pruebas combinado de 25.081 filas y un mínimo de recall por clase del 98,54 %, lo que lo hace utilizable en aplicaciones de accesibilidad sin GPU dedicada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual sobre características de landmarks (MediaPipe HandLandmarker, 21 puntos 3D, vector de 128 dimensiones); ensamble de 2 MLP con media de softmax y TTA |
| Parametros totales | 636.192 por miembro del ensamble (aproximadamente 1,27 M en el ensamble de 2 miembros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador por fotograma; el suavizado temporal usa voto mayoritario sobre una ventana no especificada) |
| Tipos de cuantizacion | No disponible (se distribuye un grafo ONNX de un solo modelo; no se documentan variantes cuantizadas) |
| Idiomas soportados | ar, en (alfabeto árabe de 32 signos; documentación y etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

El pipeline consta de cuatro etapas. Primero, MediaPipe HandLandmarker extrae 21 landmarks 3D por mano con una cascada de preprocesado que incluye relleno por replicación y filtrado bilateral, declarada con una tasa de detección del 96-99 % en las distintas fuentes. Segundo, los landmarks se normalizan para ser invariantes a traslación y escala, se reflejan a un marco canónico de mano derecha y se ensamblan en un vector fijo de 128 dimensiones. Tercero, un MLP residual de 636.192 parámetros predice uno de los 32 signos del alfabeto árabe; la versión publicada promedia el softmax de dos MLP entrenados de forma independiente con semillas distintas y aplica TTA determinista en test. Cuarto, las predicciones se suavizan temporalmente mediante voto mayoritario para mantener estable el texto mostrado.

El entrenamiento se realizó sobre un conjunto de landmarks derivado de cuatro corpus públicos, según la model card: ASLAD-190K (190.000 imágenes, CC BY 4.0), ArASL/ArSL2018 en escala de grises de 64x64 (54.049 imágenes, CC BY 4.0), ArSL21L (14.202 imágenes de 50 signantes, CC BY 4.0) y AASL (7.857 imágenes RGB de más de 200 signantes, CC BY-SA 4.0). Se aplicó limpieza de ruido de etiquetas mediante *confident learning*. El dataset de landmarks resultante se publica como `eng7mi/arabic-sign-language-landmarks-dataset`. La mejor época registrada es la 113. No se documenta en la información disponible el uso de RLHF, DPO ni fases de alineación, algo coherente con un clasificador supervisado.

## Capacidades

- Clasificación en tiempo real de 32 signos de deletreo del alfabeto árabe (incluye Alif, Ba, Ta, Tha, Jeem, Ha, Kha, Dal, Thal, Ra, Zay, Seen, Sheen, Sad, Dad, Ta, Za, Ain, Ghain, Fa, Qaf, Kaf, Lam, Meem, Nun, Ha, Waw, Ya, Ya con alef maqsura, Ta marbuta, Al y La).
- Conversión de fotogramas de webcam o vídeo a texto árabe con suavizado temporal por voto mayoritario.
- Detección robusta de manos en recortes ajustados y en imágenes de baja resolución (96-99 % de detección declarada).
- Invariabilidad a traslación y escala, y normalización a marco canónico de mano derecha.
- Inferencia en CPU mediante grafo ONNX sin dependencia de PyTorch.
- Salida con letra árabe y puntuación de confianza (`letter_ar`, `confidence`).
- No soporta tool calling, function calling, razonamiento multi-paso, ni modalidades de visión general, audio o generación de lenguaje natural: es un clasificador de fotograma.

## Casos de uso

- Accesibilidad en atención al público: integrar el predictor ONNX en un puesto de atención con webcam para que una persona sorda que deletree en ArSL vea su mensaje transcrito a letras árabes en pantalla, sin necesidad de GPU ni de servicios en la nube.
- Herramientas educativas de aprendizaje del alfabeto: el modo demo (`arsl demo --source 0 --onnx`) permite a estudiantes practicar cada signo y recibir la letra reconocida con su confianza, lo que sirve como retroalimentación inmediata.
- Transcripción de material grabado: procesar vídeos de práctica o exámenes de deletreo signo a signo y exportar el texto resultante como transcripción inicial revisable por un intérprete.
- Sistemas de comunicación aumentativa en centros sanitarios o administrativos: cuando no hay intérprete presencial disponible, el modelo cubre la comunicación básica basada en deletreo, con latencia propia de un MLP de 636.192 parámetros ejecutado en CPU.
- Etiquetado asistido de nuevos corpus de signos: usar el clasificador para preanotar fotogramas de ArSL y que un anotador humano corrija solo los casos de baja confianza, reduciendo el coste de construir datasets de entrenamiento.
- Integración en aplicaciones de escritorio o web empaquetadas con ONNX Runtime: el grafo ONNX de un solo modelo se despliega sin PyTorch, lo que simplifica la distribución en entornos con recursos limitados.
- Investigación en reconocimiento de signos: la arquitectura sirve como línea base reproducible (landmarks a vector de 128 dimensiones a MLP residual) frente a la que comparar modelos de secuencia para nivel de palabra.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre un split de test estratificado y no visto del dataset de landmarks limpio:

| Metrica | Valor |
|---|---|
| Accuracy | 0.9938 |
| Macro precision | 0.9939 |
| Macro recall | 0.9938 |
| Macro F1 | 0.9939 |
| Recall minimo por clase | 98,54 % (7 de 32 clases por debajo del 99 %) |

Rendimiento por fuente evaluada (ensamble + TTA):

| Fuente | Filas de test | Accuracy |
|---|---:|---:|
| ASLAD-190K (mayor fuente) | 18.082 | 99,71 % |
| ArSL21L | 1.304 | 98,47 % |
| AASL | 732 | 98,91 % |
| ArASL (64x64 escala de grises) | 4.963 | 98,49 % |
| Banco combinado (cifra titular) | 25.081 | 99,38 % |

Escalera de ablación declarada:

| Configuracion | Accuracy de test |
|---|---|
| MLP unico (v1, 636K parametros) | 98,12 % |
| Ensamble de 3 semillas + TTA (campana v1) | 98,12 % |
| Ensamble de 2 semillas (sin TTA) sobre datos limpios | 99,42 % |
| Ensamble de 2 semillas + TTA sobre datos limpios (final) | 99,41 % |

Se documentan métricas por clase para las 32 letras, con F1 entre 0,985 (Ha con énfasis) y 1,000 (Sheen). No se han publicado resultados de benchmarks generales de NLP (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje; no se han publicado comparaciones con modelos externos de reconocimiento de ArSL en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita, pero con 636.192 parámetros por miembro en el orden de 1-3 MB en float32, cabe holgadamente en memoria de CPU.
- GPU recomendadas: no se requieren; el modelo está diseñado para ejecutarse en hardware de clase CPU. Cualquier GPU con ONNX Runtime o PyTorch funcionaría, pero no se documentan modelos concretos.
- Cabe en cualquier GPU de consumo y en CPU sin GPU dedicada; el cuello de botella real es MediaPipe HandLandmarker y la captura de vídeo, no el clasificador.
- Opciones de despliegue: ONNX Runtime (ruta rápida de un solo modelo, sin PyTorch), PyTorch (ruta de ensamble multi-semilla) y la CLI del proyecto `arsl demo --source 0 --onnx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card afirma inferencia en tiempo real sobre hardware de clase CPU, pero no publica medidas de milisegundos por fotograma ni FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Arabic Sign Language Translator (eng7mi) | Clasificador MLP sobre landmarks MediaPipe, 32 signos | 636.192 por miembro | No aplica (por fotograma) | 99,38 % accuracy en banco combinado de 25.081 filas | MIT | Hugging Face y GitHub |
| ArSL21L (dataset de referencia) | Conjunto de datos, no modelo | No aplica | No aplica | No aplica | CC BY 4.0 | Hugging Face (`arbml/ArSL21L`) |
| ASLAD-190K (dataset de referencia) | Conjunto de datos, no modelo | No aplica | No aplica | No aplica | CC BY 4.0 | Mendeley Data |
| ArASL/ArSL2018 (dataset de referencia) | Conjunto de datos, no modelo | No aplica | No aplica | No aplica | CC BY 4.0 | Hugging Face (`pain/ArASL_Database_Grayscale`) |
| AASL (dataset de referencia) | Conjunto de datos, no modelo | No aplica | No aplica | No aplica | CC BY-SA 4.0 | Kaggle |

No se dispone en la información proporcionada de modelos comparables de reconocimiento de lengua de signos árabe con métricas publicadas; los elementos de la tabla anterior son las fuentes de datos utilizadas por el propio autor.

## Limitaciones y advertencias

- Cobertura limitada al deletreo de las 32 letras del alfabeto árabe; no reconoce palabras ni frases completas. La model card señala KArSL como siguiente paso natural y afirma que la arquitectura ya admite modelos de secuencia.
- Las entradas son únicamente landmarks de mano, por lo que los signos que se distinguen solo por la posición de la mano respecto al cuerpo son intrínsecamente ambiguos para este conjunto de características.
- La exactitud en el mundo real depende de la calidad de cámara, la iluminación y el encuadre; la cascada de preprocesado se ajustó para imágenes de webcam y recortes ajustados, pero no hay evaluación publicada fuera del reparto estratificado del dataset.
- Riesgo de sobreajuste a las condiciones de captura de los corpus de entrenamiento: las métricas por fuente (98,47 % en ArSL21L frente a 99,71 % en ASLAD-190K) muestran variación apreciable según la procedencia de los datos.
- La licencia del código y los pesos es MIT, permisiva para uso comercial, pero los datasets de origen incluyen AASL bajo CC BY-SA 4.0, cuya cláusula de compartición igual podría afectar a trabajos derivados de ese subconjunto; conviene revisarlo antes de un uso comercial productos.
- En la escalera de ablación se declara mejor exactitud para el ensamble de 2 semillas sin TTA (99,42 %) que con TTA (99,41 %), una diferencia de 0,01 puntos que sugiere que el TTA no aporta ganancia medible en este caso.
- La model card indica como pendiente que 7 de 32 clases quedan por debajo del 99 % de recall, con un mínimo del 98,54 %, por lo que existen letras con tasas de error superiores a la media.
- La versión de la model card se corta en la sección de limitaciones; la información sobre preprocesado en imágenes ruidosas puede estar incompleta en la fuente.

## Enlaces

- Hugging Face: https://huggingface.co/eng7mi/arabic-sign-language-translator
- Dataset de landmarks: https://huggingface.co/eng7mi/arabic-sign-language-landmarks-dataset
- Repositorio GitHub: https://github.com/Alqudimi/arabic-sign-language-translator
- Perfil GitHub del autor: https://github.com/Alqudimi
- ASLAD-190K: https://data.mendeley.com/datasets/2fgpn5dwgc
- ArASL Database Grayscale: https://huggingface.co/datasets/pain/ArASL_Database_Grayscale
- ArSL21L: https://huggingface.co/datasets/arbml/ArSL21L
- AASL (Kaggle): https://www.kaggle.com/datasets/muhammadalbrham/rgb-arabic-alphabets-sign-language-dataset
- Licencia MIT: https://opensource.org/licenses/MIT
