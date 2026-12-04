# Docglasses-AI/medtamil-v3-int8-mobile

## Resumen

MedTamil v3 int8 mobile es un paquete de cuatro modelos de traduccion automatica clinica ingles-tamil y tamil-ingles, exportados a ONNX con cuantizacion dinamica int8 para inferencia en CPU de telefonos y dispositivos de bajos recursos. Lo desarrolla Docglasses-AI y deriva de la familia IndicTrans2 de AI4Bharat (ai4bharat/indictrans2-en-indic-dist-200M y ai4bharat/indictrans2-indic-en-dist-200M), adaptada al dominio medico mediante ajuste fino. El problema que resuelve es la traduccion de material clinico entre ingles y tamil, incluyendo variantes coloquiales y romanizadas (Tanglish), sin necesidad de GPU.

Cada direccion de traduccion se ofrece en dos variantes: una "fast" con 3-4 capas de decodificador y una "quality" con 18 capas, lo que permite elegir entre latencia y calidad. El paquete completo ocupa 0.7 GB en el repositorio, con cada modelo int8 entre 115 MB y 228 MB. La licencia es MIT, lo que facilita su integracion en aplicaciones comerciales.

La relevancia actual reside en que lleva traduccion medica de calidad a dispositivos moviles sin conectividad ni acelerador hardware, un escenario comun en entornos sanitarios con recursos limitados donde el tamil es la lengua de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2), exportado a ONNX |
| Parametros totales | 200M (modelo base IndicTrans2-dist-200M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | fuentes truncadas a 250 piezas SentencePiece; salida maxima de 160 tokens; entrenado con frases de 30 palabras o menos |
| Tipos de cuantizacion | int8 dinamica (pesos int8 por canal, activaciones uint8, LayerNorm y softmax en fp32); se mencionan fp32 y fp16 como referencias |
| Idiomas soportados | en, ta (con registros formal, spoken, mixed/Tanglish y roman) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx) con SentencePiece y JSON de vocabulario |

Variantes incluidas:

