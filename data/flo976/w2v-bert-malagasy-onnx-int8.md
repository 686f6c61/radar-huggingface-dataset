# Flo976/w2v-bert-malagasy-onnx-int8

## Resumen

w2v-BERT Malagasy (versión int8 ONNX) es un modelo de reconocimiento automático del habla (ASR) para malgache, desarrollado por el usuario Flo976. Se trata de una cuantización dinámica a int8 en formato ONNX del modelo base `Flo976/w2v-bert-malagasy` (versión 3, diciembre de 2026), construido sobre la arquitectura Wav2Vec2-BERT (w2v-BERT 2.0) con cabeza CTC.

El objetivo es permitir inferencia en CPU sin depender de PyTorch: según el autor, consigue hasta 2,6 veces menos latencia en dos hilos de una CPU reciente con instrucciones VNNI, la mitad de memoria RAM (1,6 GB frente a 3,2 GB) y una cuarta parte del tamaño en disco (612 MB frente a 2,4 GB), sin pérdida significativa de precisión (WER de 11,42 % con KenLM en test frente a 11,46 % del modelo fp32 original).

Es relevante porque el malgache es un idioma de bajos recursos, con pocos modelos ASR públicos de calidad. Esta versión cuantizada facilita el despliegue en entornos sin GPU y con restricciones de memoria, e incluye soporte opcional de un modelo de lenguaje de 4-gramas (KenLM) para mejorar las transcripciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT (w2v-BERT 2.0) con cabeza CTC, exportada a ONNX (opset 17) y cuantizada a int8 |
| Parámetros totales | No disponible (el repo pesa 1,8 GB en total; el archivo `model.onnx` cuantizado indica 612 MB en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio; evaluado en locuciones de 2 a 8 s) |
| Tipos de cuantización | int8 (QInt8 dinámica per channel en nodos MatMul, Gemm y Conv) |
| Idiomas soportados | Malgache (código `mg`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.onnx`, con pesos int8) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Wav2Vec2-BERT (w2v-BERT 2.0) con una cabeza de clasificación CTC, orientada a reconocimiento de voz end-to-end. La versión aquí descrita es una exportación a ONNX del modelo original (precisión fp32 verificada con una diferencia máxima de 2e-5 en los logits frente a PyTorch) seguida de una cuantización dinámica a int8 con `onnxruntime.quantization.quantize_dynamic` en modo per channel sobre los nodos MatMul, Gemm y Conv. El autor probó también una variante per tensor y cuantización dinámica nativa de PyTorch; esta última perdió 0,74 puntos de WER de forma significativa, por lo que se descartó.

La versión 3 del modelo base (diciembre de 2026) también se entrenó con diez variedades regionales del malgache. No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento (número de tokens, composición, uso de RLHF o DPO). El modelo está acompañado por un KenLM de 4-gramas (`Flo976/malagasy-kenlm-4gram-v2`) utilizable en decodificación CTC mediante `pyctcdecode`.

## Capacidades

- Reconocimiento automático del habla en malgache con salida CTC y vocabulario de caracteres.
- Decodificación greedy o con modelo de lenguaje KenLM de 4-gramas para reducir errores.
- Inferencia en CPU sin dependencias de PyTorch, mediante `onnxruntime`.
- Procesamiento de audio a 16 kHz mono con `Wav2Vec2BertProcessor`.
- Evaluación publicada en locuciones cortas (2-8 s); también apto para clips más largos aunque sin métricas específicas publicadas para la versión int8.
- No soporta tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción offline en dispositivos sin GPU: el modelo cabe en 1,6 GB de RAM y 612 MB de disco, por lo que puede ejecutarse en portátiles o servidores modestos con `onnxruntime` en CPU.
- Procesamiento por lotes de archivos de audio malgaches en pipelines de datos: integrable con Python y `Wav2Vec2BertProcessor` para transcribir corpus de entrenamiento o archivos históricos.
- Sistemas de subtitulado para contenido en malgache en entornos con recursos limitados, usando decodificación con KenLM para mejorar la precisión (WER de 11,42 % en test).
- Aplicaciones de accesibilidad (dictado o lectura de voz) en malgache, aprovechando la reducción de latencia en CPUs con instrucciones VNNI (625 ms medianos en 2 hilos para una locución de 4,8 s).
- Servicio HTTP ligero de ASR desplegado en contenedores sin dependencias de CUDA ni PyTorch, reduciendo el tamaño de imagen frente a un despliegue con el modelo original.
- Investigación en ASR de bajos recursos: base reproducible para comparar cuantizaciones o combinaciones con KenLM en malgache.

## Benchmarks y rendimiento

Evaluación sobre 1.497 locuciones cortas (2-8 s) del conjunto de test y 1.496 de validación, normalizando referencias e hipótesis (minúsculas, sin acentos ni puntuación), con bootstrap emparejado al 95 % de confianza:

| Métrica | Test greedy | Test KenLM | Validación greedy | Validación KenLM |
|---|---|---|---|---|
| fp32 (original) | 12,17 % | 11,46 % | 11,96 % | 11,27 % |
| int8 ONNX (este) | 12,26 % | 11,42 % | 12,14 % | 11,31 % |
| Diferencia | +0,09 [−0,15; +0,34] | −0,04 [−0,29; +0,20] | +0,18 [−0,06; +0,44] | +0,04 [−0,18; +0,27] |

Ninguna diferencia es significativa.

Rendimiento medido en un Intel Core Ultra 7 265K (una locución de 4,8 s de media, `CUDA_VISIBLE_DEVICES=""`):

| | fp32 PyTorch | int8 ONNX |
|---|---|---|
| Latencia mediana, 2 hilos | 1.695 ms | 625 ms (2,7×) |
| Latencia mediana, 4 hilos | 1.133 ms | 487 ms (2,3×) |
| RAM pico | 3,2 GB | 1,6 GB |
| Tamaño en disco | 2,4 GB | 612 MB |

En una máquina de 2 vCPU de Hugging Face Space (`cpu-basic`), el modelo int8 tardó 3,0 s frente a 1,85 s del fp32 para una frase de 5 s (más lento).

## Requisitos de hardware

- RAM: 1,6 GB pico en CPU, según medición del autor.
- Disco: 612 MB para `model.onnx` (repo total 1,8 GB).
- GPU: no requiere GPU; la inferencia es con `CPUExecutionProvider` de `onnxruntime`.
- CPU recomendada: procesadores con instrucciones VNNI (p. ej. Intel Core Ultra 7 265K con AVX-VNNI), donde el modelo logra las mayores aceleraciones.
- CPU sin VNNI: puede ser más lento que el fp32 original (caso medido en 2 vCPU de un Space de Hugging Face).
- Ajuste de hilos: `opts.intra_op_num_threads` según los núcleos disponibles (2 o 4 hilos medidos).
- Opciones de despliegue: `onnxruntime` en Python, script `infer_int8.py` incluido, decodificación con `pyctcdecode` y KenLM; no apto para vLLM, TGI ni llama.cpp (es un modelo ASR, no un LLM).
- Throughput y latencias: ver tabla de rendimiento del apartado anterior.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Comentarios |
|---|---|---|---|---|---|
| Flo976/w2v-bert-malagasy-onnx-int8 (este) | w2v-BERT 2.0 + CTC | Malgache | CC-BY-4.0 | ONNX int8 | WER 11,42 % con KenLM en test |
| Flo976/w2v-bert-malagasy | w2v-BERT 2.0 + CTC | Malgache | CC-BY-4.0 | PyTorch fp32 | WER 11,46 % con KenLM; 2,4 GB en disco |
| Otros modelos ASR para malgache | No disponible | Malgache | No disponible | No disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- El idioma soportado es exclusivamente malgache (`mg`); no se ha validado para otros idiomas.
- Las métricas publicadas corresponden a locuciones cortas (2-8 s); los clips de más de 8 s y las diez variedades regionales no se han medido específicamente con esta versión int8.
- El rendimiento depende del hardware: en CPUs sin instrucciones VNNI (por ejemplo, 2 vCPU de cpu-basic) el modelo int8 puede ser más lento que el fp32 (3,0 s frente a 1,85 s en una frase de 5 s).
- El autor recomienda medir en el hardware objetivo antes de desplegar la versión int8.
- Es un modelo ASR con CTC: no incluye capacidades de diálogo, tool calling, visión ni razonamiento; el riesgo de alucinación se manifiesta como errores de transcripción (sustituciones, inserciones, omisiones), especialmente en audio ruidoso o con acentos regionales no evaluados.
- Licencia CC-BY-4.0: se permite uso comercial con atribución al autor original.
- Las etiquetas de decodificación con `pyctcdecode` requieren log-probabilidades (log-softmax de los logits), no los logits en bruto; el script `infer_int8.py` ya lo maneja.
- Versión 3 del modelo (diciembre de 2026): versiones anteriores pueden tener pesos y resultados distintos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Flo976/w2v-bert-malagasy-onnx-int8)
- [Modelo base fp32](https://huggingface.co/Flo976/w2v-bert-malagasy)
- [Modelo KenLM de 4-gramas](https://huggingface.co/Flo976/malagasy-kenlm-4gram-v2)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/Flo976/malagasy-asr-demo)
