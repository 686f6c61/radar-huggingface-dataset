# jason5545/vocotype-qwen3-asr-adapter-int4

## Resumen

Vocotype Qwen3-ASR Android Adapter INT4 es un paquete de artefactos de inferencia derivados de Qwen3-ASR, preparados por el usuario jason5545 para ejecutar reconocimiento automático de voz (ASR) en dispositivos Android dentro de la aplicación Vocotype. No es un modelo base nuevo, sino un adaptador de hablante y un conjunto de binarios de decodificador cuantizados y precompilados para el acelerador NPU Hexagon HTP de Qualcomm, con el encoder en ONNX (INT4) y el decodificador en formato W8A16 residente.

El repositorio ocupa 23,5 GB y contiene tanto los binarios de contexto específicos para SM8850 / HTP V81 como una carpeta `v79/` con los equivalentes para SM8750 / HTP V79, además de pesos de normalización RMSNorm en CPU, correcciones de sesgo DC por capa y ficheros de tokenizador. La propuesta es relevante porque muestra una ruta de despliegue real de un modelo ASR de la familia Qwen3 en un IME de teclado Android, con un protocolo de sesión de decodificador residente (prefill sobre un bucket fijo de 128 tokens y decodificación greedy sobre un anillo de caché KV de 127 posiciones) y un rendimiento medido de aproximadamente 108 ms por token en SM8850.

La información pública del repositorio es escasa: no hay pipeline declarado, licencia, idiomas ni métricas de calidad del modelo. Los datos disponibles se centran en el formato de los artefactos, el contrato de ejecución en Android y la compatibilidad por generación de HTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de la familia Qwen3-ASR con adaptador de hablante Vocotype; encoder ONNX pre-fusionado y decodificador con atención GQA y FFN |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la ruta de producción usa prefill sobre un bucket fijo de 128 tokens y un anillo de caché KV de 127 posiciones) |
| Tipos de cuantizacion | Encoder: INT4 (ONNX). Decodificador: W8A16 con atención u8; prefill equalizado W8A16; RMSNorm y selección de token en FP32 en CPU |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`encoder.adapter.int4.onnx`), binarios de contexto HTP (`chunk0-rtu.bin` a `chunk7-rtu.bin`, `prefill-eq-group*.bin`), pesos FP32 (`*.f32`) y tokenizador |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base ni del adaptador: no se indica número de tokens, composición del dataset, ni si hubo RLHF o DPO. Lo que sí se describe es la arquitectura de despliegue. El encoder es un ONNX pre-fusionado que incorpora el adaptador de hablante de Vocotype y se ejecuta como primer paso del pipeline. El decodificador se divide en chunks residentes de cuatro capas cada uno (`chunk0-rtu.bin` a `chunk6-rtu.bin`) más un chunk de salida con normalización final y LM head de vocabulario completo (`chunk7-rtu.bin`). La expansión de KV de GQA está plegada en la dimensión M del head Q.

El prefill utiliza núcleos de capa de atención y FFN equalizados en W8A16 (`prefill-eq-group3000.bin` a `prefill-eq-group3003.bin`) y un head de salida prefill (`prefill-eq-group2099.bin`). Las normalizaciones RMSNorm de cada capa se ejecutan en CPU con pesos FP32 (`decoder_layer*_input_norm.f32` y `decoder_layer*_post_attention_norm.f32`), igual que las sumas residuales y la selección de token. Existe además un vector de corrección DC por capa para la FFN (`decoder_ffn_dc.f32`), medido en SM8850 y restado antes de la suma residual de la FFN. Los binarios de contexto y el vector DC son específicos de la generación de HTP: el DC de V81 rompe la salida en V79, por lo que un dispositivo V79 debe usar conjuntamente los bins y el DC de `v79/`.

## Capacidades

- Reconocimiento automático de voz (ASR) en dispositivo mediante el pipeline encoder ONNX más decodificador residente en NPU Hexagon HTP.
- Adaptación de hablante mediante el adaptador Vocotype incluido en el encoder pre-fusionado.
- Decodificación greedy sobre un anillo de caché KV de 127 posiciones tras un prefill de 128 tokens.
- Soporte de sesgo de palabras clave de contexto (*hotword bias*) mediante el contrato de runtime `runtime/context-hotword-bias-20260705/`.
- Ejecución híbrida NPU/CPU: MatMul, atención, FFN y head de salida en HTP; RMSNorm, residuales y selección de token en CPU.
- Compatibilidad con dos generaciones de HTP: SM8850 / V81 (binarios en la raíz) y SM8750 / V79 (carpeta `v79/`).
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión, audio fuera del ASR ni multilingüismo.

