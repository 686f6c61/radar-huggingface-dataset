# anguoyang/pp-ocrv5-mobile-rknn-rk3588

## Resumen

PP-OCRv5 mobile (det + rec) — RKNN for RK3588 es un paquete de conversion a formato RKNN de los modelos de deteccion y reconocimiento de texto de PP-OCRv5 mobile, la familia de OCR ligera de PaddleOCR (licencia Apache-2.0). Lo publica el usuario anguoyang en Hugging Face y esta orientado a la NPU del SoC Rockchip RK3588, muy habitual en placas SBC y dispositivos de borde.

El paquete contiene dos redes: un detector de cajas de texto con entrada estatica de 1x3x640x640 y un reconocedor con entrada estatica de 1x3x48x320 y 18.385 clases de salida, acompanados del diccionario de 18.383 caracteres. La conversion se realizo con rknn-toolkit2 2.3.2 en precision FP (sin cuantizacion) a partir del repack ONNX bukuroo/PPOCRv5-ONNX, derivado del proyecto upstream PaddleOCR.

Su relevancia es practica: permite ejecutar OCR en local sobre hardware Rockchip sin GPU ni servicios en la nube, con latencias de decenas a cientos de milisegundos medidas por el autor. La model card incluye advertencias explicitas sobre debilidades en importes decimales pequenos y sobre el recorte de cajas del detector, lo que resulta util para planificar despliegues reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes CNN de segmentacion/deteccion (det, estilo DBNet) y reconocimiento (rec, secuencia CRNN-like); no se detalla la topologia interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Solo FP (sin cuantizacion) en la conversion publicada; rknn-toolkit2 2.3.2 admite otras, pero no se han publicado en este repo |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | RKNN (`.rknn`), con diccionario en texto plano (`ppocrv5_dict.txt`) y `SHA256SUMS` |
| Entrada det | Estatica 1x3x640x640 |
| Entrada rec | Estatica 1x3x48x320 |
| Clases de salida rec | 18.385 |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El paquete no entrena modelos nuevos: es una conversion de los modelos PP-OCRv5 mobile de PaddleOCR a RKNN mediante rknn-toolkit2 2.3.2, partiendo del repack ONNX `bukuroo/PPOCRv5-ONNX`. Se trata de un pipeline clasico de OCR en dos etapas: un detector que localiza regiones de texto (cajas) sobre la imagen de entrada y un reconocedor que transcribe cada recorte en una secuencia de caracteres sobre un vocabulario de 18.383 entradas.

Ambas redes tienen formas de entrada fijas y estaticas (640x640 para deteccion y 48x320 para reconocimiento), lo que obliga a redimensionar las imagenes antes de la inferencia. El detector produce cajas que, segun la propia model card, estan reducidas por diseno (comportamiento tipico de los detectores basados en mapa de probabilidad), por lo que es necesario expandirlas (unclip, aproximadamente 1,9x sobre el rectangulo de area minima) antes de recortar para el reconocedor; de lo contrario se recortan caracteres y la precision cae.

No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento ni si hubo tecnicas de ajuste como RLHF o DPO; no aplica en un modelo de vision de este tipo. Tampoco se detalla si se aplico decodificacion especulativa u otras optimizaciones mas alla de la compilacion a RKNN.

## Capacidades

- Deteccion de regiones de texto en imagenes mediante el modelo det (entrada fija 640x640).
- Reconocimiento de texto en recortes mediante el modelo rec (entrada fija 48x320, 18.385 clases).
- Soporte de caracteres chinos y latinos basicos (idiomas zh y en) gracias al diccionario de 18.383 entradas.
- Ejecucion en la NPU del Rockchip RK3588 mediante el runtime RKNN.
- No dispone de tool calling, function calling ni capacidad de agentes: es un modelo de vision puro.
- No es un modelo de lenguaje: no genera texto libre ni razonamiento multi-paso.
- No se ha documentado soporte de thinking mode, audio ni vision general (solo OCR).

## Casos de uso

