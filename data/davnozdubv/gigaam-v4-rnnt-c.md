# davnozdubv/gigaam-v4-rnnt-c

## Resumen

GigaAM v4 RNN-T C es una exportación de los pesos del modelo de reconocimiento automático del habla (ASR) GigaAM v4 en su variante end-to-end RNN-T, empaquetados en el formato propietario `gigaam_v4.gamc` del motor en C `native/gigaam` del proyecto LLM-dict. El modelo original lo desarrolla el equipo de Salute Developers (Sber) y esta versión la publica el usuario davnozdubv como contribución al ecosistema LLM-dict. El objetivo es ejecutar ASR en ruso con puntuación, mayúsculas y números sin depender de ONNX Runtime, reduciendo drásticamente el consumo de memoria mediante `mmap`.

La relevancia de esta ficha radica en que demuestra una ruta de despliegue ligera para modelos ASR rusos en entornos con memoria limitada: los pesos se mapean directamente en memoria y el motor solo reserva unos 24 MB de buffers de trabajo por frase. El repositorio ocupa 0,3 GB y los pesos están cuantizados a int8.

La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa: la model card solo documenta el proceso de exportación y una verificación cualitativa de 14 frases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder + decoder + joint) end-to-end, según nomenclatura de los ficheros ONNX de origen; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (pesos uint8 con punto cero desplazados a int8 sin pérdida) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | `gigaam_v4.gamc` (formato propietario del motor C de LLM-dict); origen ONNX int8 |

## Arquitectura y entrenamiento

Se trata de un modelo ASR end-to-end basado en RNN-T, compuesto por encoder, decoder y joint, tal como reflejan los ficheros de origen `v4_rnnt_encoder.int8.onnx`, `v4_rnnt_e2e_decoder.int8.onnx` y `v4_rnnt_e2e_joint.int8.onnx`. El modelo produce transcripciones en ruso con puntuación, mayúsculas y números. No se dispone de información sobre el número de capas, dimensión de los estados ocultos, tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

La innovación destacable de esta publicación no está en el modelo sino en el empaquetado: el script `tools/gigaam_export.py` convierte los pesos uint8 con punto cero del export ONNX a int8 mediante un desplazamiento de 128 sin pérdida, y el motor C los carga con `mmap` en lugar de copiarlos al heap. El vocabulario `v4_rnnt_e2e_vocab.txt` y el `config.json` se toman sin cambios del export de istupakov. La verificación publicada indica que la salida del encoder difiere de ONNX Runtime dentro del margen de cuantización de activaciones (coseno 0,9986) y que los tokens coinciden en 14 de 14 frases.

## Capacidades

- Reconocimiento automático del habla en ruso con puntuación, mayúsculas y números (variante e2e).
- Transcripción de audio a texto mediante el motor C `native/gigaam` de LLM-dict, sin ONNX Runtime.
- Carga de pesos por `mmap`, con páginas descartables por el sistema en caso de presión de memoria.
- Uso de buffers de trabajo de aproximadamente 24 MB por frase.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo ASR puro.
- Multilingüe: no, solo ruso.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo genera texto con puntuación y mayúsculas directamente, lo que reduce el postprocesado necesario en actas automáticas.
- Subtitulado y accesibilidad: integrado en un pipeline de audio a texto para generar subtítulos en ruso con números y puntuación correctos.
- Dictado por voz en aplicaciones de escritorio: el motor C con `mmap` y ~24 MB de buffers permite incrustar ASR en clientes ligeros sin arrastrar ONNX Runtime.
- Servicios de atención al cliente con grabaciones: transcripción por lotes de llamadas en ruso para análisis de calidad o búsqueda sobre el contenido.
- Despliegue en dispositivos con memoria limitada: el mapeo de pesos evita copias al heap y permite ejecutar el modelo en máquinas donde ONNX Runtime consumiría cientos de MB adicionales.
- Investigación y evaluación de ASR ruso: al ser una exportación sin reentrenamiento, sirve como referencia reproducible para comparar motores de inferencia (ONNX Runtime frente al motor C).

## Benchmarks y rendimiento

La model card incluye una verificación propia sobre 14 frases (73,7 s de audio) en Apple M2 Pro con 8 hilos:

| Métrica | ONNX Runtime | Motor C |
|---|---|---|
| Memoria tras carga | +425 MB | +1 MB |
| Tiempo de reconocimiento | 1,19 s | 0,96 s |
| Tokens | — | coinciden en 14 de 14 |

Además, la salida del encoder presenta un coseno de 0,9986 frente a ONNX Runtime. No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 0,3 GB; con `mmap` el motor C añade ~1 MB tras la carga y ~24 MB de buffers de trabajo por frase, según la verificación del autor.
- GPU recomendadas: no disponible; la verificación se realizó en CPU (Apple M2 Pro, 8 hilos).
- Cabe en GPU consumer: no disponible; no se documenta ejecución en GPU.
- Opciones de despliegue: motor C `native/gigaam` de LLM-dict (principal); ONNX Runtime con el export `istupakov/gigaam-v4-onnx` como alternativa.
- Latencia y throughput: 0,96 s para 73,7 s de audio en M2 Pro con 8 hilos (factor de tiempo real aproximado de 0,013), según la verificación del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davnozdubv/gigaam-v4-rnnt-c | RNN-T ASR | ru | int8 | MIT | Hugging Face (0 descargas) |
| istupakov/gigaam-v4-onnx | RNN-T ASR (ONNX) | ru | int8 | MIT | Hugging Face |
| GigaAM v4 (original, Salute Developers) | RNN-T ASR | ru | no disponible | MIT | GitHub |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks para comparar con otros modelos ASR rusos.

## Limitaciones y advertencias

- Solo soporta ruso; no hay capacidades multilingües documentadas.
- Es un modelo ASR puro: no realiza generación de texto, razonamiento ni tool calling.
- El formato `gigaam_v4.gamc` es propietario del motor C de LLM-dict; no es portable a otros runtimes sin reconversión.
- No se han publicado métricas de calidad (WER) ni detalles de entrenamiento, por lo que no es posible evaluar sesgos o robustez con datos objetivos.
- La verificación publicada se basa en 14 frases, una muestra pequeña; el rendimiento en dominios acústicos diversos no está documentado.
- Licencia MIT: permite uso comercial, pero conviene revisar el texto de `LICENSE` del repositorio.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero un ASR puede producir transcripciones incorrectas en audio ruidoso o con acentos no cubiertos por el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/davnozdubv/gigaam-v4-rnnt-c
- Modelo base ONNX: https://huggingface.co/istupakov/gigaam-v4-onnx
- GigaAM (Salute Developers): https://github.com/salute-developers/GigaAM
- LLM-dict: https://github.com/davnozdu/LLM-dict
- Script de exportación: https://github.com/davnozdu/LLM-dict/blob/main/tools/gigaam_export.py