| Carpeta | Direccion | Capas enc/dec | Tamano int8 (fp32) |
|---|---|---|---|
| en2ta-fast | Ingles → tamil | 18 / 3 | 115 MB (455 MB) |
| en2ta-quality | Ingles → tamil | 18 / 18 | 180 MB (707 MB) |
| ta2en-fast | Tamil → ingles | 18 / 4 | 168 MB (663 MB) |
| ta2en-quality | Tamil → ingles | 18 / 18 | 228 MB (899 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es IndicTrans2 en su variante distilled de 200M, un transformer encoder-decoder con atencion multi-cabeza estandar (8 cabezas, dimension 64 por cabeza segun las formas de los tensores cross_k/cross_v). La exportacion separa el encoder, que se ejecuta una vez por frase y produce las claves y valores de atencion cruzada, del decoder, que opera paso a paso con cache KV. El decoder arranca con el token 2, realimenta present_k/present_v y el token argmax hasta el token de fin de secuencia (2), con un limite de 2·len(src)+10 pasos.

La cuantizacion es dinamica mediante onnxruntime: pesos int8 por canal en todas las MatMul, tablas de embedding int8 y activaciones uint8, manteniendo LayerNorm y softmax en fp32. Los identificadores de origen siguen el esquema [eng_Latn, <mode>, tam_Taml] + ids SentencePiece + [</s>]; las fuentes tamil-ingles no llevan etiqueta de modo. El modo roman aplica una penalizacion de −1e4 a los logits de piezas objetivo con caracteres del bloque Devanagari, ya que IndicTrans2 representa el tamil internamente en Devanagari. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del corpus clinico de ajuste fino.

## Capacidades

- Traduccion ingles → tamil con cuatro registros seleccionables: formal (tamil escrito), spoken (tamil coloquial), mixed (Tanglish con terminos medicos en latin) y roman (Tanglish totalmente romanizado).
- Traduccion tamil → ingles aceptando los cuatro registros como entrada.
- Traduccion de terminologia clinica: el benchmark TICO-19 mide recuperacion de terminos del 47.7% al 97.6% segun variante y direccion.
- Inferencia en CPU pura, sin GPU, mediante onnxruntime-mobile en Android e iOS.
- Decodificacion greedy con cache KV, adecuada para ejecucion paso a paso en dispositivos.
- No se menciona soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Aplicacion movil de traduccion de instrucciones de medicacion: el modelo en2ta-fast (115 MB) cabe en el almacenamiento de un telefono y traduce frases como pautas de dosificacion a tamil coloquial o romanizado, util para personal sanitario que atiende a pacientes tamilohablantes.
- Traduccion de consentimientos informados: la variante en2ta-quality, con 18 capas de decodificador y mayor recuperacion de terminos (51.2% frente a 47.7%), es adecuada para documentos donde la precision terminologica importa mas que la latencia.
- Triaje en entornos sin conectividad: al no requerir red ni GPU, el paquete permite traducir notas clinicas en centros rurales o ambulancias donde no hay cobertura.
- Digitalizacion de historiales en Tanglish: la variante ta2en-quality acepta entradas romanizadas o mixtas y las convierte a ingles con chrF++ de 62.49 y BLEU de 37.95, facilitando la integracion en sistemas de historia clinica electronica.
- Asistencia a la entrevista clinica: traduccion bidireccional en tiempo real de preguntas y respuestas sintomas, aprovechando que las variantes fast tienen 3-4 capas de decodificador y un coste por paso aproximadamente 5 veces menor.
- Traduccion de material educativo para pacientes: folletos, prospectos e instrucciones de seguimiento pueden procesarse por lotes en servidor CPU con la variante quality, dado el ahorro de 2.1-2.4 veces frente a fp32.
- Integracion en aplicaciones de terceros: la licencia MIT y el formato ONNX plano permiten portar el runtime a Kotlin o Swift, reutilizando el encoder y decoder sin dependencias propietarias.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test TICO-19 (2.100 frases medicas traducidas por humanos):

| Modelo | chrF++ int8 (CPU) | chrF++ fp16 (GPU) | BLEU int8 | Recuperacion de terminos int8 |
|---|---|---|---|---|
| en2ta-fast | 54.71 | 54.74 | 17.00 | 47.7% |
| en2ta-quality | 54.88 | 55.35 | 17.05 | 51.2% |
| ta2en-fast | 59.19 | 59.34 | 33.61 | 91.1% |
| ta2en-quality | 62.49 | 62.58 | 37.95 | 97.6% |

Referencia: IndicTrans2-200M obtiene 54.66 (en→ta) y 62.42 (ta→en) en el mismo conjunto. La perdida por cuantizacion int8 es de 0.03 a 0.47 chrF++; en las primeras 200 frases, int8 y fp32 difieren como maximo 0.35 chrF++ y entre el 48% y el 63% de las salidas son identicas palabra por palabra.

Velocidad en CPU x86, batch 1, 4 hilos, solo tiempo de modelo, 200 frases:

| Modelo | fp32 ms/token | int8 ms/token | Aceleracion |
|---|---|---|---|
| en2ta-fast | 24.9 | 10.8 | 2.3x |
| ta2en-fast | 29.5 | 13.5 | 2.2x |
| en2ta-quality | 345.9 | 164.7 | 2.1x |
| ta2en-quality | 73.0 | 29.9 | 2.4x |

Las mediciones se tomaron con los 8 nucleos ocupados por otra tarea (carga media aproximada de 21), por lo que los tiempos absolutos son pesimistas; la latencia en telefono no se ha medido.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. El almacenamiento necesario va de 115 MB (en2ta-fast) a 228 MB (ta2en-quality).
- GPU: no requerida. Se menciona fp16 en GPU solo como referencia comparativa de calidad.
- Compatibilidad con GPU de consumo: irrelevante para este paquete, disenado para CPU movil.
- Despliegue: onnxruntime (incluida la variante mobile para Android/iOS); el runtime de referencia en Python es onnx_mt. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en servidor x86 con 4 hilos, 10.8-29.9 ms por token en las variantes fast y 29.9-164.7 ms por token en las quality. En telefono, sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ en→ta / ta→en (TICO-19) | Licencia | Despliegue |
|---|---|---|---|---|---|
| MedTamil v3 int8 mobile (en2ta-quality / ta2en-quality) | 200M | fuentes hasta 250 piezas; salida 160 tokens | 54.88 / 62.49 | MIT | ONNX CPU movil |
| IndicTrans2-200M (base) | 200M | mismo esquema IndicTrans2 | 54.66 / 62.42 | no disponible en la informacion | GPU/CPU, sin cuantizar |
| MedTamil v3 fast (en2ta-fast / ta2en-fast) | 200M | igual | 54.71 / 59.19 | MIT | ONNX CPU movil |

La comparativa con otros sistemas de traduccion medica (por ejemplo, modelos genericos de traduccion de mayor tamano) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: se recomienda mantener supervision humana en dosificacion, consentimiento y diagnostico.
- Ajustado con frases de 30 palabras o menos; las fuentes se truncan a 250 piezas y la salida a 160 tokens, lo que limita documentos largos.
- El verificador de seguridad de los repositorios principales de MedTamil (deteccion de discrepancias de numeros, negaciones y lateralidad) no esta incluido en este paquete.
- La latencia en telefono no se ha medido; las cifras de CPU proceden de un servidor x86 bajo carga alta.
- La recuperacion de terminos en en→ta es moderada (47.7-51.2%), inferior a la de ta→en (91.1-97.6%), lo que exige revision en textos donde un termino mal traducido cambia el significado clinico.
- La representacion interna del tamil en Devanagari obliga a portar la conversion Unicode y la detokenizacion al integrar en Kotlin o Swift; un error en ese paso degrada la salida.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas de sesgo en la informacion disponible.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Docglasses-AI/medtamil-v3-int8-mobile
- Checkpoints de precision completa: Docglasses-AI/medtamil-v3-en2ta-fast, Docglasses-AI/medtamil-v3-en2ta-quality, Docglasses-AI/medtamil-v3-ta2en-fast, Docglasses-AI/medtamil-v3-ta2en-quality (y variantes -draft para decodificacion especulativa)
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- Modelo base inverso: https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
- Benchmark TICO-19: no se proporciona enlace en la informacion disponible
- Paper de IndicTrans2: no se proporciona enlace en la informacion disponible
