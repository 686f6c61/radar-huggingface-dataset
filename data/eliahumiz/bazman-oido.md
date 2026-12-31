# Eliahumiz/bazman-oido

## Resumen

Oído de Bazi es una versión cuantizada a 4 bits del modelo de reconocimiento automático de voz en español `nvidia/stt_es_fastconformer_hybrid_large_pc`, publicada por Eliahumiz el 30 de diciembre de 2026. Está pensada para ejecutarse íntegramente en el teléfono, de modo que el audio no abandona el dispositivo; el autor la describe como el modelo de voz que usa su aplicación Bazmán para dictado.

El punto de partida no es el modelo de NVIDIA directamente, sino la exportación a ONNX de solo la rama CTC realizada por `csukuangfj/sherpa-onnx-nemo-fast-conformer-ctc-es-1424`. Sobre esa exportación se aplicaron dos cambios: reducción de pesos a 4 bits mediante `MatMulNBits` de ONNX Runtime y recorte de la tabla de posiciones a unos 40 segundos de audio. El resultado es un modelo ONNX de reconocimiento de voz en español, orientado a inferencia local en dispositivos con recursos limitados.

Su relevancia es práctica: demuestra el flujo de cuantización de un modelo FastConformer de NVIDIA a int4 para despliegue en móvil mediante sherpa-onnx, con licencia CC BY 4.0. No obstante, el repositorio no publica métricas de calidad tras la cuantización, por lo que la evaluación debe hacerse por parte del usuario antes de llevarlo a producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido (rama CTC), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (tabla de posiciones recortada a unos 40 s de audio) |
| Tipos de cuantizacion | int4 (ONNX Runtime `MatMulNBits`) |
| Idiomas soportados | español (es) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `stt_es_fastconformer_hybrid_large_pc` de NVIDIA NeMo, un FastConformer híbrido con salidas CTC y de atención. Esta versión conserva únicamente la rama CTC, tal como aparece en la exportación de sherpa-onnx. Los pesos se comprimen a 4 bits con el operador `MatMulNBits` de ONNX Runtime y la tabla de posiciones se recorta a unos 40 segundos de audio, lo que acota la longitud máxima de entrada utilizable.

No hay información sobre el entrenamiento o ajuste posterior del modelo base: la model card indica que no incorpora ni se entrenó con datos de usuarios. Tampoco se publica número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones adicionales más allá de la cuantización y el recorte de posiciones.

## Capacidades

- Reconocimiento automático de voz (ASR) en español a partir de audio.
- Salida CTC (transcripción directa, sin decodificador autoregresivo adicional).
- Ejecución local en el dispositivo mediante ONNX Runtime; el flujo de "dictado" del autor no envía audio fuera del teléfono.
- Integración con el ecosistema sherpa-onnx para despliegue on-device.
- No se documentan capacidades de traducción, diálogo, diarización, timestamps ni detección de idioma.

## Casos de uso

- Dictado en aplicaciones móviles: el modelo transcribe voz a texto sin salir del dispositivo, lo que permite funciones de dictado privadas y sin conexión, escenario para el que fue creado.
- Asistentes personales sin conexión: al ser un modelo ONNX ejecutable en el teléfono, se puede integrar en asistentes que no requieren enviar audio a un servidor.
- Procesamiento de notas de voz con privacidad: transcripción de grabaciones personales (reuniones, ideas, recordatorios) de hasta unos 40 segundos por segmento, manteniendo los datos en el dispositivo.
- Aplicaciones de accesibilidad: subtitulado y entrada de texto por voz para usuarios que no pueden usar teclado.
- Formularios y captura de datos en campo sin cobertura: el modelo permite convertir respuestas habladas en texto en dispositivos móviles sin red.
- Prototipos de ASR en español con sherpa-onnx: sirve como punto de partida para validar pipelines de reconocimiento de voz en español con modelos de tamaño reducido antes de adoptar soluciones en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; el modelo está pensado para ejecutarse en el teléfono dentro de ONNX Runtime, por lo que el requisito principal es memoria disponible en el dispositivo.
- GPU recomendadas: no disponible; al ser un modelo on-device, no se especifica GPU de servidor.
- Compatibilidad con GPU de consumo: no se documenta. Su formato int4/ONNX sugiere despliegue en CPU y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (operador `MatMulNBits`) y sherpa-onnx, dado que la exportación de partida es de sherpa-onnx.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cuantización | Longitud de entrada | Licencia | Notas |
|---|---|---|---|---|---|
| Oído de Bazi (este modelo) | FastConformer, solo CTC | int4 | ~40 s | CC BY 4.0 | Versión modificada por Eliahumiz |
| nvidia/stt_es_fastconformer_hybrid_large_pc | FastConformer híbrido (CTC + atención) | no disponible | no disponible | no disponible en esta ficha | Modelo original de NVIDIA NeMo |
| csukuangfj/sherpa-onnx-nemo-fast-conformer-ctc-es-1424 | FastConformer, solo CTC | no disponible | no disponible | no disponible en esta ficha | Exportación ONNX de base para este modelo |

## Limitaciones y advertencias

- La cuantización a int4 puede degradar la precisión de la transcripción; no hay métricas (WER) publicadas para verificarlo.
- La tabla de posiciones recortada a unos 40 segundos limita la duración máxima de cada segmento de audio.
- Solo soporta español; no hay información sobre variantes dialectales ni detección de idioma.
- El modelo base proviene de NVIDIA NeMo y NVIDIA no avala esta versión modificada; el crédito debe atribuirse a NVIDIA NeMo, según indica el autor.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base.
- No hay información sobre sesgos, alucinaciones o comportamiento en audio ruidoso.
- Descargas y likes son 0 en el momento de la consulta: el modelo no tiene adopción ni validación pública.

## Enlaces

- Hugging Face: https://huggingface.co/Eliahumiz/bazman-oido
- Modelo original: https://huggingface.co/nvidia/stt_es_fastconformer_hybrid_large_pc
- Exportación ONNX de partida: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-fast-conformer-ctc-es-1424
