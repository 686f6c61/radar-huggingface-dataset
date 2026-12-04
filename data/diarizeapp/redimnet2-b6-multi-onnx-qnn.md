# diarizeapp/redimnet2-b6-multi-onnx-qnn

## Resumen

ReDimNet2-B6-Multilingual-Fbank en formato QNN es una compilación precompilada del modelo de diarización y verificación de hablante PalabraAI/redimnet2 (variante b6-multi), empaquetada por diarizeapp para ejecutarse íntegramente sobre la NPU Hexagon HTP de los SoC Qualcomm Snapdragon X Elite. El modelo no genera texto: es un extractor de embeddings de hablante que convierte una ventana de 3 segundos de audio en un vector de 192 dimensiones L2-normalizado, que después se usa para tareas de diarización (quién habla cuándo) y verificación de hablante (si dos fragmentos pertenecen a la misma persona).

La relevancia de esta ficha no está en el modelo base, sino en el artefacto de despliegue: es una build 100% offload a NPU (`other_nodes=0`, sin nodos de fallback en CPU) con paridad numérica prácticamente perfecta frente a la referencia FP32 (coseno medio y mínimo de 0,99999) y una latencia p50 medida de 188,3 ms, unas 3,0 veces más rápida que la misma inferencia en CPU con SIMD (561,1 ms). Para aplicaciones de diarización en tiempo real sobre portátiles con Snapdragon X Elite, esto permite procesar ventanas de 3 s con margen holgado dentro del presupuesto de tiempo real.

El repositorio es pequeño (0,1 GB) y contiene únicamente el wrapper ONNX y el binario de contexto HTP, no los pesos originales en formato entrenable. La licencia es MIT y el pipeline declarado en Hugging Face es audio-to-audio. No se publican idiomas soportados de forma explícita, aunque el nombre de la variante ("multi", "multilingual") sugiere cobertura multilingüe en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (variante b6-multi), red neuronal para embeddings de hablante; compilada como grafo ONNX con contexto QNN para Hexagon HTP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 3,00 s @ 100 fps (300 frames) |
| Tipos de cuantizacion | no disponible (build QNN precompilada; el binario HTP es de 67,70 MB / 70.987.776 bytes) |
| Idiomas soportados | no disponible (la variante se denomina "multi"/"multilingual" en el modelo base) |
| Licencia | MIT |
| Formato de pesos | ONNX wrapper (`redimnet2_b6_multi_lm_fbank_qnn_ctx.onnx`) + binario de contexto QNN (`redimnet2_b6_multi_lm_fbank_qnn_ctx_qnn.bin`) |

Especificaciones de interfaz y hardware:

| Parametro | Valor |
|---|---|
| Entrada | `feats` `[1, 1, 72, 300]` float32 (espectrograma log-mel de 72 canales, ventana de 3,00 s a 100 fps) |
| Salida | `embedding` `[1, 192]` float32, L2-normalizado |
| Plataforma objetivo | Qualcomm Snapdragon X Elite, Hexagon HTP v73, SoC model 60 |
| Offload a NPU | 100% (`other_nodes=0`, 0 nodos en CPU) |
| Latencia medida | 188,3 ms p50 / 188,7 ms p95 en NPU; 561,1 ms en CPU SIMD (3,0x) |
| Paridad numérica | coseno 0,99999 medio / 0,99999 mínimo frente a FP32 de referencia |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es ReDimNet2, una familia de redes para representación de hablante (speaker embedding) del proyecto PalabraAI, de la que esta ficha solo documenta la variante b6-multi en su forma compilada. La arquitectura interna concreta (número de bloques, canales, mecanismo de agregación temporal) no se detalla en la información disponible; lo que sí se especifica es el contrato de E/S: entrada de espectrograma log-mel de 72 canales sobre 300 frames (3 s a 100 fps) y salida de embedding de 192 dimensiones L2-normalizado, formato habitual en sistemas de verificación de hablante basados en embeddings (estilo x-vector/ECAPA) donde la comparación se hace por similitud coseno.

El artefacto publicado no contiene información sobre el dataset de entrenamiento, número de tokens o composición de datos, ni sobre si hubo fine-tuning con RLHF/DPO (no aplicable en un modelo de embeddings de audio). La innovación técnica destacable es de despliegue: la compilación QNN con `EPContext` genera un binario de contexto HTP que ejecuta el grafo completo en la NPU, sin particionado a CPU, y el autor reporta paridad de coseno de 0,99999 frente a la referencia FP32, lo que indica que la cuantización/compilación para HTP preserva prácticamente la geometría del espacio de embeddings.

## Capacidades

- Extracción de embeddings de hablante: convierte una ventana de 3 s de audio en un vector de 192 dimensiones L2-normalizado.
- Verificación de hablante: comparación por similitud coseno entre embeddings para decidir si dos fragmentos son de la misma persona.
- Diarización de hablantes: clustering de embeddings a lo largo de una grabación para segmentar quién habla cuándo.
- Procesamiento multilingüe: la variante se denomina "multi"/"multilingual" en el modelo base, aunque la lista de idiomas no está publicada.
- Inferencia 100% en NPU: ejecución completa en Hexagon HTP sin nodos de fallback en CPU.
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo: es un modelo de representación, no un LLM.

## Casos de uso

