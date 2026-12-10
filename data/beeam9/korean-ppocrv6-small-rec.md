# Beeam9/korean-ppocrv6-small-rec

## Resumen

`korean-ppocrv6-small-rec` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto coreano, desarrollado por el usuario Beeam9 como un ajuste fino del reconocedor oficial `PaddlePaddle/PP-OCRv6_small_rec`. Su propósito es leer líneas de texto coreano ya recortadas (crops) y transcribirlas, cubriendo las 11.172 sílabas del hangul moderno junto con caracteres latinos, dígitos y puntuación. Resuelve un hueco concreto: los checkpoints oficiales de PP-OCRv6 no incluyen pesos para hangul, y el ajuste fino ingenuo sobre coreano impreso provoca un olvido severo de los caracteres no coreanos.

El modelo emplea una arquitectura de reconocimiento de PaddleOCR basada en el backbone `PPLCNetV4-small` combinado con el módulo `lightsvtr`, con decodificación CTC. Se distribuye como un ONNX de 17,80 MB (opset 17) que se ejecuta en CPU mediante ONNX Runtime, con latencias declaradas de 11,21 ms en p50 y 39,35 ms en p95 por línea. Está pensado para integrarse en pipelines de OCR de dos etapas (detección de líneas más reconocimiento) en entornos sin GPU.

Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache 2.0 y una receta de entrenamiento anti-olvido que preserva el rendimiento en símbolos y texto latino. El autor reporta una concordancia exacta del 100% entre la inferencia en Paddle y en ONNX sobre 880 líneas de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaddleOCR rec: backbone `PPLCNetV4-small` + `lightsvtr`, decodificacion CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de imagen a texto, no generativo) |
| Tipos de cuantizacion | FP32 (ONNX opset 17); no se documentan otras variantes |
| Idiomas soportados | coreano (hangul moderno completo) e ingles, mas digitos y puntuacion |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), pesos Paddle (`inference.pdiparams`, 17,80 MB) |

## Arquitectura y entrenamiento

El modelo parte del reconocedor `PP-OCRv6_small_rec` de PaddleOCR, con backbone `PPLCNetV4-small` y el modulo `lightsvtr`, y sustituye la cabeza de clasificacion para adaptarla a un diccionario de 11.946 caracteres (`ppocrv5_korean_dict.txt`) que cubre las 11.172 silabas del hangul moderno, ingles, digitos y puntuacion. La decodificacion es CTC. El autor exporto los pesos a ONNX y verifico una concordancia exacta del 100% (500/500 y 880/880) entre Paddle Inference y ONNX Runtime.

El entrenamiento se organizo en etapas controladas sobre un conjunto de validacion bloqueado de 9.109 lineas. Primero se trasplanto la cabeza del modelo (etapa 0, sin exposiciones), despues se entreno solo con datos de AI-Hub (etapa 1, 500k exposiciones), lo que provoco un olvido severo de simbolos (error del 33,42%). La etapa 2 introdujo una mezcla `B'` con un 15% de datos sinteticos (10% frases de Wikipedia coreana y 5% plantillas de texto mixto), reduciendo el CER macro de validacion a 1,142% y eliminando el olvido de simbolos (0,000%). La version final v1.0 escala a 1,5 millones de exposiciones (pool de 100.000 imagenes por 15 epocas, mejor checkpoint en 1.400.000), con BatchNorm congelado, un calentamiento de cabeza de 50k pasos y decaimiento coseno, alcanzando un CER macro del 1,014%.

## Capacidades

- Reconocimiento de texto coreano en lineas recortadas, cubriendo las 11.172 silabas del hangul moderno con un 98,6% de acierto en silabas comunes y un 93,4% en raras.
- Transcripcion de texto latino, digitos y puntuacion mezclados con coreano.
- Salida de transcripcion exacta preservando espacios, signos de puntuacion y puntos de codigo Unicode.
- Inferencia en CPU via ONNX Runtime, sin necesidad de GPU.
- Integracion en pipelines de OCR de dos etapas (deteccion de lineas mas reconocimiento).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de imagen a texto, no generativo.
- No dispone de modo de razonamiento, vision general ni audio.

## Casos de uso