- Digitalizacion de carteles y rotulos comerciales: el modelo detecta y transcribe texto en imagenes de escaparates o senaletica. En la medicion del autor, un cartel de tienda de 900x500 con 3 cajas alcanzo un 91,3 % de precision por caracter en 203,1 ms de extremo a extremo, lo que lo hace adecuado para aplicaciones interactivas en dispositivos de borde.
- Lectura de recibos y tickets en puntos de venta o dispositivos empotrados: util para extraer lineas de producto, aunque la model card advierte que los importes decimales pequenos fallan con frecuencia (4 de 5 lineas de precio incorrectas y total no detectado en la prueba), por lo que conviene anadir un paso de verificacion o correccion.
- Kioscos y terminales de autoservicio con SoC RK3588: al ejecutarse en la NPU local sin depender de la nube, permite reconocer formularios, etiquetas o documentos en entornos con conectividad limitada o requisitos de privacidad.
- Automatizacion de inventario y logistica: lectura de etiquetas y codigos textuales en cadenas de montaje o almacenes, donde la latencia de decenas de milisegundos del detector permite procesar flujos de camara en tiempo casi real.
- Accesibilidad en dispositivos empotrados: transcripcion de texto impreso para usuarios con discapacidad visual en lectores portatiles basados en RK3588, combinando deteccion y reconocimiento en un unico pipeline local.
- Preprocesado documental en pipelines de extraccion de informacion: usar el OCR como primera etapa para alimentar un extractor posterior (reglas o un LLM) en la digitalizacion de documentos en chino e ingles, aprovechando el diccionario de 18.383 caracteres.
- Prototipado rapido en SBC: al estar ya compilado para RK3588, permite validar ideas de OCR en placas como Orange Pi 5 o Radxa Rock 5 sin tener que configurar la cadena de conversion ONNX a RKNN.

## Benchmarks y rendimiento

El autor publica mediciones independientes en RK3588 (3 sesiones, mediana):

| Imagen | Det | Extremo a extremo | Cajas | Precision por caracter |
|---|---|---|---|---|
| Cartel de tienda 900x500 | 89,5 ms | 203,1 ms | 3 | 91,3 % |
| Recibo 800x1000 | 69,4 ms | 458,7 ms | 11 | 63,2 % |

El protocolo y los datos por sesion estan en `measurements.json` del repositorio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- Hardware objetivo: NPU del Rockchip RK3588 (placas como Orange Pi 5, Radxa Rock 5, FriendlyElec NanoPi R6). No se ha documentado ejecucion en GPU ni en CPU.
- VRAM: no aplica; el modelo se ejecuta en la NPU del SoC y en memoria compartida del sistema. No se especifica el consumo de memoria en la informacion disponible.
- GPU recomendadas: no disponible (el artefacto es especifico de RKNN para RK3588).
- Cabe en hardware de consumo: si, en placas SBC con RK3588; no esta pensado para GPU de escritorio.
- Opciones de despliegue: runtime RKNN (rknn-toolkit-lite2 / libreria RKNN) sobre RK3588. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: segun las mediciones del autor, deteccion en 69,4-89,5 ms y pipeline completo en 203,1-458,7 ms por imagen en RK3588.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia cualitativa, el modelo es una conversion de PP-OCRv5 mobile (PaddleOCR, Apache-2.0) y comparte categoria con otros OCR ligeros como PP-OCRv4 mobile o los modelos de OCR de RapidOCR, pero no se han incluido cifras de parametros, contexto ni rendimiento de esas alternativas en la informacion disponible, por lo que no se ofrece tabla comparativa.

## Limitaciones y advertencias

- Debilidad documentada en importes decimales pequenos: en la prueba con un recibo, 4 de 5 lineas de precio salieron incorrectas y no se detecto el total; es imprescindible anadir verificacion en produccion para montos economicos.
- Las cajas del detector estan reducidas por diseno: hay que expandirlas (unclip, aproximadamente 1,9x sobre el rectangulo de area minima) antes de recortar para el reconocedor o la precision se desploma por caracteres cortados.
- La entrada del detector esta fijada a 640x640, por lo que las imagenes no cuadradas se estiran; esto forma parte de las condiciones medidas y puede afectar a la precision en imagenes muy alargadas.
- Idiomas limitados a chino e ingles; no se ha documentado soporte para otros idiomas ni para alfabetos no latinos.
- Conversion en FP sin cuantizacion: el rendimiento y el consumo de memoria pueden no ser optimos para despliegues con restricciones severas; no se han publicado variantes cuantizadas en este repositorio.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de los terminos; conviene revisar tambien la licencia del proyecto upstream PaddleOCR y del repack ONNX intermedio.
- Riesgo de alucinacion en OCR: el reconocedor puede producir caracteres plausibles pero incorrectos en texto borroso o de baja resolucion; no hay mecanismo de confianza documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB, lo que sugiere que los metadatos pueden no reflejar el contenido real; conviene verificar los archivos y el `SHA256SUMS` antes de usarlo.
- No se ha publicado informacion sobre sesgos del modelo ni sobre su comportamiento en dominios distintos de los probados (carteles y recibos).

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/pp-ocrv5-mobile-rknn-rk3588
- Repack ONNX de referencia: https://huggingface.co/bukuroo/PPOCRv5-ONNX
- PaddleOCR (upstream): https://github.com/PaddlePaddle/PaddleOCR
- Solicitudes de evaluacion e integracion del autor: https://forwarddeployedge.com/solutions/evaluation/
- No se han encontrado en la informacion disponible enlaces a papers, blogs, demos ni repositorios adicionales.
