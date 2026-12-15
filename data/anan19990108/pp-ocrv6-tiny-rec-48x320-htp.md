# anan19990108/pp-ocrv6-tiny-rec-48x320-htp

## Resumen

PP-OCRv6 Tiny Recognition 48×320 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto, empaquetado y adaptado por el usuario anan19990108 a partir del checkpoint original de PaddlePaddle. El modelo recibe un recorte de imagen de 48 × 320 píxeles que contiene una línea de texto y devuelve la transcripción mediante decodificación CTC, pensado para su integración en pipelines de OCR en dispositivos móviles y de borde.

El paquete destaca por ofrecer el mismo modelo en tres formatos de despliegue: ONNX FP32 para CPU, TFLite como referencia en coma flotante y un contexto QNN compilado específicamente para el HTP (Hexagon Tensor Processor) v73 del SoC Qualcomm QCS8550 en Android con QAIRT 2.47. Con tan solo 4,44 MB en ONNX y 2,54 MB en el binario QNN, está diseñado para inferencia de baja latencia en hardware muy limitado, con tiempos medidos de en torno a 6,7 ms por inferencia en placa Android.

Su relevancia radica en que permite ejecutar reconocimiento de texto en tiempo real en dispositivos sin GPU dedicada, con un consumo de memoria mínimo y una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto con decodificacion CTC (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 48 × 320 pixeles) |
| Tipos de cuantizacion | FP32 (build en coma flotante); no se documentan builds cuantizados |
| Idiomas soportados | no disponible (el diccionario de caracteres no se detalla en la informacion proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN (context_qnn.bin) |

## Arquitectura y entrenamiento

Se trata de un modelo de reconocimiento de texto por linea basado en una red neuronal con decodificacion CTC, que procesa un recorte de imagen de 48 × 320 pixeles y produce la secuencia de caracteres correspondiente. El preprocesado de imagen y la decodificacion CTC se ejecutan en el host, no dentro del grafo del modelo. La informacion proporcionada no detalla el numero de capas, el tipo de bloques (convolucionales o transformer) ni el esquema de atencion empleado.

El modelo deriva del checkpoint `inference.onnx` de PaddlePaddle/PP-OCRv6_tiny_rec_onnx (revision `2612ab37152ae0a677521bae4e1e3d4fb4cf7c30`), bajo licencia Apache-2.0. El autor del paquete no aporta datos sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si hubo ajuste fino, RLHF o destilacion. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de la compilacion del grafo para el HTP de Qualcomm mediante QAIRT 2.47.

## Capacidades

- Reconocimiento de texto en lineas recortadas de 48 × 320 pixeles, con decodificacion CTC en el host.
- Ejecucion en CPU mediante ONNX Runtime (build FP32 de 4,44 MB).
- Ejecucion en Android sobre el HTP v73 del QCS8550 mediante el contexto QNN compilado (2,54 MB).
- Ejecucion con TFLite en coma flotante, con delegado QNN para aceleracion en HTP.
- Salida de texto plano a partir de la imagen, usando el diccionario empaquetado en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.

## Casos de uso

- Digitalizacion de documentos en movil: el modelo reconoce lineas de texto recortadas de facturas, recibos o formularios en un telefono Android con SoC QCS8550, con latencias de ~6,7 ms por linea que permiten procesar paginas completas en tiempo real.
- Lectura de matricula o etiquetas en dispositivos de borde: al ejecutarse via QNN en el HTP con 2,54 MB de contexto, cabe en sistemas embebidos con memoria muy limitada para tareas de inspeccion industrial o logistica.
- Accesibilidad en aplicaciones Android: integrado en un lector de pantalla que recorta lineas de texto de la interfaz y las transcribe mediante TFLite con delegado QNN, aprovechando el bajo consumo del HTP.
- Pipelines de OCR por lotes en servidor CPU: la version ONNX FP32 se ejecuta con ONNX Runtime en CPU sin GPU, adecuada para procesar archivos escaneados en entornos sin acelerador.
- Extraccion de texto en formularios y tickets para posterior postprocesado: el modelo devuelve la transcripcion de cada linea y el sistema agrupa las lineas en campos estructurados.
- Prototipado e investigacion en OCR: el paquete incluye scripts de ejemplo (`examples/infer.py`), diccionario y ficheros de verificacion SHA256, lo que facilita reproducir y comparar resultados en experimentos academicos.
- Verificacion de calidad de impresion: en lineas de produccion, el modelo transcribe etiquetas impresas para comprobar que el texto coincide con el esperado, con latencias sub-10 ms en placa.

## Benchmarks y rendimiento

| Metrica | CPU reference | TFLite HTP | ONNX QNN EP | QNN native |
|---|---|---|---|---|
| Precision exacta (sensible a mayusculas) en 100 recortes de validacion | 50 % | 50 % | 51 % | 51 % |

| Metrica de latencia en placa Android | Session.Run (ONNX) | TFLite Invoke |
|---|---|---|
| p50 | 6,667 ms | 6,703 ms |
| p95 | 6,755 ms | 6,784 ms |

Las mediciones corresponden al build en coma flotante, tras 10 ejecuciones de calentamiento, y miden tiempos de red (sin contar preprocesado ni decodificacion CTC en el host). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa 4,44 MB en ONNX FP32 y 2,54 MB en contexto QNN, por lo que cabe en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no requiere GPU. La aceleracion documentada es el HTP v73 del Qualcomm QCS8550 (Android) mediante QNN y QAIRT 2.47.
- Cabe en cualquier GPU consumer y en CPU convencional; no se documentan requisitos de VRAM especificos.
- Opciones de despliegue: ONNX Runtime (CPU), TFLite con delegado QNN (HTP), QNN nativo (context_qnn.bin) y ejecucion en CPU de referencia.
- Latencia y throughput estimados: ~6,7 ms p50 y ~6,8 ms p95 por inferencia en placa Android QCS8550 con el build en coma flotante; el throughput no se documenta de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 Tiny Recognition 48×320 (este paquete) | no disponible | Entrada fija 48 × 320 px | 50-51 % de precision exacta en 100 recortes; ~6,7 ms p50 en QCS8550 | Apache-2.0 | Hugging Face, formatos ONNX, TFLite y QNN |
| PaddlePaddle/PP-OCRv6_tiny_rec_onnx (modelo base) | no disponible | Entrada fija 48 × 320 px | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, ONNX |
| Otros modelos OCR de linea (CRNN, SVTR, etc.) | no disponible | no disponible | no disponible | variable | variable |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- La precision exacta medida es del 50-51 % en 100 recortes de validacion, lo que indica una tasa de error muy elevada para produccion si no se combina con postprocesado o diccionarios de dominio.
- El modelo solo procesa lineas de 48 × 320 pixeles; no detecta texto ni segmenta lineas por si mismo, por lo que requiere un detector previo en el pipeline.
- El preprocesado de imagen y la decodificacion CTC se ejecutan en el host, no en el acelerador; el rendimiento extremo a extremo dependera de esa parte.
- El binario QNN esta compilado para un hardware concreto (QCS8550, HTP v73, QAIRT 2.47); no es portable a otros SoC sin recompilacion.
- No se documentan los idiomas soportados ni el diccionario de caracteres, lo que impide garantizar cobertura multilingue.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo OCR, los errores se manifiestan como transcripciones incorrectas.
- La licencia Apache-2.0 permite uso comercial, pero el paquete incluye ficheros de terceros (`THIRD_PARTY_LICENSES.txt`) cuyas condiciones deben revisarse.
- El repositorio aparece con tamano de 0,0 GB en los metadatos de Hugging Face y solo 84 descargas, lo que sugiere un uso muy limitado y poca validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/pp-ocrv6-tiny-rec-48x320-htp
- Repositorio de artefactos (ONNX, TFLite, QNN): https://huggingface.co/anan19990108/pp-ocrv6-tiny-rec-48x320-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_onnx
- Checkpoint original: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec_onnx/blob/2612ab37152ae0a677521bae4e1e3d4fb4cf7c30/inference.onnx
- README detallado con mediciones: https://huggingface.co/anan19990108/pp-ocrv6-tiny-rec-48x320-htp-onnx-tflite-qnn/blob/1a45fef3b5eaca3981afde6a7ee1ce16a5133706/README.md
