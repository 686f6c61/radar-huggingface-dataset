# Abdallah2a/offline-mobile-math-ocr

## Resumen

Compact Math OCR es un conjunto de dos modelos de reconocimiento optico de matematicas (OCR matematico) ajustados y exportados por el usuario Abdallah2a a partir de modelos base de terceros: `breezedeus/pix2text-mfr-1.5` para formulas bidimensionales y `PaddlePaddle/PP-OCRv5` para lineas de texto. El objetivo es convertir ecuaciones manuscritas de primaria (cursos 4 a 6), fracciones apiladas, cuadernos de varias lineas y problemas impresos en LaTeX o texto plano, con un peso total de 37,3 MB en INT8/ONNX (41,9 MB si se anade el detector de texto upstream de 4,6 MB).

El paquete se distribuye en tres formatos: pesos PyTorch en `safetensors`, ONNX con cuantizacion dinamica INT8 y ONNX INT8 con cache KV con estado. La propuesta es de despliegue en el borde (edge): el autor indica que todo el entrenamiento, la destilacion, la seleccion de model soup y las exportaciones ONNX se ejecutaron en una unica GPU NVIDIA GeForce RTX 3050 Laptop de 4 GB de VRAM.

La relevancia es practica: ofrece un pipeline OCR matematico de dos etapas con enrutado por confianza, pensado para entornos sin conexion y dispositivos con memoria limitada, con metricas publicadas sobre conjuntos manuscritos reales (85,0% de coincidencia exacta y 2,22% de CER en ecuaciones manuscritas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos componentes: (1) reconocedor de formulas 2D VisionEncoderDecoder (encoder DeiT/ViT + decoder TrOCR) derivado de Pix2Text MFR 1.5; (2) reconocedor de lineas 1D PPLCNetV3 + SVTR + CTC de 438 clases derivado de PP-OCRv5 Rec EN |
| Parametros totales | Reconocedor de lineas: 1,94 M. Reconocedor de formulas 2D: no disponible (se indica 360/360 tensores reconstruidos desde Pix2Text MFR 1.5, sin cifra de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los decodificadores son de secuencia de texto; el reconocedor de lineas trabaja con anchos de entrada de 128, 320 y 512 px, y hasta 960 px en lineas impresas) |
| Tipos de cuantizacion | INT8 dinamico (ONNX) e INT8 con cache KV con estado (ONNX); pesos PyTorch en `safetensors` en precision flotante |
| Idiomas soportados | Ingles (`en`); incluye matematicas impresas en ingles y manuscritas |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `safetensors`, ONNX (INT8 dinamico), ONNX INT8 con cache KV con estado; el reconocedor de lineas se exporta como ONNX float32 con CTC de 438 clases |

## Arquitectura y entrenamiento

El sistema tiene dos reconocedores complementarios y un detector de texto upstream. El reconocedor de formulas 2D (`Pix2Text MFR 1.5 v10_soup`) es un `VisionEncoderDecoderModel` con encoder DeiT/ViT y decoder TrOCR, reconstruido desde el ONNX original de `breezedeus/pix2text-mfr-1.5` recuperando los 360 tensores de peso sin claves faltantes en el pooler. El reconocedor de lineas 1D (`PP-OCRv5 Rec EN v2 Cross-Soup`) replica la red PPLCNetV3 + SVTR con cabeza CTC de 438 clases, con 1.939.882 parametros entrenables en 222 tensores y estadisticas de BatchNorm congeladas; el autor reporta una diferencia maxima absoluta inferior a 2,8e-6 frente a ONNX Runtime en anchos de 128, 320 y 512 px.

El entrenamiento del modelo de formulas se hizo en dos rondas progresivas con `torch.bfloat16` y TF32: `v7` (219.000 muestras de entrenamiento y 1.000 de validacion, unos 2 epochs, LR 3,5e-5, label smoothing 0,01), `v8` (continuacion sobre el mismo split, 2 epochs, LR 1,2e-5, perdida de validacion 0,0925) y `v9` (151.859 muestras nuevas y 1.000 de validacion, 2 epochs, LR 1,0e-5, perdida de validacion 0,0703). Los pesos finales son una media en espacio de parametros con pesos iguales: 0,333·v7 + 0,333·v8 + 0,334·v9. Los corpus incluyen HME100K, MathWriting, UniMER-1M, Im2LaTeX y 32.000 muestras sinteticas de cuadernos aritmeticos de primaria en dos rondas. El reconocedor de lineas se entreno con `nn.CTCLoss(blank=0, zero_infinity=True)`, LR 1,5e-4, batch efectivo 48 y seleccion mediante model soup WiSE-FT; la ronda 1 uso 37.939 muestras de entrenamiento y 1.955 de validacion, y la ronda 2, 39.469 y 1.992, incorporando 1.867 recortes reales de lineas de estudiantes extraidos de 790 cuadernos `DrawEduMath` verificados con triple ancla.

El protocolo de datos aplica hashing de pixeles SHA-256 y exclusion por Problem-ID para evitar fuga de datos: se bloquearon 38 imagenes de referencia, 399 muestras no vistas y 12 identificadores de problema de `DrawEduMath` antes de extraer recortes.

## Capacidades

- Reconocimiento de formulas matematicas bidimensionales y conversion a LaTeX, incluidas fracciones apiladas.
- Reconocimiento de ecuaciones manuscritas de primaria (cursos 4 a 6) y cuadernos de varias lineas.
- Reconocimiento de lineas matematicas 1D: restos con la letra `R`, decimales, comas y tachones.
- Reconocimiento de problemas matematicos impresos en ingles de primaria.
- Enrutado hibrido por region: lectura de lineas con CTC y llamada selectiva al modelo 2D de LaTeX en zonas ruidosas, fragmentadas o de baja confianza.
- Ejecucion sin conexion en dispositivos de borde gracias a los formatos INT8 y al cache KV con estado.
- Soporte de tool calling, agentes, razonamiento multi-paso generativo, vision general y audio: no disponibles; el modelo es exclusivamente image-to-text para OCR matematico.

## Casos de uso

- Digitalizacion de cuadernos escolares: el reconocedor de lineas CTC procesa paginas de ejercicios manuscritos y el modelo 2D se invoca solo en fracciones o ecuaciones apiladas, reduciendo coste de computo en dispositivos de bajos recursos.
- Correccion automatica de deberes de matematicas: la salida en LaTeX o texto permite comparar la respuesta del alumno con una solucion de referencia; el autor reporta 91,7% de acierto en la respuesta final en evaluacion hibrida.
- Aplicaciones educativas sin conexion: con 37,3 MB en INT8 y formatos ONNX, el pipeline cabe en tablets y moviles para escaneo de ejercicios en aulas sin red.
- Conversion de apuntes manuscritos a LaTeX: el modelo 2D captura fracciones apiladas con 0,0% de CER en fracciones apiladas segun el autor, util para pasar cuadernos a documentos editables.
- Procesamiento de examenes impresos: el reconocedor de lineas alcanza 100,0% de recall y 1,67% de CER en problemas impresos en ingles, adecuado para extraer enunciados y montar bancos de preguntas.
- Digitalizacion masiva en el borde: el formato ONNX INT8 con cache KV con estado permite integrar el reconocedor de formulas en pipelines de inference locales sin GPU dedicada.
- Accesibilidad: transcripcion de contenido matematico manuscrito a texto y LaTeX para lectores de pantalla en entornos educativos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Valor | Conjunto |
|---|---|---|
| Coincidencia exacta (Exact Match) | 85,0% | Ecuaciones manuscritas reales (Track 1) |
| CER | 2,22% | Ecuaciones manuscritas reales (Track 1) |
| CER en fracciones apiladas | 0,0% | Fracciones apiladas (Track 1) |
| CER en recortes de lineas de estudiantes no vistos | 6,22% (mejora de 6,2x frente a 38,32%) | Cuadernos reales (Track 2) |
| Recall en problemas impresos | 100,0% | Problemas impresos de primaria (Track 3) |
| CER en texto impreso | 1,67% | Problemas impresos de primaria (Track 3) |
| Acierto en respuesta final (evaluacion hibrida) | 91,7% | Paginas manuscritas multi-paso |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra; el tamano de pesos es de 29,8 MB (reconocedor de formulas KV INT8), 7,51 MB (reconocedor de lineas ONNX) y 4,6 MB (detector upstream), por lo que la huella en memoria es muy reducida.
- GPU de entrenamiento usada por el autor: una unica NVIDIA GeForce RTX 3050 Laptop de 4 GB de VRAM con `torch.bfloat16` y TF32.
- GPU recomendadas: no disponibles; por tamano, el modelo cabe en cualquier GPU consumer, e incluso en ejecucion solo CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU con unos pocos cientos de MB libres; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (formatos INT8 dinamico y KV con estado), PyTorch con `transformers` usando los pesos `safetensors`, y el detector de texto `PaddlePaddle/PP-OCRv5`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Compact Math OCR (este modelo) | 1,94 M en el reconocedor de lineas; reconocedor 2D sin cifra; 37,3 MB INT8 total | No disponible | 85,0% EM, 2,22% CER en manuscritas; 100% recall en impresas | Apache 2.0 | Hugging Face (`Abdallah2a/offline-mobile-math-ocr`) |
| `breezedeus/pix2text-mfr-1.5` (modelo base) | No disponible | No disponible | No disponible en la informacion; es el punto de partida del ajuste | No disponible en la informacion | Hugging Face |
| `PaddlePaddle/PP-OCRv5` (modelo base) | No disponible | No disponible | No disponible en la informacion; el detector upstream ocupa 4,6 MB | Apache 2.0 | Hugging Face |
| Otros OCR matematicos (p. ej. UniMERNet, LaTeX-OCR) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento se centra en aritmetica de cursos 4 a 6, por lo que el rendimiento fuera de ese dominio (matematicas superiores, notacion cientifica avanzada) no esta evaluado.
- Riesgo de alucinacion: no se reporta una evaluacion de errores de generacion; en OCR, los errores de reconocimiento se traducen en simbolos o digitos incorrectos en la salida LaTeX, lo que exige validacion en usos criticos.
- Limitaciones de contexto o idioma: solo ingles (`en`); el reconocimiento de texto en otros idiomas o de notacion no latina no esta soportado. La longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; los componentes base deben cumplir sus propias licencias (PP-OCRv5 es Apache 2.0; la licencia del base Pix2Text MFR 1.5 no se indica en la informacion).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no publica cifras de parametros del reconocedor 2D ni latencias, por lo que conviene validar el pipeline en el dominio propio antes de produccion.
- El detector de texto `PP-OCRv5 Det` no esta incluido en el repositorio: hay que descargarlo por separado.
- La model card esta truncada en la informacion disponible (se corta en la descripcion del soup `R1_CHAMP`), por lo que pueden faltar detalles del entrenamiento y la evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdallah2a/offline-mobile-math-ocr
- Modelo base (reconocedor de formulas): https://huggingface.co/breezedeus/pix2text-mfr-1.5
- Modelo base (OCR y detector): https://huggingface.co/PaddlePaddle/PP-OCRv5
- Repositorio de Pix2Text: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