- Digitalizacion de documentos coreanos: el modelo transcribe lineas de contratos, formularios o facturas escaneadas una vez detectadas las lineas, con un CER del 1,014% en validacion, lo que reduce la correccion manual en entornos de archivo.
- Procesamiento de recibos y tickets: el autor valido explicitamente sobre 256 lineas de recibos, un escenario donde la mezcla de digitos, simbolos de moneda y hangul exige el control anti-olvido que incorpora el modelo.
- Extraccion de datos de facturas para contabilidad: al preservar espacios y puntuacion de forma estricta, la salida puede alimentar parsers posteriores que dependan de la posicion de comas y puntos decimales.
- OCR en dispositivos sin GPU: con 17,80 MB y latencias de 11,21 ms p50 en CPU, encaja en servidores modestos, contenedores o equipos de escritorio donde no hay acelerador disponible.
- Pipelines de moderacion o indexacion de contenido: permite extraer texto de capturas o imagenes coreanas para busqueda y clasificacion posterior, ejecutandose en lote sobre CPU.
- Digitalizacion de patrimonio cultural y prensa historica: la cobertura completa de hangul moderno y la preservacion de Unicode facilitan la transcripcion de textos impresos coreanos para corpus y archivos digitales.
- Automatizacion de entrada de datos en back-office: integrado tras un detector de lineas, transcribe lotes de imagenes y devuelve texto listo para validacion humana, con un throughput adecuado en CPU.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| CER macro de validacion (v1.0) | 1,014% |
| CER en las 11.172 silabas (D3) | 4,00% (98,6% comunes / 93,4% raras) |
| Error en simbolos (D6) | 0,000% |
| Concordancia Paddle-ONNX (exacta) | 880/880 (100%) |
| Latencia CPU p50 por linea | 11,21 ms |
| Latencia CPU p95 por linea | 39,35 ms |

Comparativa de etapas de entrenamiento reportada por el autor:

| Etapa | Receta | CER macro | CER D3 silabas | Error D6 simbolos |
|---|---|---|---|---|
| Ref | `PP-OCRv5_mobile_rec` coreano oficial | 3,625% | 73,75% | 0,720% |
| 1 | 500k exposiciones, solo AI-Hub | 2,160% | 59,45% | 33,42% |
| 2 | 500k exposiciones, mezcla `B'` 15% | 1,142% | 61,05% | 0,000% |
| 3 | 1,5M exposiciones, mezcla `B'` 15% | 1,014% | 4,00% | 0,000% |

Las mediciones de latencia se realizaron en Linux sobre AMD Ryzen 7 7800X3D, ONNX Runtime 1.23.2 CPU, FP32, lote de 1 y dos hilos internos, sobre 160 lineas tras 12 calentamientos; no incluyen preprocesado de imagen, deteccion de lineas ni decodificacion CTC.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecucion en CPU con ONNX Runtime en FP32. El fichero ONNX ocupa 17,80 MB.
- GPU recomendadas: no se documentan; el modelo no requiere GPU. Cualquier GPU compatible con ONNX Runtime CUDA podria acelerar la inferencia, pero no hay datos publicados al respecto.
- Cabe en cualquier equipo consumer: el requisito dominante es la CPU, no la memoria de video.
- Opciones de despliegue: ONNX Runtime (CPU), Paddle Inference (pesos `inference.pdiparams`) y el script `recognize_onnx.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 11,21 ms p50 y 39,35 ms p95 por linea en el hardware de referencia con dos hilos; el throughput escala con el numero de hilos y el tamano de lote, aunque no se publican cifras agregadas.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | CER reportado | Licencia | Notas |
|---|---|---|---|---|---|
| `Beeam9/korean-ppocrv6-small-rec` | 17,80 MB (ONNX) | coreano, ingles | 1,014% macro | Apache 2.0 | Objeto de esta ficha |
| `Beeam9/korean-ppocrv6-tiny-rec` | 6,05 MB | coreano, ingles | 1,918% macro | Apache 2.0 (segun repositorio hermano) | Version ultraligera; 3,91 ms p50 frente a 14,28 ms del reconocedor oficial movil |
| `PP-OCRv5_mobile_rec` coreano oficial | 13,34 MB | coreano | 3,625% macro | Apache 2.0 | Referencia sin ajuste adicional; cobertura de silabas muy inferior (73,75% CER) |
| `PaddlePaddle/PP-OCRv6_small_rec` | no disponible | sin hangul | no disponible | Apache 2.0 | Modelo base; no incluye pesos coreanos |

## Limitaciones y advertencias

- Solo procesa lineas ya recortadas; requiere un detector de lineas previo y no realiza deteccion ni segmentacion por si mismo.
- El alcance linguistico se limita a coreano e ingles; no cubre otros alfabetos ni escrituras mixtas fuera de esos idiomas.
- El CER del 1,014% es una media macro sobre un conjunto de validacion propio; el rendimiento puede degradarse en dominios no representados (manuscrito, baja resolucion, ruido extremo).
- Aunque el error en simbolos es del 0,000% en validacion, persisten riesgos de confusion en caracteres visualmente similares y en silabas raras (93,4% de acierto en raras).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el diccionario de caracteres deben revisarse por si arrastran condiciones adicionales.
- El repositorio tiene un tamano declarado de 0.0 GB y 14 descargas, con muy poca validacion externa; conviene verificar el SHA-256 publicado (`f9b60ad72d5f547fabeaeaeb41cee0cc33a968b86cbf4e85573e0076ca498a69`) antes de desplegar en produccion.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), que no aplican a un modelo de OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beeam9/korean-ppocrv6-small-rec
- Modelo hermano ultraligero: https://huggingface.co/Beeam9/korean-ppocrv6-tiny-rec
- Repositorio GitHub: https://github.com/bumguhan99-netizen/korean-ppocrv6-rec
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