- Diarización en tiempo real en portátiles Snapdragon X Elite: con 188,3 ms p50 por ventana de 3 s, el modelo consume aproximadamente el 6% del presupuesto temporal de una ventana, lo que permite solapar extracción de embeddings con captura de audio continua y hacer clustering incremental sin acumular retraso.
- Transcripción con etiquetado de hablante: integrado en un pipeline ASR, cada segmento de 3 s se convierte en un embedding que se asigna al hablante más cercano por coseno, produciendo transcripciones tipo "hablante 1 / hablante 2" para reuniones y entrevistas.
- Verificación biométrica de voz en local: enrolamiento con unos pocos embeddings de referencia y verificación por umbral de coseno, ejecutada íntegramente en la NPU del dispositivo sin enviar audio a la nube, lo que reduce exposición de datos personales.
- Reuniones y actas automáticas: segmentación de participantes en grabaciones de videoconferencia para atribuir intervenciones, con la ventaja de que el cómputo se hace en el propio portátil y no requiere GPU dedicada.
- Control de calidad de audio y datasets: detección de fragmentos con múltiples hablantes solapados o de inconsistencias de identidad en corpus de voz, usando la distancia coseno entre embeddings como señal de alarma antes de entrenar otros modelos.
- Análisis de contact centers y soporte: separación de agente y cliente en grabaciones mono para métricas de tiempo de habla, interrupciones y adherencia a guion, ejecutable en estaciones de trabajo con Snapdragon X Elite sin infraestructura adicional.
- Aplicaciones de accesibilidad y notas personales: identificación de interlocutores en grabaciones domésticas o de campo, donde el bajo consumo de la NPU permite procesar horas de audio en batería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (por ejemplo, EER en VoxCeleb) en la información disponible. Los únicos datos de rendimiento publicados son de latencia y paridad numérica:

| Metrica | Valor |
|---|---|
| Latencia p50 en NPU (Snapdragon X Elite, HTP v73) | 188,3 ms |
| Latencia p95 en NPU | 188,7 ms |
| Latencia en CPU SIMD (referencia) | 561,1 ms |
| Aceleración frente a CPU | 3,0x |
| Paridad coseno media vs FP32 | 0,99999 |
| Paridad coseno mínima vs FP32 | 0,99999 |
| Nodos en CPU (fallback) | 0 (`other_nodes=0`) |

## Requisitos de hardware

- Hardware objetivo único: Qualcomm Snapdragon X Elite con Hexagon HTP v73 (SoC model 60). El binario de contexto QNN está compilado para esa NPU y no es portable a otras versiones de HTP sin recompilación.
- VRAM/RAM: no disponible; el binario de contexto ocupa 67,70 MB (70.987.776 bytes) y el repo completo 0,1 GB, por lo que la huella de memoria es reducida, pero no se publica el consumo en tiempo de ejecución.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el artefacto no está pensado para CUDA y no se documenta un camino de ejecución en GPU NVIDIA.
- CPU: existe una referencia de ejecución en CPU SIMD (561,1 ms por ventana), pero el repositorio no incluye instrucciones ni un ONNX genérico separado para ese modo.
- Opciones de despliegue: ONNX Runtime con el Execution Provider QNN de Qualcomm, cargando el wrapper ONNX y el binario de contexto HTP. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Throughput estimado: a partir de la latencia p50 de 188,3 ms por ventana de 3 s, el límite teórico es de aproximadamente 5,3 ventanas por segundo en un solo hilo de NPU, muy por encima de los 0,33 windows/s necesarios para tiempo real; no se publican medidas de throughput con lotes o concurrencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Contexto o ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diarizeapp/redimnet2-b6-multi-onnx-qnn | Embeddings de hablante, build QNN para NPU | Log-mel 72x300 / vector 192 | Ventana fija de 3 s | MIT | Hugging Face, requiere Snapdragon X Elite |
| PalabraAI/redimnet2 (modelo base) | Embeddings de hablante | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de la familia ReDimNet / ECAPA-TDNN / x-vector | Embeddings de hablante | Espectrogramas / vectores de hablante | Ventanas de 2-3 s típicas | variable | Repositorios públicos y frameworks como SpeechBrain o pyannote |

La comparación cuantitativa con alternativas (EER, DER, latencia) no está disponible en la información proporcionada. La diferencia diferencial de esta build frente a cualquier alternativa es el offload completo a NPU Hexagon con paridad FP32 y latencia sub-200 ms.

## Limitaciones y advertencias

- Dependencia de hardware: el binario de contexto QNN está compilado para HTP v73 y SoC model 60 (Snapdragon X Elite); no funcionará en otras NPU Qualcomm ni en GPU/CPU genéricas sin recompilación.
- Ventana fija de 3 s: la entrada está definida como `[1, 1, 72, 300]`; audios más largos requieren segmentación externa y agregación de embeddings, y audios más cortos requieren padding, lo que puede degradar la calidad del embedding.
- Sin datos de calidad biométrica: no se publican tasas de error (EER), DER ni resultados en conjuntos como VoxCeleb, por lo que el rendimiento en verificación y diarización reales no puede validarse con la información disponible.
- Riesgo de confusión entre hablantes: como todo sistema de embeddings, voces similares, ruido, solapamientos o cambios de canal pueden producir asignaciones erróneas; se recomienda calibrar umbrales de coseno con datos propios.
- Idiomas no documentados: aunque la variante se denomine multilingüe, no se especifica la lista de idiomas ni el rendimiento por idioma.
- Sesgos: no se documentan sesgos por género, edad, acento o procedencia; en aplicaciones biométricas esto exige evaluación propia antes de producción.
- Privacidad: los embeddings de voz son datos biométricos; su almacenamiento y comparación están sujetos a normativa de protección de datos (RGPD en la UE), incluso si el cómputo es local.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni condiciones adicionales del modelo base más allá de la licencia declarada.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/redimnet2-b6-multi-onnx-qnn
- Modelo base: https://huggingface.co/PalabraAI/redimnet2
