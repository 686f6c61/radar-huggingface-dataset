# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja` es la exportación a ONNX del checkpoint japonés (float32, dequantizado) del modelo TinyASR de la arquitectura Zapformer, publicado originalmente en el repositorio `TelegramMessenger/TinyASR`. El modelo realiza reconocimiento automático del habla (ASR) en japonés y está empaquetado específicamente para su uso con el runtime `sherpa-onnx` (k2-fsa), que permite inferencia local en CPU o GPU sin framework de Python pesado.

La relevancia práctica es de ingeniería más que de investigación: se trata de una conversión de pesos (encoder, decoder y joiner en un esquema de reconocimiento tipo transducer) más cuantización int8 dinámica de ONNX Runtime, de modo que el modelo puede integrarse en aplicaciones de transcripción offline con dependencias mínimas. El repo ocupa 1,0 GB y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial según los términos de dicha licencia.

La información publicada por el autor es mínima: no hay detalles sobre número de parámetros, ventana de contexto, latencia ni datos de entrenamiento más allá del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (modelo base TinyASR de TelegramMessenger), exportado como encoder, decoder y joiner ONNX (esquema transducer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | archivos `*.int8.onnx` generados con cuantización dinámica de ONNX Runtime a partir de grafos FP32 |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (además, el repo base contiene safetensors float32 con extensión `.dequantized.safetensors`) |

## Arquitectura y entrenamiento

El modelo procede de TinyASR de TelegramMessenger y utiliza la arquitectura Zapformer, según se deduce del nombre del repositorio y de la model card. La exportación a sherpa-onnx separa el modelo en tres componentes estándar de transducer: encoder, decoder y joiner, generados con `scripts/tiny_asr/export_onnx.py`. Además, se convirtió el archivo `tokens.json` original del upstream a `tokens.txt`, formato que espera sherpa-onnx para su vocabulario.

El checkpoint de partida es el archivo `ja/model.dequantized.safetensors` del repositorio `TelegramMessenger/TinyASR`, con digest SHA-256 `7b9be41eb965c671307c74a477389b986192d01b4b35a2bf525268e3bc014121` según la model card. No se ha publicado información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del modelo más allá del propio diseño Zapformer y de la cuantización int8 aplicada en la exportación.

## Capacidades

- Reconocimiento automático del habla (ASR) en japonés, con salida de transcripción de audio.
- Ejecución offline mediante sherpa-onnx, sin necesidad de un stack de Python completo en tiempo de inferencia.
- Dos variantes de peso disponibles en el repo: grafos FP32 exportados a ONNX y versiones cuantizadas `*.int8.onnx` para reducir huella de memoria y acelerar en CPU.
- Integración con el ecosistema k2-fsa / sherpa-onnx (pipeline transducer con encoder, decoder y joiner).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es específicamente de ASR).
- Capacidades multilingües: no; únicamente japonés.
- Capacidades especiales: la model card solo describe la exportación a ONNX y la cuantización; no se documentan características adicionales como detección de idioma o puntuación.

## Casos de uso

- Transcripción offline de audio en japonés en aplicaciones de escritorio o móviles: el modelo se ejecuta con sherpa-onnx sin requerir una GPU dedicada, lo que lo hace adecuado para portar transcripción local en dispositivos con recursos limitados.
- Subtitulado automático de vídeo en japonés en entornos sin conexión: al ser un pipeline transducer ONNX, se puede llamar desde código C++ o Python y consumir archivos de audio locales.
- Sistemas de voz para atención al cliente en japonés: se utilizaría como módulo de ASR antes de un modelo de lengua o NLU, integrando la salida del joiner con el vocabulario `tokens.txt`.
- Investigación sobre ASR compacto: el modelo sirve como referencia reproducible para comparar variantes FP32 frente a int8 en cuanto a precisión y latencia, gracias a que el repo incluye ambos formatos.
- Evaluación de pipelines k2-fsa/sherpa-onnx en producción: es útil como caso de prueba de exportación de modelos Zapformer a runtime ONNX y para validar el flujo `export_onnx.py` sobre checkpoints de Tokio/TinyASR.
- Pruebas de integración de transcripción en dispositivos de borde (edge): al estar cuantizado a int8 y ser un modelo pequeño en origen (TinyASR), encaja en Raspberry Pi, NUC o dispositivos similares con CPU.
- Generación de datasets de evaluación en japonés a partir de audios etiquetados: se podría usar como baseline en comparaciones con otros ASR del ecosistema sherpa-onnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,0 GB; el tamaño concreto de cada grafo ONNX (FP32 e int8) no está desglosado en la model card.
- VRAM estimada: no disponible; al tratarse de una exportación ONNX para sherpa-onnx, el modelo puede ejecutarse en CPU, en cuyo caso la VRAM no es el factor limitante sino la RAM del sistema.
- GPU recomendadas: no disponible; no hay documentación específica de perfil de GPU para esta conversión.
- Compatibilidad con GPU de consumo: no disponible de manera explícita; al ser un modelo TinyASR es plausible que quepa en cualquier GPU de consumo, pero la model card no lo confirma.
- Opciones de despliegue: sherpa-onnx (runtime principal para el que fue exportado); ONNX Runtime como runtime de inferencia subyacente. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un ASR transducer ONNX).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja | Zapformer (TinyASR), exportado a ONNX | no disponible | no disponible | Apache-2.0 | HF, sherpa-onnx |
| TelegramMessenger/TinyASR (checkpoint ja) | Zapformer (modelo base) | no disponible | no disponible | no disponible (consultar repositorio base) | HF |
| sherpa-onnx (otros modelos ASR del ecosistema k2-fsa) | variados (transducer, conformer, etc.) | variable | variable | variable | GitHub, HF |

Comparativa detallada, no disponible: la model card no aporta cifras de rendimiento ni parámetros que permitan comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- El modelo está entrenado y exportado únicamente para japonés; no debe usarse para otros idiomas sin verificación.
- La información publicada es mínima: no hay número de parámetros, contexto, ni datos de entrenamiento, lo que dificulta estimar capacidad y calidad.
- No hay benchmarks reportados, por lo que la precisión en comparación con otros ASR no puede comprobarse a partir de la documentación disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto reciente y con poca validación comunitaria.
- La licencia Apache-2.0 aplica al artefacto exportado; la model card remite a `LICENSE` en el repositorio upstream, por lo que conviene revisar las condiciones del modelo base `TelegramMessenger/TinyASR` antes de producción comercial.
- La cuantización int8 dinámica puede degradar ligeramente la precisión frente al grafo FP32; no se han publicado métricas comparativas.
- Riesgo de alucinación inherente a modelos de transcripción: transcribirá sonidos ambigüos como texto plausible aunque no corresponda.
- El repo base se cita con una revisión concreta del upstream (commit `7a22af6e...`); cambios posteriores en TinyASR no estarán reflejados automáticamente.
- No se documentan mecanismos de detección de voz/música ni puntuación; podría requerir preprocesado de audio adicional.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de partida: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/ja/model.dequantized.safetensors
- Árbol del upstream en la revisión citada: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audios de prueba (repositorio separado): https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/tree/2365baeacb507f821a0c8120fcee3d484dba7a07/test_wavs
