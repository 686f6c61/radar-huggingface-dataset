# Docglasses-AI/medtamil-v3-int8-mobile

## Resumen

MedTamil v3 int8 mobile es un paquete de traduccion automatica clinica entre ingles y tamil, distribuido como exportaciones ONNX cuantizadas a int8 para inferencia en CPU de dispositivos moviles. Lo desarrolla Docglasses-AI y deriva de los modelos IndicTrans2 dist-200M de AI4Bharat (arquitectura transformer encoder-decoder de 200M de parametros), adaptados al dominio medico mediante ajuste fino y ampliados con cuatro registros de salida para el par ingles→tamil: formal, hablado, mixto (Tanglish con terminos medicos en alfabeto latino) y romanizado.

El paquete incluye cuatro variantes: `en2ta-fast` (18 capas de encoder, 3 de decoder, 115 MB en int8), `en2ta-quality` (18/18, 180 MB), `ta2en-fast` (18/4, 168 MB) y `ta2en-quality` (18/18, 228 MB). Su relevancia radica en que permite traduccion medica de calidad razonable (chrF++ 54,7–62,5 en el conjunto TICO-19) sin GPU, con un modelo de menos de 250 MB apto para onnxruntime-mobile en Android e iOS. La licencia es MIT y el repo ocupa 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2 dist-200M) |
| Parametros totales | 200M (modelo base IndicTrans2 dist-200M; el paquete contiene cuatro variantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; entrada truncada a 250 piezas SentencePiece y salida a 160 tokens |
| Tipos de cuantizacion | int8 dinamica (pesos int8 per-channel en MatMul, embeddings int8, activaciones uint8, LayerNorm y softmax en fp32) |
| Idiomas soportados | Ingles (en) y tamil (ta), con registros formal, hablado, Tanglish mixto y Tanglish romanizado |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx), SentencePiece (.SRC/.TGT), JSON de vocabulario y configuracion |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder clasico de IndicTrans2 dist-200M, con 18 capas de encoder y entre 3 y 18 capas de decoder segun la variante. El modelo base se entreno originalmente sobre datos paralelos indicios y ahora se ha ajustado al dominio clinico (MedTamil v3). La cuantizacion se aplica con cuantizacion dinamica de onnxruntime: pesos int8 por canal en todas las MatMul, tablas de embeddings en int8 y activaciones en uint8, manteniendo LayerNorm y softmax en fp32.

El flujo de inferencia separa encoder y decoder: el encoder se ejecuta una vez por frase y produce las claves y valores de atencion cruzada (`cross_k`, `cross_v`), mientras que el decoder ejecuta un paso greedy por token con cache KV (`past_k`/`past_v` → `present_k`/`present_v`). La identificacion de idioma y registro se hace mediante identificadores especiales en la fuente (`[eng_Latn, <mode>, tam_Taml]`), y el modo romanizado aplica una penalizacion de −1e4 a los logits de piezas objetivo con caracteres del bloque Devanagari. El tamil se representa internamente en Devanagari, por lo que el portado a movil requiere un desplazamiento fijo de bloque Unicode para unificar ambos alfabetos. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Traduccion automatica ingles→tamil y tamil→ingles en dominio clinico y medico.
- Cuatro registros de salida en ingles→tamil: formal (tamil escrito), hablado (tamil coloquial), mixto (Tanglish con terminos medicos en alfabeto latino) y romanizado (Tanglish completamente en alfabeto latino).
- Aceptacion de los cuatro registros como entrada en tamil→ingles.
- Inferencia en CPU sin GPU mediante onnxruntime y onnxruntime-mobile (Android/iOS).
- Decodificacion greedy con cache KV y control de longitud (maximo 2·len(src)+10 pasos).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de prospectos e instrucciones de medicamentos en apps de salud para pacientes tamiles: el modelo convierte frases como "Take this tablet twice a day after food" a tamil hablado o Tanglish con un modelo de 115 MB ejecutable en el telefono.
- Asistentes clinicos en zonas rurales de Tamil Nadu con conectividad limitada: la variante `en2ta-fast` permite traduccion local en CPU de frases cortas (hasta 30 palabras) sin depender de la nube.
- Traduccion inversa de notas clinicas escritas en Tanglish o tamil romanizado a ingles: `ta2en-quality` obtiene chrF++ 62,49 y 97,6 % de recuperacion de terminos en TICO-19, adecuado para normalizar registros informales.
- Comunicacion medico-paciente en consultas: el registro `spoken` produce tamil coloquial comprensible para el paciente, mientras que `formal` sirve para documentacion escrita.
- Localizacion de material educativo sanitario: traduccion por lotes de folletos y guias con el registro `formal` en servidores CPU, con un coste de 10,8–164,7 ms por token segun variante.
- Integracion en apps de triaje o formularios medicos: el pipeline ONNX (encoder una vez, decoder paso a paso) se puede portar a Kotlin/Swift y ejecutar en segundo plano en el dispositivo.
- Traduccion de consentimientos informados con revision humana: util como primera pasada para profesionales que validan dosis, negaciones y lateralidad (el paquete no incluye el verificador de seguridad de los repos principales).

