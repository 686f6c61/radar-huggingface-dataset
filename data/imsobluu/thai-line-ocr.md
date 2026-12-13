# imsobluu/thai-line-ocr

## Resumen

Thai Line OCR es un modelo experimental de reconocimiento optico de caracteres (OCR) especializado en lineas de texto en tailandes. Lo desarrolla el usuario imsobluu y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo parte del reconocedor movil PP-OCRv5 de PaddlePaddle (concretamente la variante tailandesa `th_PP-OCRv5_mobile_rec`) y se ha adaptado mediante un ajuste fino con cuantizacion (QAT) para leer lineas ya recortadas y devolver el texto mediante decodificacion CTC voraz.

El artefacto es muy ligero: un unico fichero ONNX de 2.210.416 bytes (aproximadamente 2,1 MB) que se ejecuta con ONNX Runtime en CPU con un hilo intra-op y uno inter-op. La entrada es un tensor Float32 en formato NCHW con forma dinamica `['dynamic', 3, 48, 'dynamic']`, es decir, altura fija de 48 pixeles y anchura variable, pensada para una sola linea de texto ya enderezada (la rotacion EXIF debe gestionarla quien llama).

Es relevante por su tamano minimo y su enfoque offline, pero conviene tratarlo con cautela: el propio autor lo marca como candidato experimental para evaluacion offline y advierte de que la precision en produccion y la latencia extremo a extremo no estan verificadas. La evaluacion publicada (346/370 coincidencias exactas) se hizo sobre etiquetas de plantilla reutilizadas del desarrollo, por lo que el error de transcripcion general sigue sin medirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR PP-OCRv5 (CNN + decodificacion CTC), exportado a ONNX |
| Parametros totales | no disponible (pesos ONNX de 2.210.416 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; altura fija de 48 px y anchura dinamica) |
| Tipos de cuantizacion | export QAT (cuantizacion consciente del entrenamiento); variante por defecto `qat` |
| Idiomas soportados | tailandes (lineas de texto); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`models/thai-line-ocr-qat.onnx`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de una sola linea basado en PP-OCRv5 (la familia de OCR de PaddlePaddle), en su variante movil para tailandes. Toma una imagen recortada de una linea, la procesa como tensor Float32 NCHW con altura fija de 48 pixeles y anchura variable, y produce el texto mediante decodificacion CTC voraz (greedy CTC). El resultado se exporta a ONNX para ejecutarse con ONNX Runtime en CPU.

El ajuste fino se realizo con cuantizacion consciente del entrenamiento (QAT), usando perdida CTC y destilacion en FP32, sobre 1024 lineas procedentes de cadenas sinteticas y etiquetas de plantilla. Los pesos y el vocabulario de caracteres derivan del modelo `PaddlePaddle/th_PP-OCRv5_mobile_rec` (Apache 2.0). El repositorio incluye un resumen de entrenamiento y los artefactos de inferencia, pero no los datos de entrenamiento ni el estado del optimizador. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto (OCR) en lineas individuales de tailandes ya recortadas.
- Decodificacion CTC voraz que devuelve la cadena de texto reconocida.
- Entrada de imagen Float32 NCHW con altura fija de 48 px y anchura dinamica.
- Ejecucion offline en CPU mediante ONNX Runtime con un hilo intra-op y uno inter-op.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues mas alla del tailandes.
- No dispone de modo de razonamiento (thinking), vision general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de documentos tailandeses: dado que el modelo lee una linea recortada, se integraria tras un detector de lineas para convertir facturas o formularios en texto editable. Es adecuado por su tamano minimo y su ejecucion en CPU.
- Procesamiento por lotes offline: al ser un ONNX de ~2,1 MB ejecutable con ONNX Runtime, encaja en pipelines que procesan grandes volumenes de imagenes sin GPU.
- Extraccion de texto en dispositivos con recursos limitados: su tamano permite desplegarlo en entornos con poca memoria o sin acelerador, siempre que se acepte su estado experimental.
- Preprocesado para busqueda o indexacion: convertir lineas de imagenes escaneadas en texto para alimentar un indice o un motor de busqueda interno.
- Etiquetado asistido con revision humana: usar el modelo para una primera transcripcion y validar manualmente, dado que el error de transcripcion general no esta medido.
- Prototipado y evaluacion de pipelines OCR: sirve como componente de referencia para comparar con otros reconocedores antes de comprometerse con una solucion en produccion.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Coincidencias exactas sobre etiquetas de plantilla | 346/370 | Etiquetas de plantilla; grupos de desarrollo reutilizados |
| Error de transcripcion general | no medido | El autor indica que sigue sin medirse |
| Precision en produccion | no verificada | Advertencia explicita del autor |
| Latencia extremo a extremo | no verificada | Advertencia explicita del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU con ONNX Runtime.
- GPU recomendadas: no se especifican; el runtime declarado es CPU con un hilo intra-op y uno inter-op.
- Cabe en GPU de consumo: el artefacto es de ~2,1 MB, por lo que cabria en cualquier GPU, aunque el autor no documenta despliegue en GPU.
- Opciones de despliegue: ONNX Runtime (CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor senala que la latencia extremo a extremo no esta verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Thai Line OCR (imsobluu) | no disponible (~2,1 MB ONNX) | Linea de imagen, altura 48 px, anchura dinamica | Apache 2.0 | Hugging Face, experimental |
| PaddlePaddle th_PP-OCRv5_mobile_rec | no disponible | Reconocedor PP-OCRv5 movil para tailandes | Apache 2.0 | Hugging Face (modelo base) |
| Otros reconocedores OCR tailandeses | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado en la informacion disponible es el modelo base `PaddlePaddle/th_PP-OCRv5_mobile_rec`, del que derivan los pesos y el vocabulario. No se dispone de datos de rendimiento de terceros para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Estado experimental: el autor lo describe como candidato para evaluacion offline, no para produccion.
- Precision no verificada: la evaluacion (346/370) usa etiquetas de plantilla y grupos de desarrollo reutilizados, por lo que el error de transcripcion general no esta medido.
- Latencia no verificada: no hay mediciones de latencia extremo a extremo.
- Alcance limitado: solo reconoce lineas individuales ya recortadas y enderezadas; la rotacion EXIF debe gestionarla el llamador.
- Idioma unico: solo tailandes; no se declaran otros idiomas.
- Sin datos de sesgo ni de alucinacion publicados: no disponibles.
- Datos de entrenamiento no incluidos en el repositorio, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero los materiales de terceros conservan sus propias licencias.
- El autor recomienda usar etiquetas independientes antes de tomar decisiones automatizadas.

## Enlaces

- Hugging Face: https://huggingface.co/imsobluu/thai-line-ocr
- Modelo base: https://huggingface.co/PaddlePaddle/th_PP-OCRv5_mobile_rec
- Repositorio GitHub del proyecto: https://github.com/imsobluu/thai-line-ocr
- Licencia: https://huggingface.co/imsobluu/thai-line-ocr/blob/main/LICENSE