## Casos de uso

- Dictado por voz en teclado Android (IME): el paquete está diseñado exactamente para la ruta de producción de Vocotype, con prefill de 128 tokens y decodificación incremental sobre anillo KV, lo que permite transcripción continua sin salir del teclado.
- Reconocimiento de voz offline en dispositivos de gama alta con Snapdragon: al ejecutar el decodificador en la NPU Hexagon y no depender de servicios en la nube, es adecuado para escenarios sin conectividad o con requisitos de privacidad.
- Personalización de vocabulario por contexto: el contrato de *hotword bias* permite sesgar el reconocimiento hacia nombres propios, términos técnicos o jerga del usuario en aplicaciones de mensajería o productividad.
- Integración en aplicaciones de notas y transcripción: el encoder ONNX pre-fusionado con adaptador de hablante se puede invocar desde un runtime ONNX en Android antes de pasar al decodificador residente.
- Evaluación de adaptadores de hablante: el repositorio sirve como referencia para estudiar cómo se pliega un adaptador de hablante en un encoder Qwen3-ASR y cómo se cuantiza a INT4 para móvil.
- Despliegue de ASR de bajo consumo en chipsets SM8750 y SM8850: la separación de binarios por generación de HTP y el manifiesto con SHA-256 en `v79/MANIFEST.txt` facilitan la verificación de integridad en pipelines de distribución de la app.
- Benchmarking de latencia en NPU: con ~108 ms/token medidos en SM8850, el paquete permite comparar el rendimiento de decodificación W8A16 en HTP frente a alternativas en CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU u otros) en la información disponible. El único dato de rendimiento proporcionado es de latencia: aproximadamente 108 ms por token en decodificación paso a paso sobre SM8850 con el layout W8A16 actual, con verificación de fixture de 26/26 tokens y regresión con audio en vivo el 2026-08-11.

| Metrica | Valor |
|---|---|
| Latencia de decodificación (SM8850, W8A16) | ~108 ms/token |
| Verificación de fixture | 26/26 tokens |
| Regresión con audio en vivo | 2026-08-11 |
| WER / calidad ASR | no disponible |

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP: obligatoria para el decodificador. Generaciones soportadas: SM8850 / HTP V81 (binarios en la raíz) y SM8750 / HTP V79 (carpeta `v79/`).
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 23,5 GB en disco, aunque la huella en ejecución es menor porque los chunks son residentes y se cargan por etapas.
- GPU de escritorio: no aplica; el paquete está orientado a NPU móvil y CPU para las operaciones de normalización y selección de token.
- CPU: ejecuta RMSNorm, sumas residuales y selección de token; requiere pesos FP32 (`decoder_layer*_input_norm.f32`, `decoder_layer*_post_attention_norm.f32`, `decoder_ffn_dc.f32`).
- Opciones de despliegue: runtime ONNX para el encoder y sesión de decodificador residente con binarios de contexto HTP para el decodificador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible más allá de los ~108 ms/token de decodificación en SM8850.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este paquete con alternativas de la misma categoría (adaptadores ASR para Android o despliegues de Qwen3-ASR en NPU). No hay información pública sobre parámetros, contexto, licencia ni rendimiento de calidad que permita una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vocotype Qwen3-ASR Adapter INT4 | no disponible | no disponible (prefill 128 tokens, KV ring 127) | no disponible | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido; es un riesgo relevante antes de integrarlo en producción.
- Dependencia estricta de hardware: los binarios de contexto HTP y el vector DC son específicos de la generación de NPU. Usar el DC de V81 en un dispositivo V79 rompe la salida, y viceversa.
- Contexto muy acotado en la ruta de producción: prefill fijo de 128 tokens y anillo KV de 127 posiciones, lo que limita la transcripción a segmentos cortos por sesión.
- Decodificación greedy: no se documenta muestreo ni estrategias de búsqueda alternativas.
- Idiomas no disponibles: no se indica qué idiomas reconoce el modelo base ni el adaptador.
- Sin métricas de calidad: no hay WER ni evaluaciones publicadas, por lo que no se puede valorar la precisión del reconocimiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento más allá de las actualizaciones del autor.
- El contenido de los binarios no es inspeccionable como pesos estándar; la depuración y la portabilidad a otros runtimes requieren herramientas específicas del ecosistema Qualcomm.
- Riesgo de alucinación en ASR: no se documentan mecanismos de confianza ni de detección de audio fuera de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jason5545/vocotype-qwen3-asr-adapter-int4
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