## Benchmarks y rendimiento

Resultados en el conjunto de test TICO-19 (2.100 frases medicas traducidas por humanos):

| Modelo | chrF++ int8 (CPU) | chrF++ fp16 (GPU) | BLEU int8 | Recuperacion de terminos int8 |
|---|---|---|---|---|
| en2ta-fast | 54,71 | 54,74 | 17,00 | 47,7 % |
| en2ta-quality | 54,88 | 55,35 | 17,05 | 51,2 % |
| ta2en-fast | 59,19 | 59,34 | 33,61 | 91,1 % |
| ta2en-quality | 62,49 | 62,58 | 37,95 | 97,6 % |
| IndicTrans2-200M (referencia) | 54,66 (en→ta) / 62,42 (ta→en) | — | — | — |

La perdida por cuantizacion int8 es de 0,03 a 0,47 chrF++. En las primeras 200 frases, int8 y fp32 difieren como maximo en 0,35 chrF++, y entre el 48 % y el 63 % de las salidas int8 son identicas palabra por palabra a fp32.

Velocidad en CPU (batch 1, 4 hilos, CPU x86 de servidor, solo tiempo de modelo, 200 frases):

| Modelo | fp32 ms/token | int8 ms/token | Aceleracion |
|---|---|---|---|
| en2ta-fast | 24,9 | 10,8 | 2,3× |
| ta2en-fast | 29,5 | 13,5 | 2,2× |
| en2ta-quality | 345,9 | 164,7 | 2,1× |
| ta2en-quality | 73,0 | 29,9 | 2,4× |

Las mediciones se tomaron con carga alta en el servidor (load average ≈ 21); los ratios de aceleracion son fiables, pero los tiempos absolutos son pesimistas y ruidosos. La latencia en telefono no se ha medido.

## Requisitos de hardware

- Almacenamiento: 115 MB (`en2ta-fast`), 180 MB (`en2ta-quality`), 168 MB (`ta2en-fast`) y 228 MB (`ta2en-quality`) en int8; el repo completo ocupa 0,7 GB.
- VRAM: no requiere GPU; la inferencia es en CPU con onnxruntime.
- GPU recomendadas: no aplica para esta distribucion int8; las versiones fp16 se evaluaron en GPU pero no se especifica el modelo.
- Cabe en cualquier telefono Android/iOS moderno con onnxruntime-mobile; tambien en CPUs x86 de servidor para traduccion por lotes.
- Opciones de despliegue: onnxruntime (Python de referencia con `runtime/onnx_mt.py`) y onnxruntime-mobile; no hay soporte directo de vLLM, llama.cpp, Ollama ni TGI por ser un modelo de traduccion ONNX, no un LLM.
- Latencia y throughput: en CPU x86 de servidor, 10,8–164,7 ms por token en int8 segun variante; latencia en movil no medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ en→ta / ta→en (TICO-19) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedTamil v3 int8 mobile (este) | 200M (base IndicTrans2 dist-200M) | Entrada 250 piezas, salida 160 tokens | 54,71–54,88 / 59,19–62,49 | MIT | Hugging Face, ONNX int8 |
| IndicTrans2-200M (ai4bharat) | 200M | No disponible | 54,66 / 62,42 | MIT | Hugging Face, pesos PyTorch |
| MedTamil v3 full-precision (`medtamil-v3-{en2ta,ta2en}-{fast,quality}`) | 200M | Igual que este | No disponible en esta ficha | MIT | Repos principales de Docglasses-AI |
| IndicTrans2-1B (ai4bharat) | 1B | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: se requiere supervision humana para dosis, consentimiento y diagnostico.
- Ajustado con frases de 30 palabras o menos; las fuentes se truncan a 250 piezas y la salida a 160 tokens.
- El verificador de seguridad de los repos principales (desajustes de numeros, negaciones y lateralidad) no esta incluido en este paquete.
- La latencia real en telefono no se ha medido; los tiempos de CPU publicados son pesimistas por la carga del servidor.
- El modo romanizado aplica una penalizacion heuristica de −1e4 sobre piezas con caracteres Devanagari; puede degradar la naturalidad en casos limite.
- Riesgo de alucinacion en terminos medicos poco frecuentes y en frases largas; la recuperacion de terminos en en→ta es del 47,7–51,2 %.
- Solo soporta ingles y tamil; no cubre otros idiomas indios.
- El portado a movil exige reimplementar normalizacion de texto (IndicProcessor), unificacion de alfabetos tamil↔Devanagari y detokenizacion en Kotlin/Swift.
- Licencia MIT: permite uso comercial, pero el modelo base IndicTrans2 debe verificarse en su propia licencia para condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Docglasses-AI/medtamil-v3-int8-mobile
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- Modelo base inverso: https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
- Repos de precision completa mencionados: `medtamil-v3-en2ta-fast`, `medtamil-v3-en2ta-quality`, `medtamil-v3-ta2en-fast`, `medtamil-v3-ta2en-quality` (en el perfil de Docglasses-AI en Hugging Face; URL no proporcionada)
- No se han proporcionado enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
